# -*- coding: utf-8 -*-
"""Contenu du journal Marque en Gros (FR/EN). Lot pilote : 6 articles.

Format du corps : mini-markdown
  ## Titre H2   ### Titre H3   - puce   **gras**   [texte](/chemin)   paragraphes séparés par une ligne vide
Les liens internes s'écrivent en chemin propre (/marques/ellesse, /compte-pro...) ; le build les adapte (pré-lancement / mise en ligne).
`img` : nom de fichier dans assets/blog/ (hero 16:9). Absent du disque -> l'article s'affiche sans visuel.
Sources factuelles des fiches marques : voir claude/seo-semantique-clusters-2026-11-30.md et les recherches du 30/11/2026.
"""

DATE = '2026-11-30'

ARTICLES = [
    # ------------------------------------------------------------------ 1. Ellesse
    dict(
        id='ellesse', img='ellesse-heritage.jpg', brand='EL', cat=('Culture des marques', 'Brand culture'),
        slug=('ellesse-du-tennis-italien-a-la-rue', 'ellesse-from-italian-tennis-to-the-street'),
        title=('Ellesse : du tennis italien à la rue', 'Ellesse: from Italian tennis to the street'),
        desc=('Ellesse, de Pérouse à la sneaker : l’histoire d’une marque sportswear italienne et ce qu’elle apporte à une boutique streetwear.',
              'Ellesse, from Perugia to the sneaker: the story of an Italian sportswear brand and what it brings to a streetwear shop.'),
        stand=('Fondée à Pérouse en 1959, Ellesse a transformé le vêtement de sport en objet de style. Retour sur un héritage qui nourrit aujourd’hui le sportswear, l’urbanwear et les sneakers.',
               'Founded in Perugia in 1959, Ellesse turned sportswear into a style statement. A look back at a heritage that still feeds sportswear, urbanwear and sneakers today.'),
        alt=('Sneakers blanches Ellesse posées sur un court de tennis', 'White Ellesse sneakers resting on a tennis court'),
        body=('''## Un tailleur de Pérouse, deux sports
Ellesse naît en 1959 à Pérouse, en Ombrie, sous l’impulsion du tailleur Leonardo Servadio. Son nom vient de ses initiales, L. S., qui se prononcent « elle » et « esse » en italien. Issu d’une famille de marchands de textile, Servadio part d’un constat simple : le vêtement de sport manque de style. Il applique son savoir-faire de tailleur à deux disciplines très italiennes, le ski et le tennis.

Le logo « semi-palla » en garde la trace : une demi-balle de tennis encadrée par deux spatules de ski.

## Du ski au court : une silhouette reconnaissable
Dans les années 1970, la marque se fait connaître avec des vestes matelassées et des pantalons de ski. Le « Jet Pant », pantalon de ski à genoux rembourrés et jambes larges pensé pour passer par-dessus la chaussure, est présenté en 1979 au Centre Pompidou lors d’un événement consacré au design italien.

Côté tennis, Ellesse habille Boris Becker lors de son titre à Wimbledon en 1985. La marque rejoint le groupe britannique Pentland en 1987 et reste, depuis, un nom de référence du tennis.

## Pourquoi cet héritage parle à la rue
Tennis et ski sont toujours dans le logo, mais la marque est aujourd’hui autant une marque de mode qu’une marque de sport. C’est exactement le terrain du **sportswear** et de l’**urbanwear** : des pièces techniques dans leur ADN, portées au quotidien. Les sneakers et baskets Ellesse prolongent cette logique : lignes sportives, silhouette lifestyle, signature immédiatement identifiable.

## Ce que cela change pour votre boutique
Une marque avec une vraie histoire se vend mieux qu’un produit anonyme. L’origine italienne, le tennis, le logo semi-palla : ce sont des arguments que votre équipe peut raconter en rayon, en vitrine ou sur une fiche produit en ligne.

Chez Marque en Gros, les [sneakers et baskets Ellesse](/marques/ellesse) pour homme et femme sont vendues par **packs de 12 paires**. Les prix grossiste sont visibles après connexion avec un [compte pro](/compte-pro) gratuit, et nous livrons en France et en Europe.

## À retenir
- Ellesse : fondée en 1959 à Pérouse par le tailleur Leonardo Servadio.
- Un héritage double, ski et tennis, résumé dans le logo semi-palla.
- Un positionnement sportswear et urbanwear idéal pour une boutique de sneakers ou de streetwear.
- Voir toutes nos [baskets en gros](/vetements/baskets).''',
              '''## A Perugia tailor, two sports
Ellesse was born in 1959 in Perugia, Umbria, thanks to the tailor Leonardo Servadio. The name comes from his initials, L.S., pronounced “elle” and “esse” in Italian. Coming from a family of textile merchants, Servadio started from a simple observation: sportswear lacked style. He applied his tailoring skills to two very Italian disciplines, skiing and tennis.

The “semi-palla” logo still shows it: half a tennis ball framed by two ski tips.

## From the slopes to the court: a recognisable silhouette
In the 1970s the brand made its name with quilted jackets and ski trousers. The “Jet Pant”, a ski trouser with padded knees and wide legs designed to fit over the boot, was shown in 1979 at the Centre Pompidou during an event celebrating Italian design.

In tennis, Ellesse dressed Boris Becker for his Wimbledon win in 1985. The brand joined Britain’s Pentland Group in 1987 and has remained a reference name in tennis ever since.

## Why this heritage speaks to the street
Tennis and skiing are still in the logo, but today the label is as much a fashion brand as a sports one. That is exactly the territory of **sportswear** and **urbanwear**: technical pieces in the DNA, worn every day. Ellesse sneakers and trainers extend that logic: sporty lines, a lifestyle silhouette and an instantly identifiable signature.

## What this means for your shop
A brand with a real story sells better than an anonymous product. The Italian origin, the tennis link and the semi-palla logo are arguments your team can tell on the shop floor, in the window or on an online product page.

At Marque en Gros, [Ellesse sneakers and trainers](/en/brands/ellesse) for men and women are sold in **packs of 12 pairs**. Wholesale prices are visible after logging in with a free [pro account](/en/trade-account), and we deliver across France and Europe.

## Key takeaways
- Ellesse: founded in 1959 in Perugia by the tailor Leonardo Servadio.
- A double heritage, skiing and tennis, summed up in the semi-palla logo.
- Sportswear and urbanwear positioning, ideal for a sneaker or streetwear shop.
- Browse all our [sneakers wholesale](/en/clothing/sneakers).'''),
    ),
    # ------------------------------------------------------------------ 2. Vocabulaire outerwear
    dict(
        id='outerwear', img='outerwear-vocabulaire.jpg', brand='KP', cat=('Guide produit', 'Product guide'),
        slug=('doudoune-down-jacket-puffer-parka-vocabulaire', 'down-jacket-puffer-parka-outerwear-glossary'),
        title=('Doudoune, down jacket, puffer, parka : le vocabulaire de l’outerwear', 'Down jacket, puffer, parka: the outerwear glossary'),
        desc=('Doudoune, down jacket, puffer, parka, blouson, gilet : définitions claires pour bien choisir et bien nommer vos références.',
              'Down jacket, puffer, parka, blouson, gilet: clear definitions to help you pick and name your outerwear lines.'),
        stand=('Les clients cherchent « doudoune », « puffer » ou « parka » sans toujours savoir ce qu’ils achètent. Un lexique pour classer votre rayon et nommer vos fiches produits.',
               'Customers search for “doudoune”, “puffer” or “parka” without always knowing what they are buying. A glossary to organise your shelves and name your product pages.'),
        alt=('Doudounes et parkas homme alignées sur un portant', 'Men’s down jackets and parkas on a rail'),
        body=('''## Pourquoi le vocabulaire compte
En France on dit **doudoune**, en anglais **down jacket** ou **puffer jacket**, et d’une boutique à l’autre le même vêtement porte trois noms différents. Pour un revendeur, bien nommer ses références aide les clients à les trouver, en magasin comme dans la recherche en ligne.

## Les termes à connaître
### Doudoune / down jacket / puffer jacket
Veste matelassée, remplie de duvet (down) ou d’un garnissage synthétique, qui emprisonne l’air pour isoler du froid. « Puffer » décrit l’aspect gonflé des coutures matelassées. Chez Kaporal, les [doudounes et blousons](/vetements/blousons) existent en versions à capuche ou col montant.

### Parka
Veste longue, souvent à capuche, pensée pour la mauvaise saison. La parka dépasse en général la hanche et protège davantage du vent. Retrouvez nos [vestes et parkas](/vetements/vestes) chez plusieurs marques.

### Blouson et bomber
Veste courte, coupée à la taille ou aux hanches, avec bord-côte ou ceinture élastique. Le blouson est la pièce polyvalente de la demi-saison.

### Gilet sans manches / bodywarmer / puffer vest
Version sans manches de la doudoune, utile en superposition. Voir nos [gilets en gros](/vetements/gilets).

### Polaire / fleece
Pièce intermédiaire chaude et légère, portée seule ou sous une veste.

### Doudoune hybride
Combinaison de matières, par exemple matelassage sur le buste et maille ou polaire sur les manches. Elle offre plus de liberté de mouvement.

## Duvet ou synthétique ?
Le duvet isole très bien pour un poids léger, mais craint l’humidité. Le garnissage synthétique garde mieux ses qualités quand il est mouillé et s’entretient plus facilement. Les deux ont leur place : l’essentiel est que la fiche produit indique clairement la composition.

## Organiser son rayon
- Regroupez par **fonction** (froid intense, mi-saison, superposition) plutôt que par marque seule.
- Utilisez dans vos fiches les deux termes que les clients tapent : « doudoune » et « down jacket », selon votre marché.
- Mettez en avant la composition et la coupe : capuche, col montant, longueur.

## Acheter vos doudounes en gros
Marque en Gros propose des doudounes, blousons et gilets homme **vendus par packs multi-coloris** aux professionnels. Ouvrez un [compte pro](/compte-pro) gratuit pour voir les prix grossiste, ou consultez la page [Kaporal en gros](/marques/kaporal).''',
              '''## Why vocabulary matters
In France people say **doudoune**; in English it is a **down jacket** or **puffer jacket**; and from one shop to the next the same garment can carry three different names. For a reseller, naming lines clearly helps customers find them, in store and in online search.

## The terms to know
### Down jacket / puffer jacket / doudoune
A quilted jacket filled with down or a synthetic fill that traps air to insulate against the cold. “Puffer” describes the inflated look of the quilted baffles. At Kaporal, [down jackets and blousons](/en/clothing/blouson-jackets) come in hooded or stand-collar versions.

### Parka
A long jacket, often hooded, designed for the cold season. A parka usually falls below the hip and protects more against the wind. Browse our [jackets and parkas](/en/clothing/jackets) from several brands.

### Blouson and bomber
A short jacket cut at the waist or hips, with a rib or elastic hem. The blouson is the versatile mid-season piece.

### Gilet / bodywarmer / puffer vest
The sleeveless version of the down jacket, handy for layering. See our [gilets wholesale](/en/clothing/gilets).

### Fleece
A warm, light mid-layer, worn alone or under a jacket.

### Hybrid down jacket
A mix of materials, for example quilting on the torso and knit or fleece on the sleeves. It gives more freedom of movement.

## Down or synthetic?
Down insulates extremely well for its weight but dislikes moisture. Synthetic fill keeps its qualities better when wet and is easier to care for. Both have their place: what matters is that the product page states the composition clearly.

## Organising your shelves
- Group by **function** (deep cold, mid-season, layering) rather than by brand alone.
- Use in your product pages both terms customers type: “doudoune” and “down jacket”, depending on your market.
- Highlight composition and cut: hood, stand collar, length.

## Buying your down jackets wholesale
Marque en Gros offers men’s down jackets, blousons and gilets **sold in multi-colour packs** to trade customers. Open a free [pro account](/en/trade-account) to see wholesale prices, or visit the [Kaporal wholesale](/en/brands/kaporal) page.'''),
    ),
    # ------------------------------------------------------------------ 3. Redskins
    dict(
        id='redskins', img='redskins-esprit-americain.jpg', brand='RD', cat=('Culture des marques', 'Brand culture'),
        slug=('redskins-blouson-parka-esprit-americain', 'redskins-blouson-parka-american-spirit'),
        title=('Redskins : l’esprit américain, du blouson cuir à la parka', 'Redskins: American spirit, from leather blouson to parka'),
        desc=('Redskins, marque française née en 1984, inspirée par l’Amérique et le rock : de la veste en cuir au streetwear, ce qu’elle apporte à votre rayon.',
              'Redskins, a French brand born in 1984 and inspired by America and rock: from the leather jacket to streetwear, what it brings to your shelves.'),
        stand=('Née à Paris en 1984, Redskins a bâti son identité sur le cuir et une idée très américaine de la liberté. Aujourd’hui, la marque couvre aussi vestes, parkas et sportswear.',
               'Born in Paris in 1984, Redskins built its identity on leather and a very American idea of freedom. Today the brand also covers jackets, parkas and sportswear.'),
        alt=('Blouson et parka homme Redskins en ambiance urbaine', 'Men’s Redskins blouson and parka in an urban setting'),
        body=('''## Une marque française inspirée par l’Amérique
Redskins est lancée en 1984 à Paris par Serge Aboujedid. Dès l’origine, la marque s’inspire de la culture américaine et de l’esprit rock’n’roll, avec une touche contemporaine dans chaque collection. Son terrain de départ : le vêtement en cuir, et en particulier le blouson.

## Le cuir comme signature
Le blouson en cuir reste la pièce emblématique de Redskins, déclinée en cuir d’agneau ou de mouton dans des coupes inspirées du motard et de l’aviateur. Cette identité a donné à la marque une vraie légitimité, au-delà d’une simple étiquette : un savoir-faire, une silhouette, une attitude.

## Vers le streetwear et le sportswear
La marque a ensuite élargi son offre. Aux côtés du cuir, on trouve aujourd’hui des vestes, des blousons de type bomber, des parkas et des pièces de sportswear. C’est ce qui la rend intéressante pour une boutique : l’**esprit urbain** et le côté « Amérique » restent identifiables, mais la gamme s’étend à des produits plus accessibles et plus saisonniers.

## Les références à connaître en rayon
- **Vestes et parkas** pour la saison froide, avec des coupes proches de la rue.
- **Blousons** de demi-saison, faciles à associer à un jean ou un jogging.
- Une identité graphique forte (logos, détails, finitions) qui se reconnaît d’un coup d’œil en vitrine.

## Ce que cela change pour votre boutique
Redskins combine **notoriété** (une marque installée depuis plus de trente ans) et **style marqué**. Pour un revendeur streetwear ou sportswear, c’est un moyen de proposer de l’outerwear de marque sans vendre un produit générique.

Marque en Gros propose [Redskins en gros](/marques/redskins) : vestes, parkas, doudounes et sportswear homme, vendus par **packs** aux professionnels. Les prix grossiste apparaissent après connexion avec un [compte pro](/compte-pro) gratuit. Retrouvez aussi les [vestes en gros](/vetements/vestes) toutes marques.

## À retenir
- Redskins : lancée en 1984, inspirée par la culture américaine et le rock.
- Le blouson en cuir reste la pièce signature, la gamme s’ouvre au streetwear et au sportswear.
- Un nom connu et un style identifiable, pour proposer de l’outerwear de marque en boutique.''',
              '''## A French brand inspired by America
Redskins was launched in 1984 in Paris by Serge Aboujedid. From the start the brand drew on American culture and the spirit of rock’n’roll, with a contemporary touch in every collection. Its starting point: leather clothing, and the blouson in particular.

## Leather as a signature
The leather blouson remains Redskins’ emblematic piece, offered in lamb or sheep leather in cuts inspired by bikers and aviators. This identity gave the brand real legitimacy beyond a simple label: a know-how, a silhouette, an attitude.

## Towards streetwear and sportswear
The brand then widened its range. Alongside leather you now find jackets, bomber-style blousons, parkas and sportswear pieces. That is what makes it interesting for a shop: the **urban spirit** and the “America” side remain recognisable, while the range extends to more accessible and more seasonal products.

## The lines to know on the shop floor
- **Jackets and parkas** for the cold season, with street-ready cuts.
- **Blousons** for mid-season, easy to pair with jeans or joggers.
- A strong visual identity (logos, details, finishes) that is recognised at a glance in a window.

## What this means for your shop
Redskins combines **awareness** (a brand established for over thirty years) and **distinct style**. For a streetwear or sportswear reseller, it is a way to offer branded outerwear without selling a generic product.

Marque en Gros offers [Redskins wholesale](/en/brands/redskins): men’s jackets, parkas, puffers and sportswear, sold in **packs** to trade customers. Wholesale prices appear after logging in with a free [pro account](/en/trade-account). Also browse [jackets wholesale](/en/clothing/jackets) from all brands.

## Key takeaways
- Redskins: launched in 1984, inspired by American culture and rock.
- The leather blouson remains the signature piece, and the range opens up to streetwear and sportswear.
- A well-known name and an identifiable style, to offer branded outerwear in store.'''),
    ),
    # ------------------------------------------------------------------ 4. Streetwear / urbanwear / sportswear
    dict(
        id='univers', img='streetwear-urbanwear-sportswear.jpg', brand=None, cat=('Guide produit', 'Product guide'),
        slug=('streetwear-urbanwear-sportswear-quelles-differences', 'streetwear-urbanwear-sportswear-what-is-the-difference'),
        title=('Streetwear, urbanwear, sportswear : quelles différences ?', 'Streetwear, urbanwear, sportswear: what is the difference?'),
        desc=('Streetwear, urbanwear, sportswear, athleisure, jeanswear : définitions claires et conseils pour positionner votre boutique.',
              'Streetwear, urbanwear, sportswear, athleisure, jeanswear: clear definitions and advice to position your shop.'),
        stand=('Ces mots se mélangent dans les recherches comme en boutique. Voici comment les distinguer, et pourquoi un bon revendeur travaille souvent les trois.',
               'These words blur together in searches and in shops. Here is how to tell them apart, and why a good reseller often works with all three.'),
        alt=('Silhouettes streetwear, urbanwear et sportswear côte à côte', 'Streetwear, urbanwear and sportswear looks side by side'),
        body=('''## Trois mots, trois angles
### Streetwear
Le streetwear naît dans la rue et les cultures urbaines : skate, hip-hop, sneakers. Il se reconnaît à ses coupes amples, ses logos, ses sweats, ses t-shirts et ses sneakers. Ce qui compte : l’attitude et l’appartenance à une communauté.

### Urbanwear
L’urbanwear (ou « vêtement urbain ») est plus large : tout ce qu’on porte en ville au quotidien dans un esprit moderne et décontracté. Il englobe le streetwear mais aussi des pièces plus sobres : vestes, jeans, polos, parkas.

### Sportswear
Le sportswear vient du sport : joggings, sweats, polos, vestes techniques, baskets. Il a quitté les terrains pour s’installer dans la vie courante. Les marques d’origine sportive, comme Ellesse, en sont les plus légitimes.

## Et aussi
- **Athleisure** : tenue sportive pensée pour être portée partout, pas seulement à l’entraînement.
- **Jeanswear** : l’univers du jean et du denim, des jeans aux vestes et bermudas en jean.
- **Casual** : look décontracté mais soigné, avec polos, chemises, chinos.

## Pourquoi les mélanger
Un client ne choisit pas une catégorie, il compose une tenue : jean, sweat, doudoune, sneakers. Une boutique qui couvre plusieurs univers vend plus de pièces par panier. L’enjeu pour un revendeur est de garder une **cohérence de style** et de ne pas tout mélanger sans fil conducteur.

## Comment positionner votre boutique
- **Streetwear** si votre clientèle est jeune et orientée sneakers, sweats et t-shirts.
- **Urbanwear** si vous voulez toucher un public plus large, avec de l’outerwear et du denim.
- **Sportswear** si vous misez sur des marques d’origine sportive et des basiques portables toute l’année.

## Ce que propose Marque en Gros
Nos marques couvrent ces trois univers : [Polo Team](/marques/polo-team) pour le streetwear et les basiques, [Maison Blaggio](/marques/maison-blaggio) pour le sportswear et le jeanswear, [Redskins](/marques/redskins) et [Kaporal](/marques/kaporal) pour l’outerwear urbain, [Ellesse](/marques/ellesse) pour les sneakers sportswear.

Parcourez le [catalogue complet](/collections) et ouvrez un [compte pro](/compte-pro) pour accéder aux prix grossiste.''',
              '''## Three words, three angles
### Streetwear
Streetwear was born in the street and in urban cultures: skate, hip-hop, sneakers. It is recognised by loose cuts, logos, sweatshirts, T-shirts and sneakers. What matters: attitude and belonging to a community.

### Urbanwear
Urbanwear is broader: everything worn in the city every day in a modern, relaxed spirit. It includes streetwear but also more understated pieces: jackets, jeans, polos, parkas.

### Sportswear
Sportswear comes from sport: joggers, sweatshirts, polos, technical jackets, trainers. It has left the pitch to settle into everyday life. Brands of sporting origin, such as Ellesse, are its most legitimate names.

## And also
- **Athleisure**: sporty clothing designed to be worn everywhere, not just at training.
- **Jeanswear**: the world of jeans and denim, from jeans to denim jackets and shorts.
- **Casual**: a relaxed but polished look, with polos, shirts and chinos.

## Why mix them
A customer does not choose a category, they build an outfit: jeans, sweatshirt, down jacket, sneakers. A shop that covers several universes sells more pieces per basket. The challenge for a reseller is to keep a **consistent style** and not mix everything without a thread.

## How to position your shop
- **Streetwear** if your customers are young and into sneakers, sweatshirts and T-shirts.
- **Urbanwear** if you want to reach a wider audience, with outerwear and denim.
- **Sportswear** if you rely on brands of sporting origin and basics wearable all year.

## What Marque en Gros offers
Our brands cover all three: [Polo Team](/en/brands/polo-team) for streetwear and basics, [Maison Blaggio](/en/brands/maison-blaggio) for sportswear and jeanswear, [Redskins](/en/brands/redskins) and [Kaporal](/en/brands/kaporal) for urban outerwear, [Ellesse](/en/brands/ellesse) for sportswear sneakers.

Browse the [full catalogue](/en/collections) and open a [pro account](/en/trade-account) to access wholesale prices.'''),
    ),
    # ------------------------------------------------------------------ 5. Guide acheter en gros
    dict(
        id='guide-gros', img='acheter-en-gros-guide.jpg', brand=None, cat=('Acheter en gros', 'Buying wholesale'),
        slug=('acheter-vetements-de-marque-en-gros-guide', 'buying-branded-clothing-wholesale-guide'),
        title=('Acheter des vêtements de marque en gros : le guide pour revendeurs', 'Buying branded clothing wholesale: a guide for resellers'),
        desc=('Grossiste, packs, compte pro, livraison, TVA : tout ce qu’un revendeur doit savoir avant d’acheter des vêtements de marque en gros.',
              'Wholesaler, packs, pro account, delivery, VAT: everything a reseller should know before buying branded clothing wholesale.'),
        stand=('Boutique, e-commerce, distributeur : comment fonctionne l’achat en gros de vêtements de marque, et les bonnes questions à poser avant de commander.',
               'Shop, e-commerce, distributor: how buying branded clothing wholesale works, and the right questions to ask before ordering.'),
        alt=('Cartons et portants d’un showroom de grossiste textile', 'Boxes and rails in a clothing wholesaler showroom'),
        body=('''## Grossiste de marque, déstockage, seconde main : trois modèles
Quand on cherche « grossiste vêtements », on tombe sur des offres très différentes :
- le **déstockage** (fins de séries, invendus, prix cassés, choix imprévisible) ;
- la **seconde main** (lots triés, au kilo ou à la pièce) ;
- le **grossiste de marque**, qui vend du neuf, de la collection en cours, avec un assortiment suivi.

Marque en Gros se situe dans la troisième catégorie : des vêtements et sneakers homme de marque (Kaporal, Redskins, Ellesse, Maison Blaggio, Polo Team) vendus à des professionnels.

## Comment fonctionne la vente par packs
Chaque référence est vendue par **packs complets** : une répartition de tailles, souvent en plusieurs coloris. Vous n’achetez pas à l’unité, mais cette logique garantit un assortiment équilibré et un prix de gros. Le détail du pack figure sur chaque fiche produit.

## Ouvrir un compte pro
La vente est **réservée aux professionnels** : boutiques, e-commerçants, centrales d’achat, revendeurs. L’ouverture du [compte pro](/compte-pro) est gratuite. Une fois validé, vous voyez les **prix grossiste**, composez une sélection, puis un commercial vous rappelle pour finaliser la commande. Il n’y a pas de paiement en ligne.

## Livraison et export
Le transport est offert dès **5 000 € HT** de commande en France et **10 000 € HT** dans les autres pays d’Europe (franco de port) et facturé en dessous. Nous expédions en France et en Europe, avec des réserves à faire à réception en cas de problème. Tous les détails sont sur la page [livraison et export](/livraison).

## TVA et facturation
Pour les achats entre professionnels de l’Union européenne, le régime de TVA dépend de votre situation et de votre numéro de TVA intracommunautaire. Vérifiez-le avec votre comptable avant votre première commande.

## Les 7 questions à poser à un grossiste
1. Les produits sont-ils **neufs** et de la collection en cours ?
2. Les marques sont-elles **officielles** (licence, distribution autorisée) ? Chez Marque en Gros : distributeur licencié Kaporal et Ellesse, et marques propres Polo Team et Maison Blaggio.
3. Comment sont composés les **packs** (tailles, coloris) ?
4. Y a-t-il un **minimum de commande** ou un franco de port ?
5. Quels sont les **délais** de livraison, et vers quels pays ?
6. Que se passe-t-il en cas de **problème** à réception ?
7. Aurez-vous un **interlocuteur dédié** ?

## Passer à l’action
Parcourez le [catalogue](/collections), filtrez par marque ou par saison, puis [ouvrez votre compte pro](/compte-pro). Notre showroom est à Paris, 13 rue Spontini (75116).''',
              '''## Branded wholesaler, liquidation, second-hand: three models
When you search for “clothing wholesaler” you find very different offers:
- **liquidation stock** (end of lines, unsold goods, rock-bottom prices, unpredictable range);
- **second-hand** (sorted lots, by the kilo or by the piece);
- the **branded wholesaler**, which sells new, current-collection goods with a managed range.

Marque en Gros sits in the third category: branded men’s clothing and sneakers (Kaporal, Redskins, Ellesse, Maison Blaggio, Polo Team) sold to trade customers.

## How selling by packs works
Each reference is sold in **complete packs**: a size run, often across several colours. You do not buy single pieces, but this logic guarantees a balanced range and a wholesale price. The pack details appear on each product page.

## Opening a pro account
Sales are **reserved for trade professionals**: shops, e-tailers, buying groups, resellers. Opening a [pro account](/en/trade-account) is free. Once approved, you see **wholesale prices**, build a selection, and a sales rep calls you back to finalise the order. There is no online payment.

## Delivery and export
Shipping is free from **€5,000 excl. VAT** in France and **€10,000 excl. VAT** in other European countries (carriage paid) and charged below that. We ship across France and Europe, with reservations to be made on receipt in case of a problem. Full details are on the [delivery and export](/en/delivery) page.

## VAT and invoicing
For purchases between EU businesses, VAT treatment depends on your situation and your intra-community VAT number. Check with your accountant before your first order.

## The 7 questions to ask a wholesaler
1. Are the products **new** and from the current collection?
2. Are the brands **official** (licence, authorised distribution)? At Marque en Gros: licensed distributor of Kaporal and Ellesse, and own brands Polo Team and Maison Blaggio.
3. How are the **packs** made up (sizes, colours)?
4. Is there a **minimum order** or a carriage-paid threshold?
5. What are the **delivery times**, and to which countries?
6. What happens if there is a **problem** on receipt?
7. Will you have a **dedicated contact**?

## Taking action
Browse the [catalogue](/en/collections), filter by brand or season, then [open your pro account](/en/trade-account). Our showroom is in Paris, 13 rue Spontini (75116).'''),
    ),
    # ------------------------------------------------------------------ 6. Composer ses packs
    dict(
        id='packs', img='composer-ses-commandes.jpg', brand=None, cat=('Revendre', 'Reselling'),
        slug=('composer-sa-commande-boutique-streetwear-sportswear', 'building-your-order-streetwear-sportswear-shop'),
        title=('Composer sa première commande pour une boutique streetwear et sportswear', 'Building your first order for a streetwear and sportswear shop'),
        desc=('Hiver, été, marques, tailles : une méthode simple pour composer une commande équilibrée de vêtements de marque en gros.',
              'Winter, summer, brands, sizes: a simple method to build a balanced wholesale order of branded clothing.'),
        stand=('Une bonne commande n’est pas la plus grosse, c’est la mieux équilibrée. Une méthode en cinq étapes pour une boutique streetwear, urbanwear ou sportswear.',
               'A good order is not the biggest, it is the best balanced. A five-step method for a streetwear, urbanwear or sportswear shop.'),
        alt=('Sélection de vêtements homme répartis par univers sur une table', 'A selection of men’s clothing arranged by universe on a table'),
        body=('''## 1. Partir de votre clientèle
Qui entre dans votre boutique : des jeunes qui cherchent des sneakers et des sweats, ou un public plus large qui veut du jean et de l’outerwear ? Votre réponse décide de la part de **streetwear**, d’**urbanwear** et de **sportswear** dans la commande.

## 2. Penser en saison
Les collections s’achètent à l’avance. Côté **hiver** : doudounes, parkas, vestes, gilets, sweats. Côté **été** : t-shirts, polos, bermudas, jeans légers, ensembles. Chez Marque en Gros, vous pouvez filtrer le [catalogue](/collections) par saison. Les bermudas Maison Blaggio de l’été 2027 sont, par exemple, annoncés à partir du 1er mars 2027.

## 3. Construire un socle de basiques
Commencez par ce qui se vend toute l’année : t-shirts, polos, sweats, joggings. Ce sont les pièces à fort réassort, avec peu de risque. Voir les familles [t-shirts](/vetements/t-shirts), [polos](/vetements/polos) et [joggings](/vetements/joggings).

## 4. Ajouter des pièces fortes
Une ou deux pièces d’outerwear ou de sneakers donnent du caractère à la boutique et tirent le reste de la collection : une [doudoune](/marques/kaporal), une [parka ou veste Redskins](/marques/redskins), des [sneakers Ellesse](/marques/ellesse).

## 5. Garder des tailles et des coloris cohérents
Le pack vous donne une répartition de tailles pensée pour la vente. Évitez de multiplier les coloris sur une même pièce si votre rotation est lente : mieux vaut un choix resserré, bien présenté, qu’un rayon dispersé.

## Un exemple de structure
- **Socle (environ la moitié du budget)** : basiques t-shirts, polos, sweats, joggings.
- **Pièces fortes** : outerwear et sneakers selon la saison.
- **Complément** : jeans, pantalons, bermudas, chemises.

Cette répartition est un point de départ, pas une règle : ajustez-la selon votre emplacement, votre clientèle et votre trésorerie.

## Passer commande
Ouvrez un [compte pro](/compte-pro), composez votre sélection dans le catalogue et laissez un commercial finaliser la commande avec vous. La [livraison](/livraison) est offerte dès 5 000 € HT en France et 10 000 € HT dans les autres pays d’Europe.''',
              '''## 1. Start from your customers
Who walks into your shop: young people looking for sneakers and sweatshirts, or a wider audience that wants denim and outerwear? Your answer decides the share of **streetwear**, **urbanwear** and **sportswear** in the order.

## 2. Think in seasons
Collections are bought in advance. For **winter**: down jackets, parkas, jackets, gilets, sweatshirts. For **summer**: T-shirts, polos, shorts, light jeans, sets. At Marque en Gros you can filter the [catalogue](/en/collections) by season. Maison Blaggio’s summer 2027 shorts, for example, are announced from 1 March 2027.

## 3. Build a base of basics
Start with what sells all year: T-shirts, polos, sweatshirts, joggers. These are high-replenishment pieces with little risk. See the [T-shirts](/en/clothing/t-shirts), [polo shirts](/en/clothing/polo-shirts) and [joggers](/en/clothing/joggers) categories.

## 4. Add statement pieces
One or two outerwear or sneaker pieces give the shop character and pull the rest of the collection along: a [down jacket](/en/brands/kaporal), a [Redskins parka or jacket](/en/brands/redskins), [Ellesse sneakers](/en/brands/ellesse).

## 5. Keep sizes and colours coherent
The pack gives you a size run designed for selling. Avoid multiplying colours on one piece if your turnover is slow: a tight, well-presented choice beats a scattered rail.

## An example structure
- **Base (around half the budget)**: basics, T-shirts, polos, sweatshirts, joggers.
- **Statement pieces**: outerwear and sneakers depending on the season.
- **Complement**: jeans, trousers, shorts, shirts.

This split is a starting point, not a rule: adjust it to your location, your customers and your cash flow.

## Placing the order
Open a [pro account](/en/trade-account), build your selection in the catalogue and let a sales rep finalise the order with you. [Delivery](/en/delivery) is free from €5,000 excl. VAT in France and €10,000 excl. VAT in other European countries.'''),
    ),
]

