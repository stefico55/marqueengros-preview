#!/usr/bin/env python3
"""Génère les pages SEO statiques de marqueengros.com.

  python3 scripts/build_seo_pages.py            # pré-lancement : noindex
  python3 scripts/build_seo_pages.py --index    # mise en ligne : index, follow

Source de vérité : ALL_MODELS dans Collection.dc.html (+ détails des Fiche-*.dc.html).
Sorties (à committer) :
  produits/{fr,en}/<marque>/<modele>.html     -> /marques/<marque>/<modele>  | /en/brands/<marque>/<modele>
  categories/{fr,en}/<famille>.html           -> /vetements/<famille>        | /en/clothing/<famille>
  seo/sitemap.xml, seo/llms-full.txt
Les routes propres sont déclarées dans vercel.json (script scripts/build_vercel_routes.py).
"""
# --- GARDE-FOU (02/12/2026) -------------------------------------------------------------------
# Cette version du générateur est EN RETARD sur les pages publiées : elle ne connaît pas le type
# « Blouson / Veste » (KeyError) et produit un ancien en-tête (logo en texte). Lancée telle quelle,
# elle SUPPRIME les pages de produits/ et categories/ avant de planter.
# Avant de la relancer : la remettre à niveau (comparer sa sortie aux fichiers en place), puis
# retirer ce garde-fou. Les liens et le sitemap ont été corrigés directement dans les fichiers.
import sys as _sys
if '--force' not in _sys.argv:
    _sys.exit("build_seo_pages.py : générateur en retard sur les pages publiées, voir le garde-fou en tête de fichier.")
_sys.argv.remove('--force')
# ----------------------------------------------------------------------------------------------
import argparse, glob, html, json, os, re, unicodedata
from collections import OrderedDict, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SITE = 'https://marqueengros.com'
TODAY = '2026-11-30'
ap = argparse.ArgumentParser(); ap.add_argument('--index', action='store_true'); ARGS = ap.parse_args()
ROBOTS = 'index, follow, max-image-preview:large' if ARGS.index else 'noindex, nofollow'
ROBOTS_NOTE = '' if ARGS.index else '<!-- PRÉ-LANCEMENT : relancer le script avec --index à la mise en ligne -->'

BR = {  # code: nom, slug, fiche, clé localStorage
    'PT': ('Polo Team', 'polo-team', 'Fiche-PoloTeam.dc.html', 'poloteam'),
    'MB': ('Maison Blaggio', 'maison-blaggio', 'Fiche-Blaggio.dc.html', 'blaggio'),
    'RD': ('Redskins', 'redskins', 'Fiche-Redskins.dc.html', 'redskins'),
    'KP': ('Kaporal', 'kaporal', 'Fiche-Produit.dc.html', 'kaporal'),
    'EL': ('Ellesse', 'ellesse', 'Fiche-Ellesse.dc.html', 'ellesse'),
}
# Statut de Maison des Marques par marque (fourni par le client le 30/11/2026). Redskins : non précisé -> aucune mention.
STATUS = {'RD': ('Outlet', 'Outlet'), 'KP': ('Distributeur licencié Kaporal', 'Licensed Kaporal distributor'), 'EL': ('Distributeur licencié Ellesse', 'Licensed Ellesse distributor'),
          'MB': ('Marque Maison des Marques', 'A Maison des Marques brand'), 'PT': ('Marque Maison des Marques', 'A Maison des Marques brand')}
# type: (slug FR, pluriel FR, singulier FR, slug EN, pluriel EN, singulier EN, genre)
TY = OrderedDict([
    ('Blouson', ('blousons', 'Blousons', 'blouson', 'blouson-jackets', 'Blouson jackets', 'blouson jacket')),
    ('Veste', ('vestes', 'Vestes', 'veste', 'jackets', 'Jackets', 'jacket')),
    ('Gilet', ('gilets', 'Gilets', 'gilet', 'gilets', 'Gilets', 'gilet')),
    ('Sweat', ('sweats', 'Sweats', 'sweat', 'sweatshirts', 'Sweatshirts', 'sweatshirt')),
    ('Pull', ('pulls', 'Pulls', 'pull', 'jumpers', 'Jumpers', 'jumper')),
    ('Polo', ('polos', 'Polos', 'polo', 'polo-shirts', 'Polo shirts', 'polo shirt')),
    ('T-shirt', ('t-shirts', 'T-shirts', 't-shirt', 't-shirts', 'T-shirts', 't-shirt')),
    ('Jogging', ('joggings', 'Joggings', 'jogging', 'joggers', 'Joggers', 'jogger')),
    ('Basket', ('baskets', 'Baskets', 'basket', 'sneakers', 'Sneakers', 'sneaker')),
    ('Pantalon', ('pantalons', 'Pantalons', 'pantalon', 'trousers', 'Trousers', 'trousers')),
    ('Jean', ('jeans', 'Jeans', 'jean', 'jeans', 'Jeans', 'jeans')),
    ('Bermuda', ('bermudas', 'Bermudas', 'bermuda', 'shorts', 'Shorts', 'shorts')),
    ('Chemise', ('chemises', 'Chemises', 'chemise', 'shirts', 'Shirts', 'shirt')),
    ('Ensemble', ('ensembles', 'Ensembles', 'ensemble', 'sets', 'Sets', 'set')),
])
COL_EN = {'noir': 'black', 'blanc': 'white', 'gris': 'grey', 'bleu': 'blue', 'ciel': 'sky blue', 'clair': 'light', 'foncé': 'dark', 'chiné': 'marl',
          'marine': 'navy', 'rouge': 'red', 'rose': 'pink', 'vert': 'green', 'jaune': 'yellow', 'kaki': 'khaki', 'crème': 'cream', 'écru': 'ecru',
          'cassé': 'off-white', 'pétrole': 'petrol', 'argent': 'silver', 'or': 'gold', 'brut': 'raw', 'délavé': 'washed', 'sable': 'sand',
          'sauge': 'sage', 'lagon': 'lagoon', 'corail': 'coral', 'lavande': 'lavender', 'vieux': 'dusty', 'pastel': 'pastel', 'jean': 'denim',
          'total': 'total', 'bordeaux': 'burgundy', 'anthracite': 'anthracite', 'beige': 'beige', 'camel': 'camel', 'taupe': 'taupe', 'stone': 'stone',
          'denim': 'denim', 'navy': 'navy', 'bleach': 'bleach', 'full': 'full', 'off': 'off', 'white': 'white', 'black': 'black', 'et': 'and'}


