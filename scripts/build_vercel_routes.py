#!/usr/bin/env python3
"""Ajoute les routes propres (pages SEO statiques) à vercel.json. Idempotent.
  python3 scripts/build_vercel_routes.py            # pré-lancement (en-tête X-Robots-Tag noindex conservé)
  python3 scripts/build_vercel_routes.py --live     # mise en ligne : retire l'en-tête noindex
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
# Anciennes URLs de marqueengros.com (site Maison des Marques) -> nouvelles pages (301)
REDIRECTS = [
    ('/licences', '/collections'), ('/galerie', '/collections'), ('/conditions-b2b', '/compte-pro'),
    ('/lookbook/kaporal', '/marques/kaporal'), ('/lookbook/ellesse', '/marques/ellesse'), ('/lookbook/redskins', '/marques/redskins'),
    ('/lookbook/maison-blaggio', '/marques/maison-blaggio'), ('/lookbook/polo-team', '/marques/polo-team'),
    # Paragoose : page à créer plus tard ; en attendant, redirection vers les collections
    ('/lookbook/paragoose', '/collections'),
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
]
FICHE = {'kaporal': 'Fiche-Produit', 'redskins': 'Fiche-Redskins', 'polo-team': 'Fiche-PoloTeam', 'maison-blaggio': 'Fiche-Blaggio', 'ellesse': 'Fiche-Ellesse'}
fiches = [{'source': f'/marques/{b}/produit', 'destination': f'/{f}.dc.html'} for b, f in FICHE.items()]
v['rewrites'] = KEEP + new[:6] + fiches + new[6:]
if '--live' in sys.argv:
    DC = {'/collections': 'Collection', '/contact': 'Contact', '/compte-pro': 'Compte-Pro', '/mentions-legales': 'Mentions-Legales', '/cgv': 'CGV', '/confidentialite': 'Confidentialite', '/livraison': 'Livraison', '/favoris': 'Favoris',
          '/marques/kaporal': 'Marque-Kaporal', '/marques/redskins': 'Marque-Redskins', '/marques/maison-blaggio': 'Marque-Blaggio',
          '/marques/polo-team': 'Marque-PoloTeam', '/marques/ellesse': 'Marque-Ellesse'}
    EN = {'/en': 'Main', '/en/': 'Main', '/en/collections': 'Collection', '/en/contact': 'Contact', '/en/trade-account': 'Compte-Pro', '/en/mentions-legales': 'Mentions-Legales', '/en/terms': 'CGV', '/en/privacy': 'Confidentialite', '/en/delivery': 'Livraison',
          '/en/brands/kaporal': 'Marque-Kaporal', '/en/brands/redskins': 'Marque-Redskins', '/en/brands/maison-blaggio': 'Marque-Blaggio',
          '/en/brands/polo-team': 'Marque-PoloTeam', '/en/brands/ellesse': 'Marque-Ellesse'}
    v['rewrites'] = v['rewrites'] + [{'source': k, 'destination': f'/{d}.dc.html'} for k, d in {**DC, **EN}.items()]
    v['headers'] = [h for h in v.get('headers', []) if not any(x['key'] == 'X-Robots-Tag' for x in h['headers'])]
    if not v['headers']: del v['headers']
v['redirects'] = [{'source': a, 'destination': b, 'permanent': True} for a, b in REDIRECTS]
hs = [h for h in v.get('headers', []) if h.get('source') != '/(.*)' or any(x['key'] == 'X-Robots-Tag' for x in h['headers'])]
v['headers'] = hs + [{'source': '/(.*)', 'headers': SECURITY}]
json.dump(v, open('vercel.json', 'w'), indent=2, ensure_ascii=False); open('vercel.json', 'a').write('\n')
print(len(v['rewrites']), 'rewrites')