# ------------------------------------------------------------------ Marques du marché (repères, NON distribuées)
# Source : onglet « Marques repères » du lot test Primeleads Apparel (30/11/2026). Univers = classement indicatif.
MARKET = [
    # (clé, titre FR, titre EN, [marques])
    ('jeans', 'Jeanswear et denim', 'Jeanswear and denim',
     ['Lee Cooper', 'Teddy Smith', 'Le Temps des Cerises', 'Japan Rags', 'Freeman T. Porter', 'Petrol Industries', 'Garcia', 'Cars Jeans', 'Tiffosi', 'Replay', 'Pepe Jeans', 'Levi’s', 'Lee', 'Wrangler', 'Salsa', 'Tommy Jeans']),
    ('sport', 'Sportswear et glisse', 'Sportswear and board culture',
     ['Airness', 'Kappa', 'Fila', 'Champion', 'Watts']),
    ('street', 'Streetwear', 'Streetwear',
     ['Project X Paris', 'Freegun', 'Von Dutch']),
    ('outer', 'Blousons, doudounes et outdoor', 'Jackets, down jackets and outdoor',
     ['Chevignon', 'American College', 'Geographical Norway', 'Best Mountain']),
    ('casual', 'Casual et prêt-à-porter', 'Casual and ready-to-wear',
     ['Deeluxe', 'No Excess', 'Dstrezzed', 'Blend', 'Solid', 'Only & Sons', 'Antony Morato', 'PME Legend', 'Jack & Jones', 'Tom Tailor']),
    ('other', 'Autres marques du marché', 'Other market brands',
     ['Benson & Cherry', 'Hopenlife', 'MZGZ', 'Red Legend', 'Time of Bocha', 'Pullin']),
]
# Marque en Gros : marques complémentaires par univers (pour les liens)
MARKET_OURS = {'jeans': ['MB', 'KP'], 'sport': ['EL', 'PT'], 'street': ['PT', 'RD'], 'outer': ['KP', 'RD'], 'casual': ['MB', 'PT'], 'other': ['PT', 'MB']}

