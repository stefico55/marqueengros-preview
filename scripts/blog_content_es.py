# -*- coding: utf-8 -*-
"""Journal Marque en Gros : version espagnole des articles (même ordre que ARTICLES dans blog_content.py).

Les pages sont produites par scripts/build_es.py à partir des pages anglaises déjà générées (en-tête et pied de page)
et du texte ci-dessous. Liens internes : pages espagnoles quand elles existent (/es/marcas/..., /es/colecciones,
/es/cuenta-profesional, /es/entrega) ; les pages catégories et « marques du marché » n'existent pas encore en espagnol
et pointent vers la version anglaise.
"""

UI = dict(j='Revista', jt='La revista de Marque en Gros',
          jd='Cultura de marcas, guías de producto y consejos para revendedores de streetwear, urbanwear y sportswear.',
          by='Por Marque en Gros', upd='Actualizado el', min_='min de lectura', more='Siga leyendo', cta_t='¿Es usted revendedor?',
          cta_p='Abra una cuenta profesional gratuita para ver los precios mayoristas y componer su selección.',
          cta2='Abrir mi cuenta profesional', catalog='Ver el catálogo', home='Inicio',
          index_title='Revista del mayorista de streetwear y sportswear | Marque en Gros', market='Marcas del mercado')

ARTICLES = [
dict(slug='ellesse-del-tenis-italiano-a-la-calle', cat='Cultura de marca',
     title='Ellesse: del tenis italiano a la calle',
     desc='Ellesse, de Perugia a la zapatilla: la historia de una marca italiana de sportswear y lo que aporta a una tienda de streetwear.',
     stand='Fundada en Perugia en 1959, Ellesse convirtió la ropa deportiva en una declaración de estilo. Repaso de una herencia que sigue alimentando hoy el sportswear, el urbanwear y las zapatillas.',
     alt='Zapatillas Ellesse blancas sobre una pista de tenis',
     body='''## Un sastre de Perugia, dos deportes
Ellesse nació en 1959 en Perugia, en Umbría, de la mano del sastre Leonardo Servadio. El nombre procede de sus iniciales, L.S., que en italiano se pronuncian «elle» y «esse». Procedente de una familia de comerciantes textiles, Servadio partió de una constatación sencilla: a la ropa deportiva le faltaba estilo. Aplicó su oficio de sastre a dos disciplinas muy italianas, el esquí y el tenis.

El logotipo «semi-palla» lo sigue mostrando: media pelota de tenis enmarcada por dos puntas de esquí.

## De las pistas de esquí a la pista de tenis: una silueta reconocible
En los años setenta la marca se dio a conocer con chaquetas acolchadas y pantalones de esquí. El «Jet Pant», un pantalón de esquí con rodillas acolchadas y perneras anchas pensado para ir por encima de la bota, se expuso en 1979 en el Centro Pompidou durante un evento dedicado al diseño italiano.

En el tenis, Ellesse vistió a Boris Becker en su victoria en Wimbledon en 1985. La marca se incorporó al grupo británico Pentland en 1987 y desde entonces sigue siendo un nombre de referencia en el tenis.

## Por qué esta herencia conecta con la calle
El tenis y el esquí siguen en el logotipo, pero hoy la firma es tanto una marca de moda como una marca deportiva. Ese es exactamente el territorio del **sportswear** y del **urbanwear**: prendas técnicas en el ADN, que se llevan a diario. Las zapatillas Ellesse prolongan esa lógica: líneas deportivas, silueta lifestyle y una firma que se identifica al instante.

## Qué significa para su tienda
Una marca con una historia real se vende mejor que un producto anónimo. El origen italiano, el vínculo con el tenis y el logotipo semi-palla son argumentos que su equipo puede contar en la tienda, en el escaparate o en una ficha de producto en línea.

En Marque en Gros, las [zapatillas Ellesse](/es/marcas/ellesse) de hombre y mujer se venden en **packs de 12 pares**. Los precios mayoristas se muestran tras iniciar sesión con una [cuenta profesional](/es/cuenta-profesional) gratuita, y entregamos en Francia y en toda Europa.

## Lo esencial
- Ellesse: fundada en 1959 en Perugia por el sastre Leonardo Servadio.
- Una doble herencia, esquí y tenis, resumida en el logotipo semi-palla.
- Posicionamiento sportswear y urbanwear, ideal para una tienda de zapatillas o de streetwear.
- Consulte todas nuestras [zapatillas al por mayor](/en/clothing/sneakers).'''),

dict(slug='plumifero-down-jacket-puffer-parka-glosario', cat='Guía de producto',
     title='Plumífero, down jacket, puffer, parka: el glosario de las prendas de abrigo',
     desc='Plumífero, puffer, parka, cazadora, chaleco: definiciones claras para elegir y nombrar sus líneas de prendas de abrigo.',
     stand='Los clientes buscan «plumífero», «puffer» o «parka» sin saber siempre qué están comprando. Un glosario para organizar su surtido y nombrar sus fichas de producto.',
     alt='Plumíferos y parkas de hombre en un perchero',
     body='''## Por qué importa el vocabulario
En España se dice **plumífero** o **plumas**; en inglés, **down jacket** o **puffer jacket**; en francés, **doudoune**; y de una tienda a otra la misma prenda puede llevar tres nombres distintos. Para un revendedor, nombrar con claridad las líneas ayuda a que los clientes las encuentren, en la tienda y en las búsquedas en internet.

## Los términos que hay que conocer
### Plumífero / down jacket / puffer
Una chaqueta acolchada rellena de plumón o de fibra sintética, que retiene el aire para aislar del frío. «Puffer» describe el aspecto hinchado de los canales acolchados. En Kaporal, los [plumíferos y cazadoras](/en/clothing/blouson-jackets) existen con capucha o con cuello alto.

### Parka
Una chaqueta larga, a menudo con capucha, pensada para la temporada fría. La parka suele llegar por debajo de la cadera y protege más del viento. Vea nuestras [chaquetas y parkas](/en/clothing/jackets) de varias marcas.

### Cazadora y bomber
Una chaqueta corta, cortada a la cintura o a la cadera, con bajo de canalé o elástico. La cazadora es la prenda versátil de entretiempo.

### Chaleco / bodywarmer
La versión sin mangas del plumífero, práctica para vestir por capas. Vea nuestros [chalecos al por mayor](/en/clothing/gilets).

### Forro polar
Una capa intermedia cálida y ligera, que se lleva sola o debajo de una chaqueta.

### Plumífero híbrido
Una mezcla de materiales, por ejemplo acolchado en el torso y punto o forro polar en las mangas. Ofrece más libertad de movimiento.

## ¿Plumón o sintético?
El plumón aísla muy bien para lo poco que pesa, pero lleva mal la humedad. El relleno sintético conserva mejor sus cualidades cuando se moja y es más fácil de cuidar. Ambos tienen su sitio: lo importante es que la ficha de producto indique claramente la composición.

## Cómo organizar su surtido
- Agrupe por **función** (frío intenso, entretiempo, capas) y no solo por marca.
- Utilice en sus fichas de producto los términos que escriben los clientes: «plumífero», «plumas» o «down jacket», según su mercado.
- Destaque la composición y el corte: capucha, cuello alto, largo.

## Comprar sus plumíferos al por mayor
Marque en Gros ofrece plumíferos, cazadoras y chalecos de hombre **vendidos en packs multicolor** a profesionales. Abra una [cuenta profesional](/es/cuenta-profesional) gratuita para ver los precios mayoristas, o visite la página de [Kaporal al por mayor](/es/marcas/kaporal).'''),

dict(slug='redskins-cazadora-parka-espiritu-americano', cat='Cultura de marca',
     title='Redskins: espíritu americano, de la cazadora de cuero a la parka',
     desc='Redskins, marca francesa nacida en 1984 e inspirada en Estados Unidos y en el rock: de la cazadora de cuero al streetwear, lo que aporta a su tienda.',
     stand='Nacida en París en 1984, Redskins construyó su identidad sobre el cuero y una idea muy americana de la libertad. Hoy la marca abarca también chaquetas, parkas y sportswear.',
     alt='Cazadora y parka Redskins de hombre en un entorno urbano',
     body='''## Una marca francesa inspirada en Estados Unidos
Redskins fue lanzada en 1984 en París por Serge Aboujedid. Desde el principio, la marca se inspiró en la cultura americana y en el espíritu del rock and roll, con un toque contemporáneo en cada colección. Su punto de partida: la ropa de cuero y, en particular, la cazadora.

## El cuero como firma
La cazadora de cuero sigue siendo la prenda emblemática de Redskins, en piel de cordero u oveja y con cortes inspirados en los moteros y los aviadores. Esta identidad dio a la marca una legitimidad real, más allá de una simple etiqueta: un oficio, una silueta, una actitud.

## Hacia el streetwear y el sportswear
Después, la marca amplió su gama. Junto al cuero se encuentran hoy chaquetas, cazadoras de estilo bomber, parkas y prendas de sportswear. Eso es lo que la hace interesante para una tienda: el **espíritu urbano** y el lado «americano» siguen siendo reconocibles, mientras que la gama se extiende a productos más accesibles y más de temporada.

## Las líneas que hay que conocer en tienda
- **Chaquetas y parkas** para la temporada fría, con cortes pensados para la calle.
- **Cazadoras** de entretiempo, fáciles de combinar con vaqueros o joggers.
- Una identidad visual fuerte (logotipos, detalles, acabados) que se reconoce de un vistazo en un escaparate.

## Qué significa para su tienda
Redskins combina **notoriedad** (una marca asentada desde hace más de treinta años) y **estilo propio**. Para un revendedor de streetwear o de sportswear, es una forma de ofrecer prendas de abrigo de marca sin vender un producto genérico.

Marque en Gros ofrece [Redskins al por mayor](/es/marcas/redskins): chaquetas, parkas, plumíferos y sportswear de hombre, vendidos en **packs** a profesionales. Los precios mayoristas aparecen tras iniciar sesión con una [cuenta profesional](/es/cuenta-profesional) gratuita. Vea también las [chaquetas al por mayor](/en/clothing/jackets) de todas las marcas.

## Lo esencial
- Redskins: lanzada en 1984, inspirada en la cultura americana y en el rock.
- La cazadora de cuero sigue siendo la prenda de referencia, y la gama se abre al streetwear y al sportswear.
- Un nombre conocido y un estilo identificable, para ofrecer prendas de abrigo de marca en la tienda.'''),

dict(slug='streetwear-urbanwear-sportswear-diferencias', cat='Guía de producto',
     title='Streetwear, urbanwear, sportswear: ¿en qué se diferencian?',
     desc='Streetwear, urbanwear, sportswear, athleisure, jeanswear: definiciones claras y consejos para posicionar su tienda.',
     stand='Estas palabras se confunden en las búsquedas y en las tiendas. Así se distinguen, y por eso un buen revendedor suele trabajar las tres.',
     alt='Looks de streetwear, urbanwear y sportswear, uno junto a otro',
     body='''## Tres palabras, tres enfoques
### Streetwear
El streetwear nació en la calle y en las culturas urbanas: skate, hip-hop, zapatillas. Se reconoce por los cortes amplios, los logotipos, las sudaderas, las camisetas y las zapatillas. Lo que cuenta: la actitud y la pertenencia a una comunidad.

### Urbanwear
El urbanwear es más amplio: todo lo que se lleva en la ciudad a diario con un espíritu moderno y relajado. Incluye el streetwear, pero también prendas más sobrias: chaquetas, vaqueros, polos, parkas.

### Sportswear
El sportswear viene del deporte: joggers, sudaderas, polos, chaquetas técnicas, zapatillas. Ha salido del terreno de juego para instalarse en el día a día. Las marcas de origen deportivo, como Ellesse, son sus nombres más legítimos.

## Y además
- **Athleisure**: ropa deportiva pensada para llevarse en cualquier parte, no solo para entrenar.
- **Jeanswear**: el universo del vaquero y del denim, del pantalón a las chaquetas y bermudas vaqueras.
- **Casual**: un estilo relajado pero cuidado, con polos, camisas y chinos.

## Por qué mezclarlos
Un cliente no elige una categoría, compone un conjunto: vaqueros, sudadera, plumífero, zapatillas. Una tienda que cubre varios universos vende más prendas por compra. El reto para un revendedor es mantener un **estilo coherente** y no mezclarlo todo sin un hilo conductor.

## Cómo posicionar su tienda
- **Streetwear** si sus clientes son jóvenes y buscan zapatillas, sudaderas y camisetas.
- **Urbanwear** si quiere llegar a un público más amplio, con prendas de abrigo y denim.
- **Sportswear** si se apoya en marcas de origen deportivo y en básicos que se llevan todo el año.

## Lo que ofrece Marque en Gros
Nuestras marcas cubren los tres: [Polo Team](/es/marcas/polo-team) para el streetwear y los básicos, [Maison Blaggio](/es/marcas/maison-blaggio) para el sportswear y el jeanswear, [Redskins](/es/marcas/redskins) y [Kaporal](/es/marcas/kaporal) para las prendas de abrigo urbanas, [Ellesse](/es/marcas/ellesse) para las zapatillas de sportswear.

Consulte el [catálogo completo](/es/colecciones) y abra una [cuenta profesional](/es/cuenta-profesional) para acceder a los precios mayoristas.'''),

dict(slug='comprar-ropa-de-marca-al-por-mayor-guia', cat='Comprar al por mayor',
     title='Comprar ropa de marca al por mayor: guía para revendedores',
     desc='Mayorista, packs, cuenta profesional, entrega, IVA: todo lo que un revendedor debe saber antes de comprar ropa de marca al por mayor.',
     stand='Tienda, comercio en línea, distribuidor: cómo funciona la compra de ropa de marca al por mayor y qué preguntas hacerse antes de pedir.',
     alt='Cajas y percheros en el showroom de un mayorista de ropa',
     body='''## Mayorista de marcas, liquidación, segunda mano: tres modelos
Al buscar «mayorista de ropa» se encuentran ofertas muy distintas:
- los **stocks de liquidación** (fines de serie, invendidos, precios muy bajos, surtido imprevisible);
- la **segunda mano** (lotes clasificados, al kilo o por pieza);
- el **mayorista de marcas**, que vende mercancía nueva, de la colección actual, con un surtido controlado.

Marque en Gros pertenece a la tercera categoría: ropa y zapatillas de marca para hombre (Kaporal, Redskins, Ellesse, Maison Blaggio, Polo Team) vendidas a profesionales.

## Cómo funciona la venta por packs
Cada referencia se vende en **packs completos**: una serie de tallas, a menudo en varios colores. No se compra por unidades, pero esta lógica garantiza un surtido equilibrado y un precio mayorista. El detalle del pack figura en cada ficha de producto.

## Abrir una cuenta profesional
La venta está **reservada a profesionales**: tiendas, comercios en línea, centrales de compras, revendedores. Abrir una [cuenta profesional](/es/cuenta-profesional) es gratuito. Una vez validada, usted ve los **precios mayoristas**, compone una selección y un comercial le llama para cerrar el pedido. No hay pago en línea.

## Entrega y exportación
El transporte es gratuito a partir de **5.000 € sin IVA** en Francia y de **10.000 € sin IVA** en el resto de Europa (portes pagados) y se factura por debajo de ese importe. Enviamos a Francia y a toda Europa; en caso de incidencia, las reservas deben formularse en el momento de la recepción. Todos los detalles están en la página de [entrega y exportación](/es/entrega).

## IVA y facturación
En las compras entre empresas de la Unión Europea, el tratamiento del IVA depende de su situación y de su NIF-IVA intracomunitario. Consúltelo con su asesor fiscal antes de su primer pedido.

## Las 7 preguntas que hay que hacer a un mayorista
1. ¿Los productos son **nuevos** y de la colección actual?
2. ¿Las marcas son **oficiales** (licencia, distribución autorizada)? En Marque en Gros: distribuidor licenciado de Kaporal y Ellesse, y marcas propias Polo Team y Maison Blaggio.
3. ¿Cómo se componen los **packs** (tallas, colores)?
4. ¿Hay un **pedido mínimo** o un umbral de portes gratuitos?
5. ¿Cuáles son los **plazos de entrega** y a qué países se envía?
6. ¿Qué ocurre si hay una **incidencia** en la recepción?
7. ¿Tendrá un **interlocutor dedicado**?

## Pasar a la acción
Consulte el [catálogo](/es/colecciones), filtre por marca o por temporada y [abra su cuenta profesional](/es/cuenta-profesional). Nuestro showroom está en París, 13 rue Spontini (75116).'''),

dict(slug='componer-su-pedido-tienda-streetwear-sportswear', cat='Reventa',
     title='Componer su primer pedido para una tienda de streetwear y sportswear',
     desc='Invierno, verano, marcas, tallas: un método sencillo para componer un pedido equilibrado de ropa de marca al por mayor.',
     stand='Un buen pedido no es el más grande, sino el mejor equilibrado. Un método en cinco pasos para una tienda de streetwear, urbanwear o sportswear.',
     alt='Selección de ropa de hombre ordenada por universos sobre una mesa',
     body='''## 1. Parta de sus clientes
¿Quién entra en su tienda: jóvenes que buscan zapatillas y sudaderas, o un público más amplio que quiere denim y prendas de abrigo? La respuesta decide el peso del **streetwear**, del **urbanwear** y del **sportswear** en el pedido.

## 2. Piense por temporadas
Las colecciones se compran con antelación. Para el **invierno**: plumíferos, parkas, chaquetas, chalecos, sudaderas. Para el **verano**: camisetas, polos, bermudas, vaqueros ligeros, conjuntos. En Marque en Gros puede filtrar el [catálogo](/es/colecciones) por temporada. Las bermudas de verano 2027 de Maison Blaggio, por ejemplo, están anunciadas a partir del 1 de marzo de 2027.

## 3. Construya una base de básicos
Empiece por lo que se vende todo el año: camisetas, polos, sudaderas, joggers. Son prendas de alta reposición y poco riesgo. Vea las categorías de [camisetas](/en/clothing/t-shirts), [polos](/en/clothing/polo-shirts) y [joggers](/en/clothing/joggers).

## 4. Añada prendas con carácter
Una o dos prendas de abrigo o unas zapatillas dan personalidad a la tienda y tiran del resto de la colección: un [plumífero](/es/marcas/kaporal), una [parka o chaqueta Redskins](/es/marcas/redskins), unas [zapatillas Ellesse](/es/marcas/ellesse).

## 5. Mantenga la coherencia de tallas y colores
El pack le ofrece una serie de tallas pensada para la venta. Evite multiplicar los colores de una misma prenda si su rotación es lenta: una oferta ajustada y bien presentada vale más que un perchero disperso.

## Un ejemplo de estructura
- **Base (alrededor de la mitad del presupuesto)**: básicos, camisetas, polos, sudaderas, joggers.
- **Prendas con carácter**: prendas de abrigo y zapatillas según la temporada.
- **Complemento**: vaqueros, pantalones, bermudas, camisas.

Este reparto es un punto de partida, no una regla: adáptelo a su ubicación, a sus clientes y a su tesorería.

## Hacer el pedido
Abra una [cuenta profesional](/es/cuenta-profesional), componga su selección en el catálogo y deje que un comercial cierre el pedido con usted. La [entrega](/es/entrega) es gratuita a partir de 5.000 € sin IVA en Francia y de 10.000 € sin IVA en el resto de Europa.'''),

dict(slug='completar-su-surtido-chevignon-airness-project-x-paris', cat='Reventa',
     title='Completar un surtido de Chevignon, Airness o Project X Paris: marcas que encajan',
     desc='¿Ya vende Chevignon, Airness, Project X Paris o Von Dutch? Cómo equilibrar su surtido con marcas complementarias al por mayor.',
     stand='Un surtido construido sobre unas pocas marcas fuertes se vuelve frágil enseguida. Así se completa sin diluirlo, con marcas disponibles al por mayor para profesionales.',
     alt='Perchero de tienda que mezcla streetwear, sportswear y prendas de abrigo',
     body='''Marque en Gros **no distribuye** Chevignon, Airness, Project X Paris, Von Dutch, Freegun, American College, Geographical Norway ni Best Mountain. Estas marcas pertenecen a sus respectivos titulares. Si usted ya las vende, este artículo le ayuda a pensar el resto de su surtido.

## Por qué completar un surtido de marcas
Una tienda que depende de dos o tres marcas sufre sus altibajos: roturas de stock, cambios de política comercial, ciclos de moda. Añadir marcas complementarias estabiliza la actividad sin traicionar la identidad de la tienda.

## Piense por universos
- **Streetwear** (por ejemplo, Project X Paris, Freegun, Von Dutch): un cliente joven, sensible a los logotipos y a las colaboraciones. Un complemento útil: básicos de precio estable en sudaderas, camisetas y joggers, como [Polo Team](/es/marcas/polo-team).
- **Sportswear** (por ejemplo, Airness): el complemento natural es una marca de origen deportivo con una herencia real, como [Ellesse](/es/marcas/ellesse) para las zapatillas.
- **Chaquetas, plumíferos y outdoor** (por ejemplo, Chevignon, American College, Geographical Norway, Best Mountain): en la temporada fría es donde la compra media es más alta. Complete con los [plumíferos y cazadoras Kaporal](/es/marcas/kaporal) y las [chaquetas y parkas Redskins](/es/marcas/redskins).

## Qué hay que evitar
- Acumular marcas del mismo nivel de precio y del mismo estilo: se hace usted la competencia.
- Multiplicar los colores en cantidades pequeñas: dé prioridad a packs fáciles de leer.
- Descuidar la temporada: un surtido de invierno completo se prepara antes del verano.

## Cómo hacer el pedido
Los packs son multicolor y están reservados a profesionales. Abra una [cuenta profesional](/es/cuenta-profesional) para ver los precios mayoristas, o consulte el [catálogo](/es/colecciones). Vea también nuestra página de [marcas del mercado](/en/market-brands) para situar cada universo.'''),

dict(slug='jeanswear-marcas-de-referencia-lee-cooper-teddy-smith-levis', cat='Guía de producto',
     title='Jeanswear: las marcas de referencia del mercado y cómo completar su surtido de denim',
     desc='Lee Cooper, Teddy Smith, Levi’s, Le Temps des Cerises, Replay, Pepe Jeans: referencias del jeanswear para revendedores y cómo completar un surtido de denim al por mayor.',
     stand='El denim sigue siendo el corazón de muchas tiendas. Un panorama de las marcas de referencia y de las formas de renovar un surtido de vaqueros.',
     alt='Perchero de vaqueros de hombre con cortes y lavados variados',
     body='''Marque en Gros **no distribuye** las marcas citadas a continuación (Lee Cooper, Teddy Smith, Levi’s, Lee, Wrangler, Le Temps des Cerises, Replay, Pepe Jeans, Petrol Industries, Garcia, Cars Jeans y otras). Se mencionan aquí como referencias del mercado; sus nombres pertenecen a sus titulares.

## El jeanswear, un mundo aparte
El **jeanswear** abarca los vaqueros, las chaquetas vaqueras, las bermudas vaqueras y las prendas afines. Las tiendas centradas en el denim suelen trabajar con varias marcas a la vez: marcas americanas históricas, marcas francesas de denim y marcas europeas más casual.

## Las familias de marcas del mercado
- **Denim histórico**: Levi’s, Lee, Wrangler.
- **Denim francés o europeo**: Lee Cooper, Teddy Smith, Le Temps des Cerises, Freeman T. Porter, Replay, Pepe Jeans, Petrol Industries, Garcia, Cars Jeans, Salsa.
- **Casual en torno al denim**: Jack & Jones, Tom Tailor, Only & Sons, PME Legend.

## Completar un surtido de denim
Los surtidos de denim suelen flaquear en tres puntos: la renovación de los cortes, los precios de entrada y las prendas que acompañan al vaquero (chaquetas, bermudas, partes de arriba).
- Para cortes nuevos y lavados variados, descubra los [vaqueros al por mayor](/en/clothing/jeans) de [Maison Blaggio](/es/marcas/maison-blaggio) y de [Kaporal](/es/marcas/kaporal), marca de denim nacida en Marsella.
- Para la temporada cálida, las [bermudas al por mayor](/en/clothing/shorts) prolongan el surtido de denim; las bermudas de verano 2027 de Maison Blaggio están anunciadas a partir del 1 de marzo de 2027.
- Para las prendas que acompañan al vaquero, vea las [camisetas](/en/clothing/t-shirts), los [polos](/en/clothing/polo-shirts) y las [sudaderas](/en/clothing/sweatshirts).

## Hacer un pedido
Abra una [cuenta profesional](/es/cuenta-profesional) para ver los precios mayoristas por pack. La [entrega](/es/entrega) es gratuita a partir de 5.000 € sin IVA en Francia y de 10.000 € sin IVA en el resto de Europa. Vea también las [marcas del mercado](/en/market-brands).'''),
]