def slugify(s):
    s = unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def e(s):
    return html.escape(str(s), quote=True)


def arr(s, name):
    i = s.find(name + ' = [')
    if i < 0: return []
    j = s.find('[', i); d = 0
    for k in range(j, len(s)):
        if s[k] == '[': d += 1
        elif s[k] == ']':
            d -= 1
            if d == 0: return json.loads(s[j:k + 1])
    return []


# ---------- données ----------
col = open('Collection.dc.html', encoding='utf-8').read()
ALL = json.loads(re.search(r'ALL_MODELS\s*=\s*(\[.*?\]);\n', col, re.S).group(1))
EXTRA = {}
for code, f, names in [('PT', 'Fiche-PoloTeam.dc.html', ['MODELS']), ('MB', 'Fiche-Blaggio.dc.html', ['HIVER_MODELS', 'ETE_MODELS']),
                       ('RD', 'Fiche-Redskins.dc.html', ['MODELS']), ('KP', 'Fiche-Produit.dc.html', ['MODELS']), ('EL', 'Fiche-Ellesse.dc.html', ['MODELS'])]:
    t = open(f, encoding='utf-8').read()
    for n in names:
        for m in arr(t, 'const ' + n):
            EXTRA[(code, m['key'].lower())] = m
            EXTRA[(code, m['name'].lower())] = m

models = []
seen = defaultdict(int)
for m in ALL:
    ex = EXTRA.get((m['b'], m['ok'].lower())) or EXTRA.get((m['b'], m['name'].lower())) or {}
    exc = {c['k']: c for c in ex.get('cols', [])}
    cols = []
    for c in m['cols']:
        x = exc.get(c['k'], {})
        cols.append({**c, **{k: v for k, v in x.items() if k in ('box', 'szl', 'rg', 'imgB', 'ppc', 'ean', 'sl')}})
    slug = slugify(m['name'])
    if seen[(m['b'], slug)]:
        slug = slugify(m['ok'].replace('-' + m['b'].lower(), ''))
        if seen[(m['b'], slug)]: slug = slugify(m['ok'])
    seen[(m['b'], slugify(m['name']))] += 1; seen[(m['b'], slug)] += 1
    models.append({**m, 'cols': cols, 'slug': slug, 'desc': ex.get('desc', ''), 'comp': ex.get('comp', ''), 'ref': ex.get('ref', '')})
# unicité
ids = [(m['b'], m['slug']) for m in models]
assert len(ids) == len(set(ids)), [i for i in ids if ids.count(i) > 1]


# ---------- textes ----------
def col_name(n, lang):
    if lang == 'fr': return n
    def tr(part):
        w = [COL_EN.get(x.lower(), x.lower()) for x in part.split()]
        if len(w) > 1 and w[-1] in ('dark', 'light', 'marl'): w = [w[-1]] + w[:-1]
        return ' '.join(w)
    return ' / '.join(tr(x) for x in n.split('/')).capitalize()


def box_en(s):
    for a, b in [('Carton de', 'Carton of'), ('Pack de', 'Pack of'), ('Lot de', 'Lot of'), ('pièces', 'pieces'), ('paires', 'pairs'), ('coloris', 'colours'), (' par ', ' per ')]:
        s = s.replace(a, b)
    return s


def sizes(m):
    c = m['cols'][0]
    if c.get('szl'): return (c['szl'][0] + ' – ' + c['szl'][-1])
    if c.get('rg'): return c['rg'].replace(' à ', ' – ')
    return 'S – XXL'


def pack(m, lang):
    boxes = []
    for c in m['cols']:
        b = c.get('box', '')
        if b and b not in boxes: boxes.append(b)
    if boxes:
        t = ' / '.join(boxes[:2])
        return t if lang == 'fr' else box_en(t)
    p = m['cols'][0].get('pcs')
    if p: return (f'{p} pièces par pack' if lang == 'fr' else f'{p} pieces per pack')
    return 'Vendu par packs complets' if lang == 'fr' else 'Sold by full packs'


