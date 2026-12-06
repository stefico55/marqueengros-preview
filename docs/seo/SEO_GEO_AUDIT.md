# Audit SEO / GEO — marqueengros.com

Date : 6 décembre 2026 · Branche : `seo/audit-geo-p0` · Production au moment de l'audit : commit `9328801`

Ce dossier `docs/` n'est pas publié sur le site (`.vercelignore`).

## Méthode

- Lecture du dépôt (24 pages `.dc.html`, pages statiques `produits/`, `categories/`, `blog/`, `marches/`, `vercel.json`, `seo/`).
- Lecture du site en ligne sans JavaScript (page d'accueil, 6 décembre au soir).
- Site servi en local avec les routes de Vercel (`scripts/serve_local.py`), parcouru sur les 419 adresses du plan de site ; rendu comparé avant/après dans Chrome sans écran.

## Ce que l'audit externe (ChatGPT) avait vu, et ce qui est exact

| Point | Verdict | Preuve |
|---|---|---|
| Variables `{{tx.k15}}`, `{{tx.k16}}`… lues à la place du texte | **Confirmé, encore vrai en production** | Lecture de `https://marqueengros.com/` sans JavaScript le 6/12 : le vrai texte est présent (ajouté le 6/12 par le pré-rendu), mais le gabarit de la page suit, avec `{{tx.k0}}`, `{{favCount}}`, `{{it.name}}` et un second H1 `{{tx.k15}} {{tx.k16}}` |
| Site « français et anglais » | Inexact | Trois langues en ligne : français, anglais, espagnol (63 adresses espagnoles au plan de site) |
| robots.txt à vérifier | Conforme | Tout est ouvert sauf `/api/`, `/admin/`, `/compte/` ; OAI-SearchBot, ChatGPT-User, PerplexityBot, Claude-SearchBot, GPTBot, ClaudeBot, Google-Extended autorisés |
| Plan de site à vérifier | Conforme | 419 adresses, toutes en 200, toutes canoniques vers elles-mêmes, balises de langue réciproques |
| Anciennes adresses `.dc.html` | Conformes | 12 redirections permanentes (code 308 sur Vercel) vers les adresses propres |
| llms.txt | Déjà en place | `/llms.txt` et `/llms-full.txt` |

## Anomalies trouvées (non signalées par l'audit externe)

### P0-1 — Le gabarit des pages est lisible par les robots sans JavaScript
Les 24 pages `.dc.html` (accueil, catalogue, 5 pages marque, contact, pages légales, fiches) contiennent leur gabarit en clair dans le `<body>`. Un robot qui n'exécute pas le JavaScript lit donc environ 300 variables par page et deux H1. **Corrigé sur cette branche** (scellage, voir le journal des modifications).

### P0-2 — Balises de référencement hors du `<head>` dans le HTML servi
Sur ces mêmes pages, la description, l'adresse canonique, les balises de langue et les données structurées étaient écrites dans le gabarit, donc dans le `<body>`. Seul un navigateur les remontait dans le `<head>`. Un robot sans JavaScript ne trouvait dans le `<head>` que le `<title>`. **Corrigé sur cette branche.**

### P0-3 — Balises de langue perdues après affichage
Mesuré dans Chrome : après affichage, il ne restait que 2 des 6 balises `hreflang` sur les pages principales (le moteur de la page n'en garde qu'une partie). Google lisait donc un jeu incomplet sur la page, le plan de site compensant. **Corrigé sur cette branche** : 6 balises sur 6 (5 sur les fiches).

### P1-1 — Liens en `.dc.html` dans le contenu pré-rendu
Le contenu pré-rendu des pages marque renvoyait chaque produit vers une même fiche générique (`Fiche-Redskins.dc.html`, 114 fois sur la page Redskins) et le compte pro vers `Compte-Pro.dc.html`. **Corrigé sur cette branche** : chaque produit pointe vers sa page (`/marques/redskins/aled`…), en français et en anglais.

### P2 — À traiter ensuite
- 45 titres dépassent 62 caractères (63 à 68) : risque de coupure dans Google, sans gravité.
- Les fiches animées (`/marques/<marque>/produit`) n'ont pas de contenu pré-rendu ; elles sont canoniques vers la page marque et absentes du plan de site, donc sans enjeu d'indexation.
- Pas de pages produit ni catégorie en espagnol : en espagnol, les noms de produits du contenu pré-rendu restent sans lien.
- Hébergement : le projet Vercel est sur l'offre Hobby (usage non commercial) ; à régulariser.

## Non vérifiable depuis cet audit
- Liens entrants et autorité du domaine (pas d'outil de backlinks connecté).
- Volumes de recherche et difficulté des mots-clés (pas d'outil connecté ; seules les requêtes réelles de la Search Console sont disponibles).
- Présence dans les réponses de ChatGPT, Perplexity, Gemini, Copilot : à mesurer par le protocole `GEO_BENCHMARK` (non commencé).
- Core Web Vitals de terrain : trafic trop faible pour des données réelles ; seules des mesures de laboratoire sont possibles.

## Cartographie
`SEO_URL_MAP.csv` : les 419 adresses du plan de site avec statut, langue, canonique, title et H1 (relevé sur la version corrigée).
