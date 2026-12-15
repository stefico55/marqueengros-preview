# Textes des pages légales (FR + EN). Édité ici, injecté par build_legal_pages.py.
ID = ("MAISON DES MARQUES, société par actions simplifiée au capital de 26 000 €, dont le siège est situé 13 rue Spontini, 75116 Paris, "
      "immatriculée au RCS de Paris sous le numéro 948 053 392 (TVA intracommunautaire FR05948053392)")
ID_EN = ("MAISON DES MARQUES, a simplified joint-stock company (SAS) with a share capital of €26,000, registered office at 13 rue Spontini, 75116 Paris, France, "
         "registered with the Paris Trade and Companies Register under no. 948 053 392 (EU VAT no. FR05948053392)")

DOCS = {
'cgv': {
 'slug': 'cgv', 'slug_en': 'en/terms', 'file': 'CGV.dc.html',
 'fr': {
  'crumb': 'Conditions générales de vente', 'eyebrow': 'Vente en gros · Professionnels', 'h1': 'Conditions générales de vente',
  'title': 'Conditions générales de vente | Marque en Gros',
  'desc': 'Conditions générales de vente de Marque en Gros (Maison des Marques) : vente en gros réservée aux professionnels, commandes par packs, paiement, livraison, retours.',
  'intro': 'Les présentes conditions régissent les ventes de vêtements en gros réalisées via le site marqueengros.com. Dernière mise à jour : 30 novembre 2026.',
  'sections': [
   ('Vendeur', [ID + '. Contact : info@marqueengros.com, +33 7 68 58 21 14.']),
   ('Champ d’application', [
     'Les présentes conditions générales de vente (CGV) s’appliquent à toute vente conclue entre le vendeur et un acheteur professionnel (ci-après « le client »). Elles prévalent sur tout autre document du client, sauf dérogation écrite du vendeur.',
     'La vente est exclusivement réservée aux professionnels disposant d’un numéro SIRET valide (ou équivalent à l’étranger) et achetant pour les besoins de leur activité. Aucune vente n’est consentie aux particuliers.']),
   ('Compte professionnel', [
     'L’accès aux tarifs et la composition d’une sélection nécessitent l’ouverture d’un compte professionnel. Le vendeur vérifie les informations transmises (identité de la société, SIRET, activité) et se réserve le droit d’accepter ou de refuser une demande d’ouverture, notamment si les informations sont incomplètes, inexactes ou non conformes à une activité professionnelle.',
     'Le client garantit l’exactitude des informations fournies, s’engage à les mettre à jour et reste responsable de la confidentialité de ses identifiants.']),
   ('Produits et disponibilité', [
     'Les produits sont des vêtements de marque (Kaporal, Redskins, Maison Blaggio, Polo Team, Ellesse, etc.) vendus par packs, dont la composition (modèle, coloris, tailles, nombre de pièces) est indiquée sur chaque fiche. Il n’est pas vendu de pièce à l’unité. Il n’existe pas de minimum de commande global : la commande minimale est un pack.',
     'Les photographies et descriptions sont données à titre indicatif ; de légères variations de teinte ou de présentation peuvent exister. Les offres sont valables dans la limite des stocks disponibles. En cas d’indisponibilité après commande, le vendeur en informe le client et propose, selon le cas, un produit équivalent, un report ou un remboursement des sommes déjà versées pour les produits concernés.']),
   ('Prix', [
     'Les prix sont exprimés en euros, par pièce, hors taxes et hors frais de transport. Ils sont visibles après connexion à un compte professionnel validé et peuvent être modifiés à tout moment ; le prix applicable est celui confirmé par le vendeur lors de la validation de la commande.',
     'Les prix publics conseillés éventuellement indiqués sont donnés à titre d’information et ne constituent pas une obligation de revente à ce prix.']),
   ('Commande', [
     'Le client compose sa sélection sur le site puis la transmet au vendeur. Un commercial prend contact avec lui pour finaliser la commande. La vente n’est conclue qu’à l’envoi par le vendeur d’une confirmation de commande (ou d’une facture proforma) acceptée par le client.',
     'Toute modification ou annulation après confirmation est soumise à l’accord écrit du vendeur.']),
   ('Paiement', [
     'Le paiement est exigible intégralement à la commande, avant toute expédition, par virement bancaire ou par carte bancaire. La commande n’est préparée qu’après réception du paiement.',
     'Tout retard de paiement entraîne de plein droit, sans mise en demeure, des pénalités calculées au taux de trois fois le taux d’intérêt légal, ainsi que l’indemnité forfaitaire de 40 € pour frais de recouvrement (articles L441-10 et D441-5 du Code de commerce), sans préjudice de toute indemnisation complémentaire justifiée.']),
   ('Livraison et transport', [
     'Les conditions de livraison, de franco de port (à partir de 5 000 € HT de commande en France et de 10 000 € HT dans les autres pays d’Europe), de délais, d’export et de réception sont détaillées dans la page « Livraison & export », qui fait partie intégrante des présentes CGV.']),
   ('Réserves à réception et réclamations', [
     'Le client vérifie la marchandise à réception. Toute anomalie de quantité, de référence ou de conformité apparente ainsi que tout dommage de transport doivent être mentionnés précisément sur le bon de livraison et confirmés par écrit à info@marqueengros.com dans les 48 heures ouvrées suivant la livraison, photographies à l’appui.',
     'Passé ce délai, aucune réclamation portant sur des défauts apparents ne pourra être acceptée.']),
   ('Retours', [
     'Les ventes étant conclues entre professionnels, le client ne bénéficie d’aucun droit de rétractation. Aucun retour n’est accepté, sauf en cas d’erreur du vendeur (référence, coloris, taille ou quantité différents de la commande confirmée) ou de produit défectueux signalé dans le délai de 48 heures ouvrées prévu ci-dessus et accepté par le vendeur.',
     'Dans ces cas, le vendeur procède, au choix, à l’échange des articles concernés ou à l’établissement d’un avoir. Aucun retour ne peut être expédié sans accord préalable et numéro de retour communiqués par le vendeur. Les articles doivent être neufs, non portés, non lavés et dans leur emballage d’origine.']),
   ('Garanties', [
     'Le vendeur reste tenu de la garantie légale des vices cachés dans les conditions des articles 1641 et suivants du Code civil. Le client doit agir dans les délais légaux et apporter la preuve du défaut. La garantie ne couvre pas l’usure normale, un mauvais entretien ni une utilisation inadaptée.']),
   ('Réserve de propriété', [
     'Le vendeur conserve la propriété des marchandises livrées jusqu’au paiement complet du prix, en principal et accessoires. Le transfert des risques s’opère toutefois à la livraison.']),
   ('Marques et propriété intellectuelle', [
     'Les marques, logos, visuels et photographies appartiennent à leurs titulaires. Le client est autorisé à les utiliser pour la seule promotion des produits achetés, dans le respect des chartes des marques concernées. Toute autre utilisation est interdite sans autorisation écrite.']),
   ('Force majeure', [
     'Le vendeur n’est pas responsable d’un manquement ou d’un retard dû à un cas de force majeure au sens de l’article 1218 du Code civil, notamment grève, rupture d’approvisionnement indépendante de sa volonté, événement climatique ou défaillance d’un transporteur.']),
   ('Données personnelles', [
     'Les données personnelles sont traitées conformément à la politique de confidentialité accessible sur le site.']),
   ('Droit applicable et litiges', [
     'Les présentes CGV sont soumises au droit français. En cas de litige, les parties recherchent une solution amiable. À défaut, le tribunal de commerce de Paris est seul compétent, y compris en cas de pluralité de défendeurs ou d’appel en garantie.']),
  ]},
 'en': {
  'crumb': 'Terms of sale', 'eyebrow': 'Wholesale · Professionals', 'h1': 'Terms of sale',
  'title': 'Terms of sale | Marque en Gros',
  'desc': 'Marque en Gros (Maison des Marques) terms of sale: wholesale reserved for professionals, orders by packs, payment, delivery and returns.',
  'intro': 'These terms govern wholesale clothing sales made through marqueengros.com. Last updated: 30 November 2026.',
  'sections': [
   ('Seller', [ID_EN + '. Contact: info@marqueengros.com, +33 7 68 58 21 14.']),
   ('Scope', [
     'These terms of sale apply to every sale between the seller and a professional buyer (“the customer”). They prevail over any other customer document unless the seller agrees otherwise in writing.',
     'Sales are strictly reserved for professionals holding a valid company registration number (SIRET or foreign equivalent) and buying for the purposes of their business. No sales are made to consumers.']),
   ('Trade account', [
     'Access to prices and the ability to build a selection require a trade account. The seller checks the information provided (company identity, registration number, activity) and may accept or refuse an application, in particular where information is incomplete, inaccurate or inconsistent with a professional activity.',
     'The customer warrants that the information provided is accurate, undertakes to keep it up to date and remains responsible for the confidentiality of its login details.']),
   ('Products and availability', [
     'Products are branded clothing (Kaporal, Redskins, Maison Blaggio, Polo Team, Ellesse, etc.) sold in packs whose composition (model, colour, sizes, number of pieces) is shown on each product page. Single pieces are not sold. There is no overall minimum order: the minimum order is one pack.',
     'Photographs and descriptions are indicative; slight variations in shade or presentation may occur. Offers are valid while stocks last. If an item becomes unavailable after the order, the seller informs the customer and offers, as appropriate, an equivalent product, a postponement or a refund of sums already paid for the items concerned.']),
   ('Prices', [
     'Prices are in euros, per piece, excluding taxes and transport costs. They are shown after logging in to a validated trade account and may change at any time; the applicable price is the one confirmed by the seller when the order is validated.',
     'Any recommended retail prices shown are for information only and are not an obligation to resell at that price.']),
   ('Ordering', [
     'The customer builds a selection on the site and sends it to the seller. A sales representative then contacts the customer to finalise the order. The sale is concluded only when the seller sends an order confirmation (or proforma invoice) accepted by the customer.',
     'Any change or cancellation after confirmation requires the seller’s written agreement.']),
   ('Payment', [
     'Payment is due in full at the time of order, before any shipment, by bank transfer or by card. The order is prepared only once payment is received.',
     'Late payment automatically entails, without prior notice, penalties at three times the legal interest rate and a fixed recovery indemnity of €40 (French Commercial Code, articles L441-10 and D441-5), without prejudice to any further justified compensation.']),
   ('Delivery and transport', [
     'Delivery terms, free-carriage threshold (orders from €5,000 excl. VAT in France and €10,000 excl. VAT in other European countries), lead times, export and receipt are set out on the “Delivery & export” page, which forms an integral part of these terms.']),
   ('Reservations on receipt and claims', [
     'The customer inspects the goods on receipt. Any apparent discrepancy in quantity, reference or conformity and any transport damage must be noted precisely on the delivery note and confirmed in writing to info@marqueengros.com within 48 working hours of delivery, with photographs.',
     'After that period, no claim for apparent defects will be accepted.']),
   ('Returns', [
     'Sales being made between professionals, the customer has no right of withdrawal. No returns are accepted, except in case of a seller error (reference, colour, size or quantity differing from the confirmed order) or a defective product reported within the 48 working hours above and accepted by the seller.',
     'In such cases the seller will, at its choice, exchange the items concerned or issue a credit note. No return may be shipped without prior approval and a return number issued by the seller. Items must be new, unworn, unwashed and in their original packaging.']),
   ('Warranties', [
     'The seller remains liable for the statutory warranty against hidden defects under articles 1641 et seq. of the French Civil Code. The customer must act within the statutory time limits and prove the defect. The warranty does not cover normal wear, poor maintenance or unsuitable use.']),
   ('Retention of title', [
     'The seller retains title to the goods delivered until full payment of the price, principal and incidentals. Risk nevertheless passes on delivery.']),
   ('Brands and intellectual property', [
     'Brands, logos, visuals and photographs belong to their owners. The customer may use them solely to promote the products purchased, in compliance with the relevant brand guidelines. Any other use is prohibited without written permission.']),
   ('Force majeure', [
     'The seller is not liable for any failure or delay caused by force majeure within the meaning of article 1218 of the French Civil Code, including strikes, supply interruptions beyond its control, weather events or carrier failure.']),
   ('Personal data', [
     'Personal data is processed in accordance with the privacy policy available on the site.']),
   ('Governing law and disputes', [
     'These terms are governed by French law. In the event of a dispute, the parties will seek an amicable solution. Failing that, the Paris Commercial Court has sole jurisdiction, including where there are several defendants or third-party claims.']),
  ]},
},
'privacy': {
 'slug': 'confidentialite', 'slug_en': 'en/privacy', 'file': 'Confidentialite.dc.html',
 'fr': {
  'crumb': 'Politique de confidentialité', 'eyebrow': 'Données personnelles', 'h1': 'Politique de confidentialité',
  'title': 'Politique de confidentialité | Marque en Gros',
  'desc': 'Politique de confidentialité de Marque en Gros : données collectées, finalités, durées de conservation, destinataires et exercice de vos droits (RGPD).',
  'intro': 'Cette page explique quelles données personnelles nous collectons sur marqueengros.com, pourquoi, combien de temps nous les conservons et comment exercer vos droits. Dernière mise à jour : 15 décembre 2026.',
  'sections': [
   ('Responsable du traitement', [ID + '. Contact : info@marqueengros.com.']),
   ('Données collectées', [
     'Formulaire de contact : nom, société, e-mail, téléphone, SIRET, numéro de TVA, activité, objet et contenu du message.',
     'Ouverture de compte professionnel : identité du contact, société, SIRET, e-mail, mot de passe (stocké sous forme chiffrée), et les justificatifs d’entreprise que vous choisissez de nous transmettre.',
     'Newsletter : adresse e-mail professionnelle.',
     'Navigation : votre langue, votre sélection d’articles et vos favoris sont mémorisés dans votre navigateur (stockage local). Ces informations ne sont pas transmises à nos serveurs tant que vous ne soumettez pas de demande.']),
   ('Finalités et bases légales', [
     'Répondre à vos demandes de contact et vous recontacter : intérêt légitime et mesures précontractuelles.',
     'Instruire une demande de compte professionnel, vérifier qu’elle émane d’un professionnel, gérer votre compte, vos commandes et la facturation : exécution du contrat et obligations légales.',
     'Vous envoyer des informations commerciales sur les nouveautés et arrivages : votre consentement, retirable à tout moment (lien de désinscription dans chaque envoi).',
     'Assurer la sécurité du site et prévenir les abus : intérêt légitime.']),
   ('Destinataires', [
     'Vos données sont destinées aux équipes habilitées de Maison des Marques (commerce, administration). Elles ne sont ni vendues ni cédées à des tiers à des fins commerciales.',
     'Nous faisons appel à des sous-traitants techniques : Supabase (base de données, hébergée dans l’Union européenne, région Paris) et Vercel Inc. (hébergement du site, États-Unis). Pour les transferts hors Union européenne, des garanties appropriées sont mises en place (notamment clauses contractuelles types de la Commission européenne).',
     'Les polices de caractères du site sont chargées depuis Google Fonts, ce qui transmet votre adresse IP à Google lors de l’affichage des pages.']),
   ('Durées de conservation', [
     'Demandes de contact et prospects : 3 ans à compter du dernier échange.',
     'Comptes et données clients : pendant la durée de la relation commerciale, puis archivage pour la durée des obligations légales (notamment 10 ans pour les pièces comptables).',
     'Newsletter : jusqu’à votre désinscription, ou 3 ans après votre dernière interaction.']),
   ('Cookies et stockage local', [
     'Les éléments strictement nécessaires au fonctionnement (langue, sélection, favoris, session de connexion) ne demandent pas de consentement. Avec votre accord uniquement, recueilli par le bandeau affiché à la première visite et conservé 6 mois, le site active via Google Tag Manager : la mesure d’audience (Google Analytics 4, adresse IP anonymisée) ; le pixel Meta (Meta Platforms Ireland Ltd, pour Facebook et Instagram) et la balise LinkedIn Insight (LinkedIn Ireland Unlimited Company), qui mesurent l’efficacité de nos campagnes publicitaires et permettent de présenter nos offres à des professionnels susceptibles d’être intéressés. Le site ne leur transmet ni votre nom ni votre adresse e-mail. Ces partenaires peuvent transférer des données hors de l’Union européenne, avec les garanties prévues par le RGPD (Data Privacy Framework, clauses contractuelles types). Vous pouvez modifier votre choix à tout moment via le lien « Cookies » en bas de page ; le refus est aussi simple que l’acceptation et efface les cookies de mesure et de publicité.']),
   ('Sécurité', [
     'Nous mettons en œuvre des mesures techniques et organisationnelles adaptées : connexion chiffrée (HTTPS), accès aux données restreint par des règles de sécurité, mots de passe chiffrés, accès aux tarifs réservé aux comptes validés.']),
   ('Vos droits', [
     'Vous disposez d’un droit d’accès, de rectification, d’effacement, d’opposition, de limitation et de portabilité sur vos données, ainsi que du droit de définir des directives sur leur sort après votre décès. Pour les exercer, écrivez à info@marqueengros.com en justifiant de votre identité ; nous répondons dans un délai d’un mois.',
     'Vous pouvez à tout moment retirer votre consentement à la réception de la newsletter. Vous pouvez également introduire une réclamation auprès de la CNIL (cnil.fr).']),
   ('Mises à jour', [
     'Cette politique peut évoluer ; la date de dernière mise à jour figure en haut de page.']),
  ]},
 'en': {
  'crumb': 'Privacy policy', 'eyebrow': 'Personal data', 'h1': 'Privacy policy',
  'title': 'Privacy policy | Marque en Gros',
  'desc': 'Marque en Gros privacy policy: data collected, purposes, retention periods, recipients and how to exercise your rights (GDPR).',
  'intro': 'This page explains which personal data we collect on marqueengros.com, why, how long we keep it and how to exercise your rights. Last updated: 15 December 2026.',
  'sections': [
   ('Data controller', [ID_EN + '. Contact: info@marqueengros.com.']),
   ('Data we collect', [
     'Contact form: name, company, email, phone, company registration number, VAT number, activity, subject and message.',
     'Trade account application: contact identity, company, registration number, email, password (stored encrypted) and any company documents you choose to send us.',
     'Newsletter: business email address.',
     'Browsing: your language, item selection and favourites are stored in your browser (local storage). This information is not sent to our servers unless you submit a request.']),
   ('Purposes and legal bases', [
     'Answering your enquiries and contacting you back: legitimate interest and pre-contractual steps.',
     'Processing a trade account application, checking it comes from a professional, managing your account, orders and invoicing: performance of a contract and legal obligations.',
     'Sending you commercial information about new arrivals: your consent, which you can withdraw at any time (unsubscribe link in every mailing).',
     'Securing the site and preventing abuse: legitimate interest.']),
   ('Recipients', [
     'Your data is intended for authorised Maison des Marques staff (sales, administration). It is not sold or passed to third parties for commercial purposes.',
     'We use technical processors: Supabase (database, hosted in the European Union, Paris region) and Vercel Inc. (site hosting, United States). For transfers outside the EU, appropriate safeguards are in place (notably the European Commission’s standard contractual clauses).',
     'The site’s fonts are loaded from Google Fonts, which sends your IP address to Google when pages are displayed.']),
   ('Retention periods', [
     'Contact requests and prospects: 3 years from the last exchange.',
     'Customer accounts and data: for the duration of the business relationship, then archived for the length of legal obligations (notably 10 years for accounting records).',
     'Newsletter: until you unsubscribe, or 3 years after your last interaction.']),
   ('Cookies and local storage', [
     'Items strictly necessary for operation (language, selection, favourites, login session) do not require consent. Only with your consent, collected through the banner shown on your first visit and kept for 6 months, the site enables through Google Tag Manager: audience measurement (Google Analytics 4, anonymised IP address); the Meta pixel (Meta Platforms Ireland Ltd, for Facebook and Instagram) and the LinkedIn Insight Tag (LinkedIn Ireland Unlimited Company), which measure the effectiveness of our advertising campaigns and help us show our offers to professionals likely to be interested. The site does not send them your name or email address. These partners may transfer data outside the European Union, under the safeguards provided by the GDPR (Data Privacy Framework, standard contractual clauses). You can change your choice at any time via the “Cookies” link in the footer; declining is as easy as accepting and deletes the measurement and advertising cookies.']),
   ('Security', [
     'We apply appropriate technical and organisational measures: encrypted connection (HTTPS), data access restricted by security rules, encrypted passwords, pricing reserved for validated accounts.']),
   ('Your rights', [
     'You have the right to access, rectify, erase, object to, restrict and port your data, and to give instructions about its fate after your death. To exercise them, write to info@marqueengros.com with proof of identity; we reply within one month.',
     'You may withdraw your consent to the newsletter at any time. You may also lodge a complaint with the CNIL (cnil.fr).']),
   ('Updates', [
     'This policy may change; the date of the last update is shown at the top of the page.']),
  ]},
},
'delivery': {
 'slug': 'livraison', 'slug_en': 'en/delivery', 'file': 'Livraison.dc.html',
 'fr': {
  'crumb': 'Livraison & export', 'eyebrow': 'France et export', 'h1': 'Livraison & export',
  'title': 'Livraison et export | Marque en Gros',
  'desc': 'Livraison et export Marque en Gros : franco de port dès 5 000 € HT, transport facturé en dessous, expédition France et export, réserves à réception.',
  'intro': 'Comment vos commandes de gros sont expédiées, à partir de quel montant le transport est offert et comment signaler une anomalie.',
  'sections': [
   ('Franco de port', [
     'Le transport est offert (franco de port) à partir de 5 000 € HT de marchandises par commande en France, et à partir de 10 000 € HT dans les autres pays d’Europe.',
     'En dessous de ces montants, les frais de transport sont à la charge du client. Ils sont communiqués par votre commercial avant validation de la commande, selon le poids, le volume et la destination.']),
   ('Zones desservies', [
     'Nous livrons les professionnels en France et à l’export. Hors de France, le transport fait l’objet d’un devis en dessous du franco de port ; hors d’Europe, il est toujours sur devis.']),
   ('Délais', [
     'Les commandes sont préparées après réception du paiement (paiement à la commande). Le délai d’expédition prévisible est confirmé par votre commercial lors de la validation de la commande, en fonction de la disponibilité des articles et de la destination. Les délais sont donnés à titre indicatif.']),
   ('Transport', [
     'Le vendeur choisit le transporteur, sauf demande écrite du client d’utiliser le sien. Le transfert des risques au client intervient à la livraison, conformément aux conditions générales de vente.']),
   ('Export', [
     'Pour les livraisons vers un autre pays de l’Union européenne, la vente peut être exonérée de TVA sur présentation d’un numéro de TVA intracommunautaire valide. Pour les livraisons hors Union européenne, la vente est exonérée de TVA à l’exportation sur justificatifs.',
     'Les droits de douane, taxes et formalités du pays de destination sont à la charge du client. Les conditions de transport (Incoterms) sont précisées dans le devis.']),
   ('Réception et réserves', [
     'À la livraison, vérifiez le nombre de colis et leur état. Mentionnez précisément toute anomalie sur le bon du transporteur et confirmez-la par écrit à info@marqueengros.com, photos à l’appui, dans les 48 heures ouvrées suivant la livraison.',
     'Les erreurs de référence, coloris, taille ou quantité sont traitées selon les conditions de retour prévues dans nos conditions générales de vente.']),
   ('Une question ?', [
     'Votre commercial vous répond au +33 7 68 58 21 14 ou à info@marqueengros.com.']),
  ]},
 'en': {
  'crumb': 'Delivery & export', 'eyebrow': 'France and export', 'h1': 'Delivery & export',
  'title': 'Delivery and export | Marque en Gros',
  'desc': 'Marque en Gros delivery and export: free carriage from €5,000 excl. VAT, transport charged below, shipping within France and abroad, checks on receipt.',
  'intro': 'How your wholesale orders are shipped, from what amount carriage is free and how to report an issue.',
  'sections': [
   ('Free carriage', [
     'Transport is free (carriage paid) for orders from €5,000 excl. VAT of goods in France, and from €10,000 excl. VAT in other European countries.',
     'Below these amounts, transport costs are borne by the customer. Your sales representative will give them to you before the order is validated, based on weight, volume and destination.']),
   ('Areas served', [
     'We deliver to professionals in France and abroad. Outside France, transport is quoted below the free-carriage threshold; outside Europe, it is always quoted.']),
   ('Lead times', [
     'Orders are prepared once payment is received (payment at order). The expected shipping time is confirmed by your sales representative when the order is validated, depending on item availability and destination. Lead times are indicative.']),
   ('Transport', [
     'The seller chooses the carrier unless the customer asks in writing to use its own. Risk passes to the customer on delivery, in accordance with the terms of sale.']),
   ('Export', [
     'For deliveries to another EU country, the sale may be exempt from VAT on presentation of a valid intra-Community VAT number. For deliveries outside the EU, the sale is exempt from VAT as an export, subject to proof.',
     'Customs duties, taxes and formalities in the destination country are borne by the customer. Transport terms (Incoterms) are specified in the quote.']),
   ('Receipt and reservations', [
     'On delivery, check the number of parcels and their condition. Note any issue precisely on the carrier’s document and confirm it in writing to info@marqueengros.com, with photos, within 48 working hours of delivery.',
     'Errors in reference, colour, size or quantity are handled under the returns conditions of our terms of sale.']),
   ('A question?', [
     'Your sales representative will answer at +33 7 68 58 21 14 or info@marqueengros.com.']),
  ]},
},
}
