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
# --- GARDE-FOU (02/12/2026) -------------------------------------------------------------------
# Le site est en ligne depuis le 01/12/2026. Ce script servait UNE fois, à la bascule : relancé tel
# quel, il repasserait Compte-Pro en « index », changerait les balises robots des fiches et
# relancerait build_seo_pages.py, qui est en retard sur les pages publiées.
import sys as _sys
if '--force' not in _sys.argv:
    _sys.exit("go_live.py : le site est déjà en ligne, ce script ne doit plus être lancé (voir l'en-tête). "
              "Pour les routes : python3 scripts/build_vercel_routes.py")
_sys.argv.remove('--force')
# ----------------------------------------------------------------------------------------------
import glob, os, re, subprocess, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHECK = '--check' in sys.argv
NOINDEX_PAGES = ('Fiche-', 'Favoris')
# En-tête des pages .dc.html servies en URL propre (/marques/kaporal, /en/contact…) :
#  - <base href="/"> : les chemins relatifs (assets, liens) restent valables quelle que soit l'URL ;
#  - une URL /en/… affiche la version anglaise ;
#  - les ancres internes (#catalogue) restent sur la page malgré la balise base.
HEAD = ('<base href="/">\n<script>(function(){try{if(/^\\/en(\\/|$)/.test(location.pathname))localStorage.setItem("meg-lang","en")}catch(e){}'
        'document.addEventListener("click",function(e){var a=e.target&&e.target.closest&&e.target.closest(\'a[href^="#"]\');if(!a)return;'
        'var h=a.getAttribute("href");e.preventDefault();if(h.length>1){var t=document.getElementById(h.slice(1));if(t)t.scrollIntoView({behavior:"smooth"})}})})()</script>')
changed = []
for f in sorted(glob.glob('*.dc.html')):
    t = o = open(f, encoding='utf-8').read()
    val = 'noindex, follow' if f.startswith(NOINDEX_PAGES) else 'index, follow, max-image-preview:large'
    t = re.sub(r'<meta name="robots" content="[^"]*">(<!--[^>]*PRÉ-LANCEMENT[^>]*-->)?', f'<meta name="robots" content="{val}">', t)
    if '<base ' not in t: t = t.replace('<head>', '<head>\n' + HEAD, 1)
    if t != o:
        changed.append((f, val))
        if not CHECK: open(f, 'w', encoding='utf-8').write(t)
for f, v in changed: print(f'{f:34s} -> {v}')
if not CHECK:
    subprocess.check_call([sys.executable, 'scripts/build_seo_pages.py', '--index'])
    subprocess.check_call([sys.executable, 'scripts/build_vercel_routes.py', '--live'])
print(len(changed), 'pages .dc.html', 'à modifier' if CHECK else 'modifiées')
