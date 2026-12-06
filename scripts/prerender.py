"""Pré-rendu des pages principales : écrit leur contenu (titres, textes, liens) dans le HTML servi.

Pourquoi : une page .dc.html n'affiche son contenu qu'après exécution du JavaScript. Google l'exécute, mais pas
les robots des assistants IA ni la plupart des autres robots : ils recevaient une page sans texte.

Ce script ouvre chaque page dans Chrome (français, anglais, espagnol), relève le contenu affiché et l'enregistre :
  - seo/prerender/<Page>.fr.html, <Page>.en.html et <Page>.es.html (la source) ;
  - dans <Page>.dc.html, entre <!-- prerender:start --> et <!-- prerender:end --> (version française).
Les versions anglaise et espagnole sont posées au déploiement par scripts/build-en-pages.mjs.
Dans un navigateur, le bloc se retire de lui-même dès le chargement : l'affichage du site ne change pas.

À RELANCER après toute modification du contenu d'une page principale (textes, produits, menus) :
    node scripts/build-en-pages.mjs && python3 scripts/prerender.py && node scripts/build-en-pages.mjs
    (lance scripts/serve_local.py sur le dépôt, Chrome requis)
Le déploiement Vercel ne peut pas le faire lui-même (pas de navigateur) : le résultat est enregistré dans le dépôt.
"""
import json, os, re, subprocess, sys, time
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = {  # fichier -> (adresse française, adresse anglaise) ; l'adresse espagnole vient de seo/pages-es.json
    'Main': ('/', '/en/'), 'Collection': ('/collections', '/en/collections'), 'Contact': ('/contact', '/en/contact'),
    'Livraison': ('/livraison', '/en/delivery'), 'CGV': ('/cgv', '/en/terms'),
    'Confidentialite': ('/confidentialite', '/en/privacy'), 'Mentions-Legales': ('/mentions-legales', '/en/mentions-legales'),
    'Marque-Kaporal': ('/marques/kaporal', '/en/brands/kaporal'), 'Marque-Redskins': ('/marques/redskins', '/en/brands/redskins'),
    'Marque-Blaggio': ('/marques/maison-blaggio', '/en/brands/maison-blaggio'),
    'Marque-PoloTeam': ('/marques/polo-team', '/en/brands/polo-team'), 'Marque-Ellesse': ('/marques/ellesse', '/en/brands/ellesse'),
}
START, END = '<!-- prerender:start -->', '<!-- prerender:end -->'
# Le bloc se retire lui-même quand le JavaScript s'exécute (navigateurs, Googlebot) ; il reste pour les robots sans JavaScript.
OPEN = '<div id="meg-static"><script>document.currentScript.parentNode.remove()</script>'

EXTRACT = r"""() => {
  const KEEP = new Set(['H1','H2','H3','H4','H5','H6','P','A','UL','OL','LI','NAV','MAIN','HEADER','FOOTER','ADDRESS','SECTION','ARTICLE','STRONG','EM','TABLE','THEAD','TBODY','TR','TH','TD','DL','DT','DD','BLOCKQUOTE']);
  const SKIP = new Set(['SCRIPT','STYLE','SVG','NOSCRIPT','TEMPLATE','IFRAME','INPUT','SELECT','TEXTAREA','BUTTON','FORM','VIDEO','AUDIO','CANVAS','HELMET','LINK','META']);
  const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  const attr = s => esc(s).replace(/"/g,'&quot;');
  const hidden = el => { const c = getComputedStyle(el); return c.display === 'none' || c.visibility === 'hidden' || el.getAttribute('aria-hidden') === 'true' || el.hidden; };
  function walk(node) {
    if (node.nodeType === 3) return esc(node.nodeValue.replace(/\s+/g, ' '));
    if (node.nodeType !== 1) return '';
    const tag = node.tagName.toUpperCase();
    if (SKIP.has(tag) || node.id === 'meg-static' || hidden(node)) return '';
    if (tag === 'BR') return '<br>';
    if (tag === 'IMG') { const a = (node.getAttribute('alt') || '').trim(); return a ? ' ' + esc(a) + ' ' : ''; }
    let inner = ''; for (const c of node.childNodes) inner += walk(c);
    if (!inner.replace(/<br>/g, '').trim()) return '';
    if (tag === 'A') { const h = node.getAttribute('href'); return h ? '<a href="' + attr(h) + '">' + inner.trim() + '</a> ' : inner; }
    if (KEEP.has(tag)) { const t = tag.toLowerCase(); return '<' + t + '>' + inner.trim() + '</' + t + '>\n'; }
    const block = !/^inline/.test(getComputedStyle(node).display);
    const direct = [...node.childNodes].some(c => c.nodeType === 3 && c.nodeValue.trim());
    if (block && direct) return '<p>' + inner.trim() + '</p>\n';
    return block ? inner + '\n' : inner + ' ';
  }
  let out = ''; for (const c of document.body.childNodes) out += walk(c);
  return out.replace(/[ \t]+/g, ' ').replace(/ ?\n ?/g, '\n').replace(/\n{2,}/g, '\n').replace(/<p>[\s\/·|]*<\/p>\n?/g, '').trim();
}"""


