# Récupération du référencement historique — marqueengros.com

Date : 6 décembre 2026 · Production : commit `d925ef7` · Branche de ce document : `seo/legacy-recovery`

## 1. Correction d'un point du cahier des charges

Le cahier des charges présente les adresses en `.dc.html` comme les adresses de l'ancien site, conservées pour préserver son référencement. **Ce n'est pas le cas.** `.dc.html` est le nom technique des fichiers du nouveau site (en ligne depuis le 1er décembre 2026). L'ancien site utilisait d'autres adresses.

Preuve : les adresses de l'ancien site que Google affiche encore dans la Search Console sont `/lookbook/polo-team`, `/lookbook/kaporal`, `/lookbook/redskins`, `/lookbook/paragoose`, `/lookbook/maison-blaggio`, `/lookbook/ellesse`, `/conditions-b2b`, `/galerie`, `/licences` et un fichier `LOOKBOOK-POLO-TEAM-FW26.pdf`. Les quatre adresses en `.dc.html` qui y figurent totalisent 9 impressions et viennent du nouveau site.

Conséquence : les adresses publiques du site restent les adresses propres (`/marques/kaporal`…), et les `.dc.html` y renvoient par redirection permanente. Rien à changer.

## 2. Données disponibles et données manquantes

| Donnée demandée | Disponible ? | Détail |
|---|---|---|
| Trafic et positions avant migration | **Non** | La propriété Search Console a été créée le 2 décembre 2026 ; elle ne contient que les 2, 3 et 4 décembre |
| Liste complète des anciennes adresses | Partielle | Uniquement celles que Google affiche encore (10) et celles reprises à la migration (motifs WordPress `/produit…`, `/category…`) |
| Liens entrants (backlinks) | Oui, par Semrush (relevé du 6/12) | Score d'autorité 7 sur 100 ; 1 671 domaines référents, 1 924 liens. Les 40 domaines les mieux notés sont des annuaires automatiques et des sites de revente de domaines ou de référencement (sitelike.org, autour-de-moi.com, galerie-creation.com, trustfeed.com…) : aucun média, annuaire professionnel ou site de marque |
| Contenu des anciennes pages | **Non** | Archives web non accessibles depuis cet environnement |
| Conversions avant migration | **Non** | Analytics installé le 3 décembre 2026 |

Pour comparer avant et après, il faut l'un de ces accès, à demander au client ou à l'ancien prestataire : l'ancienne propriété Search Console, l'ancien compte Analytics, ou un export de l'ancien site (liste des pages).

Autres constats : le compte Search Console ne contient aucune autre propriété pour ce domaine, et l'ancien site (Next.js) n'était indexé que depuis décembre 2025. Le « capital historique » est donc récent et son autorité externe faible : l'enjeu est moins de le préserver que de le construire.

## 3. État des anciennes adresses

Contrôle : `vercel.json` (44 redirections) et relevé Search Console du 6 décembre. Détail ligne par ligne dans `LEGACY_URL_MAPPING.csv`.

| Contrôle | Attendu | Observé | Statut |
|---|---|---|---|
| Anciennes adresses vues par Google | aucune en 404 | 10 sur 10 redirigées (relevé du 6/12, doc projet `verif-redirections`) | Conforme |
| Type de redirection | permanente | `permanent: true`, soit un code 308 sur Vercel, traité comme un 301 par Google | Conforme |
| Chaînes de redirection | un seul saut | un seul saut (39 testées le 2/12) | Conforme |
| Renvoi massif vers l'accueil | aucun | aucune redirection vers l'accueil ; destinations par marque ou par type de produit | Conforme |
| Adresse inconnue | vrai 404 | vrai 404 (testé le 2/12) | Conforme |
| Pertinence de `/conditions-b2b` → `/cgv` | page équivalente | page juridique pour des recherches commerciales (« b2b grossiste », « grossiste textile prix dégressifs ») | À améliorer, P1 |
| Pertinence de `/lookbook/paragoose` → `/collections` | page équivalente | la marque n'existe pas sur le nouveau site ; 23 impressions en 3 jours, position 6 | Opportunité perdue, P2 |
| Pertinence de `/licences` → `/collections` | page équivalente | contenu d'origine inconnu | À confirmer, P2 |

## 4. Ce que Google montre déjà (2 au 4 décembre)

- 17 clics, 520 impressions, position moyenne 13.
- Les anciennes adresses `/lookbook/…` reçoivent encore 122 impressions et 4 clics : Google n'a pas fini de les remplacer, ce qui est normal une semaine après une migration. Leurs positions (6 à 11) passent aux nouvelles pages au fil du recrawl.
- Requêtes de marque de l'entreprise déjà bien placées : « maison des marques » position 7, « maison marques » position 1.
- Requêtes métier visibles : « b2b grossiste » 10, « grossistes vetement » 9, « fournisseur streetwear » 11, « grossiste des marques » 11, « grossiste doudoune » 16, « grossiste polo homme » 12, « polo en gros » 6.

## 5. Corrections techniques résiduelles du cahier des charges

| Point | Observé | Preuve | Statut |
|---|---|---|---|
| Variables de traduction | 0 sur `/`, `/en/`, `/Main.dc.html`, `/es/marcas/kaporal`, `/contact` | HTML servi en production le 6/12 après déploiement `d925ef7` | Corrigé |
| `/en` et `/en/` | même page, canonique vers `/en/` | `vercel.json`, HTML servi | Conforme ; redirection de `/en` vers `/en/` possible, sans urgence |
| robots.txt, llms.txt | 200, lisibles | relevés en production le 6/12 | Conforme |
| sitemap.xml | 419 adresses en 200 | parcours local du 6/12 | Conforme |
| Canonical, hreflang | dans le `<head>`, 6 balises de langue | HTML servi en production | Conforme |
| Contenu sans JavaScript | titres, textes et liens présents | HTML servi en production | Conforme |
| **Tailles Kaporal** | **incohérence confirmée** | page marque, phrase d'introduction : « du S au 3XL » ; cartes de la même page et les 8 fiches produit (texte et données structurées) : « S à XXL » | **À corriger après confirmation du client** |

## 6. Recommandations

1. **P1 — Page « Conditions d'achat B2B »** à l'adresse historique `/conditions-b2b` : packs, quantités minimales, franco de port (5 000 € HT en France, 10 000 € en Europe), paiement, délai de réponse, ouverture de compte. Elle reprend une adresse que Google connaît, répond à des recherches commerciales et donne aux moteurs IA des faits citables.
2. **P1 — Tailles Kaporal** : aligner la page marque sur la composition réelle des packs, une fois celle-ci confirmée.
3. **P1 — Obtenir l'historique** : ancienne Search Console ou ancien Analytics, sans quoi le « taux de récupération » ne peut pas être calculé.
4. **P2 — Paragoose** : créer la page marque quand la marque sera ajoutée, puis y rediriger `/lookbook/paragoose`.
5. **P2 — `/licences`** : confirmer avec le client ce que contenait la page.
6. **Suivi** : relevé hebdomadaire déjà programmé chaque lundi ; y ajouter le suivi des anciennes adresses jusqu'à leur disparition des résultats.
