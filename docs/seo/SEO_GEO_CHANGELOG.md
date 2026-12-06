# Journal des modifications SEO / GEO

## Branche `seo/audit-geo-p0` — 6 décembre 2026 (en aperçu, pas en production)

1. **Scellage des pages servies** (`scripts/build-en-pages.mjs`, fonction `seal`)
   - Le bloc de balises de référencement monte du gabarit vers le vrai `<head>`.
   - Le gabarit est rangé dans une balise `<script>` que les robots ignorent ; une ligne de JavaScript le remet en place avant le démarrage de la page.
   - S'applique aux 50 pages servies (24 françaises, 13 anglaises, 13 espagnoles), au moment du déploiement sur Vercel seulement. Les fichiers du dépôt ne changent pas : ils restent modifiables comme avant.
   - Pourquoi : anomalies P0-1, P0-2 et P0-3 de l'audit.
2. **Liens propres dans le contenu pré-rendu** (`scripts/prerender.py`, fonction `relink`)
   - Plus aucun lien en `.dc.html` ; les produits des pages marque pointent vers leur page statique.
   - Suppression des paragraphes vides « / / ».
   - Contenu pré-rendu régénéré pour les 12 pages × 3 langues.
3. **Dossier `docs/` et `README.md` exclus de la publication** (`.vercelignore`).

## Déjà en production le 6 décembre 2026 (commits `54723f5`, `530d684`, `9328801`)
- Contenu pré-rendu des 12 pages principales en trois langues, liens du pied de page vers les catégories.
- Guides d'achat et questions fréquentes sur polos, blousons et t-shirts.
- Titres raccourcis, textes alternatifs, couleurs en anglais.

## Accueil — 6 décembre 2026 (validé par Stéphane)
- Le H1 devient « Grossiste en vêtements de marque pour professionnels » (anglais : « Branded clothing wholesaler for trade buyers », espagnol : « Mayorista de ropa de marca para profesionales »), en petite ligne au-dessus de l'accroche.
- L'accroche « Sportswear de marque, en gros. » garde sa taille et sa place ; elle n'est plus le H1.
