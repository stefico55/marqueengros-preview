# -*- coding: utf-8 -*-
# Partie « journal + marques du marché » de build_seo_pages.py (exécutée dans son espace de noms via exec).
import sys as _sys
_sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import blog_content as BC

BLOG_UI = {'fr': dict(j='Journal', jt='Le journal Marque en Gros', jd='Culture des marques, guides produit et conseils pour revendeurs de streetwear, urbanwear et sportswear.',
                      read='Lire l’article', by='Par Marque en Gros', upd='Mis à jour le', min_='min de lecture', more='À lire aussi', cta_t='Vous êtes revendeur ?',
                      cta_p='Ouvrez un compte pro gratuit pour voir les prix grossiste et composer votre sélection.'),
           'en': dict(j='Journal', jt='The Marque en Gros journal', jd='Brand culture, product guides and advice for streetwear, urbanwear and sportswear resellers.',
                      read='Read the article', by='By Marque en Gros', upd='Updated', min_='min read', more='Keep reading', cta_t='Are you a reseller?',
                      cta_p='Open a free pro account to see wholesale prices and build your selection.')}
P_BLOG = {'fr': '/blog', 'en': '/en/blog'}
P_MKT = {'fr': '/marques-du-marche', 'en': '/en/market-brands'}


def art_url(a, lang):
    return f"{SITE}{P_BLOG[lang]}/{a['slug'][0 if lang == 'fr' else 1]}"


def _inline(s):
    s = e(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'\[(.+?)\]\((.+?)\)', lambda m: f'<a href="{L(html.unescape(m.group(2)))}">{m.group(1)}</a>', s)
    return s


def md(text):
    out, ul = [], False
    for blk in re.split(r'\n\s*\n', text.strip()):
        lines = blk.split('\n')
        if all(l.startswith('- ') for l in lines):
            out.append('<ul>' + ''.join(f'<li>{_inline(l[2:])}</li>' for l in lines) + '</ul>')
        elif blk.startswith('## '):
            h, rest = lines[0][3:], '\n'.join(lines[1:])
            out.append(f'<h2>{_inline(h)}</h2>')
            if rest.strip(): out.append(md(rest))
        elif blk.startswith('### '):
            h, rest = lines[0][4:], '\n'.join(lines[1:])
            out.append(f'<h3>{_inline(h)}</h3>')
            if rest.strip(): out.append(md(rest))
        else:
            out.append(f'<p>{_inline(" ".join(lines))}</p>')
    return '\n'.join(out)


def _wc(a, lang): return len(re.findall(r'\w+', a['body'][0 if lang == 'fr' else 1]))
def _min(a, lang): return max(2, round(_wc(a, lang) / 200))
def _hero(a):
    p = f"assets/blog/{a['img']}"
    return ('/' + p) if os.path.exists(p) else None
OG_DEFAULT = abs_img(models[0]['cols'][0]['img'])
def _og(a):
    h = _hero(a); return SITE + h if h else OG_DEFAULT


