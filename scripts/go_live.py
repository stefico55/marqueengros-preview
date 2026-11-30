#!/usr/bin/env python3
"""Bascule de pré-lancement -> mise en ligne (à exécuter le jour du changement de domaine).

  python3 scripts/go_live.py            # applique
  python3 scripts/go_live.py --check    # montre seulement ce qui changerait

Fait :
 1. meta robots des pages .dc.html : pages indexables -> "index, follow, max-image-preview:large" ;
    fiches interactives (Fiche-*) et Favoris -> "noindex, follow" (le référencement passe par les pages statiques produits).
 2. régénère les pages statiques produits/familles en indexables (build_seo_pages.py --index) + sitemap + llms-full.
 3. vercel.json : retire l'en-tête X-Robots-Tag noindex + ajoute les URL propres des pages (build_vercel_routes.py --live).
 4. injecte <base href="/"> dans les pages .dc.html pour que leurs chemins relatifs fonctionnent en URL propre (/marques/kaporal, /en/contact…).
Ensuite : committer, pousser, vérifier https://marqueengros.com/robots.txt, soumettre le sitemap (Search Console, Bing).
"""
import glob, os, re, subprocess, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHECK = '--check' in sys.argv
NOINDEX_PAGES = ('Fiche-', 'Favoris')
changed = []
for f in sorted(glob.glob('*.dc.html')):
    t = o = open(f, encoding='utf-8').read()
    val = 'noindex, follow' if f.startswith(NOINDEX_PAGES) else 'index, follow, max-image-preview:large'
    t = re.sub(r'<meta name="robots" content="[^"]*">(<!--[^>]*PRÉ-LANCEMENT[^>]*-->)?', f'<meta name="robots" content="{val}">', t)
    if '<base ' not in t: t = t.replace('<head>', '<head>\n<base href="/">', 1)
    if t != o:
        changed.append((f, val))
        if not CHECK: open(f, 'w', encoding='utf-8').write(t)
for f, v in changed: print(f'{f:34s} -> {v}')
if not CHECK:
    subprocess.check_call([sys.executable, 'scripts/build_seo_pages.py', '--index'])
    subprocess.check_call([sys.executable, 'scripts/build_vercel_routes.py', '--live'])
print(len(changed), 'pages .dc.html', 'à modifier' if CHECK else 'modifiées')
