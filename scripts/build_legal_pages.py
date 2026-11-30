#!/usr/bin/env python3
"""Génère CGV, Confidentialité et Livraison (FR+EN) à partir de Mentions-Legales.dc.html et scripts/legal_content.py.
   python3 scripts/build_legal_pages.py   (idempotent ; à relancer après modification des textes)"""
import json, os, re, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, 'scripts')
from legal_content import DOCS
SRC = open('Mentions-Legales.dc.html', encoding='utf-8').read()
H2 = "margin: 0; font-family: 'Inter Tight', sans-serif; font-weight: 800; font-size: 22px; letter-spacing: -0.03em; text-transform: uppercase; line-height: 1.05"
BODY = '''  <section aria-labelledby="ml-h" style="background: #F2F3F4; border-bottom: 1px solid #E3E5E8; padding: 56px 0 52px">
    <div class="meg-wrap" style="display: flex; flex-direction: column; gap: 18px">
      <span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; letter-spacing: 0.08em; text-transform: uppercase; color: #6B727C">{{doc.eyebrow}}</span>
      <h1 id="ml-h" style="margin: 0; font-family: 'Inter Tight', sans-serif; font-weight: 900; font-size: clamp(36px, 4vw, 56px); line-height: 0.96; letter-spacing: -0.045em; text-transform: uppercase">{{doc.h1}}</h1>
      <p style="margin: 0; font-size: 17px; line-height: 1.6; color: #545B66; max-width: 640px">{{doc.intro}}</p>
    </div>
  </section>

  <section aria-label="{{doc.crumb}}" style="padding: 40px 0 96px">
    <div class="meg-wrap">
      <sc-for list="{{lgSections}}" as="s" hint-placeholder-count="3">
        <div class="lg-row" style="display: grid; grid-template-columns: 340px minmax(0, 1fr); gap: 56px; padding: 40px 0; border-top: 1px solid #0E1116">
          <h2 style="%s">{{s.h}}</h2>
          <div><sc-for list="{{s.ps}}" as="p" hint-placeholder-count="1"><p style="margin: 0 0 12px; font-size: 15px; line-height: 1.65; color: #2A2F36">{{p.t}}</p></sc-for></div>
        </div>
      </sc-for>
    </div>
  </section>

''' % H2
a = SRC.index('  <section aria-labelledby="ml-h"'); b = SRC.index('  </main>')
for key, d in DOCS.items():
    t = SRC[:a] + BODY + SRC[b:]
    fr, en = d['fr'], d['en']; slug = d['slug']
    t = t.replace('<title>Mentions légales | Marque en Gros</title>', f"<title>{fr['title']}</title>")
    t = re.sub(r'(<meta name="description" content=")[^"]*"', lambda m: m.group(1) + fr['desc'] + '"', t, count=1)
    t = t.replace('og:title" content="Mentions légales | Marque en Gros"', f'og:title" content="{fr["title"]}"')
    t = re.sub(r'(og:description" content=")[^"]*"', lambda m: m.group(1) + fr['desc'] + '"', t, count=1)
    t = t.replace('https://marqueengros.com/en/mentions-legales', 'https://marqueengros.com/' + d['slug_en'])
    t = t.replace('https://marqueengros.com/mentions-legales', 'https://marqueengros.com/' + slug)
    t = t.replace('"name": "Mentions légales"', f'"name": "{fr["crumb"]}"')
    # logique : DOC injecté après cx
    docjs = json.dumps({l: {'crumb': x['crumb'], 'eyebrow': x['eyebrow'], 'h1': x['h1'], 'intro': x['intro'],
                            'sections': [{'h': h, 'ps': [{'t': p} for p in ps]} for h, ps in x['sections']]} for l, x in (('fr', fr), ('en', en))}, ensure_ascii=False)
    lines = t.split('\n')
    i = next(k for k, l in enumerate(lines) if l.startswith('    const cx = {'))
    lines.insert(i + 1, "    const DOC = (" + docjs + ")[en ? 'en' : 'fr']; cx.crumb = DOC.crumb;")
    t = '\n'.join(lines)
    assert '      tx, cx, submitC' in t
    t = t.replace('      tx, cx, submitC', '      doc: DOC, lgSections: DOC.sections, tx, cx, submitC', 1)
    open(d['file'], 'w', encoding='utf-8').write(t)
    print('écrit', d['file'], len(t) // 1024, 'Ko')
