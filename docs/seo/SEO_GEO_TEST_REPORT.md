# Rapport de tests — branche `seo/audit-geo-p0`

Date : 6 décembre 2026. Tests en local (routes de Vercel émulées), Chrome sans écran, fenêtre 1440 × 900.

## Avant / après le scellage — 47 adresses servies par une page `.dc.html`

| Contrôle | Avant | Après |
|---|---|---|
| Texte affiché à l'écran | référence | identique sur 47/47 |
| Erreurs JavaScript | 0 | 0 |
| Variables `{{…}}` dans le HTML lisible sans JavaScript | présentes sur toutes les pages | 0 |
| H1 dans le HTML lisible sans JavaScript (pages principales) | 2 (dont un en variables) | 1 |
| Canonique dans le `<head>` du HTML servi | absente | 1 |
| Données structurées dans le `<head>` du HTML servi | absentes | 1 bloc |
| Après affichage : canonique / données structurées / H1 | 1 / 1 / 1 | 1 / 1 / 1 |
| Après affichage : balises de langue | 2 | 6 (5 sur les fiches) |

Les pages `/compte-pro`, `/favoris` et les fiches animées n'ont pas de H1 dans le HTML servi (pas de pré-rendu) : elles sont en noindex ou canoniques vers la page marque.

## Parcours du plan de site — 419 adresses
- 419 en statut 200, aucune redirection ni 404.
- 419 canoniques vers elles-mêmes, une description et un seul H1 chacune.
- Aucun title en double. 45 titles entre 63 et 68 caractères.
- Aucune variable visible.

## Pré-rendu
- 36 fichiers régénérés (12 pages × français, anglais, espagnol), 0 refus, 0 lien en `.dc.html`.

## Non testé
- Formulaires (contact, inscription pro, commande) et connexion : non rejoués sur cette branche ; à vérifier sur l'aperçu Vercel avant la mise en production.
- Affichage sur téléphone réel.
- Performances (Lighthouse) avant/après.
