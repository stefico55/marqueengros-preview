#!/usr/bin/env python3
"""Génère les routes de vercel.json : URL propres de toutes les pages, redirections de l'ancien site. Idempotent.
  python3 scripts/build_vercel_routes.py            # régénère les routes (en-têtes X-Robots-Tag existants conservés)
  python3 scripts/build_vercel_routes.py --live     # idem + retire l'en-tête noindex global de pré-lancement

Les URL propres des pages .dc.html (/collections, /marques/kaporal, /en/contact…) sont TOUJOURS générées :
les canonicals, le sitemap et les redirections de l'ancien site pointent dessus.
"""
import json, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

CSP = ("default-src 'self'; script-src 'self' 'unsafe-inline' 'unsafe-eval'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
       "font-src 'self' https://fonts.gstatic.com data:; img-src 'self' data: blob: https:; connect-src 'self' https://erbaynbwpbjptvlnyrgu.supabase.co; "
       "frame-ancestors 'none'; base-uri 'self'; form-action 'self'; object-src 'none'")
SECURITY = [
    {'key': 'Content-Security-Policy', 'value': CSP},
    {'key': 'X-Content-Type-Options', 'value': 'nosniff'},
    {'key': 'X-Frame-Options', 'value': 'DENY'},
    {'key': 'Referrer-Policy', 'value': 'strict-origin-when-cross-origin'},
    {'key': 'Permissions-Policy', 'value': 'camera=(), microphone=(), geolocation=(), payment=()'},
    {'key': 'Strict-Transport-Security', 'value': 'max-age=63072000; includeSubDomains'},
]
# URL propres des pages .dc.html (FR puis EN)
DC = {'/collections': 'Collection', '/contact': 'Contact', '/compte-pro': 'Compte-Pro', '/mentions-legales': 'Mentions-Legales', '/cgv': 'CGV', '/confidentialite': 'Confidentialite', '/livraison': 'Livraison', '/favoris': 'Favoris',
      '/marques/kaporal': 'Marque-Kaporal', '/marques/redskins': 'Marque-Redskins', '/marques/maison-blaggio': 'Marque-Blaggio',
      '/marques/polo-team': 'Marque-PoloTeam', '/marques/ellesse': 'Marque-Ellesse'}
EN = {'/en': 'Main', '/en/': 'Main', '/en/collections': 'Collection', '/en/contact': 'Contact', '/en/trade-account': 'Compte-Pro', '/en/mentions-legales': 'Mentions-Legales', '/en/terms': 'CGV', '/en/privacy': 'Confidentialite', '/en/delivery': 'Livraison',
      '/en/brands/kaporal': 'Marque-Kaporal', '/en/brands/redskins': 'Marque-Redskins', '/en/brands/maison-blaggio': 'Marque-Blaggio',
      '/en/brands/polo-team': 'Marque-PoloTeam', '/en/brands/ellesse': 'Marque-Ellesse'}
# Espagnol : copie de la page avec en-tête SEO espagnol (es-pages/), texte traduit par assets/meg-es.js
ES = {"/es": "Main", "/es/": "Main", "/es/colecciones": "Collection", "/es/marcas/kaporal": "Marque-Kaporal", "/es/marcas/redskins": "Marque-Redskins", "/es/marcas/maison-blaggio": "Marque-Blaggio", "/es/marcas/polo-team": "Marque-PoloTeam", "/es/marcas/ellesse": "Marque-Ellesse", "/es/contacto": "Contact", "/es/cuenta-profesional": "Compte-Pro", "/es/entrega": "Livraison", "/es/condiciones-de-venta": "CGV", "/es/privacidad": "Confidentialite", "/es/aviso-legal": "Mentions-Legales"}
# Pages privées : pas de redirection .dc.html -> URL propre (liens d'e-mails et de connexion à ne pas toucher)
NO_DC_REDIRECT = ('Compte-Pro', 'Favoris')

