#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Version espagnole : pages du journal et référencement. Idempotent.

  python3 scripts/build_es.py

À relancer après scripts/build_seo_pages.py (qui régénère le journal français/anglais et le sitemap sans l'espagnol).

Ce que fait ce script :
  1. blog/es/*.html : les articles et l'index du journal en espagnol. L'en-tête et le pied de page viennent de la page
     anglaise déjà générée (blog/en/), le texte de scripts/blog_content_es.py.
  2. Balise hreflang « es » ajoutée aux pages du journal français et anglais.
  3. seo/sitemap.xml : adresses espagnoles (pages de seo/pages-es.json et journal) et leurs balises hreflang.

Routes : /es/blog et /es/blog/:s sont déclarées dans vercel.json.
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import blog_content as BC
import blog_content_es as ES

SITE = 'https://marqueengros.com'
U = ES.UI
assert len(ES.ARTICLES) == len(BC.ARTICLES), 'blog_content_es.py : un article espagnol par article de blog_content.py'
e = lambda s: html.escape(str(s), quote=True)


def short(s, n):
    s = re.sub(r'\s+', ' ', s).strip()
    if len(s) <= n: return s
    return s[:n - 1].rsplit(' ', 1)[0].rstrip(' ,;:·-') + '…'


def _inline(s):
    s = e(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return re.sub(r'\[(.+?)\]\((.+?)\)', lambda m: f'<a href="{html.unescape(m.group(2))}">{m.group(1)}</a>', s)


def md(text):
    out = []
    for blk in re.split(r'\n\s*\n', text.strip()):
        lines = blk.split('\n')
        if all(l.startswith('- ') for l in lines):
            out.append('<ul>' + ''.join(f'<li>{_inline(l[2:])}</li>' for l in lines) + '</ul>')
        elif blk.startswith('## ') or blk.startswith('### '):
            n = 3 if blk.startswith('### ') else 2
            out.append(f'<h{n}>{_inline(lines[0][n + 1:])}</h{n}>')
            rest = '\n'.join(lines[1:])
            if rest.strip(): out.append(md(rest))
        else:
            out.append(f'<p>{_inline(" ".join(lines))}</p>')
    return '\n'.join(out)


# Adresses anglaises -> espagnoles dans l'en-tête et le pied de page (les pages sans version espagnole restent en anglais).
LINKS = [('/en/brands/', '/es/marcas/'), ('/en/collections', '/es/colecciones'), ('/en/contact', '/es/contacto'),
         ('/en/trade-account', '/es/cuenta-profesional'), ('/en/mentions-legales', '/es/aviso-legal'), ('/en/blog', '/es/blog')]
CHROME = [('Trade customers only · France and export', 'Venta exclusiva para profesionales · Francia y exportación'),
          ('aria-label="Brands"', 'aria-label="Marcas"'), ('>Catalogue<', '>Catálogo<'), ('>Contact<', '>Contacto<'),
          ('>Open my pro account<', '>Abrir mi cuenta profesional<'), ('>Pro account<', '>Cuenta profesional<'),
          ('© 2026 Marque en Gros. All rights reserved.', '© 2026 Marque en Gros. Todos los derechos reservados.'),
          ('>Journal<', '>Revista<'), ('>Market brands<', '>Marcas del mercado<'), ('>Legal notice<', '>Aviso legal<')]


def chrome(page_en, title, desc, canon, fr, en, graph, article):
    """En-tête et pied de page de la page anglaise, passés en espagnol."""
    a, b = page_en.index('<main class="wrap">'), page_en.index('</main>')
    top, bottom = page_en[:a], page_en[b + len('</main>'):]

    def sub(pat, rep, s, what):
        out, n = re.subn(pat, lambda m: rep, s, count=1, flags=re.S)
        if not n: raise SystemExit('build_es.py : élément introuvable dans la page anglaise : ' + what)
        return out
    top = re.sub(r'\n<link rel="alternate" hreflang="es" href="[^"]*">', '', top)  # page anglaise déjà passée par hreflang_on
    for x, y in LINKS: top, bottom = top.replace(f'href="{x}', f'href="{y}'), bottom.replace(f'href="{x}', f'href="{y}')
    top, bottom = top.replace('href="/en/"', 'href="/es/"'), bottom.replace('href="/en/"', 'href="/es/"')
    for x, y in CHROME: top, bottom = top.replace(x, y), bottom.replace(x, y)
    top = sub(r'<html lang="en">', '<html lang="es">', top, 'html lang')
    top = sub(r'<title>.*?</title>', f'<title>{e(title)}</title>', top, 'title')
    top = sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(desc)}">', top, 'description')
    top = sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{canon}">', top, 'canonical')
    top = sub(r'<link rel="alternate" hreflang="en" href="[^"]*">', f'<link rel="alternate" hreflang="en" href="{en}">\n<link rel="alternate" hreflang="es" href="{canon}">', top, 'hreflang en')
    top = sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(title)}">', top, 'og:title')
    top = sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{e(desc)}">', top, 'og:description')
    top = sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{canon}">', top, 'og:url')
    top = sub(r'<meta property="og:locale" content="[^"]*">', '<meta property="og:locale" content="es_ES">', top, 'og:locale')
    top = sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{e(title)}">', top, 'twitter:title')
    top = sub(r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{e(desc)}">', top, 'twitter:description')
    top = sub(r'<script type="application/ld\+json">.*?</script>',
              '<script type="application/ld+json">' + json.dumps(graph, ensure_ascii=False, separators=(',', ':')) + '</script>', top, 'données structurées')
    # Bandeau du haut : liens vers les deux autres langues.
    top = sub(r'<a href="[^"]*" hreflang="fr" lang="fr">[^<]*</a>',
              f'<a href="{fr.replace(SITE, "")}" hreflang="fr" lang="fr">Version française</a> · <a href="{en.replace(SITE, "")}" hreflang="en" lang="en">English</a>', top, 'lien de langue')
    # Langue espagnole mémorisée + traduction du bandeau cookies (assets/meg-es.js)
    top = top.replace('<script src="/assets/meg-consent.js" defer></script>',
                      '<script>try{localStorage.setItem("meg-lang","es")}catch(e){}</script><script src="/assets/meg-es.js"></script>\n<script src="/assets/meg-consent.js" defer></script>', 1)
    return top, '</main>' + bottom


def url(i, lang):
    if lang == 'es': return f"{SITE}/es/blog/{ES.ARTICLES[i]['slug']}"
    return f"{SITE}{'/blog' if lang == 'fr' else '/en/blog'}/{BC.ARTICLES[i]['slug'][0 if lang == 'fr' else 1]}"


def crumbs(items):
    return '<nav class="bc" aria-label="Breadcrumb"><ol>' + ''.join(
        f'<li><a href="{e(u)}">{e(t)}</a></li>' if u else f'<li aria-current="page">{e(t)}</li>' for t, u in items) + '</ol></nav>'


def crumbs_ld(items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': n + 1, 'name': t, **({'item': SITE + u} if u else {})} for n, (t, u) in enumerate(items)]}


def read(p): return open(p, encoding='utf-8').read()
def write(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(s)


def build_article(i):
    a, src = ES.ARTICLES[i], BC.ARTICLES[i]
    canon, fr, en = url(i, 'es'), url(i, 'fr'), url(i, 'en')
    title, desc = a['title'], short(a['desc'], 158)
    page_en = read(f"blog/en/{src['slug'][1]}.html")
    og = re.search(r'<meta property="og:image" content="([^"]*)">', page_en).group(1)
    bc = [(U['home'], '/es/'), (U['j'], '/es/blog'), (short(title, 60), None)]
    graph = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', '@id': canon + '#article', 'headline': short(title, 110), 'description': desc, 'inLanguage': 'es', 'datePublished': BC.DATE, 'dateModified': BC.DATE,
         'mainEntityOfPage': canon, 'image': [og], 'articleSection': a['cat'],
         'author': {'@type': 'Organization', 'name': 'Marque en Gros', 'url': SITE}, 'publisher': {'@type': 'Organization', 'name': 'Marque en Gros', 'url': SITE}},
        crumbs_ld(bc)]}
    head_title = short(title + ' | Marque en Gros', 68) if len(title) < 52 else title
    top, bottom = chrome(page_en, head_title, desc, canon, fr, en, graph, True)
    others = [n for n in range(len(ES.ARTICLES)) if n != i][:3]
    more = ''.join(f'<a class="art-card" href="{url(n, "es").replace(SITE, "")}"><span class="eyebrow">{e(ES.ARTICLES[n]["cat"])}</span><strong>{e(ES.ARTICLES[n]["title"])}</strong></a>' for n in others)
    minutes = max(2, round(len(re.findall(r'\w+', a['body'])) / 200))
    main = f'''<main class="wrap">
{crumbs(bc)}
<article class="art">
<header><p class="eyebrow">{e(a['cat'])}</p><h1>{e(title)}</h1><p class="lead">{e(a['stand'])}</p>
<p class="art-meta">{U['by']} · {U['upd']} {BC.DATE[8:]}/{BC.DATE[5:7]}/{BC.DATE[:4]} · {minutes} {U['min_']}</p></header>

<div class="art-body">
{md(a['body'])}
</div>
<aside class="art-cta"><h2>{U['cta_t']}</h2><p>{U['cta_p']}</p><div class="ctas"><a class="btn" href="/es/cuenta-profesional">{U['cta2']}</a><a class="btn-o" href="/es/colecciones">{U['catalog']}</a></div></aside>
</article>
<section class="blk"><h2>{U['more']}</h2><div class="art-grid">{more}</div></section>
'''
    write(f"blog/es/{a['slug']}.html", top + main + bottom)


def build_index():
    canon, fr, en = SITE + '/es/blog', SITE + '/blog', SITE + '/en/blog'
    bc = [(U['home'], '/es/'), (U['j'], None)]
    cards = ''.join(f'<a class="art-card art-card-l" href="{url(n, "es").replace(SITE, "")}"><span class="eyebrow">{e(a["cat"])}</span>'
                    f'<strong>{e(a["title"])}</strong><span class="card-m">{e(a["stand"])}</span></a>' for n, a in enumerate(ES.ARTICLES))
    graph = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', '@id': canon, 'name': U['jt'], 'url': canon, 'description': U['jd'], 'inLanguage': 'es',
         'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'url': url(n, 'es'), 'name': a['title']} for n, a in enumerate(ES.ARTICLES)]}},
        crumbs_ld(bc)]}
    top, bottom = chrome(read('blog/en/index.html'), short(U['index_title'], 66), short(U['jd'], 158), canon, fr, en, graph, False)
    main = f'''<main class="wrap">
{crumbs(bc)}
<header class="cat-h"><h1>{e(U['jt'])}</h1><p class="lead">{e(U['jd'])}</p></header>
<section class="blk"><div class="art-grid">{cards}</div></section>
<section class="blk"><div class="chips"><a class="chip" href="/en/market-brands">{U['market']}</a><a class="chip" href="/es/colecciones">{U['catalog']}</a><a class="chip" href="/es/cuenta-profesional">{U['cta2']}</a></div></section>
'''
    write('blog/es/index.html', top + main + bottom)


def hreflang_on(path, es_url):
    """Ajoute la balise hreflang « es » à une page française ou anglaise du journal (une seule fois)."""
    s = read(path)
    if 'hreflang="es"' in s: return
    m = re.search(r'<link rel="alternate" hreflang="en" href="[^"]*">', s)
    if not m: raise SystemExit('build_es.py : hreflang en introuvable dans ' + path)
    write(path, s.replace(m.group(0), m.group(0) + f'\n<link rel="alternate" hreflang="es" href="{es_url}">', 1))


def sitemap(triples):
    """triples : (adresse fr, adresse en, adresse es). Ajoute l'alternative espagnole aux entrées existantes et une entrée par adresse espagnole."""
    p = 'seo/sitemap.xml'; s = read(p); today = __import__('datetime').date.today().isoformat(); add = []
    for fr, en, es in triples:
        alt = f'<xhtml:link rel="alternate" hreflang="en" href="{en}"/>'
        alt_es = f'<xhtml:link rel="alternate" hreflang="es" href="{es}"/>'
        for loc in (fr, en):
            m = re.search(r'  <url><loc>' + re.escape(loc) + r'</loc>.*?</url>\n', s)
            if m and alt_es not in m.group(0): s = s.replace(m.group(0), m.group(0).replace(alt, alt + alt_es))
        if f'<loc>{es}</loc>' not in s:
            add.append(f'  <url><loc>{es}</loc><lastmod>{today}</lastmod><xhtml:link rel="alternate" hreflang="fr" href="{fr}"/>{alt}{alt_es}'
                       f'<xhtml:link rel="alternate" hreflang="x-default" href="{fr}"/></url>\n')
    write(p, s.replace('</urlset>', ''.join(add) + '</urlset>'))
    return len(add)


for i in range(len(ES.ARTICLES)):
    build_article(i)
    hreflang_on(f"blog/fr/{BC.ARTICLES[i]['slug'][0]}.html", url(i, 'es'))
    hreflang_on(f"blog/en/{BC.ARTICLES[i]['slug'][1]}.html", url(i, 'es'))
build_index()
hreflang_on('blog/fr/index.html', SITE + '/es/blog'); hreflang_on('blog/en/index.html', SITE + '/es/blog')

pages = json.load(open('seo/pages-es.json', encoding='utf-8'))
triples = [(SITE + v['url_fr'], SITE + v['url_en'], SITE + v['url_es']) for k, v in pages.items() if k != 'Compte-Pro']
triples += [(SITE + '/blog', SITE + '/en/blog', SITE + '/es/blog')] + [(url(i, 'fr'), url(i, 'en'), url(i, 'es')) for i in range(len(ES.ARTICLES))]
n = sitemap(triples)
print(f'[build_es] {len(ES.ARTICLES)} articles + index du journal en espagnol, {n} adresse(s) ajoutée(s) au sitemap')