def season(m, lang):
    if m['season'] == 'ete': return 'Collection Printemps-Été 27' if lang == 'fr' else 'Spring-Summer 27 collection'
    if m['season'] == 'hiver': return 'Collection Automne-Hiver' if lang == 'fr' else 'Autumn-Winter collection'
    return 'Toute l’année' if lang == 'fr' else 'All year round'


def url_prod(m, lang):
    return f"{SITE}/marques/{BR[m['b']][1]}/{m['slug']}" if lang == 'fr' else f"{SITE}/en/brands/{BR[m['b']][1]}/{m['slug']}"


def url_cat(t, lang):
    return f"{SITE}/vetements/{TY[t][0]}" if lang == 'fr' else f"{SITE}/en/clothing/{TY[t][3]}"


def url_brand(b, lang):
    return f"{SITE}/marques/{BR[b][1]}" if lang == 'fr' else f"{SITE}/en/brands/{BR[b][1]}"


def abs_img(p):
    p = p.split('?')[0]
    return SITE + '/' + p.lstrip('./')


def rel_img(p):
    return '/' + p.lstrip('./')


def short(s, n):
    s = re.sub(r'\s+', ' ', s).strip()
    if len(s) <= n: return s
    s = s[:n - 1].rsplit(' ', 1)[0].rstrip(' ,;:·-')
    return s + '…'


def sub_txt(m, lang):
    s = m['sub']
    if lang == 'fr': return s
    import re as _r
    mo = _r.search(r'pack de (\d+) par coloris', s)
    return (f'{TY[m["type"]][5].capitalize()} · pack of {mo.group(1)} per colour' if mo else TY[m['type']][5].capitalize())


def title_desc(m, lang):
    bn = BR[m['b']][0]; t = m['type']; n = len(m['cols'])
    if lang == 'fr':
        title = f"{m['name'].title() if m['name'].isupper() and len(m['name'])>3 else m['name']} {bn} en gros, {TY[t][2]} | Marque en Gros"
        title = f"{m['name']} {bn} : {TY[t][2]} en gros | Marque en Gros"
        d = f"{TY[t][2].capitalize()} {m['name']} {bn} en gros : {n} coloris, {pack(m,'fr').lower() if not pack(m,'fr').startswith('Vendu') else 'vente par packs'}. Réservé aux professionnels, prix grossiste après connexion pro."
    else:
        title = f"{m['name']} {bn}: wholesale {TY[t][5]} | Marque en Gros"
        d = f"{m['name']} {bn} {TY[t][5]} wholesale: {n} colours, {pack(m,'en').lower()}. Trade customers only, wholesale prices after pro login."
    return short(title, 68), short(d, 158)


def description(m, lang):
    bn = BR[m['b']][0]; t = m['type']; names = [col_name(c['n'], lang) for c in m['cols']]
    sub = m['sub'].split(' · ')[0] if lang == 'fr' else ''
    if lang == 'fr':
        s = f"{m['name']} est un modèle {TY[t][2]} de la marque {bn}" + (f" ({sub.lower()})" if sub and sub.lower() != TY[t][2] else '') + ". "
        if m['desc']: s += m['desc'].rstrip('.') + '. '
        s += f"Il existe en {len(names)} coloris : {', '.join(names)}. Tailles {sizes(m)}. " + (f"Conditionnement : {pack(m,'fr')}. " if not pack(m,'fr').startswith('Vendu') else '')
        s += season(m, 'fr') + '. Vente par packs complets, réservée aux professionnels.'
    else:
        s = f"{m['name']} is a {TY[t][5]} from {bn}. "
        s += f"Available in {len(names)} colours: {', '.join(names)}. Sizes {sizes(m)}. Packing: {pack(m,'en')}. "
        s += season(m, 'en') + '. Sold by full packs, trade customers only.'
    return s


def faq(m, lang):
    bn = BR[m['b']][0]
    if lang == 'fr':
        return [(f"Peut-on acheter {m['name']} à la pièce ?", "Non. Marque en Gros vend uniquement par packs complets, multi-coloris, aux professionnels."),
                (f"Où voir le prix de {m['name']} ?", "Les prix grossiste sont visibles après connexion avec un compte professionnel validé. L’ouverture du compte est gratuite."),
                ("Livrez-vous à l’export ?", "Oui, livraison en France et à l’international. Un commercial dédié vous rappelle pour finaliser votre sélection, sans paiement en ligne.")]
    return [(f"Can I buy {m['name']} as a single piece?", "No. Marque en Gros sells by full multi-colour packs to trade professionals only."),
            (f"Where can I see the price of {m['name']}?", "Wholesale prices are visible after logging in with a validated trade account. Opening an account is free."),
            ("Do you ship abroad?", "Yes, we deliver in France and worldwide. A dedicated sales rep calls you back to finalise your selection, with no online payment.")]