# Redirections permanentes (308). L'ordre compte : la première règle qui correspond s'applique.
REDIRECTS = [
    # 1. Site Maison des Marques (Next.js, indexé depuis déc. 2025)
    ('/licences', '/collections'), ('/galerie', '/collections'),  # /conditions-b2b : page recréée (infos/), plus de redirection
    ('/lookbook/kaporal', '/marques/kaporal'), ('/lookbook/ellesse', '/marques/ellesse'), ('/lookbook/redskins', '/marques/redskins'),
    ('/lookbook/maison-blaggio', '/marques/maison-blaggio'), ('/lookbook/polo-team', '/marques/polo-team'),
    # Paragoose (page à créer plus tard), Tommy Hilfiger, Georges Rech… : marques sans page -> collections
    ('/lookbook/:marque', '/collections'), ('/lookbook', '/collections'),
    ('/LOOKBOOK-POLO-TEAM-(.*)', '/marques/polo-team'), ('/LOOKBOOK-MAISON-BLAGGIO-(.*)', '/marques/maison-blaggio'),
    ('/LOOKBOOK-KAPORAL-(.*)', '/marques/kaporal'), ('/LOOKBOOK-REDSKINS-(.*)', '/marques/redskins'), ('/LOOKBOOK-ELLESSE-(.*)', '/marques/ellesse'),
    ('/LOOKBOOK-(.*)', '/collections'),
    # 2. Ancien WordPress (encore dans l'index) : vers la famille de produits la plus proche
    ('/produit/(jeans|jean)-(.*)', '/vetements/jeans'), ('/produit/bermuda-(.*)', '/vetements/bermudas'),
    ('/produit/pantalon-(.*)', '/vetements/pantalons'), ('/produit/(doudoune|blouson|parka)-(.*)', '/vetements/blousons'),
    ('/produit/(veste)-(.*)', '/vetements/vestes'), ('/produit/(sweat|hoodie)-(.*)', '/vetements/sweats'),
    ('/produit/(polo)-(.*)', '/vetements/polos'), ('/produit/(t-shirt|tee-shirt|tshirt)-(.*)', '/vetements/t-shirts'),
    # (.*) et non :path* : les URL WordPress finissent par une barre oblique, que :path* ne capte pas sur Vercel
    ('/produit(.*)', '/collections'), ('/category(.*)', '/collections'),
    ('/politique-de-confidentialite(.*)', '/confidentialite'),
    # 3. Fichiers .dc.html -> URL propre (une seule adresse par page)
    ('/Main.dc.html', '/'),
] + [(f'/{d}.dc.html', k) for k, d in DC.items() if d not in NO_DC_REDIRECT] + [
    # 4. Barre oblique finale -> même adresse sans barre (sinon 404). /en/ est exclu : c'est l'adresse canonique de l'accueil anglais.
    ('/((?!(?:en|es)/?$).+)/', '/$1'),
]
v = json.load(open('vercel.json'))
KEEP = [r for r in v['rewrites'] if r['source'].startswith('/_blob/') or r['source'] == '/']
cats = [('/vetements/', 'fr'), ('/en/clothing/', 'en')]
new = [
    {'source': '/robots.txt', 'destination': '/seo/robots.txt'},
    {'source': '/sitemap.xml', 'destination': '/seo/sitemap.xml'},
    {'source': '/llms.txt', 'destination': '/seo/llms.txt'},
    {'source': '/llms-full.txt', 'destination': '/seo/llms-full.txt'},
    {'source': '/vetements/:f', 'destination': '/categories/fr/:f.html'},
    {'source': '/en/clothing/:f', 'destination': '/categories/en/:f.html'},
    {'source': '/marques/:b/:s', 'destination': '/produits/fr/:b/:s.html'},
    {'source': '/en/brands/:b/:s', 'destination': '/produits/en/:b/:s.html'},
    {'source': '/blog', 'destination': '/blog/fr/index.html'},
    {'source': '/en/blog', 'destination': '/blog/en/index.html'},
    {'source': '/blog/:s', 'destination': '/blog/fr/:s.html'},
    {'source': '/en/blog/:s', 'destination': '/blog/en/:s.html'},
    {'source': '/marques-du-marche', 'destination': '/marches/fr.html'},
    {'source': '/en/market-brands', 'destination': '/marches/en.html'},
    {'source': '/conditions-b2b', 'destination': '/infos/conditions-b2b.fr.html'},
    {'source': '/en/trade-terms', 'destination': '/infos/conditions-b2b.en.html'},
    {'source': '/es/condiciones-b2b', 'destination': '/infos/conditions-b2b.es.html'},
]
FICHE = {'kaporal': 'Fiche-Produit', 'redskins': 'Fiche-Redskins', 'polo-team': 'Fiche-PoloTeam', 'maison-blaggio': 'Fiche-Blaggio', 'ellesse': 'Fiche-Ellesse'}
fiches = [{'source': f'/marques/{b}/produit', 'destination': f'/{f}.dc.html'} for b, f in FICHE.items()]
v['rewrites'] = KEEP + new[:6] + fiches + new[6:]
v['rewrites'] = v['rewrites'] + [{'source': k, 'destination': f'/{d}.dc.html'} for k, d in DC.items()]
# Les URL /en/… servent la copie anglaise de la page (en-tête SEO en anglais), générée à chaque déploiement
# par scripts/build-en-pages.mjs dans en-pages/ (dossier jamais enregistré dans le dépôt).
v['rewrites'] += [{'source': k, 'destination': f'/en-pages/{d}.dc.html'} for k, d in EN.items()]
v['rewrites'] += [{'source': k, 'destination': f'/es-pages/{d}.dc.html'} for k, d in ES.items()]
v['buildCommand'] = 'node scripts/build-en-pages.mjs'
# Avec une commande de build, Vercel cherche un dossier « public » : on lui indique que le site est à la racine.
v['outputDirectory'] = '.'
if '--live' in sys.argv:
    v['headers'] = [h for h in v.get('headers', []) if not (h.get('source') == '/(.*)' and any(x['key'] == 'X-Robots-Tag' for x in h['headers']))]
v['redirects'] = [{'source': a, 'destination': b, 'permanent': True} for a, b in REDIRECTS]
hs = [h for h in v.get('headers', []) if h.get('source') != '/(.*)' or any(x['key'] == 'X-Robots-Tag' for x in h['headers'])]
v['headers'] = hs + [{'source': '/(.*)', 'headers': SECURITY}]
json.dump(v, open('vercel.json', 'w'), indent=2, ensure_ascii=False); open('vercel.json', 'a').write('\n')
print(len(v['rewrites']), 'rewrites')