FICHES = {'Fiche-Produit': 'kaporal', 'Fiche-Redskins': 'redskins', 'Fiche-PoloTeam': 'polo-team', 'Fiche-Blaggio': 'maison-blaggio', 'Fiche-Ellesse': 'ellesse'}
SPECIAL = {'Compte-Pro': {'fr': '/compte-pro', 'en': '/en/trade-account', 'es': '/es/cuenta-profesional'}}


def slugify(t):
    import unicodedata
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')


def relink(html, lang, es):
    """Aucun lien en .dc.html dans le contenu pré-rendu : adresses propres, et fiches produit vers leur page statique.

    Les liens des cartes produit pointent, dans la page animée, vers une fiche générique (Fiche-X.dc.html) remplie par
    le JavaScript. Pour un robot c'est une seule et même adresse : on la remplace par la page du produit
    (/marques/<marque>/<produit>), trouvée à partir du nom affiché. Sans page correspondante, le texte reste, sans lien.
    Pas de pages produit en espagnol pour l'instant : en espagnol le nom reste en texte simple."""
    def sub(m):
        name, tail, text = m.group(1), m.group(2) or '', m.group(3)
        if name in PAGES:
            url = {'fr': PAGES[name][0], 'en': PAGES[name][1], 'es': es[name]['url_es']}[lang]
            return f'<a href="{url}{tail if tail.startswith("#") else ""}">{text}</a>'
        if name in SPECIAL:
            return f'<a href="{SPECIAL[name][lang]}">{text}</a>'
        brand = next((b for k, b in FICHES.items() if name == k or name.startswith(k + '-')), None)
        if brand and lang in ('fr', 'en'):
            folder = os.path.join(ROOT, 'produits', lang, brand)
            slugs = sorted((f[:-5] for f in os.listdir(folder) if f.endswith('.html')), key=len, reverse=True)
            t = slugify(re.sub(r'<[^>]+>', '', text))
            t = t[len(brand) + 1:] if t.startswith(brand + '-') else t
            hit = next((x for x in slugs if t == x or t.startswith(x + '-')), None)
            if hit:
                return f'<a href="{"/marques/" if lang == "fr" else "/en/brands/"}{brand}/{hit}">{text}</a>'
        return text
    return re.sub(r'<a href="(?:\./|/)?([A-Za-z-]+)\.dc\.html([?#][^"]*)?">(.*?)</a>', sub, html, flags=re.S)


def main():
    port = 8791
    srv = None
    base = os.environ.get('MEG_BASE')
    if not base:
        emu = os.environ.get('MEG_SERVER', os.path.join(ROOT, 'scripts/serve_local.py'))
        if not os.path.isfile(emu):
            sys.exit("Serveur local introuvable : indiquer MEG_BASE=http://… (site servi avec les mêmes routes que Vercel).")
        srv = subprocess.Popen([sys.executable, '-I', emu, ROOT, str(port)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        base = f'http://127.0.0.1:{port}'; time.sleep(1.5)
    es = json.load(open(os.path.join(ROOT, 'seo/pages-es.json'), encoding='utf-8'))
    os.makedirs(os.path.join(ROOT, 'seo/prerender'), exist_ok=True)
    report = {}
    try:
        with sync_playwright() as pw:
            b = pw.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'), args=['--no-sandbox'])
            for page, urls in PAGES.items():
                for lang, url in zip(('fr', 'en', 'es'), urls + (es[page]['url_es'],)):
                    ctx = b.new_context(viewport={'width': 1440, 'height': 900}, locale={'fr': 'fr-FR', 'en': 'en-GB', 'es': 'es-ES'}[lang])
                    pg = ctx.new_page(); errs = []
                    pg.on('pageerror', lambda e: errs.append(str(e)))
                    pg.goto(base + url, wait_until='networkidle'); pg.wait_for_timeout(1500)
                    html = pg.evaluate(EXTRACT)
                    ctx.close()
                    html = relink(html, lang, es)
                    if '.dc.html' in html:
                        sys.exit(f'Pré-rendu refusé pour {url} : il reste un lien en .dc.html')
                    if errs or '{{' in html or '<h1>' not in html or len(html) < 800:
                        sys.exit(f'Pré-rendu refusé pour {url} : erreurs={errs[:1]} variables={"{{" in html} h1={"<h1>" in html} taille={len(html)}')
                    open(os.path.join(ROOT, f'seo/prerender/{page}.{lang}.html'), 'w', encoding='utf-8').write(html + '\n')
                    report[url] = len(html)
            b.close()
    finally:
        if srv: srv.terminate()
    for page in PAGES:
        f = os.path.join(ROOT, page + '.dc.html'); s = open(f, encoding='utf-8').read()
        block = START + OPEN + '\n' + open(os.path.join(ROOT, f'seo/prerender/{page}.fr.html'), encoding='utf-8').read() + '</div>' + END
        if START in s:
            s = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda m: block, s, flags=re.S)
        else:
            assert s.count('<body>\n<x-dc>') == 1, f
            s = s.replace('<body>\n<x-dc>', '<body>\n' + block + '\n<x-dc>')
        open(f, 'w', encoding='utf-8').write(s)
    print(json.dumps(report, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