UI = {
    'fr': dict(lang='fr', top='Vente réservée aux professionnels · France et export', home='Accueil', brands='Marques', catalog='Catalogue', contact='Contact',
               account='Ouvrir mon compte pro', account_s='Compte pro', fam='Famille', brand='Marque', refs='Références', cols='Coloris', packing='Conditionnement', size='Tailles', comp='Composition',
               coll='Collection', cta='Composer mon pack', cta2='Ouvrir un compte pro', price='Prix grossiste visibles après connexion pro', also_type='Dans la même famille',
               also_brand='Autres modèles', faq='Questions fréquentes', colours='Coloris disponibles', ref='Réf.', legal='Mentions légales', rights='© 2026 Marque en Gros. Tous droits réservés.',
               other='English version', filt='Filtrer par marque et saison', all_models='Tous les modèles', models='modèles', colours_n='coloris', views='Vue', see='Voir la fiche'),
    'en': dict(lang='en', top='Trade customers only · France and export', home='Home', brands='Brands', catalog='Catalogue', contact='Contact',
               account='Open my pro account', account_s='Pro account', fam='Category', brand='Brand', refs='References', cols='Colours', packing='Packing', size='Sizes', comp='Composition',
               coll='Collection', cta='Build my pack', cta2='Open a pro account', price='Wholesale prices visible after pro login', also_type='In the same category',
               also_brand='More models', faq='Frequently asked questions', colours='Available colours', ref='Ref.', legal='Legal notice', rights='© 2026 Marque en Gros. All rights reserved.',
               other='Version française', filt='Filter by brand and season', all_models='All models', models='models', colours_n='colours', views='View', see='View product'),
}
DCMAP = {'/': 'Main.dc.html', '/en/': 'Main.dc.html', '/collections': 'Collection.dc.html', '/en/collections': 'Collection.dc.html',
         '/contact': 'Contact.dc.html', '/en/contact': 'Contact.dc.html', '/compte-pro': 'Compte-Pro.dc.html', '/en/trade-account': 'Compte-Pro.dc.html',
         '/mentions-legales': 'Mentions-Legales.dc.html', '/en/mentions-legales': 'Mentions-Legales.dc.html',
         '/cgv': 'CGV.dc.html', '/en/terms': 'CGV.dc.html', '/confidentialite': 'Confidentialite.dc.html', '/en/privacy': 'Confidentialite.dc.html', '/livraison': 'Livraison.dc.html', '/en/delivery': 'Livraison.dc.html'}
for _c in BR:
    DCMAP['/marques/' + BR[_c][1]] = DCMAP['/en/brands/' + BR[_c][1]] = 'Marque-%s.dc.html' % {'PT': 'PoloTeam', 'MB': 'Blaggio', 'RD': 'Redskins', 'KP': 'Kaporal', 'EL': 'Ellesse'}[_c]


def L(path):
    """Pré-lancement : les pages « app » (.dc.html) ne sont pas encore servies en URL propre -> lien direct vers le fichier. En --index : URL propre."""
    return path  # les URL propres sont en ligne depuis le 02/12/2026 : toujours des liens propres
    base, q = (path.split('?') + [''])[:2]
    return ('/' + DCMAP[base] + ('?' + q if q else '')) if base in DCMAP else path


_P = {'fr': dict(home='/', cat='/collections', contact='/contact', acc='/compte-pro', legal='/mentions-legales'),
      'en': dict(home='/en/', cat='/en/collections', contact='/en/contact', acc='/en/trade-account', legal='/en/mentions-legales')}
PATH = {l: {k: L(v) for k, v in d.items()} for l, d in _P.items()}


def head(lang, title, desc, canon, alt_fr, alt_en, og_img, extra=''):
    u = UI[lang]
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{ROBOTS}">{ROBOTS_NOTE}
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="fr" href="{alt_fr}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="x-default" href="{alt_fr}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Marque en Gros">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:locale" content="{'fr_FR' if lang=='fr' else 'en_GB'}">
<meta property="og:image" content="{og_img}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{og_img}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600;800;900&amp;family=Inter:wght@400;500;600;700&amp;family=IBM+Plex+Mono:wght@400;500;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/seo-pages.css">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" href="/assets/icon-512.png" sizes="512x512"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
{extra}<script src="/assets/meg-consent.js" defer></script>
</head>
'''


def chrome_top(lang, other_url):
    u = UI[lang]; p = PATH[lang]
    brand_links = ''.join(f'<a href="{L(url_brand(c, lang).replace(SITE, ""))}">{BR[c][0]}</a>' for c in BR)
    return f'''<body>
<div class="top"><span>{u['top']}</span><a href="{other_url}" hreflang="{'en' if lang=='fr' else 'fr'}" lang="{'en' if lang=='fr' else 'fr'}">{u['other']}</a></div>
<header class="hdr"><div class="wrap hdr-in">
<a class="logo" href="{p['home']}">MARQUE EN GROS</a>
<nav class="nav" aria-label="{u['brands']}"><a href="{p['cat']}">{u['catalog']}</a>{brand_links}<a href="{p['contact']}">{u['contact']}</a></nav>
<a class="btn-w" href="{p['acc']}"><span class="l">{u['account']}</span><span class="s">{u['account_s']}</span></a>
</div></header>
'''


def chrome_bottom(lang):
    u = UI[lang]; p = PATH[lang]
    return f'''<footer class="ftr"><div class="wrap">
