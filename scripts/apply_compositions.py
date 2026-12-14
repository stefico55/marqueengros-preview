"""Compositions des fiches Maison Blaggio et Polo Team (source : seo/compositions.json).
Rejouable : remplace le bloc COMPO, la ligne comp des fiches, les traductions EN (I18N) et ES (assets/meg-es.js).
Un modèle absent de la table n'affiche pas la ligne Composition."""
import json, re
M = json.load(open('seo/compositions.json'))
FR = {k: v[0] for k, v in M.items()}
EN = {v[0]: v[1] for v in M.values()}
ES = {v[1]: v[2] for v in M.values()}

ROW = re.compile(r'(\s*)(<div style="display: flex; justify-content: space-between; gap: 16px; padding: 12px 0; border-bottom: 1px solid #ECEDEF; font-size: 14px"><dt style="color: #6B727C">\{\{tx\.k18\}\}</dt><dd style="margin: 0; font-weight: 600[^"]*">\{\{comp\}\}</dd></div>)')

for f, keys in [('Fiche-Blaggio.dc.html', None), ('Fiche-PoloTeam.dc.html', None)]:
    s = open(f).read()
    # 1. table COMPO juste avant MODELS
    s = re.sub(r'\n    const COMPO = \{.*?\};', '', s)
    block = '\n    const COMPO = ' + json.dumps(FR, ensure_ascii=False) + ';'
    s = s.replace('\n    const MODELS = ', block + '\n    const MODELS = ', 1)
    # 2. valeur affichée
    s = re.sub(r"comp: (?:m\.type === 'T-shirt' \? T\('100% coton'\) : )?T\('À renseigner'\),",
               "comp: COMPO[m.key] ? T(COMPO[m.key]) : '', hasComp: !!COMPO[m.key],", s)
    s = re.sub(r"comp: COMPO\[m\.key\] \? T\(COMPO\[m\.key\]\) : '', hasComp: !!COMPO\[m\.key\],",
               "comp: COMPO[m.key] ? T(COMPO[m.key]) : '', hasComp: !!COMPO[m.key],", s)
    # 3. ligne masquée sans composition
    if '<sc-if value="{{hasComp}}"' not in s:
        s, n = ROW.subn(r'\1<sc-if value="{{hasComp}}" hint-placeholder-val="{{ false }}">\2</sc-if>', s, count=1)
        assert n == 1, f
    # 4. traductions anglaises
    add = ''.join(f' {json.dumps(fr, ensure_ascii=False)}: {json.dumps(en, ensure_ascii=False)},' for fr, en in EN.items() if f'"{fr}": ' not in s)
    s = s.replace('"100% polyester": "100% polyester",', '"100% polyester": "100% polyester",' + add, 1)
    assert 'hasComp: !!COMPO' in s, f
    open(f, 'w').write(s)

es = open('assets/meg-es.js').read()
add = ''.join(f'\n    {json.dumps(en, ensure_ascii=False)}: {json.dumps(sp, ensure_ascii=False)},' for en, sp in ES.items() if f'{json.dumps(en, ensure_ascii=False)}: ' not in es)
es = es.replace('\n    "100% polyester": "100 % poliéster",', '\n    "100% polyester": "100 % poliéster",' + add, 1)
open('assets/meg-es.js', 'w').write(es)
print('ok', len(FR))

# 5. pages produits indexables (produits/fr|en/<marque>/<modèle>.html) : ligne Composition + "material" JSON-LD
import glob, os, html as H
def key_for(path):
    b = os.path.basename(path)[:-5]
    if '/polo-team/' in path:
        return b.replace('-team', '-pt')
    for k in (b, b + '-a', b + '-b'):
        if k in M: return k
    return b
n = 0
for lang, idx, anchor in (('fr', 0, '<div><dt>Conditionnement</dt>'), ('en', 1, '<div><dt>Packing</dt>')):
    for p in sorted(glob.glob(f'produits/{lang}/maison-blaggio/*.html') + glob.glob(f'produits/{lang}/polo-team/*.html')):
        k = key_for(p)
        if k not in M: continue
        val = M[k][idx]
        s = open(p).read()
        s = re.sub(r'<div><dt>Composition</dt><dd>[^<]*</dd></div>', '', s)
        s = re.sub(r'"material":"[^"]*",', '', s)
        assert anchor in s, p
        s = s.replace(anchor, f'<div><dt>Composition</dt><dd>{H.escape(val)}</dd></div>' + anchor, 1)
        s = s.replace('{"@type":"Product","name":', '{"@type":"Product","material":' + json.dumps(val, ensure_ascii=False) + ',"name":')
        open(p, 'w').write(s); n += 1
print('pages produits mises à jour :', n)
