"""Ajoute le guide d'achat et les questions fréquentes aux pages catégories (texte visible + données structurées FAQPage).

Le contenu est dans seo/categories-guide.json. Le script est rejouable : il remplace le bloc entre
<!-- guide:start --> et <!-- guide:end --> et le script JSON-LD marqué data-guide.
À relancer après toute régénération des pages catégories, et à tenir à jour quand le catalogue change.
    python3 scripts/enrich_categories.py
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START, END = '<!-- guide:start -->', '<!-- guide:end -->'
LD = re.compile(r'<script type="application/ld\+json" data-guide>.*?</script>\n?', re.S)
strip = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s))


def block(d):
    out = [START, '<section class="blk guide">', f'<h2>{d["h2"]}</h2>', f'<p>{d["intro"]}</p>']
    for h, p in d['blocks']:
        out += [f'<h3>{h}</h3>', f'<p>{p}</p>']
    if d.get('related'): out.append(f'<p>{d["related"]}</p>')
    out += ['</section>', '<section class="blk guide">', f'<h2>{d["faq_h"]}</h2>']
    for q, a in d['faq']:
        out += [f'<h3>{q}</h3>', f'<p>{a}</p>']
    out += ['</section>', END]
    return '\n'.join(out)


def main():
    data = json.load(open(os.path.join(ROOT, 'seo/categories-guide.json'), encoding='utf-8'))
    for cat, langs in data.items():
        if cat.startswith('_'): continue
        for lang, d in langs.items():
            f = os.path.join(ROOT, d['file']); s = open(f, encoding='utf-8').read()
            b = block(d)
            if START in s:
                s = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda m: b, s, flags=re.S)
            else:
                anchor = re.search(r'<section class="blk"><h2>[^<]*</h2><div class="chips">', s)
                assert anchor, f
                s = s[:anchor.start()] + b + '\n' + s[anchor.start():]
            faq = {'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': lang,
                   'mainEntity': [{'@type': 'Question', 'name': strip(q), 'acceptedAnswer': {'@type': 'Answer', 'text': strip(a)}} for q, a in d['faq']]}
            ld = '<script type="application/ld+json" data-guide>' + json.dumps(faq, ensure_ascii=False, separators=(',', ':')) + '</script>\n'
            s = LD.sub('', s)
            assert s.count('</head>') == 1, f
            s = s.replace('</head>', ld + '</head>')
            open(f, 'w', encoding='utf-8').write(s)
            words = len(strip(b).split())
            print(f'{d["file"]}: guide de {words} mots, {len(d["faq"])} questions')


if __name__ == '__main__':
    main()
