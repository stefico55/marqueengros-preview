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

## Branche `seo/legacy-recovery` — 6 décembre 2026 (en aperçu, pas en production)
- Page « Conditions d'achat B2B » recréée à l'adresse historique `/conditions-b2b` (anglais `/en/trade-terms`, espagnol `/es/condiciones-b2b`), à la place de la redirection vers les CGV. Faits repris des CGV et de la page Livraison. Générateur : `scripts/build_conditions_page.py`.
- Pied de page des 24 pages : « Conditions de vente » pointe vers cette page ; le lien « CGV » de la ligne du bas reste.
- Plan de site : 3 adresses ajoutées (422). llms.txt : page ajoutée.
- `vercel.json` modifié à la main : `scripts/build_vercel_routes.py` est en retard sur le fichier publié (il retire les routes `/es/blog` et quatre redirections Maison Blaggio) et ne doit pas être relancé tel quel.
- Tailles Kaporal alignées sur la fiche produit (pack de 12 pièces du S au 3XL) : cartes de la page marque, 16 fiches statiques et guide de la catégorie blousons.
- CGV : paiement « par virement bancaire ou par carte bancaire » (FR, EN, ES), date de mise à jour au 6 décembre 2026.
- Pages marque : le H1 (logo) porte désormais le texte « Grossiste <marque> homme » (anglais « <marque> wholesale for men », espagnol « Mayorista <marque> hombre ») ; l'affichage ne change pas.
- Accueil : espace rétabli entre « Grossiste de marque, » et « pas une boutique. » ; fiche d'organisation complétée (raison sociale, téléphone, e-mail, numéro de TVA).
- Non modifié après examen : balisage produit des fiches (l'erreur signalée par Google demande un prix, un avis ou une note, que le site ne publie pas) ; titres de 61 à 68 caractères.