ARTICLES += [
    dict(
        id='completer', img='completer-un-rayon.jpg', brand=None, cat=('Revendre', 'Reselling'),
        slug=('completer-son-rayon-chevignon-airness-project-x-paris', 'complementing-your-range-chevignon-airness-project-x-paris'),
        title=('Compléter un rayon Chevignon, Airness ou Project X Paris : les marques qui vont avec', 'Complementing a Chevignon, Airness or Project X Paris range: brands that fit'),
        desc=('Vous vendez déjà Chevignon, Airness, Project X Paris ou Von Dutch ? Comment équilibrer votre rayon avec des marques complémentaires en gros.',
              'Already selling Chevignon, Airness, Project X Paris or Von Dutch? How to balance your range with complementary wholesale brands.'),
        stand=('Un rayon construit sur quelques marques fortes se fragilise vite. Voici comment le compléter sans le diluer, avec des marques disponibles en gros pour les professionnels.',
               'A range built on a few strong brands gets fragile fast. Here is how to complete it without diluting it, with brands available wholesale for trade customers.'),
        alt=('Rayon de boutique mêlant streetwear, sportswear et outerwear', 'Shop rail mixing streetwear, sportswear and outerwear'),
        body=('''Marque en Gros **ne distribue pas** Chevignon, Airness, Project X Paris, Von Dutch, Freegun, American College, Geographical Norway ni Best Mountain. Ces marques appartiennent à leurs propriétaires respectifs. Si vous les vendez déjà, cet article vous aide à penser le reste de votre rayon.

## Pourquoi compléter un rayon de marques
Une boutique qui dépend de deux ou trois marques subit leurs hauts et leurs bas : rupture de stock, changement de politique commerciale, effet de mode. Ajouter des marques complémentaires lisse l’activité sans renier l’identité de la boutique.

## Raisonner par univers
- **Streetwear** (par exemple Project X Paris, Freegun, Von Dutch) : une clientèle jeune, sensible aux logos et aux collaborations. Complément utile : des basiques sweats, t-shirts et joggings à prix stable, comme ceux de [Polo Team](/marques/polo-team).
- **Sportswear** (par exemple Airness) : le complément naturel est une marque d’origine sportive avec un vrai héritage, comme [Ellesse](/marques/ellesse) pour les sneakers et les baskets.
- **Blousons, doudounes et outdoor** (par exemple Chevignon, American College, Geographical Norway, Best Mountain) : en saison froide, c’est le panier moyen le plus élevé. Complétez avec les [doudounes et blousons Kaporal](/marques/kaporal) et les [vestes et parkas Redskins](/marques/redskins).

## Ce qu’il faut éviter
- Empiler des marques de même niveau de prix et de même style : vous vous concurrencez vous-même.
- Multiplier les coloris sur de petites quantités : privilégiez des packs lisibles.
- Négliger la saison : un rayon hiver complet se prépare avant l’été.

## Comment commander
Les packs sont multi-coloris et réservés aux professionnels. Ouvrez un [compte pro](/compte-pro) pour voir les prix grossiste, ou parcourez le [catalogue](/collections). Consultez aussi notre page [marques du marché](/marques-du-marche) pour situer chaque univers.''',
              '''Marque en Gros **does not distribute** Chevignon, Airness, Project X Paris, Von Dutch, Freegun, American College, Geographical Norway or Best Mountain. These brands belong to their respective owners. If you already sell them, this article helps you think about the rest of your range.

## Why complement a brand range
A shop that depends on two or three brands rides their ups and downs: stock-outs, changes in trade policy, fashion cycles. Adding complementary brands smooths the business without betraying the shop’s identity.

## Think by universe
- **Streetwear** (for example Project X Paris, Freegun, Von Dutch): a young customer, sensitive to logos and collaborations. A useful complement: stable-priced basics in sweatshirts, T-shirts and joggers, such as [Polo Team](/en/brands/polo-team).
- **Sportswear** (for example Airness): the natural complement is a brand of sporting origin with real heritage, such as [Ellesse](/en/brands/ellesse) for sneakers and trainers.
- **Jackets, down jackets and outdoor** (for example Chevignon, American College, Geographical Norway, Best Mountain): in the cold season this carries the highest basket. Complement with [Kaporal down jackets and blousons](/en/brands/kaporal) and [Redskins jackets and parkas](/en/brands/redskins).

## What to avoid
- Stacking brands at the same price point and in the same style: you compete with yourself.
- Multiplying colours on small quantities: favour readable packs.
- Neglecting the season: a complete winter range is prepared before summer.

## How to order
Packs are multi-colour and reserved for trade customers. Open a [pro account](/en/trade-account) to see wholesale prices, or browse the [catalogue](/en/collections). See also our [market brands](/en/market-brands) page to place each universe.'''),
    ),
    dict(
        id='jeanswear', img='jeanswear-marques-reperes.jpg', brand=None, cat=('Guide produit', 'Product guide'),
        slug=('jeanswear-marques-reperes-lee-cooper-teddy-smith-levis', 'jeanswear-reference-brands-lee-cooper-teddy-smith-levis'),
        title=('Jeanswear : les marques repères du marché et comment compléter son rayon jean', 'Jeanswear: the market’s reference brands and how to complete your denim range'),
        desc=('Lee Cooper, Teddy Smith, Levi’s, Le Temps des Cerises, Replay, Pepe Jeans : repères jeanswear pour revendeurs, et comment compléter un rayon jean en gros.',
              'Lee Cooper, Teddy Smith, Levi’s, Le Temps des Cerises, Replay, Pepe Jeans: jeanswear reference points for resellers, and how to complete a denim range wholesale.'),
        stand=('Le jean reste le cœur de nombreuses boutiques. Un tour d’horizon des marques repères et des pistes pour renouveler un rayon denim.',
               'Denim remains the heart of many shops. An overview of reference brands and ways to refresh a denim range.'),
        alt=('Rayon de jeans homme avec coupes et délavages variés', 'Men’s denim rail with varied cuts and washes'),
        body=('''Marque en Gros **ne distribue pas** les marques citées ci-dessous (Lee Cooper, Teddy Smith, Levi’s, Lee, Wrangler, Le Temps des Cerises, Replay, Pepe Jeans, Petrol Industries, Garcia, Cars Jeans et autres). Elles servent ici de repères de marché ; leurs noms appartiennent à leurs propriétaires.

## Le jeanswear, un univers à part
Le **jeanswear** regroupe les jeans, les vestes en jean, les bermudas denim et les pièces associées. Les boutiques spécialisées en jean travaillent souvent plusieurs marques en parallèle : des marques historiques américaines, des marques françaises de jean et des marques européennes plus casual.

## Les familles de marques du marché
- **Jean historique** : Levi’s, Lee, Wrangler.
- **Jean français ou européen** : Lee Cooper, Teddy Smith, Le Temps des Cerises, Freeman T. Porter, Replay, Pepe Jeans, Petrol Industries, Garcia, Cars Jeans, Salsa.
- **Casual autour du jean** : Jack & Jones, Tom Tailor, Only & Sons, PME Legend.

## Compléter un rayon jean
Les rayons jean peinent souvent sur trois points : le renouvellement des coupes, les prix d’appel et les pièces autour du jean (vestes, bermudas, hauts).
- Pour de nouvelles coupes et des délavages variés, découvrez les [jeans en gros](/vetements/jeans) de [Maison Blaggio](/marques/maison-blaggio) et de [Kaporal](/marques/kaporal), marque de jean née à Marseille.
- Pour la belle saison, les [bermudas en gros](/vetements/bermudas) prolongent le rayon jean ; les bermudas Maison Blaggio de l’été 2027 sont annoncés à partir du 1er mars 2027.
- Pour les pièces autour du jean, voir les [t-shirts](/vetements/t-shirts), [polos](/vetements/polos) et [sweats](/vetements/sweats).

## Passer commande
Ouvrez un [compte pro](/compte-pro) pour voir les prix grossiste par pack. La [livraison](/livraison) est offerte dès 5 000 € HT en France et 10 000 € HT dans les autres pays d’Europe. Voir aussi les [marques du marché](/marques-du-marche).''',
              '''Marque en Gros **does not distribute** the brands named below (Lee Cooper, Teddy Smith, Levi’s, Lee, Wrangler, Le Temps des Cerises, Replay, Pepe Jeans, Petrol Industries, Garcia, Cars Jeans and others). They are used here as market reference points; their names belong to their owners.

## Jeanswear, a world of its own
**Jeanswear** covers jeans, denim jackets, denim shorts and related pieces. Denim-focused shops often work with several brands at once: historic American brands, French denim brands and more casual European brands.

## The market’s brand families
- **Heritage denim**: Levi’s, Lee, Wrangler.
- **French or European denim**: Lee Cooper, Teddy Smith, Le Temps des Cerises, Freeman T. Porter, Replay, Pepe Jeans, Petrol Industries, Garcia, Cars Jeans, Salsa.
- **Casual around denim**: Jack & Jones, Tom Tailor, Only & Sons, PME Legend.

## Completing a denim range
Denim ranges often struggle on three points: renewing cuts, entry prices and pieces around the jeans (jackets, shorts, tops).
- For new cuts and varied washes, discover [jeans wholesale](/en/clothing/jeans) from [Maison Blaggio](/en/brands/maison-blaggio) and [Kaporal](/en/brands/kaporal), a denim brand born in Marseille.
- For the warm season, [shorts wholesale](/en/clothing/shorts) extend the denim range; Maison Blaggio’s summer 2027 shorts are announced from 1 March 2027.
- For pieces around the jeans, see [T-shirts](/en/clothing/t-shirts), [polo shirts](/en/clothing/polo-shirts) and [sweatshirts](/en/clothing/sweatshirts).

## Placing an order
Open a [pro account](/en/trade-account) to see wholesale prices per pack. [Delivery](/en/delivery) is free from €5,000 excl. VAT in France and €10,000 excl. VAT in other European countries. See also [market brands](/en/market-brands).'''),
    ),
]