def build_article(a, lang):
    i = 0 if lang == 'fr' else 1; u = UI[lang]; p = PATH[lang]; b = BLOG_UI[lang]
    canon = art_url(a, lang); fr = art_url(a, 'fr'); en = art_url(a, 'en')
    title = a['title'][i]; desc = short(a['desc'][i], 158)
    bc = [(u['home'], p['home']), (b['j'], P_BLOG[lang]), (short(title, 60), None)]
    hero = _hero(a)
    himg = f'<figure class="art-hero"><img src="{hero}" alt="{e(a["alt"][i])}" width="1600" height="900" loading="eager" fetchpriority="high"></figure>' if hero else ''
    others = [x for x in BC.ARTICLES if x is not a][:3]
    more = ''.join(f'<a class="art-card" href="{art_url(x, lang).replace(SITE, "")}"><span class="eyebrow">{e(x["cat"][i])}</span><strong>{e(x["title"][i])}</strong></a>' for x in others)
    g = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', '@id': canon + '#article', 'headline': short(title, 110), 'description': desc, 'inLanguage': lang, 'datePublished': BC.DATE, 'dateModified': BC.DATE,
         'mainEntityOfPage': canon, 'image': [_og(a)], 'articleSection': a['cat'][i],
         'author': {'@type': 'Organization', 'name': 'Marque en Gros', 'url': SITE}, 'publisher': {'@type': 'Organization', 'name': 'Marque en Gros', 'url': SITE}},
        crumbs_ld(bc)]}
    body = chrome_top(lang, (en if lang == 'fr' else fr).replace(SITE, '')) + f'''<main class="wrap">
{crumbs(bc)}
<article class="art">
<header><p class="eyebrow">{e(a['cat'][i])}</p><h1>{e(title)}</h1><p class="lead">{e(a['stand'][i])}</p>
<p class="art-meta">{b['by']} · {b['upd']} {BC.DATE[8:]}/{BC.DATE[5:7]}/{BC.DATE[:4]} · {_min(a, lang)} {b['min_']}</p></header>
{himg}
<div class="art-body">
{md(a['body'][i])}
</div>
<aside class="art-cta"><h2>{b['cta_t']}</h2><p>{b['cta_p']}</p><div class="ctas"><a class="btn" href="{p['acc']}">{u['cta2']}</a><a class="btn-o" href="{p['cat']}">{u['catalog']}</a></div></aside>
</article>
<section class="blk"><h2>{b['more']}</h2><div class="art-grid">{more}</div></section>
</main>
''' + chrome_bottom(lang)
    return head(lang, short(title + ' | Marque en Gros', 68) if len(title) < 52 else title, desc, canon, fr, en, _og(a), ld(g)).replace('og:type" content="website"', 'og:type" content="article"') + body


def build_blog_index(lang):
    i = 0 if lang == 'fr' else 1; u = UI[lang]; p = PATH[lang]; b = BLOG_UI[lang]
    canon = SITE + P_BLOG[lang]; fr = SITE + P_BLOG['fr']; en = SITE + P_BLOG['en']
    title = short(('Journal du grossiste streetwear et sportswear | Marque en Gros' if lang == 'fr' else 'Streetwear and sportswear wholesale journal | Marque en Gros'), 66)
    bc = [(u['home'], p['home']), (b['j'], None)]
    cards = ''
    for a in BC.ARTICLES:
        h = _hero(a)
        im = f'<img src="{h}" alt="{e(a["alt"][i])}" width="800" height="450" loading="lazy">' if h else ''
        cards += (f'<a class="art-card art-card-l" href="{art_url(a, lang).replace(SITE, "")}">{im}<span class="eyebrow">{e(a["cat"][i])}</span>'
                  f'<strong>{e(a["title"][i])}</strong><span class="card-m">{e(a["stand"][i])}</span></a>')
    g = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', '@id': canon, 'name': b['jt'], 'url': canon, 'description': b['jd'], 'inLanguage': lang,
         'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'url': art_url(a, lang), 'name': a['title'][i]} for n, a in enumerate(BC.ARTICLES)]}},
        crumbs_ld(bc)]}
    body = chrome_top(lang, (en if lang == 'fr' else fr).replace(SITE, '')) + f'''<main class="wrap">
{crumbs(bc)}
<header class="cat-h"><h1>{e(b['jt'])}</h1><p class="lead">{e(b['jd'])}</p></header>
<section class="blk"><div class="art-grid">{cards}</div></section>
<section class="blk"><div class="chips"><a class="chip" href="{P_MKT[lang]}">{'Marques du marché' if lang == 'fr' else 'Market brands'}</a><a class="chip" href="{p['cat']}">{u['catalog']}</a><a class="chip" href="{p['acc']}">{u['cta2']}</a></div></section>
</main>
''' + chrome_bottom(lang)
    return head(lang, title, short(b['jd'], 158), canon, fr, en, OG_DEFAULT, ld(g)) + body


