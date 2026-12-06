"""Page « Conditions d'achat B2B » (français, anglais, espagnol), à l'adresse historique /conditions-b2b.

Les faits viennent des conditions générales de vente et de la page Livraison : toute modification de ces pages
doit être reportée ici, puis `python3 scripts/build_conditions_page.py`.
"""
import html, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://marqueengros.com'
URL = {'fr': '/conditions-b2b', 'en': '/en/trade-terms', 'es': '/es/condiciones-b2b'}
NAV = {
 'fr': dict(home='/', cat='/collections', b='/marques/', contact='/contact', acct='/compte-pro', deliv='/livraison', cgv='/cgv', blog='/blog', mk='/marques-du-marche', legal='/mentions-legales'),
 'en': dict(home='/en/', cat='/en/collections', b='/en/brands/', contact='/en/contact', acct='/en/trade-account', deliv='/en/delivery', cgv='/en/terms', blog='/en/blog', mk='/en/market-brands', legal='/en/mentions-legales'),
 'es': dict(home='/es/', cat='/es/colecciones', b='/es/marcas/', contact='/es/contacto', acct='/es/cuenta-profesional', deliv='/es/entrega', cgv='/es/condiciones-de-venta', blog='/es/blog', mk='/en/market-brands', legal='/es/aviso-legal'),
}
T = {
'fr': dict(
 title="Conditions d'achat B2B : packs, prix, franco | Marque en Gros",
 desc="Qui peut acheter, commande minimale, vente par packs, prix HT, paiement, franco de port et livraison : les conditions d'achat en gros chez Marque en Gros.",
 top="Vente réservée aux professionnels · France et export", alt=[('en', 'English version'), ('es', 'Versión española')],
 navl="Marques", cat="Catalogue", contact="Contact", acct_l="Ouvrir mon compte pro", acct_s="Compte pro", bc_home="Accueil", bc="Conditions d'achat B2B",
 h1="Conditions d'achat B2B", h1s="grossiste vêtements de marque",
 lead="Marque en Gros est l'enseigne de vente en gros de Maison des Marques. Elle fournit en vêtements de marque pour homme les boutiques, e-commerçants, centrales d'achat et revendeurs, en France et à l'export. Voici, en une page, les conditions pour acheter.",
 h_sum="L'essentiel", rows=[
  ("Qui peut acheter", "Les professionnels disposant d'un numéro SIRET valide, ou de son équivalent à l'étranger. Aucune vente aux particuliers."),
  ("Commande minimale", "Un pack. Il n'y a pas de minimum de commande global."),
  ("Mode de vente", "Par packs complets, dont la composition (modèle, coloris, tailles, nombre de pièces) figure sur chaque fiche. Pas de vente à la pièce."),
  ("Prix", "En euros, par pièce, hors taxes et hors transport. Visibles après connexion à un compte professionnel validé."),
  ("Paiement", "À la commande, par virement ou carte bancaire. La commande est préparée après réception du paiement."),
  ("Franco de port", "Transport offert à partir de 5 000 € HT de marchandises en France, et de 10 000 € HT dans les autres pays d'Europe."),
  ("Livraison", "France et export. Hors d'Europe, le transport est toujours sur devis."),
  ("Retours", "Aucun retour, sauf erreur de notre part ou produit défectueux signalé dans les 48 heures ouvrées suivant la livraison."),
 ],
 h_acct="Ouvrir un compte professionnel",
 p_acct="L'ouverture d'un compte est gratuite. Vous indiquez votre société, votre numéro SIRET (ou équivalent) et votre numéro de TVA. Nous vérifions ces informations et répondons sous 48 heures. Une fois le compte validé, les prix grossiste apparaissent sur chaque fiche : prix à la pièce, prix du pack complet et prix public conseillé.",
 h_order="Comment se passe une commande", steps=[
  "Vous composez votre sélection de packs sur le site.",
  "Vous validez votre bon de commande.",
  "Un commercial vous rappelle pour finaliser la commande et confirmer les disponibilités.",
  "Vous recevez une confirmation de commande, puis vous réglez.",
  "La commande est préparée et expédiée après réception du paiement."],
 p_order="Il n'y a pas de paiement en ligne : la vente est conclue à la confirmation de commande envoyée par notre équipe.",
 h_exp="TVA et export",
 p_exp="Pour une livraison dans un autre pays de l'Union européenne, la vente peut être exonérée de TVA sur présentation d'un numéro de TVA intracommunautaire valide. Hors Union européenne, la vente est exonérée de TVA à l'exportation sur justificatifs. Les droits de douane et taxes du pays de destination sont à la charge du client.",
 h_brands="Les marques proposées",
 p_brands="Maison des Marques est distributeur licencié de Kaporal et d'Ellesse. Polo Team et Maison Blaggio sont des marques de Maison des Marques. Redskins est proposée en outlet.",
 h_co="La société",
 p_co="MAISON DES MARQUES, société par actions simplifiée au capital de 26 000 €, 13 rue Spontini, 75116 Paris. RCS Paris 948 053 392, TVA intracommunautaire FR05948053392. Contact : info@marqueengros.com, +33 7 68 58 21 14.",
 more="Pour le détail", l_deliv="Livraison et export", l_cgv="Conditions générales de vente", l_cat="Catalogue", l_contact="Contact", cta="Ouvrir un compte pro",
 h_faq="Questions fréquentes", faq=[
  ("Quel est le minimum de commande chez Marque en Gros ?", "Un pack. Il n'existe pas de minimum de commande global. La composition de chaque pack est indiquée sur sa fiche."),
  ("Peut-on acheter à la pièce ?", "Non. Les articles sont vendus par packs complets, avec une répartition de tailles et de coloris fixée."),
  ("Les particuliers peuvent-ils commander ?", "Non. La vente est réservée aux professionnels disposant d'un numéro SIRET valide ou de son équivalent à l'étranger."),
  ("À partir de quel montant le transport est-il offert ?", "À partir de 5 000 € HT de marchandises par commande en France, et de 10 000 € HT dans les autres pays d'Europe."),
  ("Comment voir les prix grossiste ?", "En ouvrant un compte professionnel, gratuit. Après validation, sous 48 heures, les prix apparaissent sur chaque fiche."),
 ],
 foot="© 2026 Marque en Gros. Tous droits réservés.", blog="Journal", mk="Marques du marché", legal="Mentions légales"),
'en': dict(
 title="B2B buying terms: packs, prices, carriage | Marque en Gros",
 desc="Who can buy, minimum order, sale by the pack, prices excl. VAT, payment, free carriage and delivery: the wholesale buying terms at Marque en Gros.",
 top="Trade customers only · France and export", alt=[('fr', 'Version française'), ('es', 'Versión española')],
 navl="Brands", cat="Catalogue", contact="Contact", acct_l="Open my pro account", acct_s="Pro account", bc_home="Home", bc="B2B buying terms",
 h1="B2B buying terms", h1s="branded clothing wholesaler",
 lead="Marque en Gros is the wholesale arm of Maison des Marques. It supplies branded men’s clothing to shops, online retailers, buying groups and resellers, in France and for export. Here are the terms for buying, on one page.",
 h_sum="At a glance", rows=[
  ("Who can buy", "Businesses with a valid SIRET number, or its equivalent outside France. No sales to private individuals."),
  ("Minimum order", "One pack. There is no overall minimum order."),
  ("How we sell", "In full packs. The make-up of each pack (style, colours, sizes, number of pieces) is shown on its product page. No single pieces."),
  ("Prices", "In euros, per piece, excluding VAT and carriage. Visible after logging in with an approved trade account."),
  ("Payment", "With the order, by bank transfer or card. The order is prepared once payment is received."),
  ("Free carriage", "Carriage is free from €5,000 excl. VAT of goods in France, and from €10,000 excl. VAT in other European countries."),
  ("Delivery", "France and export. Outside Europe, carriage is always quoted."),
  ("Returns", "No returns, except for an error on our side or a faulty product reported within 48 working hours of delivery."),
 ],
 h_acct="Opening a trade account",
 p_acct="Opening an account is free. You give us your company details, your SIRET number (or equivalent) and your VAT number. We check them and reply within 48 hours. Once the account is approved, wholesale prices appear on each product page: price per piece, full pack price and recommended retail price.",
 h_order="How an order works", steps=[
  "You build your selection of packs on the site.",
  "You confirm your order form.",
  "A sales rep calls you back to finalise the order and confirm availability.",
  "You receive an order confirmation, then you pay.",
  "The order is prepared and shipped once payment is received."],
 p_order="There is no online payment: the sale is concluded when our team sends the order confirmation.",
 h_exp="VAT and export",
 p_exp="For delivery to another European Union country, the sale can be VAT-exempt on presentation of a valid intra-community VAT number. Outside the European Union, the sale is exempt from VAT as an export, subject to supporting documents. Customs duties and taxes in the destination country are payable by the customer.",
 h_brands="The brands we offer",
 p_brands="Maison des Marques is a licensed distributor of Kaporal and Ellesse. Polo Team and Maison Blaggio are Maison des Marques brands. Redskins is offered as outlet stock.",
 h_co="The company",
 p_co="MAISON DES MARQUES, a French simplified joint-stock company (SAS) with share capital of €26,000, 13 rue Spontini, 75116 Paris, France. Paris trade register 948 053 392, VAT number FR05948053392. Contact: info@marqueengros.com, +33 7 68 58 21 14.",
 more="In detail", l_deliv="Delivery and export", l_cgv="Terms and conditions of sale", l_cat="Catalogue", l_contact="Contact", cta="Open a pro account",
 h_faq="Frequently asked questions", faq=[
  ("What is the minimum order at Marque en Gros?", "One pack. There is no overall minimum order. The make-up of each pack is shown on its product page."),
  ("Can I buy single pieces?", "No. Items are sold in full packs, with a set breakdown of sizes and colours."),
  ("Can private individuals order?", "No. Sales are reserved for businesses with a valid SIRET number or its equivalent outside France."),
  ("From what amount is carriage free?", "From €5,000 excl. VAT of goods per order in France, and from €10,000 excl. VAT in other European countries."),
  ("How do I see wholesale prices?", "By opening a trade account, which is free. Once it is approved, within 48 hours, prices appear on each product page."),
 ],
 foot="© 2026 Marque en Gros. All rights reserved.", blog="Journal", mk="Market brands", legal="Legal notice"),
'es': dict(
 title="Condiciones de compra B2B: packs y precios | Marque en Gros",
 desc="Quién puede comprar, pedido mínimo, venta por packs, precios sin IVA, pago, portes pagados y entrega: las condiciones de compra al por mayor en Marque en Gros.",
 top="Venta exclusiva para profesionales · Francia y exportación", alt=[('fr', 'Version française'), ('en', 'English')],
 navl="Marcas", cat="Catálogo", contact="Contacto", acct_l="Abrir mi cuenta profesional", acct_s="Cuenta profesional", bc_home="Inicio", bc="Condiciones de compra B2B",
 h1="Condiciones de compra B2B", h1s="mayorista de ropa de marca",
 lead="Marque en Gros es la enseña de venta al por mayor de Maison des Marques. Suministra ropa de marca para hombre a tiendas, comercios en línea, centrales de compras y revendedores, en Francia y para la exportación. Estas son, en una sola página, las condiciones para comprar.",
 h_sum="Lo esencial", rows=[
  ("Quién puede comprar", "Los profesionales con un número SIRET válido o su equivalente fuera de Francia (NIF). No se vende a particulares."),
  ("Pedido mínimo", "Un pack. No hay un pedido mínimo global."),
  ("Forma de venta", "Por packs completos, cuya composición (modelo, colores, tallas, número de piezas) figura en cada ficha. No se vende por unidad."),
  ("Precios", "En euros, por pieza, sin IVA y sin transporte. Visibles tras iniciar sesión con una cuenta profesional validada."),
  ("Pago", "Al hacer el pedido, por transferencia o tarjeta bancaria. El pedido se prepara una vez recibido el pago."),
  ("Portes pagados", "Transporte gratuito a partir de 5 000 € sin IVA de mercancía en Francia, y de 10 000 € sin IVA en los demás países de Europa."),
  ("Entrega", "Francia y exportación. Fuera de Europa, el transporte se presupuesta siempre."),
  ("Devoluciones", "No se admiten devoluciones, salvo error por nuestra parte o producto defectuoso comunicado en las 48 horas hábiles siguientes a la entrega."),
 ],
 h_acct="Abrir una cuenta profesional",
 p_acct="Abrir una cuenta es gratuito. Usted indica su empresa, su número SIRET (o equivalente) y su número de IVA. Comprobamos estos datos y respondemos en un plazo de 48 horas. Una vez validada la cuenta, los precios mayoristas aparecen en cada ficha: precio por pieza, precio del pack completo y precio de venta recomendado.",
 h_order="Cómo se realiza un pedido", steps=[
  "Usted compone su selección de packs en el sitio.",
  "Valida su hoja de pedido.",
  "Un comercial le llama para cerrar el pedido y confirmar la disponibilidad.",
  "Recibe una confirmación de pedido y, a continuación, realiza el pago.",
  "El pedido se prepara y se envía una vez recibido el pago."],
 p_order="No hay pago en línea: la venta se formaliza con la confirmación de pedido que envía nuestro equipo.",
 h_exp="IVA y exportación",
 p_exp="Para una entrega en otro país de la Unión Europea, la venta puede quedar exenta de IVA presentando un número de IVA intracomunitario válido. Fuera de la Unión Europea, la venta está exenta de IVA por exportación, con los justificantes correspondientes. Los derechos de aduana e impuestos del país de destino corren a cargo del cliente.",
 h_brands="Las marcas disponibles",
 p_brands="Maison des Marques es distribuidor con licencia de Kaporal y Ellesse. Polo Team y Maison Blaggio son marcas de Maison des Marques. Redskins se ofrece en outlet.",
 h_co="La empresa",
 p_co="MAISON DES MARQUES, sociedad por acciones simplificada (SAS) con un capital de 26 000 €, 13 rue Spontini, 75116 París, Francia. Registro Mercantil de París 948 053 392, IVA intracomunitario FR05948053392. Contacto: info@marqueengros.com, +33 7 68 58 21 14.",
 more="Más detalles", l_deliv="Entrega y exportación", l_cgv="Condiciones generales de venta", l_cat="Catálogo", l_contact="Contacto", cta="Abrir una cuenta profesional",
 h_faq="Preguntas frecuentes", faq=[
  ("¿Cuál es el pedido mínimo en Marque en Gros?", "Un pack. No existe un pedido mínimo global. La composición de cada pack se indica en su ficha."),
  ("¿Se puede comprar por unidad?", "No. Los artículos se venden por packs completos, con un reparto fijo de tallas y colores."),
  ("¿Pueden comprar los particulares?", "No. La venta está reservada a profesionales con un número SIRET válido o su equivalente fuera de Francia."),
  ("¿A partir de qué importe el transporte es gratuito?", "A partir de 5 000 € sin IVA de mercancía por pedido en Francia, y de 10 000 € sin IVA en los demás países de Europa."),
  ("¿Cómo se ven los precios mayoristas?", "Abriendo una cuenta profesional, que es gratuita. Tras la validación, en 48 horas, los precios aparecen en cada ficha."),
 ],
 foot="© 2026 Marque en Gros. Todos los derechos reservados.", blog="Revista", mk="Marcas del mercado", legal="Aviso legal"),
}
LOCALE = {'fr': 'fr_FR', 'en': 'en_GB', 'es': 'es_ES'}
e = html.escape
def page(L):
    t, n, u = T[L], NAV[L], SITE + URL[L]
    hl = ''.join(f'<link rel="alternate" hreflang="{k}" href="{SITE + URL[k]}">\n' for k in ('fr', 'en', 'es')) + f'<link rel="alternate" hreflang="x-default" href="{SITE + URL["fr"]}">'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": u, "name": t['title'], "url": u, "description": t['desc'], "inLanguage": L, "about": {"@id": SITE + "/#organization"}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": t['bc_home'], "item": SITE + n['home']}, {"@type": "ListItem", "position": 2, "name": t['bc']}]},
        {"@type": "FAQPage", "inLanguage": L, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t['faq']]}]}
    alt = ' · '.join(f'<a href="{URL[k]}" hreflang="{k}" lang="{k}">{lab}</a>' for k, lab in t['alt'])
    brands = ''.join(f'<a href="{n["b"]}{s}">{nm}</a>' for s, nm in (('polo-team', 'Polo Team'), ('maison-blaggio', 'Maison Blaggio'), ('redskins', 'Redskins'), ('kaporal', 'Kaporal'), ('ellesse', 'Ellesse')))
    rows = ''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in t['rows'])
    steps = ''.join(f'<li>{e(s)}</li>' for s in t['steps'])
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in t['faq'])
    return f'''<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{u}">
{hl}
<meta property="og:type" content="website"><meta property="og:site_name" content="Marque en Gros">
<meta property="og:title" content="{e(t['title'])}"><meta property="og:description" content="{e(t['desc'])}">
<meta property="og:url" content="{u}"><meta property="og:locale" content="{LOCALE[L]}">
<meta property="og:image" content="{SITE}/assets/og-image.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(t['title'])}"><meta name="twitter:description" content="{e(t['desc'])}"><meta name="twitter:image" content="{SITE}/assets/og-image.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600;800;900&amp;family=Inter:wght@400;500;600;700&amp;family=IBM+Plex+Mono:wght@400;500;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/seo-pages.css">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" href="/assets/icon-512.png" sizes="512x512"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(',', ':'))}</script>
<script src="/assets/meg-consent.js" defer></script>
</head>
<body>
<div class="top"><span>{e(t['top'])}</span>{alt}</div>
<header class="hdr"><div class="wrap hdr-in">
<a class="logo" href="{n['home']}" aria-label="Marque en Gros"><img src="/assets/logo-marque-en-gros-blanc.svg" alt="Marque en Gros" width="233" height="27"></a>
<nav class="nav" aria-label="{t['navl']}"><a href="{n['cat']}">{t['cat']}</a>{brands}<a href="{n['contact']}">{t['contact']}</a></nav>
<a class="btn-w" href="{n['acct']}"><span class="l">{t['acct_l']}</span><span class="s">{t['acct_s']}</span></a>
</div></header>
<main class="wrap">
<nav class="bc" aria-label="Breadcrumb"><ol><li><a href="{n['home']}">{t['bc_home']}</a></li><li aria-current="page">{e(t['bc'])}</li></ol></nav>
<header class="cat-h"><h1>{e(t['h1'])} <span>{e(t['h1s'])}</span></h1><p class="lead">{e(t['lead'])}</p>
<div class="ctas"><a class="btn" href="{n['acct']}">{t['cta']}</a><a class="btn-o" href="{n['cat']}">{t['l_cat']}</a></div></header>
<section class="blk guide"><h2>{e(t['h_sum'])}</h2><table class="cond"><tbody>{rows}</tbody></table></section>
<section class="blk guide"><h2>{e(t['h_acct'])}</h2><p>{e(t['p_acct'])}</p>
<h2>{e(t['h_order'])}</h2><ol class="cond-steps">{steps}</ol><p>{e(t['p_order'])}</p>
<h2>{e(t['h_exp'])}</h2><p>{e(t['p_exp'])}</p>
<h2>{e(t['h_brands'])}</h2><p>{e(t['p_brands'])}</p>
<h2>{e(t['h_co'])}</h2><p>{e(t['p_co'])}</p>
<p>{e(t['more'])} : <a href="{n['deliv']}">{e(t['l_deliv'])}</a>, <a href="{n['cgv']}">{e(t['l_cgv'])}</a>, <a href="{n['contact']}">{e(t['l_contact'])}</a>.</p></section>
<section class="blk faq"><h2>{e(t['h_faq'])}</h2>{faq}</section>
</main>
<footer class="ftr"><div class="wrap">
<div class="ftr-r"><span>{t['foot']}</span><a href="{n['blog']}">{t['blog']}</a><a href="{n['mk']}">{t['mk']}</a><a href="{n['legal']}">{t['legal']}</a><a href="{n['legal']}#cookies" data-meg-cookies>Cookies</a></div>
<div class="sig">Web Design <a href="https://visionair-studio.com" target="_blank" rel="noopener"><b>Visionair Studio</b></a></div>
</div></footer>
</body>
</html>
'''
os.makedirs(os.path.join(ROOT, 'infos'), exist_ok=True)
for L in T:
    assert len(T[L]['title']) <= 62, (L, len(T[L]['title']))
    open(os.path.join(ROOT, 'infos', f'conditions-b2b.{L}.html'), 'w', encoding='utf-8').write(page(L))
    print(L, URL[L], len(T[L]['title']), len(T[L]['desc']))