<div class="ftr-r"><span>{u['rights']}</span><a href="{'/blog' if lang=='fr' else '/en/blog'}">{'Journal'}</a><a href="{'/marques-du-marche' if lang=='fr' else '/en/market-brands'}">{'Marques du marché' if lang=='fr' else 'Market brands'}</a><a href="{p['legal']}">{u['legal']}</a><a href="{'/mentions-legales#cookies' if lang=='fr' else '/en/mentions-legales#cookies'}" data-meg-cookies>Cookies</a></div>
<div class="sig">Web Design <a href="https://visionair-studio.com" target="_blank" rel="noopener"><b>Visionair Studio</b></a></div>
</div></footer>
</body>
</html>
'''


def crumbs(items):
    return '<nav class="bc" aria-label="Breadcrumb"><ol>' + ''.join(
        f'<li><a href="{e(u)}">{e(t)}</a></li>' if u else f'<li aria-current="page">{e(t)}</li>' for t, u in items) + '</ol></nav>'


def crumbs_ld(items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': t, **({'item': SITE + u if u.startswith('/') else u} if u else {})} for i, (t, u) in enumerate(items)]}


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + '</script>\n'


BYTYPE = defaultdict(list); BYBRAND = defaultdict(list)
for m in models:
    BYTYPE[m['type']].append(m); BYBRAND[m['b']].append(m)


def related(m):
    same = [x for x in BYTYPE[m['type']] if x is not m]
    same.sort(key=lambda x: (x['b'] == m['b'], x['name']))  # autres marques d'abord
    same = [x for x in same if x['season'] == m['season'] or x['season'] == 'all' or m['season'] == 'all'] or same
    ob = [x for x in BYBRAND[m['b']] if x is not m and x['type'] != m['type']]
    return same[:6], ob[:6]


def card(m, lang):
    u = UI[lang]; c = m['cols'][0]
    link = url_prod(m, lang).replace(SITE, '')
    return (f'<a class="card" href="{link}"><span class="card-i"><img src="{rel_img(c["img"])}" alt="{e(BR[m["b"]][0] + " " + m["name"] + " " + col_name(c["n"], lang))}" loading="lazy" width="400" height="500"></span>'
            f'<span class="card-n">{e(m["name"])}</span><span class="card-m">{e(BR[m["b"]][0])} · {e(TY[m["type"]][2 if lang=="fr" else 5])} · {len(m["cols"])} {u["colours_n"]}</span></a>')


def build_product(m, lang):
    u = UI[lang]; p = PATH[lang]; bn, bslug, fiche, lk = BR[m['b']]
    canon = url_prod(m, lang); fr = url_prod(m, 'fr'); en = url_prod(m, 'en')
    title, desc = title_desc(m, lang)
    c0 = m['cols'][0]; imgs = []
    for c in m['cols']:
        imgs.append(abs_img(c['img']))
        if c.get('imgB'): imgs.append(abs_img(c['imgB']))
    imgs = list(OrderedDict.fromkeys(imgs))[:12]
    t = m['type']
    bc = [(u['home'], p['home']), (u['brands'], url_brand(m['b'], lang).replace(SITE, '').rsplit('/', 1)[0] if False else url_brand(m['b'], lang).replace(SITE, '')),
          (TY[t][1 if lang == 'fr' else 4] + ' ' + bn, url_cat(t, lang).replace(SITE, '')), (m['name'], None)]
    bc[1] = (bn, L(url_brand(m['b'], lang).replace(SITE, '')))
    refs = []
    for c in m['cols']:
        if c.get('code') and c['code'] not in refs: refs.append(c['code'])
    fiche_href = ('/Fiche-Ellesse-%s.dc.html' % m['ok']) if m['b'] == 'EL' else '/' + fiche
    cur = ''.join(f'<figure class="sw"><img src="{rel_img(c["img"])}" alt="{e(bn + " " + m["name"] + " " + col_name(c["n"], lang))}" loading="lazy" width="320" height="400"><figcaption><b>{e(col_name(c["n"], lang))}</b>'
                  f'{"<span>" + u["ref"] + " " + e(c["code"]) + "</span>" if c.get("code") else ""}</figcaption></figure>' for c in m['cols'])
    specs = [(u['brand'], f'<a href="{L(url_brand(m["b"], lang).replace(SITE, ""))}">{e(bn)}</a>'),
             (u['fam'], f'<a href="{url_cat(t, lang).replace(SITE, "")}">{e(TY[t][1 if lang=="fr" else 4])}</a>'),
             ('Statut' if lang == 'fr' else 'Status', e(STATUS[m['b']][0 if lang == 'fr' else 1])) if m['b'] in STATUS else None,
             (u['refs'], e(', '.join(refs[:8]) + ('…' if len(refs) > 8 else ''))) if refs else None,
             (u['cols'], e(', '.join(col_name(c['n'], lang) for c in m['cols']))),
             (u['size'], e(sizes(m))), (u['packing'], e(pack(m, lang))), (u['coll'], e(season(m, lang))),
             (u['comp'], e(m['comp'])) if m['comp'] else None]
    spec_html = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in [s for s in specs if s])
    rel_t, rel_b = related(m)
    rel = ''
    if rel_t: rel += f'<section class="blk"><h2>{u["also_type"]} : {e(TY[t][1 if lang=="fr" else 4])}</h2><div class="grid">{"".join(card(x, lang) for x in rel_t)}</div></section>'
    if rel_b: rel += f'<section class="blk"><h2>{u["also_brand"]} {e(bn)}</h2><div class="grid">{"".join(card(x, lang) for x in rel_b)}</div></section>'
    fq = faq(m, lang)
    fq_html = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in fq)
    pg = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'ProductGroup', '@id': canon + '#product', 'name': f'{m["name"]} {bn}', 'url': canon, 'description': description(m, lang),
         'brand': {'@type': 'Brand', 'name': bn}, 'category': TY[t][1 if lang == 'fr' else 4], 'productGroupID': m['key'], 'inLanguage': lang,
         'image': imgs, 'audience': {'@type': 'PeopleAudience', 'suggestedGender': 'male'}, 'variesBy': ['https://schema.org/color'],
         **({'material': m['comp']} if m['comp'] else {}),
         'additionalProperty': [{'@type': 'PropertyValue', 'name': u['packing'], 'value': pack(m, lang)}, {'@type': 'PropertyValue', 'name': u['size'], 'value': sizes(m)}],
         'hasVariant': [{'@type': 'Product', 'name': f'{m["name"]} {bn} {col_name(c["n"], lang)}', 'color': col_name(c['n'], lang), 'image': abs_img(c['img']),
                         **({'sku': c['code'], 'mpn': c['code']} if c.get('code') else {}), 'brand': {'@type': 'Brand', 'name': bn}} for c in m['cols']]},
        crumbs_ld([(a, b) for a, b in bc]),
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in fq]}]}
    body = chrome_top(lang, (en if lang == 'fr' else fr).replace(SITE, '')) + f'''<main class="wrap">
{crumbs(bc)}
<article class="pdp">
<div class="pdp-img"><img src="{rel_img(c0["img"])}" alt="{e(bn + " " + m["name"] + " " + col_name(c0["n"], lang))}" width="800" height="1000" fetchpriority="high"></div>
<div class="pdp-txt">
<p class="eyebrow">{e(bn)} · {e(TY[t][2 if lang=="fr" else 5])}</p>
<h1>{e(m["name"])} <span>{e(bn)}</span></h1>
<p class="sub">{e(sub_txt(m, lang))}</p>
<p class="lead">{e(description(m, lang))}</p>
<dl class="spec">{spec_html}</dl>
<p class="note">{u["price"]}</p>
<div class="ctas"><a class="btn" href="{fiche_href}" data-lk="{lk}" data-mk="{e(m["ok"])}" data-ck="{e(c0["k"])}" data-lang="{lang}">{u["cta"]}</a><a class="btn-o" href="{p["acc"]}">{u["cta2"]}</a></div>
</div>
</article>
<section class="blk"><h2>{u["colours"]} ({len(m["cols"])})</h2><div class="sws">{cur}</div></section>
<section class="blk faq"><h2>{u["faq"]}</h2>{fq_html}</section>
{rel}
</main>
<script>document.addEventListener("click",function(ev){{var a=ev.target.closest&&ev.target.closest("a");if(!a)return;try{{localStorage.setItem("meg-lang","{lang}")}}catch(x){{}}if(!a.dataset.lk)return;try{{localStorage.setItem("meg-go-"+a.dataset.lk,JSON.stringify({{mk:a.dataset.mk,ck:a.dataset.ck,t:Date.now()}}));localStorage.setItem("meg-lang",a.dataset.lang)}}catch(x){{}}}});</script>
''' + chrome_bottom(lang)
    return head(lang, title, desc, canon, fr, en, abs_img(c0['img']), ld(pg)) + body


# Champ sémantique par famille (uniquement des termes réellement couverts par le catalogue)
CAT_SEM = {  # type: (titre FR, titre EN, termes FR, termes EN)
    'Blouson': ('Doudounes et blousons', 'Down jackets and blousons', 'doudounes, down jackets, puffer jackets, blousons et jackets urbains', 'down jackets, puffer jackets, blouson jackets and urban outerwear'),
    'Veste': ('Vestes et parkas', 'Jackets and parkas', 'vestes, parkas, jackets et outerwear streetwear', 'jackets, parkas and streetwear outerwear'),
    'Gilet': ('Gilets et doudounes sans manches', 'Gilets and puffer vests', 'gilets, doudounes sans manches, bodywarmers et puffer vests', 'gilets, sleeveless puffer jackets, bodywarmers and puffer vests'),
    'Sweat': ('Sweats et hoodies', 'Sweatshirts and hoodies', 'sweats, hoodies, sweats à capuche et sweatshirts sportswear', 'sweatshirts, hoodies and sportswear tops'),
    'Pull': ('Pulls et mailles', 'Jumpers and knitwear', 'pulls, mailles et knitwear homme', 'jumpers, sweaters and menswear knitwear'),
    'Polo': ('Polos', 'Polo shirts', 'polos, polos manches courtes et manches longues', 'polo shirts, short and long sleeve'),
    'T-shirt': ('T-shirts et tees', 'T-shirts and tees', 't-shirts, tee-shirts, tees streetwear et basiques de marque', 'T-shirts, tees, streetwear tees and branded basics'),
    'Jogging': ('Joggings et pantalons de survêtement', 'Joggers and tracksuit bottoms', 'joggings, joggers, bas de survêtement et pantalons sportswear', 'joggers, tracksuit bottoms and sportswear trousers'),
    'Basket': ('Sneakers et baskets', 'Sneakers and trainers', 'sneakers, baskets, chaussures de sport et trainers lifestyle', 'sneakers, trainers and lifestyle sports shoes'),
    'Pantalon': ('Pantalons et chinos', 'Trousers and chinos', 'pantalons, chinos et pantalons casual', 'trousers, chinos and casual pants'),
    'Jean': ('Jeans et denim', 'Jeans and denim', 'jeans, denim, jeanswear et pantalons en jean', 'jeans, denim and jeanswear'),
    'Bermuda': ('Bermudas et shorts', 'Bermuda shorts', 'bermudas, shorts, bermudas en jean, chino et jogg', 'bermuda shorts, shorts, denim, chino and jogger shorts'),
    'Chemise': ('Chemises', 'Shirts', 'chemises homme, chemises casual et chemises manches longues', 'men’s shirts, casual and long-sleeve shirts'),
    'Ensemble': ('Ensembles et survêtements', 'Sets and tracksuits', 'ensembles, survêtements, tracksuits et coordonnés sportswear', 'matching sets, tracksuits and sportswear co-ords'),
}


def cat_intro(t, lst, lang):
    n = len(lst); bs = OrderedDict()
    for x in lst: bs[x['b']] = bs.get(x['b'], 0) + 1
    ncol = sum(len(x['cols']) for x in lst)
    bl = ', '.join(f'{BR[b][0]} ({k})' for b, k in bs.items()) if len(bs) > 1 else BR[next(iter(bs))][0]
    if lang == 'fr':
        return (f"{TY[t][1]} homme de marque en gros : {n} modèle{'s' if n>1 else ''} et {ncol} coloris {('chez ' + str(len(bs)) + ' marques (' + bl + ')') if len(bs)>1 else ('chez ' + bl)}. "
                "Chaque référence est vendue par packs complets, multi-coloris, aux professionnels : boutiques, e-commerçants, centrales d’achat et revendeurs. "
                f"Streetwear, urbanwear et sportswear : {CAT_SEM[t][2]}. "
                "Les prix grossiste sont visibles après connexion avec un compte pro validé. Livraison en France et en Europe.")
    return (f"Branded men’s {TY[t][4].lower()} wholesale: {n} style{'s' if n>1 else ''} and {ncol} colours {('from ' + str(len(bs)) + ' brands (' + bl + ')') if len(bs)>1 else ('from ' + bl)}. "
            "Every reference is sold by full multi-colour packs to trade professionals: shops, e-tailers, buying groups and resellers. "
            f"Streetwear, urbanwear and sportswear: {CAT_SEM[t][3]}. "
            "Wholesale prices are visible after logging in with a validated trade account. Delivery in France and across Europe.")


def build_cat(t, lang):
    u = UI[lang]; p = PATH[lang]; lst = BYTYPE[t]
    canon = url_cat(t, lang); fr = url_cat(t, 'fr'); en = url_cat(t, 'en')
    pl = TY[t][1 if lang == 'fr' else 4]
    title = short(f'Grossiste {CAT_SEM[t][0].lower()} homme B2B | Marque en Gros' if lang == 'fr' else f'Men’s {CAT_SEM[t][1].lower()} wholesale B2B | Marque en Gros', 68)
    desc = short(f"{TY[t][1] if lang=='fr' else TY[t][4]} homme en gros : {CAT_SEM[t][2]}. Packs pour revendeurs, livraison France et Europe." if lang == 'fr' else f"Men’s {TY[t][4].lower()} wholesale: {CAT_SEM[t][3]}. Packs for resellers, delivery across Europe.", 158)
    bc = [(u['home'], p['home']), (u['catalog'], p['cat']), (pl, None)]
    groups = OrderedDict()
    for x in sorted(lst, key=lambda x: (list(BR).index(x['b']), x['name'])): groups.setdefault(x['b'], []).append(x)
    sec = ''.join(f'<section class="blk"><h2><a href="{L(url_brand(b, lang).replace(SITE, ""))}">{e(BR[b][0])}</a> <small>{len(g)} {u["models"]}</small></h2><div class="grid">{"".join(card(x, lang) for x in g)}</div></section>' for b, g in groups.items())
    others = ' '.join(f'<a class="chip" href="{url_cat(k, lang).replace(SITE, "")}">{e(v[1 if lang=="fr" else 4])} ({len(BYTYPE[k])})</a>' for k, v in TY.items() if k != t)
    first = [x for g in groups.values() for x in g]
    pg = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', '@id': canon, 'name': title, 'url': canon, 'description': desc, 'inLanguage': lang,
         'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(lst), 'itemListElement': [
             {'@type': 'ListItem', 'position': i + 1, 'url': url_prod(x, lang), 'name': f'{x["name"]} {BR[x["b"]][0]}'} for i, x in enumerate(first)]}},
        crumbs_ld(bc)]}
    body = chrome_top(lang, (en if lang == 'fr' else fr).replace(SITE, '')) + f'''<main class="wrap">
{crumbs(bc)}
<header class="cat-h"><h1>{e(pl)} <span>{'homme en gros' if lang=='fr' else 'wholesale'}</span></h1><p class="lead">{e(cat_intro(t, lst, lang))}</p>
<div class="ctas"><a class="btn" href="{L(("/collections" if lang=="fr" else "/en/collections") + "?t=" + t)}">{u["filt"]}</a><a class="btn-o" href="{p["acc"]}">{u["cta2"]}</a></div></header>
{sec}
<section class="blk"><h2>{'Autres familles' if lang=='fr' else 'Other categories'}</h2><div class="chips">{others}</div></section>
</main>
<script>document.addEventListener("click",function(ev){{var a=ev.target.closest&&ev.target.closest("a");if(!a)return;try{{localStorage.setItem("meg-lang","{lang}")}}catch(x){{}}}});</script>
''' + chrome_bottom(lang)
    return head(lang, title, desc, canon, fr, en, abs_img(first[0]['cols'][0]['img']), ld(pg)) + body


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(content)


# ---------- génération ----------
import shutil
for d in ('produits', 'categories'): shutil.rmtree(d, ignore_errors=True)
n = 0
for m in models:
    for lang in ('fr', 'en'):
        write(f"produits/{lang}/{BR[m['b']][1]}/{m['slug']}.html", build_product(m, lang)); n += 1
for t in TY:
    for lang in ('fr', 'en'):
        write(f"categories/{lang}/{TY[t][0] if lang=='fr' else TY[t][3]}.html", build_cat(t, lang)); n += 1
print('pages générées :', n)
exec(open('scripts/blog_part.py', encoding='utf-8').read())

# ---------- sitemap ----------
STATIC = [('/', '/en/'), ('/collections', '/en/collections'), ('/marques/kaporal', '/en/brands/kaporal'), ('/marques/redskins', '/en/brands/redskins'),
          ('/marques/maison-blaggio', '/en/brands/maison-blaggio'), ('/marques/polo-team', '/en/brands/polo-team'), ('/marques/ellesse', '/en/brands/ellesse'),
          ('/contact', '/en/contact'),  # /compte-pro est en noindex : pas dans le sitemap
          ('/mentions-legales', '/en/mentions-legales'),
          ('/cgv', '/en/terms'), ('/confidentialite', '/en/privacy'), ('/livraison', '/en/delivery')]
STATIC += [('/blog', '/en/blog'), ('/marques-du-marche', '/en/market-brands')] + [('/blog/' + a['slug'][0], '/en/blog/' + a['slug'][1]) for a in BC.ARTICLES]
pairs = [(SITE + a, SITE + b) for a, b in STATIC] + [(url_cat(t, 'fr'), url_cat(t, 'en')) for t in TY] + [(url_prod(m, 'fr'), url_prod(m, 'en')) for m in models]
out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for fr, en in pairs:
    for loc in (fr, en):
        out.append(f'  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod><xhtml:link rel="alternate" hreflang="fr" href="{fr}"/><xhtml:link rel="alternate" hreflang="en" href="{en}"/><xhtml:link rel="alternate" hreflang="x-default" href="{fr}"/></url>')
out.append('</urlset>')
write('seo/sitemap.xml', '\n'.join(out) + '\n')
print('sitemap :', len(pairs) * 2, 'URL')

# ---------- llms-full.txt ----------
L = ['# Marque en Gros — catalogue complet', '',
     '> Grossiste de vêtements et sneakers homme de marque, vente par packs réservée aux professionnels (France et export). Prix grossiste visibles après connexion pro. Showroom : 13 rue Spontini, 75116 Paris.', '', 'Statuts : distributeur licencié Kaporal et Ellesse ; Polo Team et Maison Blaggio sont des marques de Maison des Marques.', '']
for c in BR:
    L += [f'## {BR[c][0]}', f'- [Page marque]({url_brand(c, "fr")})']
    for t in TY:
        ms = [m for m in BYBRAND[c] if m['type'] == t]
        if not ms: continue
        L.append(f'### {TY[t][1]}')
        for m in ms:
            L.append(f'- [{m["name"]}]({url_prod(m, "fr")}) : {m["sub"]}, {len(m["cols"])} coloris, {pack(m, "fr")}')
    L.append('')
L += ['## Familles de produits'] + [f'- [{TY[t][1]}]({url_cat(t, "fr")}) : {len(BYTYPE[t])} modèles' for t in TY]
L += ['', '## Journal et marques du marché', f'- [Journal]({SITE}/blog)', f'- [Marques du marché (repères, non distribuées)]({SITE}/marques-du-marche)'] + [f'- [{a["title"][0]}]({art_url(a, "fr")})' for a in BC.ARTICLES]
write('seo/llms-full.txt', '\n'.join(L) + '\n')
print('llms-full.txt écrit')
# Version espagnole (journal, hreflang, sitemap) : toujours refaite après la génération française/anglaise.
import subprocess as _sp
_sp.run([_sys.executable, 'scripts/build_es.py'], check=False)