MKT_TXT = {
    'fr': dict(title='Marques streetwear, sportswear et jeanswear : repères du marché | Marque en Gros',
               desc='Chevignon, Airness, Lee Cooper, Teddy Smith, Project X Paris, Freegun… repères du marché et marques complémentaires en gros pour revendeurs.',
               h1='Marques du marché', h1s='repères pour revendeurs',
               lead='Streetwear, sportswear, jeanswear, outerwear : voici les marques que l’on retrouve le plus souvent dans les boutiques multimarques en France et en Europe, et les marques complémentaires que Marque en Gros propose en gros aux professionnels.',
               warn='**Important :** Marque en Gros ne distribue pas les marques citées dans la section « Repères du marché ». Leurs noms appartiennent à leurs propriétaires respectifs, et aucun lien n’est suggéré. Nos marques en gros sont Kaporal et Ellesse (distributeur licencié), Maison Blaggio et Polo Team (marques de Maison des Marques) et Redskins.',
               ref='Repères du marché', ours='Nos marques complémentaires', pairs='Se compare bien avec', see='Voir la marque', faq='Questions fréquentes',
               faqs=[('Marque en Gros distribue-t-elle Chevignon, Lee Cooper, Airness ou Project X Paris ?', 'Non. Ces marques sont citées comme repères de marché. Marque en Gros est grossiste de Kaporal, Redskins, Ellesse, Maison Blaggio et Polo Team.'),
                     ('Pourquoi citer ces marques ?', 'Pour aider un revendeur qui travaille déjà ces marques à situer son rayon et à repérer des marques complémentaires disponibles en gros.'),
                     ('Qui peut acheter chez Marque en Gros ?', 'Les professionnels uniquement : boutiques, e-commerçants, centrales d’achat, revendeurs. Un compte pro gratuit donne accès aux prix grossiste.'),
                     ('Livrez-vous en Europe ?', 'Oui, en France et en Europe, avec le transport offert dès 5 000 € HT de commande en France et 10 000 € HT ailleurs en Europe.')]),
    'en': dict(title='Streetwear, sportswear and jeanswear brands: market reference points | Marque en Gros',
               desc='Chevignon, Airness, Lee Cooper, Teddy Smith, Project X Paris, Freegun… market reference brands and complementary wholesale brands for resellers.',
               h1='Market brands', h1s='reference points for resellers',
               lead='Streetwear, sportswear, jeanswear, outerwear: these are the brands most often found in multi-brand shops in France and Europe, and the complementary brands Marque en Gros offers wholesale to trade customers.',
               warn='**Important:** Marque en Gros does not distribute the brands named in the “Market reference points” section. Their names belong to their respective owners and no affiliation is implied. Our wholesale brands are Kaporal and Ellesse (licensed distributor), Maison Blaggio and Polo Team (Maison des Marques brands) and Redskins.',
               ref='Market reference points', ours='Our complementary brands', pairs='Pairs well with', see='View the brand', faq='Frequently asked questions',
               faqs=[('Does Marque en Gros distribute Chevignon, Lee Cooper, Airness or Project X Paris?', 'No. These brands are named as market reference points. Marque en Gros is the wholesaler of Kaporal, Redskins, Ellesse, Maison Blaggio and Polo Team.'),
                     ('Why name these brands?', 'To help a reseller who already works with these brands place their range and spot complementary brands available wholesale.'),
                     ('Who can buy from Marque en Gros?', 'Trade customers only: shops, e-tailers, buying groups, resellers. A free pro account gives access to wholesale prices.'),
                     ('Do you deliver across Europe?', 'Yes, in France and across Europe, with free shipping from €5,000 excl. VAT in France and €10,000 excl. VAT elsewhere in Europe.')])}
