"""Raccourcit la balise <title> (et og:title, twitter:title) des pages dont le titre dépasse la largeur affichée par Google.

Le H1 et les données structurées gardent le titre complet. Rejouable : à relancer après toute régénération du blog
ou des pages « marques du marché ».
    python3 scripts/short_titles.py
"""
import html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TITLES = {
    'marches/fr.html': 'Marques streetwear, sportswear et jeanswear | Marque en Gros',
    'marches/en.html': 'Streetwear, sportswear & jeanswear brands guide | Marque en Gros',
    'blog/fr/completer-son-rayon-chevignon-airness-project-x-paris.html': 'Compléter un rayon Chevignon, Airness ou Project X Paris',
    'blog/en/complementing-your-range-chevignon-airness-project-x-paris.html': 'Brands that fit a Chevignon, Airness or Project X Paris range',
    'blog/es/completar-su-surtido-chevignon-airness-project-x-paris.html': 'Completar un surtido Chevignon, Airness o Project X Paris',
    'blog/fr/jeanswear-marques-reperes-lee-cooper-teddy-smith-levis.html': 'Jeanswear : les marques repères pour compléter son rayon jean',
    'blog/en/jeanswear-reference-brands-lee-cooper-teddy-smith-levis.html': 'Jeanswear: reference brands to complete your denim range',
    'blog/es/jeanswear-marcas-de-referencia-lee-cooper-teddy-smith-levis.html': 'Jeanswear: marcas de referencia y cómo completar su denim',
    'blog/es/plumifero-down-jacket-puffer-parka-glosario.html': 'Plumífero, down jacket, puffer, parka: glosario de abrigo',
    'blog/fr/composer-sa-commande-boutique-streetwear-sportswear.html': 'Première commande pour une boutique streetwear et sportswear',
}


def main():
    for rel, new in TITLES.items():
        assert len(new) <= 65, (rel, len(new))
        f = os.path.join(ROOT, rel); s = open(f, encoding='utf-8').read()
        esc = html.escape(new, quote=True)
        s, n1 = re.subn(r'(<title>)[^<]*(</title>)', lambda m: m.group(1) + esc + m.group(2), s, count=1)
        s, n2 = re.subn(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + esc + m.group(2), s, count=1)
        s, n3 = re.subn(r'(<meta name="twitter:title" content=")[^"]*(")', lambda m: m.group(1) + esc + m.group(2), s, count=1)
        assert n1 == 1, rel
        open(f, 'w', encoding='utf-8').write(s)
        print(f'{rel}: {len(new)} caractères (og {n2}, twitter {n3})')


if __name__ == '__main__':
    main()
