#!/usr/bin/env python3
"""Applique titles/descriptions FR (champ sémantique grossiste / B2B / revendeurs / Europe) aux pages .dc.html
et met à jour seo/seo.json. Idempotent.   python3 scripts/apply_seo_meta.py
"""
import json, os, re, html
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
M = {
 'Main': ("Grossiste textile homme B2B, marques en gros | Marque en Gros",
          "Grossiste textile B2B pour boutiques et revendeurs : Kaporal, Redskins, Ellesse, Maison Blaggio, Polo Team en packs. Livraison France et Europe."),
 'Marque-Kaporal': ("Grossiste Kaporal homme : doudounes en gros B2B | Marque en Gros",
          "Kaporal en gros pour revendeurs : doudounes, blousons, gilets, polaires et t-shirts homme en packs. Fournisseur B2B, compte pro gratuit, livraison Europe."),
 'Marque-Redskins': ("Grossiste Redskins homme : vestes, parkas B2B | Marque en Gros",
          "Redskins en gros pour revendeurs : vestes, parkas, doudounes et sportswear homme en packs. Fournisseur B2B, livraison France et Europe, compte pro gratuit."),
 'Marque-Blaggio': ("Grossiste Maison Blaggio homme : sportswear B2B | Marque en Gros",
          "Maison Blaggio en gros pour revendeurs : sportswear homme, polos, jeans, bermudas, ensembles et blousons en packs. Fournisseur B2B, livraison France et Europe."),
 'Marque-PoloTeam': ("Grossiste Polo Team homme : sweats, polos B2B | Marque en Gros",
          "Polo Team en gros pour revendeurs : sweats, pulls, polos, t-shirts, gilets et joggings homme en packs. Fournisseur B2B, livraison France et Europe."),
 'Marque-Ellesse': ("Grossiste sneakers Ellesse en gros B2B | Marque en Gros",
          "Ellesse en gros pour revendeurs : sneakers homme et femme en packs de 12 paires. Fournisseur B2B pour boutiques et e-commerce, livraison France et Europe."),
 'Collection': ("Collections Hiver et Été en gros B2B | Marque en Gros",
          "Collections Hiver et Été pour revendeurs : Polo Team, Maison Blaggio, Redskins, Kaporal, Ellesse. Vêtements homme en gros par packs, prix après connexion pro."),
 'Compte-Pro': ("Compte pro grossiste textile : prix en gros B2B | Marque en Gros",
          "Ouvrez gratuitement votre compte professionnel : prix grossiste, packs et catalogues Kaporal, Redskins, Ellesse, Maison Blaggio, Polo Team. Réservé aux revendeurs."),
 'Contact': ("Contact grossiste textile homme Paris | Marque en Gros",
          "Contactez Marque en Gros, grossiste textile B2B à Paris 16e (13 rue Spontini). Un commercial dédié répond aux boutiques, e-commerçants et distributeurs."),
 'Livraison': ("Livraison grossiste vêtements France, Europe | Marque en Gros",
          "Livraison et export Marque en Gros : franco de port dès 5 000 € HT, expédition en France et en Europe, transport facturé en dessous, réserves à réception."),
}
def q(s): return html.escape(s, quote=True)
seo = json.load(open('seo/seo.json'))
for page, (t, d) in M.items():
    f = f'{page}.dc.html'
    s = open(f, encoding='utf-8').read(); o = s
    s = re.sub(r'<title>.*?</title>', f'<title>{q(t)}</title>', s, count=1)
    s = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1)+q(d)+m.group(2), s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1)+q(t)+m.group(2), s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1)+q(d)+m.group(2), s, count=1)
    s = re.sub(r'(<meta name="twitter:title" content=")[^"]*(")', lambda m: m.group(1)+q(t)+m.group(2), s, count=1)
    s = re.sub(r'(<meta name="twitter:description" content=")[^"]*(")', lambda m: m.group(1)+q(d)+m.group(2), s, count=1)
    if s != o: open(f, 'w', encoding='utf-8').write(s); print('maj', f, len(t), len(d))
    if page in seo: seo[page]['title_fr'], seo[page]['desc_fr'] = t, d
json.dump(seo, open('seo/seo.json', 'w'), indent=1, ensure_ascii=False)