BR_LINE = {'fr': {'KP': 'Jeans, doudounes et blousons', 'RD': 'Vestes, parkas et sportswear', 'EL': 'Sneakers et baskets sportswear', 'MB': 'Sportswear et jeanswear', 'PT': 'Streetwear et basiques'},
           'en': {'KP': 'Jeans, down jackets and blousons', 'RD': 'Jackets, parkas and sportswear', 'EL': 'Sportswear sneakers and trainers', 'MB': 'Sportswear and jeanswear', 'PT': 'Streetwear and basics'}}


def build_market(lang):
    i = 0 if lang == 'fr' else 1; u = UI[lang]; p = PATH[lang]; t = MKT_TXT[lang]
    canon = SITE + P_MKT[lang]; fr = SITE + P_MKT['fr']; en = SITE + P_MKT['en']
    bc = [(u['home'], p['home']), (t['h1'], None)]
    secs = ''
    for key, tf, te, brands in BC.MARKET:
        ours = ''.join(f'<a class="chip" href="{L(url_brand(c, lang).replace(SITE, ""))}">{e(BR[c][0])} · {e(BR_LINE[lang][c])}</a>' for c in BC.MARKET_OURS[key])
        secs += (f'<section class="blk"><h2>{e(tf if i == 0 else te)}</h2><p class="sub">{t["ref"]}</p>'
                 f'<ul class="mk">{"".join(f"<li>{e(x)}</li>" for x in brands)}</ul>'
                 f'<p class="sub">{t["pairs"]}</p><div class="chips">{ours}</div></section>')
    ours_all = ''.join(f'<a class="chip" href="{L(url_brand(c, lang).replace(SITE, ""))}">{e(BR[c][0])} · {e(BR_LINE[lang][c])}</a>' for c in BR)
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in t['faqs'])
    arts = ''.join(f'<a class="art-card" href="{art_url(x, lang).replace(SITE, "")}"><span class="eyebrow">{e(x["cat"][i])}</span><strong>{e(x["title"][i])}</strong></a>' for x in BC.ARTICLES if x['id'] in ('completer', 'jeanswear', 'univers'))
    g = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': canon, 'name': t['title'], 'url': canon, 'description': t['desc'], 'inLanguage': lang},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in t['faqs']]},
        crumbs_ld(bc)]}
    body = chrome_top(lang, (en if lang == 'fr' else fr).replace(SITE, '')) + f'''<main class="wrap">
{crumbs(bc)}
<header class="cat-h"><h1>{e(t['h1'])} <span>{e(t['h1s'])}</span></h1><p class="lead">{e(t['lead'])}</p><p class="warn">{_inline(t['warn'])}</p></header>
{secs}
<section class="blk"><h2>{t['ours']}</h2><div class="chips">{ours_all}</div><div class="ctas"><a class="btn" href="{p['acc']}">{u['cta2']}</a><a class="btn-o" href="{p['cat']}">{u['catalog']}</a></div></section>
<section class="blk"><h2>{BLOG_UI[lang]['more']}</h2><div class="art-grid">{arts}</div></section>
<section class="blk faq"><h2>{t['faq']}</h2>{faq}</section>
</main>
''' + chrome_bottom(lang)
    return head(lang, t['title'], short(t['desc'], 158), canon, fr, en, OG_DEFAULT, ld(g)) + body


for _d in ('blog', 'marches'): shutil.rmtree(_d, ignore_errors=True)
for _lang in ('fr', 'en'):
    write(f'blog/{_lang}/index.html', build_blog_index(_lang))
    write(f'marches/{_lang}.html', build_market(_lang))
    for _a in BC.ARTICLES:
        write(f"blog/{_lang}/{_a['slug'][0 if _lang == 'fr' else 1]}.html", build_article(_a, _lang))
print('journal :', len(BC.ARTICLES), 'articles x2 + index + marques du marché')
