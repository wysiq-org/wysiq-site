#!/usr/bin/env python3
"""Build the public WysiQ site (Discover / Enterprise / Expert AI).

Usage, from the repository root:
    python site-tools/build_world_site.py
After DNS + GitHub Pages are ready for the planned main domain:
    WYSIQ_PUBLIC_BASE=https://www.wysiq.net/ python site-tools/build_world_site.py

One architecture for the five languages (FR, EN, DE, ES, IT): every page is
generated from the same Python builders; texts live in site_i18n.py (new pages)
and world_content.py (release history, measured-demo protocol, template store).

Catalogue figures are never typed into pages: they come from
data/catalog-stats.json and data/catalog-providers.json, produced by
site-tools/catalog_stats.py from the historical catalogue or, later, from a
WysiNetData export. The browser also refreshes the counters from the JSON.

No executable, price, date or qualified-producer count is invented. Standard
library only. Older documentation folders (help/, how-to-use/, docs/, papers/)
are left untouched and linked.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
from html import escape
from pathlib import Path

from site_i18n import S, LANGS, tr
from illustrated_guides import GUIDES, LANGS as GUIDE_LANGS, INTRO as GUIDE_INTRO, HEAD as GUIDE_HEAD
from world_content import C
from world_only_content import apply_world_only_content

apply_world_only_content(C)

ROOT = Path(__file__).resolve().parent.parent
TOOLS = Path(__file__).resolve().parent
PUBLIC_BASE = os.environ.get('WYSIQ_PUBLIC_BASE', 'https://wysiq-org.github.io/wysiq-site/').strip().rstrip('/') + '/'
ASSET_V = '20261207'
LASTMOD = '2026-12-07'

SLUG = {
    'home': '{lang}.html', 'world': 'discover-{lang}.html', 'enterprise': 'enterprise-{lang}.html',
    'editions': 'editions-{lang}.html', 'guides': 'guides-{lang}.html',
    'catalog': 'catalog-{lang}.html', 'features': 'features-{lang}.html', 'examples': 'examples-{lang}.html',
    'docs': 'help-{lang}.html', 'downloads': 'downloads-{lang}.html', 'decision': 'decision-{lang}.html',
    'ai': 'ai-{lang}.html', 'ecosystem': 'ecosystem-{lang}.html', 'legal': 'legal-{lang}.html',
    'store': 'store-{lang}.html', 'changes': 'changes-{lang}.html', 'papers': 'papers-{lang}.html',
    'videos': 'videos-{lang}.html', 'benchmarks': 'benchmarks-{lang}.html',
}
NAV = [('home', 'nav_home'), ('editions', 'nav_editions'), ('catalog', 'nav_catalog'),
       ('features', 'nav_features'), ('examples', 'nav_examples'), ('guides', 'nav_guides'),
       ('downloads', 'nav_download')]


def fn(key: str, lang: str) -> str:
    if key.startswith('theme:'):
        return f'theme-{key[6:].replace("_", "-")}-{lang}.html'
    if key.startswith('manual:'):
        return f'docs/manual/{lang}/{key[7:]}.html'
    return SLUG[key].format(lang=lang)


def e(v) -> str:
    return escape(str(v), quote=True)


def fmt_int(n: int, lang: str) -> str:
    s = f'{n:,}'
    return {'fr': s.replace(',', ' '), 'de': s.replace(',', '.'), 'es': s.replace(',', '.') if n >= 10000 else s.replace(',', ''),
            'it': s.replace(',', '.'), 'en': s}[lang]


# ── data ────────────────────────────────────────────────────────────────────
def load_json(rel):
    return json.loads((ROOT / rel).read_text(encoding='utf8'))


STATS = load_json('data/catalog-stats.json')
PROVIDERS = load_json('data/catalog-providers.json')['providers']
PROV_BY_ID = {p['id']: p for p in PROVIDERS}
THEMES = load_json('data/themes.json')['themes']
THEME_BY_ID = {t['id']: t for t in THEMES}
CATV = STATS['source'].get('catalog_version') or '—'


def theme_count(tid):
    return (STATS.get('themes', {}).get(tid) or {}).get('site_definitions', 0)


# ── shell ───────────────────────────────────────────────────────────────────
def shell(lang, key, title, desc, body, *, active=None, depth=0, image='assets/world-hero.webp'):
    P = '../' * depth
    here = fn(key, lang)
    url = PUBLIC_BASE + here
    available = _TOPIC_LANGS.get(key[7:], LANGS) if key.startswith('manual:') else LANGS
    alts = '\n'.join(f'<link rel="alternate" hreflang="{ll}" href="{e(PUBLIC_BASE + fn(key, ll))}">' for ll in available)
    langlinks = ''.join(f'<a href="{P}{fn(key, ll)}" lang="{ll}" hreflang="{ll}"' + (' aria-current="true"' if ll == lang else '') + f'>{e(tr("langname", ll))}</a>' for ll in available)
    nav = ''.join(f'<a href="{P}{fn(k, lang)}"' + (' class="nav-world"' if k == 'editions' else '') + (' aria-current="page"' if k == active else '') + f'>{e(tr(lbl, lang))}</a>' for k, lbl in NAV)
    ld = {'@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': 'WysiQ Discover',
          'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Windows, Linux, macOS',
          'description': tr('home_sub', 'en'), 'url': PUBLIC_BASE} if key == 'home' else \
         {'@context': 'https://schema.org', '@type': 'WebPage', 'name': title, 'inLanguage': lang, 'url': url}

    def fl(k, label_key=None, text=None):
        return f'<li><a href="{P}{fn(k, lang)}">{e(text or tr(label_key, lang))}</a></li>'
    footer = f'''<footer class="site-foot"><div class="wrap">
<div class="foot-grid">
 <div class="foot-brand"><a class="brand" href="{P}{fn('home', lang)}"><img src="{P}assets/wysiq-mark-64.png" alt="" width="30" height="30">WysiQ</a>
 <p>{e(tr('closing', lang))}</p><p>{e(tr('footer_domains', lang))}</p></div>
 <div><h2>{e(tr('footer_product', lang))}</h2><ul>{fl('editions', 'nav_editions')}{fl('world', 'nav_world')}{fl('enterprise', 'nav_enterprise')}{fl('features', 'nav_features')}{fl('decision', 'nav_decision')}{fl('ai', text='Expert AI')}{fl('downloads', 'nav_download')}</ul></div>
 <div><h2>{e(tr('footer_data', lang))}</h2><ul>{fl('catalog', 'nav_catalog')}{fl('examples', 'nav_examples')}{fl('store', 'nav_store')}{fl('ecosystem', 'nav_ecosystem')}</ul></div>
 <div><h2>{e(tr('footer_resources', lang))}</h2><ul>{fl('guides', 'nav_guides')}{fl('docs', 'nav_docs')}{fl('changes', 'nav_changes')}{fl('papers', 'nav_papers')}{fl('videos', 'nav_videos')}{fl('benchmarks', 'nav_bench')}</ul></div>
 <div><h2>{e(tr('footer_info', lang))}</h2><ul>{fl('legal', 'nav_legal')}<li><a href="{P}{fn('legal', lang)}#producers">{e(tr('nav_producers', lang))}</a></li></ul></div>
</div>
<div class="foot-bottom"><span>© 2026 WysiQ</span><span>{e(tr('footer_data_note', lang))}</span></div>
</div></footer>'''
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0e2535">
<link rel="canonical" href="{e(url)}">
{alts}
<link rel="alternate" hreflang="x-default" href="{e(PUBLIC_BASE + 'index.html')}">
<meta property="og:type" content="website"><meta property="og:site_name" content="WysiQ"><meta property="og:locale" content="{lang}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{e(PUBLIC_BASE + image)}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{P}assets/favicon.ico">
<link rel="preload" href="{P}assets/fonts/source-sans-3-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{P}assets/wysiq.css?v={ASSET_V}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace('</', '<' + chr(92) + '/')}</script>
</head>
<body data-page="{e(key)}">
<a class="skip" href="#main">{e(tr('skip', lang))}</a>
<header class="site-head"><div class="wrap">
 <a class="brand" href="{P}{fn('home', lang)}"><img src="{P}assets/wysiq-mark-64.png" alt="" width="30" height="30">WysiQ</a>
 <nav class="primary-nav" aria-label="WysiQ">{nav}</nav>
 <div class="head-tools">
  <details class="drop"><summary aria-label="{e(tr('lang_label', lang))}">{lang.upper()}</summary><div class="drop-panel">{langlinks}</div></details>
  <details class="drop menu-toggle"><summary>{e(tr('menu', lang))}</summary><div class="drop-panel">{nav}</div></details>
 </div>
</div></header>
<main id="main">
{body}
</main>
{footer}
<script defer src="{P}assets/wysiq.js?v={ASSET_V}"></script>
</body>
</html>'''


def btn(lang, key, label_key, cls='btn-primary', depth=0, anchor=''):
    return f'<a class="btn {cls}" href="{"../" * depth}{fn(key, lang)}{anchor}">{e(tr(label_key, lang))}</a>'


def intro(product, h1, lead, crumbs=''):
    p = f'<p class="product">{e(product)}</p>' if product else ''
    return f'<section class="intro paper"><div class="wrap">{crumbs}{p}<h1>{e(h1)}</h1>' + (f'<p class="lead">{e(lead)}</p>' if lead else '') + '</div></section>'


def figure(src, cap, w, h, loading='lazy', cls='screen'):
    return f'<figure class="{cls}"><img src="{src}" alt="{e(cap)}" width="{w}" height="{h}" loading="{loading}" decoding="async"><figcaption>{e(cap)}</figcaption></figure>'


# ── shared blocks ───────────────────────────────────────────────────────────
def readout(lang, heading=True):
    c = STATS['counters']
    hist = tr('stat_hist_note', lang).format(v=CATV) if STATS['source']['kind'] == 'historical_catalog' else tr('stat_qual_note', lang)

    def box(stat, label_key, note):
        v = c[stat]['value']
        if v is None:
            return (f'<div data-stat-box class="pending"><span class="value" data-stat="{stat}">—</span>'
                    f'<span class="label">{e(tr(label_key, lang))}</span><span class="state">{e(tr("stat_pending", lang))}. {e(tr("stat_pending_note", lang))}.</span></div>')
        of = f' <small>{e(tr("stat_of", lang).format(n=c[stat]["of"]))}</small>' if c[stat].get('of') else ''
        return (f'<div data-stat-box><span class="value num" data-stat="{stat}">{fmt_int(v, lang)}{of}</span>'
                f'<span class="label">{e(tr(label_key, lang))}</span><span class="state">{e(note)}</span></div>')
    q = c['qualified_producers']['value']
    target = STATS.get('target_producers', 1000)
    width = 0 if q is None else min(100, 100 * q / target)
    ticks = ''.join(f'<span class="tick{" end" if t == target else ""}" style="left:{100 * t / target:.2f}%"><span class="num">{fmt_int(t, lang)}</span></span>' for t in (0, 250, 500, 750, 1000))
    head = f'<div class="readout-head"><h2>{e(tr("counters_title", lang))}</h2></div>' if heading else ''
    return f'''{head}<div class="readout">
{box('qualified_producers', 'stat_qualified', hist)}{box('countries', 'stat_countries', hist)}{box('connectors', 'stat_connectors', hist)}{box('themes', 'stat_themes', hist)}
</div>
<div class="goal"><div class="goal-axis" aria-hidden="true"><span class="track"></span><span class="fill" data-goal-fill style="width:{width:.2f}%"></span>{ticks}</div>
<p><strong>{e(tr('stat_goal', lang))}</strong></p></div>
<p class="fineprint">{e(tr('stat_defs_note', lang).format(defs=fmt_int(c['site_definitions']['value'], lang), conn=fmt_int(c['connectors']['value'], lang)))} {e(tr('stat_generated', lang).format(date=STATS['generated_at'][:10]))}</p>'''


def theme_index(lang, depth=0):
    items = []
    for t in THEMES:
        n = theme_count(t['id'])
        cls = '' if n else ' class="building"'
        cnt = f'<span class="tcount num">{n}</span>' if n else f'<span class="tcount">{e(tr("theme_building", lang))}</span>'
        items.append(f'<li{cls}><a href="{"../" * depth}{fn("theme:" + t["id"], lang)}"><span class="tname">{e(t["label"][lang])}</span>{cnt}</a></li>')
    return '<ul class="theme-index">' + ''.join(items) + '</ul>'


def glossary(lang):
    rows = ''.join(f'<div><dt>{e(term[lang])}</dt><dd>{e(d[lang])}</dd></div>' for term, d in S['gloss'])
    return f'<h2 style="font-size:clamp(1.4rem,2.2vw,1.8rem);margin-bottom:18px">{e(tr("gloss_title", lang))}</h2><dl class="glossary">{rows}</dl>'


def badge(state, lang):
    label = {'impl': tr('st_implemented', lang), 'dev': tr('st_dev', lang), 'planned': tr('st_planned', lang),
             'yes': tr('cmp_included', lang), 'no': tr('cmp_not', lang)}[state]
    return f'<span class="badge {state}">{e(label)}</span>'


PLATFORMS = [('windows_x64', 'Windows', 'x86-64 (Intel / AMD)', False), ('windows_arm64', 'Windows', 'ARM64', True),
             ('linux_x64', 'Linux', 'x86-64 (Intel / AMD)', False), ('linux_arm64', 'Linux', 'ARM64 / AArch64', True),
             ('macos_arm64', 'macOS', 'Apple Silicon (ARM64)', False), ('macos_x64', 'macOS', 'Intel (x86-64)', False)]


def platform_cards(lang, edition):
    out = []
    for key, osname, arch, planned in PLATFORMS:
        k = f'{edition}_{key}'
        st = tr('status_planned', lang) if planned else tr('status_unpublished', lang)
        out.append(f'<article class="platform"><span class="os">{e(osname)}</span><span class="arch">{e(arch)}</span>'
                   f'<span class="status" data-download-status="{k}">{e(st)}</span>'
                   f'<a class="btn btn-secondary btn-small" data-download="{k}" role="link" aria-disabled="true" tabindex="-1">{e(tr("download_soon", lang))}</a></article>')
    return '<div class="platforms">' + ''.join(out) + '</div>'


def compare_table(lang):
    rows = ''.join(f'<tr><td>{e(lbl[lang])}</td><td>{badge(w, lang)}</td><td>{badge(ent, lang)}</td></tr>' for lbl, w, ent in S['cmp_rows'])
    return (f'<div class="table-wrap"><table class="compare"><thead><tr><th>{e(tr("cmp_feature", lang))}</th><th>WysiQ Discover</th><th>WysiQ Enterprise</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div><p class="fineprint">{e(tr("st_legend", lang))}</p>')


def edition_cards(lang):
    return f'''<div class="editions editions-three">
  <article class="edition lead-edition" id="discover"><p class="eyebrow">01 · Discover</p><h3>WysiQ Discover</h3>
   <p>{e(tr('ed_world', lang))}</p><div class="btn-row">{btn(lang, 'world', 'cta_discover')}</div></article>
  <article class="edition" id="enterprise"><p class="eyebrow">02 · Enterprise</p><h3>WysiQ Enterprise</h3>
   <p>{e(tr('ed_enterprise', lang))}</p><div class="btn-row">{btn(lang, 'enterprise', 'cta_enterprise', 'btn-secondary')}</div></article>
  <article class="edition ai-edition" id="expert-ai"><p class="eyebrow">03 · Expert AI</p><h3>WysiQ Expert AI</h3>
   <p class="edition-tag">{e(tr('ed_ai_label', lang))}</p><p>{e(tr('ed_ai', lang))}</p>
   <div class="btn-row">{btn(lang, 'ai', 'cta_ai_option', 'btn-secondary')}</div></article>
 </div>'''


def p_editions(lang):
    return intro('WysiQ', tr('editions_h1', lang), tr('editions_lead', lang)) + f'''
<section class="section"><div class="wrap">
 <div class="section-head"><h2>{e(tr('ed_title', lang))}</h2><p>{e(tr('editions_base', lang))} · {e(tr('editions_ai', lang))}</p></div>
 {edition_cards(lang)}
 <div class="edition-path"><strong>{e(tr('ed_ai_combos', lang))}</strong><p>{e(tr('editions_matrix_ai', lang))}</p></div>
</div></section>
<section class="section band"><div class="wrap">
 <div class="section-head"><h2>{e(tr('editions_table', lang))}</h2></div>{compare_table(lang)}
 <p class="fineprint">{e(tr('editions_footer', lang))}</p>
</div></section>
<section class="section"><div class="wrap">
 <div class="section-head"><h2>{e(tr('nav_guides', lang))}</h2><p>{e(tr('guide_lead', lang))}</p></div>
 <div class="btn-row">{btn(lang, 'guides', 'cta_guides')}{btn(lang, 'downloads', 'nav_download', 'btn-secondary')}</div>
</div></section>'''


# ── pages ───────────────────────────────────────────────────────────────────
def p_home(lang):
    caps = ''.join(f'<div><dt>{e(a[lang])}</dt><dd>{e(b[lang])}</dd></div>' for a, b in S['caps'])
    steps = ''.join(f'<li><h3>{e(a[lang])}</h3><p>{e(b[lang])}</p></li>' for a, b in S['dec_steps'])
    exs = ''.join(f'<article><h3><a href="{fn("examples", lang)}#{x["id"]}">{e(x["title"][lang])}</a></h3><p>{e(x["text"][lang])}</p></article>' for x in S['examples'][:6])
    return f'''
<section class="hero paper"><div class="wrap hero-grid">
 <div>
  <p class="slogan">WysiQ · {e(tr('slogan', lang))}</p>
  <h1>{e(tr('home_h1a', lang))} <span class="l2">{e(tr('home_h1b', lang))}</span></h1>
  <p class="sub">{e(tr('home_sub', lang))}</p>
  <p class="audience">{e(tr('home_audience', lang))}</p>
  <div class="btn-row">{btn(lang, 'world', 'cta_try')}{btn(lang, 'editions', 'cta_editions', 'btn-secondary')}</div>
 </div>
 {figure('assets/world-hero.webp', tr('hero_caption', lang), 1600, 961, loading='eager')}
</div></section>
<span id="data-access"></span><section class="readout-section"><div class="wrap">{readout(lang)}</div></section>
<span id="features"></span><span id="analysis"></span><section class="section band" id="capabilities"><div class="wrap">
 <div class="section-head"><h2>{e(tr('more_title', lang))}</h2><p>{e(tr('more_lead', lang))}</p></div>
 <dl class="caps">{caps}</dl>
 <div class="show"><div class="show-text"><h3>{e(tr('shot_catalog_title', lang))}</h3><p>{e(tr('shot_catalog_text', lang))}</p></div>{figure('assets/world-catalog-window.webp', tr('shot_catalog_cap', lang), 1202, 836)}</div>
 <div class="show flip"><div class="show-text"><h3>{e(tr('shot_polar_title', lang))}</h3><p>{e(tr('shot_polar_text', lang))}</p></div>{figure('assets/world-polar.webp', tr('shot_polar_cap', lang), 1600, 869)}</div>
 <div class="show"><div class="show-text"><h3>{e(tr('shot_rules_title', lang))}</h3><p>{e(tr('shot_rules_text', lang))}</p></div>{figure('assets/world-overlay.webp', tr('shot_rules_cap', lang), 1600, 872)}</div>
 <div class="btn-row">{btn(lang, 'features', 'cta_features', 'btn-secondary')}</div>
</div></section>
<section class="section" id="themes"><div class="wrap">
 <div class="section-head"><h2>{e(tr('themes_title', lang))}</h2><p>{e(tr('themes_lead', lang))}</p></div>
 {theme_index(lang)}
 <div class="btn-row">{btn(lang, 'catalog', 'cta_catalog', 'btn-secondary')}</div>
</div></section>
<span id="parcours"></span><span id="journey"></span><section class="section deep" id="decision"><div class="wrap">
 <div class="section-head"><h2>{e(tr('dec_title', lang))}</h2><p>{e(tr('dec_lead', lang))}</p></div>
 <ol class="steps">{steps}</ol>
 <p style="margin-top:34px"><a href="{fn('decision', lang)}">{e(tr('cta_decision', lang))}</a></p>
</div></section>
<section class="section" id="examples"><div class="wrap">
 <div class="section-head"><h2>{e(tr('ex_title', lang))}</h2><p>{e(tr('ex_lead', lang))}</p></div>
 <div class="ex-list">{exs}</div>
 <div class="btn-row">{btn(lang, 'examples', 'cta_examples', 'btn-secondary')}</div>
</div></section>
<span id="world"></span><section class="section band" id="editions"><div class="wrap">
 <div class="section-head"><h2>{e(tr('ed_title', lang))}</h2></div>
 {edition_cards(lang)}
 <p class="edition-path"><strong>{e(tr('ed_ai_combos', lang))}</strong></p>
 <p style="margin-top:20px"><a href="{fn('editions', lang)}">{e(tr('cta_compare', lang))}</a></p>
</div></section>
<section class="section"><div class="wrap split">
 <div><h2>{e(tr('net_title', lang))}</h2><p style="margin-top:14px" class="muted">{e(tr('net_text', lang))}</p><p style="margin-top:14px"><a href="{fn('ecosystem', lang)}">{e(tr('cta_ecosystem', lang))}</a></p></div>
 <div><h2>{e(tr('ai_title', lang))}</h2><p style="margin-top:14px" class="muted">{e(tr('ai_text', lang))}</p><p style="margin-top:14px"><a href="{fn('ai', lang)}">{e(tr('cta_ai', lang))}</a></p></div>
</div></section>
<span id="help"></span><section class="closing paper"><div class="wrap">
 <h2>{e(tr('end_title', lang))}</h2><p>{e(tr('end_text', lang))}</p>
 <div class="btn-row">{btn(lang, 'world', 'cta_try')}{btn(lang, 'guides', 'cta_guides', 'btn-secondary')}</div>
 <p class="tagline">{e(tr('closing', lang))}</p>
</div></section>'''


def p_world(lang):
    items = ''.join(f'<li>{e(x[lang])}</li>' for x in S['world_items'])
    return intro('WysiQ Discover', tr('world_h1', lang), tr('world_lead', lang)) + f'''
<section class="section"><div class="wrap split">
 <div><h2>{e(tr('world_1000_title', lang))}</h2></div>
 <div><p>{e(tr('world_1000_text', lang))}</p></div>
</div>
<div class="wrap" style="margin-top:44px">{glossary(lang)}</div></section>
<section class="section band" id="catalogue"><div class="wrap">{readout(lang)}<div class="btn-row">{btn(lang, 'catalog', 'cta_catalog', 'btn-secondary')}</div></div></section>
<section class="section" id="contents"><div class="wrap">
 <div class="section-head"><h2>{e(tr('world_contains', lang))}</h2></div>
 <ul class="checklist">{items}</ul>
 <div class="note info" style="margin-top:26px"><p>{e(tr('world_excluded', lang))}</p><p>{e(tr('world_no_ai', lang))}</p></div>
</div></section>
<section class="section band" id="platforms"><div class="wrap">
 <div class="section-head"><h2>{e(tr('platforms_title', lang))}</h2><p>{e(tr('dl_portable', lang))}</p></div>
 {platform_cards(lang, 'discover')}
 <div class="note" style="margin-top:22px"><p>{e(tr('download_notice', lang))}</p><p>{e(tr('world_licence', lang))}</p></div>
</div></section>
<section class="section" id="compare"><div class="wrap">
 <div class="section-head"><h2>{e(tr('cmp_title', lang))}</h2></div>{compare_table(lang)}
 <div class="btn-row">{btn(lang, 'editions', 'cta_compare', 'btn-secondary')}{btn(lang, 'guides', 'cta_guides', 'btn-secondary')}</div>
</div></section>'''


def p_enterprise(lang):
    caps = ''.join(f'<li><h3>{e(t[lang])}</h3>{badge(st, lang)}<p>{e(d[lang])}</p></li>' for t, st, d in S['ent_caps'])
    return intro('WysiQ Enterprise', tr('ent_h1', lang), tr('ent_lead', lang)) + f'''
<section class="section"><div class="wrap split">
 <div><h2>{e(tr('ent_example_title', lang))}</h2></div><div><p style="font-size:1.15rem">{e(tr('ent_example', lang))}</p></div>
</div></section>
<section class="section band"><div class="wrap">
 <div class="section-head"><h2>{e(tr('ent_caps_title', lang))}</h2><p>{e(tr('st_legend', lang))}</p></div>
 <ul class="cap-status">{caps}</ul>
 <div class="note" style="margin-top:24px"><p>{e(tr('ent_avail', lang))}</p></div>
</div></section>
<section class="section"><div class="wrap">
 <div class="section-head"><h2>{e(tr('cmp_title', lang))}</h2></div>{compare_table(lang)}
 <div class="btn-row">{btn(lang, 'editions', 'cta_compare')}{btn(lang, 'downloads', 'cta_downloads', 'btn-secondary')}</div>
</div></section>'''


def p_catalog(lang):
    c = STATS['counters']
    return intro(tr('nav_catalog', lang), tr('cat_h1', lang), tr('cat_lead', lang)) + f'''
<section class="readout-section"><div class="wrap">{readout(lang)}</div></section>
<section class="section band" id="themes"><div class="wrap">
 <div class="section-head"><h2>{e(tr('themes_title', lang))}</h2><p>{e(tr('themes_lead', lang))}</p></div>
 {theme_index(lang)}
</div></section>
<section class="section"><div class="wrap">{glossary(lang)}</div></section>
<section class="section band"><div class="wrap split">
 <div><h2>{e(tr('cat_hist_title', lang))}</h2></div>
 <div><p>{e(tr('cat_hist_text', lang).format(defs=fmt_int(c['site_definitions']['value'], lang), conn=fmt_int(c['connectors']['value'], lang)))}</p>
 <p style="margin-top:12px">{e(tr('cat_templates', lang))} <a href="{fn('store', lang)}">{e(tr('nav_store', lang))}</a></p>
 <p style="margin-top:12px" class="muted">{e(tr('cat_rights', lang))} <a href="{fn('legal', lang)}#producers">{e(tr('nav_producers', lang))}</a></p>
 <p style="margin-top:12px"><a href="{fn('ecosystem', lang)}">{e(tr('cta_ecosystem', lang))}</a></p></div>
</div></section>'''


def p_theme(lang, t):
    tid = t['id']
    provs = sorted((p for p in PROVIDERS if tid in p['themes']), key=lambda p: (-p['connectors'], p['name'].lower()))
    crumbs = f'<p class="crumbs"><a href="{fn("catalog", lang)}">{e(tr("nav_catalog", lang))}</a> / <a href="{fn("catalog", lang)}#themes">{e(tr("th_all", lang))}</a></p>'
    body = intro('', t['label'][lang], '', crumbs)
    body += f'<section class="section"><div class="wrap split"><div><h2>{e(tr("th_scope", lang))}</h2></div><div><p style="font-size:1.15rem">{e(t["scope"][lang])}</p></div></div></section>'
    if tid == 'energy':
        body += f'<section class="section band"><div class="wrap">{figure("assets/world-hero.webp", tr("th_shot_cap", lang), 1600, 961)}<p style="margin-top:18px"><a href="{fn("decision", lang)}">{e(tr("cta_decision", lang))}</a></p></div></section>'
    if provs:
        rows = []
        for p in provs:
            name = e(p['name'])
            topics = f'<span class="topics">{e(p["topics"])}</span>' if p.get('topics') else ''
            site = f'<a href="{e(p["homepage"])}" rel="noopener" >{e(tr("th_visit", lang))}</a>' if p.get('homepage', '').startswith('https://') or p.get('homepage', '').startswith('http://') else ''
            rows.append(f'<tr><td><strong>{name}</strong>{topics}</td><td>{e(p.get("coverage", ""))}</td><td class="n">{p["connectors"]}</td><td>{e(p.get("licence", ""))}</td><td class="link">{site}</td></tr>')
        n = len(provs)
        cnt = tr('th_count1', lang) if n == 1 else tr('th_count', lang).format(n=n)
        body += f'''<section class="section"><div class="wrap">
<div class="section-head"><h2>{e(tr('th_providers', lang))}</h2><p>{e(cnt)}. {e(tr('th_providers_note', lang).format(v=CATV))}</p></div>
<div class="table-wrap"><table><thead><tr><th>{e(tr('th_col_name', lang))}</th><th>{e(tr('th_col_cov', lang))}</th><th>{e(tr('th_col_conn', lang))}</th><th>{e(tr('th_col_lic', lang))}</th><th></th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>
<p class="fineprint">{e(tr('cat_rights', lang))}</p></div></section>'''
    else:
        body += f'<section class="section"><div class="wrap"><div class="note"><p><strong>{e(tr("th_empty_title", lang))}.</strong> {e(tr("th_empty_text", lang))}</p></div></div></section>'
    rel = [x for x in S['examples'] if tid in x['themes']]
    if rel:
        exs = ''.join(f'<article><h3><a href="{fn("examples", lang)}#{x["id"]}">{e(x["title"][lang])}</a></h3><p>{e(x["text"][lang])}</p></article>' for x in rel)
        body += f'<section class="section band"><div class="wrap"><div class="section-head"><h2>{e(tr("th_related", lang))}</h2></div><div class="ex-list">{exs}</div></div></section>'
    body += f'<section class="section"><div class="wrap"><div class="section-head"><h2>{e(tr("th_all", lang))}</h2></div>{theme_index(lang)}</div></section>'
    return body


def p_features(lang):
    groups = ''.join(f'<section><h3>{e(g[lang])}</h3><ul>' + ''.join(f'<li>{e(i[lang])}</li>' for i in items) + '</ul></section>' for g, items in S['feat_groups'])
    names = ['Query', 'Metrics', 'Statistical Tests', 'Identity', 'Signals', 'Area', 'Rules & Vars', 'Scenario']
    mods = ''.join(f'<div><h3>{e(n)}</h3><p>{e(C[lang]["module_desc"][i])}</p></div>' for i, n in enumerate(names))
    caps = ''.join(f'<div><dt>{e(a[lang])}</dt><dd>{e(b[lang])}</dd></div>' for a, b in S['caps'])
    return intro(tr('nav_features', lang), tr('feat_h1', lang), tr('feat_lead', lang)) + f'''
<section class="section"><div class="wrap"><dl class="caps">{caps}</dl></div></section>
<section class="section band"><div class="wrap"><div class="groups">{groups}</div></div></section>
<section class="section"><div class="wrap">
 <div class="section-head"><h2>{e(tr('feat_modules', lang))}</h2><p>{e(tr('feat_manual', lang))} <a href="{fn('docs', lang)}">{e(tr('nav_docs', lang))}</a></p></div>
 <div class="modules">{mods}</div>
 <div class="show"><div class="show-text"><h3>{e(tr('shot_multi_title', lang))}</h3><p>{e(tr('shot_multi_text', lang))}</p></div>{figure('assets/graph_multiseries.webp', tr('shot_multi_cap', lang), 1920, 1153)}</div>
 <div class="show flip"><div class="show-text"><h3>{e(tr('shot_rules_title', lang))}</h3><p>{e(tr('shot_rules_text', lang))}</p></div>{figure('assets/world-overlay.webp', tr('shot_rules_cap', lang), 1600, 872)}</div>
</div></section>
<section class="section deep"><div class="wrap"><div class="section-head"><h2>{e(tr('dec_title', lang))}</h2><p>{e(tr('dec_lead', lang))}</p></div><p><a href="{fn('decision', lang)}">{e(tr('cta_decision', lang))}</a> · <a href="{fn('ai', lang)}">{e(tr('cta_ai', lang))}</a></p></div></section>
<section class="section"><div class="wrap"><div class="section-head"><h2>{e(tr('cmp_title', lang))}</h2></div>{compare_table(lang)}</div></section>'''


def p_decision(lang):
    steps = ''.join(f'<li><h3>{e(a[lang])}</h3><p>{e(b[lang])}</p></li>' for a, b in S['dec_steps'])
    energy = ''.join(f'<p>{e(x[lang])}</p>' for x in S['decp_energy'])
    return intro(tr('decp_title', lang), tr('dec_title', lang), tr('dec_lead', lang)) + f'''
<section class="section"><div class="wrap"><ol class="steps light">{steps}</ol></div></section>
<section class="section band" id="energy"><div class="wrap">
 <div class="section-head"><h2>{e(tr('decp_energy_title', lang))}</h2></div>
 <div class="split"><div class="prose">{energy}<div class="note"><p>{e(tr('decp_note', lang))}</p></div></div>
 <div>{figure('assets/world-overlay.webp', tr('shot_rules_cap', lang), 1600, 872)}<div style="height:22px"></div>{figure('assets/world-polar.webp', tr('decp_polar_cap', lang), 1600, 869)}</div></div>
</div></section>
<section class="closing paper"><div class="wrap"><h2>{e(tr('end_title', lang))}</h2><p>{e(tr('end_text', lang))}</p><div class="btn-row">{btn(lang, 'world', 'cta_try')}{btn(lang, 'examples', 'cta_examples', 'btn-secondary')}</div></div></section>'''


def p_examples(lang):
    arts = []
    for x in S['examples']:
        status = f'<span class="badge {"impl" if x["status"] == "illustrated" else "planned"}">{e(tr("exp_status_illustrated" if x["status"] == "illustrated" else "exp_status_prep", lang))}</span>'
        themes = ''.join(f'<a class="badge theme" href="{fn("theme:" + t, lang)}">{e(THEME_BY_ID[t]["label"][lang])}</a>' for t in x['themes'])
        provs = [PROV_BY_ID[p] for p in x['providers'] if p in PROV_BY_ID]
        plist = '<ul>' + ''.join(f'<li>{e(p["name"])}</li>' for p in provs) + '</ul>' if provs else f'<p class="fineprint">{e(tr("exp_nosource", lang))}</p>'
        visual = ''
        if x['status'] == 'illustrated':
            visual = figure('assets/world-hero.webp', tr('hero_caption', lang), 1600, 961) + f'<p style="margin-top:12px"><a href="{fn("decision", lang)}#energy">{e(tr("cta_decision", lang))}</a></p>'
        arts.append(f'''<article class="example" id="{x['id']}"><div>
<h2>{e(x['title'][lang])}</h2><div class="meta">{status}{themes}</div>
<h3>{e(tr('exp_understand', lang))}</h3><p class="understand">{e(x['text'][lang])}</p>{visual}</div>
<div><h3 style="margin-top:4px">{e(tr('exp_sources', lang))}</h3>{plist}</div></article>''')
    return intro(tr('nav_examples', lang), tr('exp_h1', lang), tr('ex_lead', lang)) + f'''
<section class="section"><div class="wrap"><div class="note info"><p>{e(tr('exp_workspace', lang))}</p></div>{''.join(arts)}</div></section>'''


def p_ai(lang):
    goals = ''.join(f'<li>{e(x[lang])}</li>' for x in S['aip_goals'])
    return intro(tr('aip_title', lang), tr('aip_h1', lang), tr('aip_lead', lang)) + f'''
<section class="section band"><div class="wrap">
 <div class="section-head"><h2>{e(tr('editions_ai', lang))}</h2><p>{e(tr('editions_matrix_ai', lang))}</p></div>
 <div class="edition-path"><strong>{e(tr('ed_ai_combos', lang))}</strong></div>
 <div class="btn-row">{btn(lang, 'editions', 'cta_compare', 'btn-secondary')}</div>
</div></section>
<section class="section"><div class="wrap"><div class="section-head"><h2>{e(tr('aip_goals_title', lang))}</h2><p>{badge('dev', lang)}</p></div><ul class="checklist">{goals}</ul></div></section>
<section class="section band"><div class="wrap split">
 <div><h2>{e(tr('aip_local_title', lang))}</h2><p style="margin-top:14px" class="muted">{e(tr('aip_local', lang))}</p></div>
 <div><h2>{e(tr('aip_limits_title', lang))}</h2><p style="margin-top:14px" class="muted">{e(tr('aip_limits', lang))}</p></div>
</div></section>
<section class="section"><div class="wrap"><div class="note info"><p>{e(tr('world_no_ai', lang))}</p></div><div class="btn-row">{btn(lang, 'world', 'cta_discover')}{btn(lang, 'enterprise', 'cta_enterprise', 'btn-secondary')}</div></div></section>'''


def p_ecosystem(lang):
    chain = ''.join(f'<li><strong>{e(n)}</strong><span>{e(d[lang])}</span></li>' for n, d in S['eco_chain'])
    pr = ''.join(f'<li>{e(x[lang])}</li>' for x in S['eco_principles'])
    chain += '<li><strong>WysiBroker / WysiData</strong><span>MQTT · Kafka · DuckDB / SQL</span></li>'
    return intro('WysiNetData', tr('eco_h1', lang), tr('eco_lead', lang)) + f'''
<section class="section"><div class="wrap"><div class="section-head"><h2>{e(tr('eco_chain_title', lang))}</h2></div><ol class="chain">{chain}</ol>
<p class="fineprint" style="margin-top:18px">{e(tr('net_text', lang))}</p></div></section>
<section class="section band"><div class="wrap"><div class="section-head"><h2>{e(tr('eco_principles_title', lang))}</h2></div><ul class="checklist">{pr}</ul>
<div class="note" style="margin-top:24px"><p>{e(tr('eco_status', lang))}</p></div></div></section>
<section class="readout-section"><div class="wrap">{readout(lang)}</div></section>'''


def p_downloads(lang):
    return intro(tr('nav_download', lang), tr('dl_h1', lang), tr('dl_lead', lang)) + f'''
<section class="section"><div class="wrap">
 <div class="note" style="margin-bottom:34px"><p>{e(tr('download_notice', lang))}</p><p>{e(tr('dl_portable', lang))}</p></div>
 <div class="edition-block" id="discover"><div class="section-head"><h2>WysiQ Discover</h2><p>{e(tr('ed_world', lang))}</p></div>{platform_cards(lang, 'discover')}</div>
 <div class="edition-block" id="enterprise"><div class="section-head"><h2>WysiQ Enterprise</h2><p>{e(tr('ent_avail', lang))}</p></div>{platform_cards(lang, 'enterprise')}</div>
</div></section>
<section class="section"><div class="wrap"><div class="section-head"><h2>WysiQ Expert AI</h2><p>{e(tr('ed_ai', lang))}</p></div>
 <div class="edition-path"><strong>{e(tr('ed_ai_combos', lang))}</strong></div>
 <div class="btn-row">{btn(lang, 'ai', 'cta_ai_option', 'btn-secondary')}</div>
</div></section>
<section class="section band"><div class="wrap split"><div><h2>{e(tr('nav_store', lang))}</h2></div><div><p>{e(tr('dl_templates', lang))}</p><div class="btn-row">{btn(lang, 'store', 'nav_store', 'btn-secondary')}{btn(lang, 'docs', 'nav_docs', 'btn-secondary')}</div></div></div></section>'''


# ── manual (help_source → HTML) ─────────────────────────────────────────────
MANUAL_GROUPS = [
    ('start', ['main_window', 'graph', 'graph_window', 'graph_remote', 'params_window', 'params_globals', 'params_zoom_display', 'params_logs', 'save_dialog_create', 'png_export_dialog']),
    ('data', ['import_files', 'import_check_window', 'table_palette', 'table_layout', 'table_catalog', 'copy_table', 'sort_x', 'live_sources']),
    ('www', ['www_overview', 'www_connection', 'www_connection_test', 'www_connector_wizard', 'www_discover', 'www_download_live', 'www_history', 'www_sdmx_directory']),
    ('query', ['query_params', 'query_catalog', 'params_query', 'series_palette', 'combo_editor', 'var_picker', 'variables_catalog']),
    ('analysis', ['metrics_catalog', 'metric_scope', 'area_palette', 'area_tests', 'area_tests_stats', 'stats_tests_window', 'stats_best_correlation_window', 'stats_notebooks', 'signal_palette', 'pca_workbench', 'query_pca', 'thresholds', 'scenario_palette']),
    ('enterprise', ['db_connections_json', 'sqlassistant']),
]
# All source topics, including edition-specific variants. No inferred translations.
_EXTRA_GROUPS = {
    'ai': ('IA et outils experts (manuel source complet)', 'AI and expert tools (full source manual)', 'KI und Expertenwerkzeuge (vollstaendiges Quellhandbuch)', 'IA y herramientas expertas (manual fuente completo)', 'IA e strumenti esperti (manuale sorgente completo)'),
    'live': ('Actualisation des données et partage', 'Data refresh and sharing', 'Datenaktualisierung und Freigabe', 'Actualización de datos y compartición', 'Aggiornamento dati e condivisione'),
    'other': ('Autres rubriques du manuel complet', 'Other full manual topics', 'Weitere Themen des Vollhandbuchs', 'Otros temas del manual completo', 'Altri argomenti del manuale completo'),
    'standard': ('Manuel Standard (nom dans les sources)', 'Standard manual (source edition name)', 'Standard-Handbuch (Name im Quellcode)', 'Manual Standard (nombre en las fuentes)', 'Manuale Standard (nome nelle fonti)'),
    'free': ('Aide Free (nom dans les sources)', 'Free help (source edition name)', 'Free-Hilfe (Name im Quellcode)', 'Ayuda Free (nombre en las fuentes)', 'Guida Free (nome nelle fonti)'),
}
for g, labels in _EXTRA_GROUPS.items():
    S['doc_groups'][g] = dict(zip(('fr','en','de','es','it'), labels))
    S['guide_category_'+g] = S['doc_groups'][g]
    MANUAL_GROUPS.append((g, []))
_TOPIC_LANGS = {}
def configure_manual_groups(topics):
    _TOPIC_LANGS.clear()
    known = {n for _, ns in MANUAL_GROUPS for n in ns}
    groups = dict(MANUAL_GROUPS)
    for n in sorted(set().union(*(set(v) for v in topics.values()))):
        _TOPIC_LANGS[n] = [l for l in LANGS if n in topics[l]]
        if n in known: continue
        if n.startswith('standard__'): g='standard'
        elif n.startswith('free__'): g='free'
        elif n.startswith(('ai_', 'params_ai', 'expert_', 'ask_ai', 'scan_local_llms', 'prompt_', 'activity_', 'mcp_')): g='ai'
        elif n.startswith(('live_', 'share_', 'telegram_')): g='live'
        elif n.startswith('www_'): g='www'
        elif n in ('datasource','params_db_connection'): g='enterprise'
        elif n in ('query_window','axes_window'): g='query'
        else: g='other'
        groups[g].append(n)

_SEP = re.compile(r'^[\s═━─=\-_*~·•]{3,}$')
_DROP = re.compile(r'^\s*(Screen|Écran|Ecran|Topic|Level|Bildschirm|Pantalla|Schermata)\s*:', re.I)


def _clean(line: str) -> str:
    line = re.sub(r'xiquery[\\/]', '', line)
    return line.replace('XIQUERY', 'WysiQ').replace('XiQuery', 'WysiQ')


_BULLET = re.compile(r'^\s*([•·\-–*]|\d+[.)]|[a-z][.)])\s+')
_DEF = re.compile(r'^([^:\s][^:]{0,38}?)\s?:\s+(\S.*)$')


def _is_heading(line: str) -> bool:
    x = line.strip()
    return (0 < len(x) < 64 and not x.endswith(('.', ',', ';', ':')) and not _BULLET.match(line)
            and not _DEF.match(x) and not line.startswith((' ', '\t')))


def _render_block(b):
    """One blank-line-separated block of help text -> HTML."""
    out = []
    if len(b) > 1 and _is_heading(b[0]) and not b[1].startswith((' ', '\t')) or (len(b) > 1 and _is_heading(b[0]) and _BULLET.match(b[1])):
        out.append(f'<h2>{e(b[0].strip())}</h2>')
        b = b[1:]
    if len(b) == 1 and _is_heading(b[0]):
        return out + [f'<h2>{e(b[0].strip())}</h2>']
    if _BULLET.match(b[0]) and all(_BULLET.match(x) or x.startswith((' ', '\t')) or not x.strip() for x in b):
        items, cur = [], ''
        for x in b:
            if _BULLET.match(x):
                if cur:
                    items.append(cur)
                cur = _BULLET.sub('', x, count=1).strip()
            else:
                cur += ' ' + x.strip()
        items.append(cur)
        tag = 'ol' if re.match(r'^\s*\d+[.)]', b[0]) else 'ul'
        return out + [f'<{tag}>' + ''.join(f'<li>{e(i)}</li>' for i in items) + f'</{tag}>']
    defs = [x for x in b if not x.startswith((' ', '\t')) and _DEF.match(x.strip())]
    if len(b) >= 2 and len(defs) >= max(2, len(b) // 2):
        items = []
        for x in b:
            m = _DEF.match(x.strip()) if not x.startswith((' ', '\t')) else None
            if m:
                items.append([m.group(1), m.group(2)])
            elif items:
                items[-1][1] += ' ' + x.strip()
            else:
                items.append(['', x.strip()])
        return out + ['<ul class="defs">' + ''.join(f'<li><strong>{e(k)}</strong> : {e(v)}</li>' if k else f'<li>{e(v)}</li>' for k, v in items) + '</ul>']
    indented = sum(1 for x in b if x.startswith(('  ', '\t')))
    if b and (indented >= max(2, len(b) // 2) or any(re.search(r'\S {3,}\S', x) for x in b)):
        return out + ['<pre>' + e('\n'.join(b)) + '</pre>']
    return out + (['<p>' + e(' '.join(x.strip() for x in b)) + '</p>'] if b else [])


def manual_parse(text: str):
    lines = [_clean(x.rstrip()) for x in text.replace('\r\n', '\n').split('\n')]
    lines = [x for x in lines if not _DROP.match(x)]
    while lines and not lines[0].strip():
        lines.pop(0)
    banner = []
    if lines and lines[0].strip().upper() == 'WORKSPACE / LIVE':
        # A shared notice is prepended to some topics; the real title follows it.
        i = 1
        while i < len(lines) and lines[i].strip():
            banner.append(lines[i].strip())
            i += 1
        lines = lines[i:]
        while lines and not lines[0].strip():
            lines.pop(0)
    title = lines[0].strip() if lines else ''
    blocks, cur = [], []
    for ln in lines[1:]:
        if ln.strip() and _SEP.match(ln):
            if cur:
                blocks.append(cur)
                cur = []
            continue
        if not ln.strip():
            if cur:
                blocks.append(cur)
                cur = []
        else:
            cur.append(ln)
    if cur:
        blocks.append(cur)
    html = []
    if banner:
        html.append('<div class="note info"><p>' + e(' '.join(banner)) + '</p></div>')
    for b in blocks:
        html.extend(_render_block(b))
    return title, '\n'.join(html)


# Two help files share the same title in every language; the UI window name tells them apart.
TOPIC_HINT = {'query_params': 'Query', 'params_query': 'Params'}


def retired_topic(n):
    n = n.split('__')[-1].lower()
    return n.startswith(('mqtt_', 'local_mqtt', 'live_mqtt', 'iot_', 'ble_', 'ps3_', 'wysibroker', 'sparkplug'))

SCOPE_NOTE = dict(zip(('fr','en','de','es','it'), (
    'Les références historiques à MQTT, IoT et WysiBroker dans ce manuel source ne décrivent pas des fonctions des nouvelles éditions WysiQ. Le transport relève de WysiBroker ; WysiQ conserve l’analyse et l’actualisation des données.',
    'Historical references to MQTT, IoT and WysiBroker in this source manual do not describe features of the new WysiQ editions. WysiBroker handles transport; WysiQ retains analysis and data refresh.',
    'Historische Verweise auf MQTT, IoT und WysiBroker in diesem Quellhandbuch sind keine Funktionen der neuen WysiQ-Editionen. WysiBroker übernimmt den Transport; WysiQ behält Analyse und Datenaktualisierung.',
    'Las referencias históricas a MQTT, IoT y WysiBroker en este manual no describen funciones de las nuevas ediciones WysiQ. WysiBroker gestiona el transporte; WysiQ conserva el análisis y la actualización de datos.',
    'I riferimenti storici a MQTT, IoT e WysiBroker in questo manuale non descrivono funzioni delle nuove edizioni WysiQ. WysiBroker gestisce il trasporto; WysiQ mantiene analisi e aggiornamento dei dati.')))

def manual_topics():
    out = {}
    for lang in LANGS:
        out[lang] = {}
        for f in sorted((TOOLS / 'help_source' / lang).glob('*.txt')):
            if retired_topic(f.stem):
                continue
            text = f.read_text(encoding='utf-8-sig')
            title, _ = manual_parse(text)
            title = title or f.stem
            if f.stem in TOPIC_HINT:
                title = f'{title} ({TOPIC_HINT[f.stem]})'
            html = '<pre class="manual-source-text" style="white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.55;font-family:inherit;font-size:1rem">' + e(text) + '</pre>'
            if re.search(r'\b(?:MQTT|IoT|WysiBroker|Sparkplug)\b', text, re.I):
                html = '<div class="note info"><p>' + e(SCOPE_NOTE[lang]) + '</p></div>' + html
            out[lang][f.stem] = (title, html)
    return out


def p_manual(lang, topic, title, html, gkey):
    crumbs = f'<p class="crumbs"><a href="../../../{fn("guides", lang)}">{e(tr("nav_guides", lang))}</a> / {e(S["doc_groups"][gkey][lang])}</p>'
    return intro(tr("manual_note", lang), title, "", crumbs).replace('class="intro paper"', 'class="intro paper manual-h1"') + f'<section class="section"><div class="wrap"><article class="prose">{html}</article><p style="margin-top:34px"><a href="../../../{fn("guides", lang)}#all-guides">{e(tr("nav_guides", lang))}</a></p></div></section>'


def p_docs(lang, topics):
    secs = []
    for gkey, names in MANUAL_GROUPS:
        lis = ''.join(f'<li><a href="{fn("manual:" + n, lang)}">{e(topics[lang][n][0])}</a></li>' for n in names if n in topics[lang])
        secs.append(f'<section><h3>{e(S["doc_groups"][gkey][lang])}</h3><ul>{lis}</ul></section>')
    res = ''.join(f'<li><a href="{path.format(lang=lang)}">{e(lbl[lang])}</a></li>' for path, lbl in S['doc_res'] if (ROOT / path.format(lang=lang)).exists())
    res += ''.join(f'<li><a href="{fn(k, lang)}">{e(tr(lbl, lang))}</a></li>' for k, lbl in [('changes', 'nav_changes'), ('papers', 'nav_papers'), ('videos', 'nav_videos'), ('benchmarks', 'nav_bench'), ('store', 'nav_store')])
    return intro(tr('nav_docs', lang), tr('doc_h1', lang), tr('doc_lead', lang)) + f'''
<section class="section band"><div class="wrap"><div class="btn-row">{btn(lang, 'guides', 'cta_guides')}</div></div></section>
<section class="section" id="manual"><div class="wrap"><div class="section-head"><h2>{e(tr('doc_manual', lang))}</h2></div><div class="manual-index">{''.join(secs)}</div></div></section>
<section class="section band"><div class="wrap"><div class="groups"><section><h3>{e(tr('doc_more', lang))}</h3><ul>{res}</ul></section></div></div></section>'''


GUIDE_HIGHLIGHTS = ['main_window', 'import_files', 'www_connection', 'graph_window',
                    'area_palette', 'scenario_palette']


def p_guides(lang, topics):
    idx = GUIDE_LANGS.index(lang)
    highlights = []
    for slug, *titles in GUIDES:
        edition = 'Enterprise' if slug == 'db-connections' else 'Discover / Enterprise'
        highlights.append(f'<a class="guide-feature" href="docs/guides/{slug}/index.html" hreflang="en">'
                          f'<span class="guide-feature-label">{edition} · EN</span>'
                          f'<strong>{e(titles[idx])}</strong><span aria-hidden="true">↗</span></a>')
    sections = []
    total = 0
    for gkey, names in MANUAL_GROUPS:
        links = []
        for topic in names:
            if topic not in topics[lang]:
                continue
            total += 1
            name, _ = topics[lang][topic]
            links.append(f'<li data-guide-item data-search="{e(name + " " + topic + " " + gkey)}">'
                         f'<a href="{fn("manual:" + topic, lang)}">{e(name)}</a></li>')
        if links:
            info = f'<p class="guide-note">{e(tr("guide_edition_hint", lang))}</p>' if gkey == 'enterprise' else ''
            sections.append(f'<section class="guide-module" data-guide-group><h3>{e(tr("guide_category_" + gkey, lang))}</h3>'
                            f'{info}<ul>{"".join(links)}</ul></section>')
    return intro('WysiQ', tr('guide_h1', lang), tr('guide_lead', lang)) + f'''
<section class="section"><div class="wrap">
 <div class="section-head"><h2>{e(GUIDE_HEAD[idx])}</h2><p>{e(GUIDE_INTRO[idx])}</p></div>
 <div class="guide-highlights">{''.join(highlights)}</div>
</div></section>
<section class="section band" id="all-guides"><div class="wrap">
 <div class="section-head"><h2>{e(tr('guide_full', lang))}</h2><p id="guide-count" aria-live="polite">{total}{e(tr('guide_count_suffix', lang))}</p></div>
 <label class="guide-search-label" for="guide-search">{e(tr('guide_search', lang))}</label>
 <input id="guide-search" type="search" autocomplete="off" placeholder="{e(tr('guide_search', lang))}" aria-controls="guide-directory">
 <div class="guide-directory" id="guide-directory">{''.join(sections)}</div>
 <p id="guide-empty" class="guide-empty" hidden>{e(tr('guide_empty', lang))}</p>
 <div class="note info" style="margin-top:28px"><p>{e(tr('guide_note', lang))}</p><p>{e(tr('guide_expert_hint', lang))}</p></div>
 <div class="btn-row">{btn(lang, 'docs', 'guide_more', 'btn-secondary')}</div>
</div></section>'''


# ── kept pages (store, changes, papers, videos, benchmarks) ─────────────────
REGIONS = {'fr': {'fr': 'France', 'en': 'France', 'de': 'Frankreich', 'es': 'Francia', 'it': 'Francia'},
           'eu': {'fr': 'Europe', 'en': 'Europe', 'de': 'Europa', 'es': 'Europa', 'it': 'Europa'},
           'us': {'fr': 'États-Unis', 'en': 'United States', 'de': 'USA', 'es': 'Estados Unidos', 'it': 'Stati Uniti'},
           'global': {'fr': 'Monde', 'en': 'Global', 'de': 'Weltweit', 'es': 'Global', 'it': 'Globale'}}
SECTORS = {'energy': {'fr': 'Énergie', 'en': 'Energy', 'de': 'Energie', 'es': 'Energía', 'it': 'Energia'},
           'weather': {'fr': 'Météo / climat', 'en': 'Weather / Climate', 'de': 'Wetter / Klima', 'es': 'Meteorología / clima', 'it': 'Meteo / clima'},
           'economy': {'fr': 'Économie', 'en': 'Economy', 'de': 'Wirtschaft', 'es': 'Economía', 'it': 'Economia'},
           'pensions': {'fr': 'Retraites', 'en': 'Pensions', 'de': 'Renten', 'es': 'Pensiones', 'it': 'Pensioni'},
           'environment': {'fr': 'Environnement', 'en': 'Environment', 'de': 'Umwelt', 'es': 'Medioambiente', 'it': 'Ambiente'},
           'finance': {'fr': 'Finance', 'en': 'Finance', 'de': 'Finanzen', 'es': 'Finanzas', 'it': 'Finanza'},
           'science': {'fr': 'Sciences', 'en': 'Science', 'de': 'Wissenschaft', 'es': 'Ciencia', 'it': 'Scienza'}}
PROVIDER_REGION = {'odre_eco2mix': 'fr', 'entsoe': 'eu', 'open_meteo': 'global', 'nasa_power': 'us', 'insee': 'fr', 'eurostat': 'eu',
                   'cnav_pensions': 'fr', 'drees_pensions': 'fr', 'usgs_earthquakes': 'us', 'frankfurter_fx': 'eu', 'owid': 'global',
                   'hubeau_hydrometry': 'fr', 'world_bank': 'global', 'noaa_space_weather': 'us'}
CATEGORY_SECTOR = {'Energy': 'energy', 'Weather': 'weather', 'Economy': 'economy', 'Pensions': 'pensions', 'Environment': 'environment', 'Finance': 'finance', 'Science': 'science'}
PACK_LABEL = {'france': REGIONS['fr'], 'europe': REGIONS['eu'], 'usa': REGIONS['us'], 'world': REGIONS['global'],
              'energy': SECTORS['energy'], 'economy': SECTORS['economy'], 'environment': SECTORS['environment'], 'pensions': SECTORS['pensions']}


def store_data():
    items = load_json('data/www-addons.json')['items']
    for it in items:
        if hashlib.sha256((ROOT / it['path']).read_bytes()).hexdigest() != it['sha256']:
            raise SystemExit('Checksum mismatch: ' + it['path'])
    packs = load_json('data/store-packs.json')['packs']
    for p in packs:
        f = ROOT / p['path']
        if not f.exists() or hashlib.sha256(f.read_bytes()).hexdigest() != p['sha256']:
            raise SystemExit('Pack missing or changed: ' + p['path'])
    return items, packs


def p_store(lang, items, packs):
    t = C[lang]
    ph = ''.join(f'<article class="tpl"><span class="prov">{p["count"]} JSON</span><h3>{e(PACK_LABEL[p["id"]][lang])}</h3><a class="btn btn-secondary btn-small" href="{e(p["path"])}" download>{e(t["store_pack"])}</a></article>' for p in packs)
    oreg = ''.join(f'<option value="{k}">{e(v[lang])}</option>' for k, v in REGIONS.items())
    osec = ''.join(f'<option value="{k}">{e(v[lang])}</option>' for k, v in SECTORS.items())
    cards = []
    colon = '\u202f: ' if lang == 'fr' else ': '
    for x in items:
        reg, sec = PROVIDER_REGION[x['provider']], CATEGORY_SECTOR[x['category_en']]
        name = x['name_fr'] if lang == 'fr' else x['name_en']
        srch = ' '.join([x['provider'], x['resource'], x['name_en'], x['name_fr'], REGIONS[reg][lang], SECTORS[sec][lang]])
        cards.append(f'<article class="tpl" data-region="{reg}" data-sector="{sec}" data-search="{e(srch)}"><span class="prov">{e(x["provider"])}</span><h3>{e(name)}</h3>'
                     f'<span class="meta">{e(t["store_country"])}{colon}{e(REGIONS[reg][lang])} | {e(t["store_sectorlabel"])}{colon}{e(SECTORS[sec][lang])}</span>'
                     f'<a class="btn btn-secondary btn-small" download href="{e(x["path"])}">{e(t["store_download"])}</a></article>')
    return intro(tr('nav_catalog', lang), tr('store_h1', lang), tr('store_lead', lang)) + f'''
<section class="section"><div class="wrap"><div class="note"><p>{e(tr('store_qualify', lang))}</p></div>
<div class="section-head" style="margin-top:40px"><h2>{e(t['store_packs_title'])}</h2><p>{e(t['store_import'])}</p></div><div class="tpl-grid">{ph}</div></div></section>
<section class="section band"><div class="wrap"><div class="section-head"><h2>{e(t['store_browse'])}</h2></div>
<div class="filters"><label class="visually-hidden" for="tpl-search" hidden>{e(t['store_search'])}</label><input id="tpl-search" type="search" autocomplete="off" placeholder="{e(t['store_search'])}" aria-label="{e(t['store_search'])}">
<select id="tpl-region" aria-label="{e(t['store_region'])}"><option value="all">{e(t['store_region'])}</option>{oreg}</select>
<select id="tpl-sector" aria-label="{e(t['store_sector'])}"><option value="all">{e(t['store_sector'])}</option>{osec}</select></div>
<p class="fineprint" aria-live="polite" id="tpl-count">{len(items)} {e(t['store_results'])}</p>
<div class="tpl-grid" style="margin-top:16px">{''.join(cards)}</div><p class="empty-state" id="tpl-empty" hidden>{e(t['store_no'])}</p>
<p style="margin-top:28px"><a href="{fn('catalog', lang)}">{e(tr('cta_catalog', lang))}</a></p></div></section>'''


def p_changes(lang, releases):
    t = C[lang]
    opts = ''.join(f'<option value="{e(r["version"])}">{e(r["version"])}</option>' for r in releases)
    blocks, cnt = [], 0
    for r in releases:
        rows = []
        for typ, cat, frtxt, entxt, *_ in r['items']:
            if any(w in (frtxt + ' ' + entxt).casefold() for w in ('standard', 'free /', 'expert /', 'enterprise', 'lite /')):
                continue
            txt = frtxt if lang == 'fr' else entxt
            kind = t['changes_fix'] if typ == 'Fix' else t['changes_improvement']
            rows.append(f'<li data-change-type="{e(typ)}"><span class="kind{" fix" if typ == "Fix" else ""}">{e(kind)}</span><span class="category">{e(cat)}</span><span>{e(txt)}</span></li>')
            cnt += 1
        note = ' (provisional)' if r['certainty'] != 'source' else ''
        title = t['release_113_title'] if r['version'] == '1.1.3' else (r['fr'] if lang == 'fr' else r['en'])
        blocks.append(f'<section class="release" data-version="{e(r["version"])}"><div class="release-head"><h2>WysiQ {e(r["version"])}</h2><small>{e(r["date"])}{note}. {e(title)}</small></div><ul class="release-list">{"".join(rows)}</ul></section>')
    fallback = '' if lang in ('fr', 'en') else '<p class="fineprint">Historical detailed release-note descriptions remain in English while localization is being completed.</p>'
    return intro(tr('nav_changes', lang), t['changes_title'], t['changes_lead']) + f'''
<section class="section"><div class="wrap"><div class="note"><p>{e(t['changes_note'])}</p></div>{fallback}
<div class="filters"><select id="change-version" aria-label="{e(t['changes_filter'])}"><option value="all">{e(t['changes_filter'])}</option>{opts}</select>
<select id="change-type" aria-label="{e(t['changes_alltypes'])}"><option value="all">{e(t['changes_alltypes'])}</option><option value="Fix">{e(t['changes_fix'])}</option><option value="Improvement">{e(t['changes_improvement'])}</option></select></div>
<p class="fineprint" aria-live="polite" id="change-count">{cnt} {e(t['changes_count'])}</p>{''.join(blocks)}</div></section>'''


def p_papers(lang):
    return intro(tr('nav_papers', lang), tr('pap_h1', lang), tr('pap_lead', lang)) + f'''
<section class="section"><div class="wrap"><div class="editions">
<article class="edition lead-edition"><h3>{e(tr('decp_title', lang))}</h3><p>{e(tr('dec_lead', lang))}</p><div class="btn-row">{btn(lang, 'decision', 'nav_decision')}</div></article>
<article class="edition"><span class="badge planned">{e(tr('pap_inprep', lang))}</span><h3 style="margin-top:12px">WysiQ Discover / Enterprise / Expert AI</h3><p>{e(tr('pap_next', lang))}</p></article>
</div></div></section>'''


def p_videos(lang):
    t = C[lang]
    return intro(tr('nav_videos', lang), t['bench_video'], t['benchmark_lead']) + f'''
<section class="section"><div class="wrap"><div class="note"><p>{e(t['bench_noresults'])}</p></div><div id="videos" style="margin-top:30px"></div>
<div class="btn-row">{btn(lang, 'benchmarks', 'nav_bench', 'btn-secondary')}</div></div></section>'''


def p_bench(lang):
    t = C[lang]
    stats = ''.join(f'<div><strong>{n}</strong><span>{e(l)}</span></div>' for n, l in [('14', t['bench_years']), ('250k', t['bench_dates']), ('2.5M', t['bench_values'])])
    vids = ''.join(f'<li><h3>{e(title)}</h3><p>{e(t["bench_descriptions"][i])}</p></li>' for i, title in enumerate(t['bench_slots']))
    rules = ''.join(f'<li>{e(r)}</li>' for r in t['bench_rules'])
    return intro(tr('nav_bench', lang), t['benchmark_title'], t['benchmark_lead']) + f'''
<section class="section"><div class="wrap"><div class="section-head"><h2>{e(t['bench_spec'])}</h2><p>{e(t['bench_warning'])}</p></div><div class="metrics">{stats}</div>
<div class="note"><p>{e(t['bench_noresults'])}</p></div></div></section>
<section class="section band"><div class="wrap"><div class="section-head"><h2>{e(t['bench_video'])}</h2></div><ol class="steps light">{vids}</ol></div></section>
<section class="section"><div class="wrap"><div class="section-head"><h2>{e(t['bench_protocol'])}</h2></div><ul class="checklist">{rules}</ul>
<div class="btn-row">{btn(lang, 'videos', 'nav_videos', 'btn-secondary')}</div></div></section>'''


def p_legal(lang):
    cfg = load_json('site-config.json')
    pub = cfg.get('publisher') or {}
    if pub.get('name'):
        lines = [pub.get('name'), pub.get('address'), pub.get('contact'), pub.get('registration')]
        publisher = '<p>' + '<br>'.join(e(x) for x in lines if x) + '</p>'
    else:
        publisher = f'<p>{e(tr("leg_publisher_pending", lang))}</p>'
    rows = ''.join(
        f'<tr><td><strong>{e(p["name"])}</strong></td><td>{e(p.get("licence", ""))}</td><td>' +
        (f'<a href="{e(p["homepage"])}" rel="noopener">{e(re.sub(r"^https?://(www[.])?", "", p["homepage"]).rstrip("/"))}</a>' if p.get('homepage', '').startswith(('https://', 'http://')) else '') +
        '</td></tr>' for p in sorted(PROVIDERS, key=lambda p: p['name'].lower()))
    return intro(tr('footer_info', lang), tr('leg_h1', lang), '') + f'''
<section class="section"><div class="wrap split">
 <div><h2>{e(tr('leg_publisher', lang))}</h2><div style="margin-top:12px">{publisher}</div>
  <h2 style="margin-top:34px">{e(tr('leg_hosting', lang))}</h2><p style="margin-top:12px">{e(tr('leg_hosting_text', lang))}</p>
  <p style="margin-top:12px" class="muted">{e(tr('footer_domains', lang))}</p></div>
 <div><h2>{e(tr('leg_software', lang))}</h2><p style="margin-top:12px">{e(tr('leg_software_text', lang))}</p>
  <h2 style="margin-top:34px">{e(tr('leg_privacy', lang))}</h2><p style="margin-top:12px">{e(tr('leg_privacy_text', lang))}</p>
  <p style="margin-top:12px" class="muted">{e(tr('leg_fonts', lang))}</p></div>
</div></section>
<section class="section band" id="producers"><div class="wrap">
 <div class="section-head"><h2>{e(tr('nav_producers', lang))}</h2><p>{e(tr('leg_producers_text', lang))}</p></div>
 <div class="table-wrap"><table><thead><tr><th>{e(tr('th_col_name', lang))}</th><th>{e(tr('th_col_lic', lang))}</th><th>{e(tr('th_visit', lang))}</th></tr></thead><tbody>{rows}</tbody></table></div>
 <p class="fineprint">{e(tr('th_providers_note', lang).format(v=CATV))}</p>
</div></section>'''


# ── redirects, index, sitemap, config ───────────────────────────────────────
def redirect(path, target, lang):
    html = f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="robots" content="noindex,follow">
<link rel="canonical" href="{e(PUBLIC_BASE + target)}"><meta http-equiv="refresh" content="0;url={e(target)}"><title>WysiQ</title></head>
<body><p><a href="{e(target)}">WysiQ</a></p></body></html>'''
    (ROOT / path).write_text(html, encoding='utf8')


def write(rel, html):
    f = ROOT / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html, encoding='utf8')


def do_index():
    links = ' | '.join(f'<a href="{fn("home", l)}" lang="{l}">{e(tr("langname", l))}</a>' for l in LANGS)
    html = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>WysiQ — The world generates data. WysiQ helps you understand it.</title>
<meta name="description" content="Discover, explore and simulate data with WysiQ Discover. Connect remote databases with Enterprise and extend your analysis with Expert AI.">
<link rel="icon" href="assets/favicon.ico">
<script>(function(){var l=navigator.languages||[navigator.language||"en"],c=["fr","en","de","es","it"],k="en";for(var i=0;i<l.length;i++){var x=String(l[i]).split("-")[0].toLowerCase();if(c.indexOf(x)>=0){k=x;break}}location.replace(k+".html"+location.search+location.hash)})();</script>
<noscript><meta http-equiv="refresh" content="0;url=en.html"></noscript>
<style>body{background:#f4f7f9;color:#13212d;font:1.1rem/1.6 system-ui,sans-serif;margin:14vh auto;padding:20px;max-width:640px}a{color:#123f8c}</style></head>
<body><h1>WysiQ</h1><p>The world generates data. WysiQ helps you understand it.</p><p>''' + links + '</p></body></html>'
    write('index.html', html)


def do_config():
    f = ROOT / 'site-config.json'
    cfg = json.loads(f.read_text(encoding='utf8'))
    dl = cfg.get('downloads', {})
    # Preserve a previously verified World release when migrating to Discover.
    # Never activate a link merely by renaming it.
    for key, _, _, _ in PLATFORMS:
        legacy = f'world_{key}'
        current = f'discover_{key}'
        if current not in dl and legacy in dl:
            dl[current] = dict(dl[legacy])
        dl.pop(legacy, None)
    for ed in ('discover', 'enterprise'):
        for key, _, _, planned in PLATFORMS:
            k = f'{ed}_{key}'
            if dl.get(k, {}).get('status') != 'published':
                dl[k] = {'version': '', 'status': 'planned' if planned else 'unpublished', 'url': '', 'sha256': '', 'size': '', 'published_at': ''}
    cfg['downloads'] = dl
    cfg['product_name'] = 'WysiQ Discover / WysiQ Enterprise / WysiQ Expert AI (optional)'
    cfg['editions'] = {'base': ['discover', 'enterprise'], 'optional_extension': 'expert_ai',
                       'expert_ai_compatible_with': ['discover', 'enterprise'], 'expert_ai_status': 'in_development'}
    cfg['public_base'] = PUBLIC_BASE
    cfg['site_revision'] = LASTMOD
    cfg.setdefault('publisher', {'name': '', 'address': '', 'contact': '', 'registration': ''})
    cfg['release_policy'] = 'No executable supplied; every link stays disabled until status=published with an https URL and a full SHA-256.'
    f.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + '\n', encoding='utf8')


def do_sitemap(keys):
    import xml.sax.saxutils as sx
    ent = []
    for k in keys:
        for l in (_TOPIC_LANGS.get(k[7:], LANGS) if k.startswith('manual:') else LANGS):
            alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{ll}" href="{sx.escape(PUBLIC_BASE + fn(k, ll))}"/>' for ll in (_TOPIC_LANGS.get(k[7:], LANGS) if k.startswith('manual:') else LANGS))
            ent.append(f'<url><loc>{sx.escape(PUBLIC_BASE + fn(k, l))}</loc><lastmod>{LASTMOD}</lastmod>{alts}</url>')
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(ent) + '\n</urlset>\n'
    write('sitemap.xml', xml)
    write('robots.txt', 'User-agent: *\nAllow: /\nSitemap: ' + PUBLIC_BASE + 'sitemap.xml\n')


def refresh_legacy_help(topics):
    # Keep historical paths working without serving obsolete duplicate manuals.
    for lang in LANGS:
        folder = ROOT / 'help' / lang
        for f in folder.glob('*.html'):
            topic = f.stem
            target = fn('manual:' + topic, lang) if topic in topics[lang] else fn('docs', lang)
            relative = '../../' + target
            write(f'help/{lang}/{f.name}', f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="robots" content="noindex,follow"><link rel="canonical" href="{e(PUBLIC_BASE + target)}"><meta http-equiv="refresh" content="0;url={e(relative)}"><title>WysiQ</title></head><body><a href="{e(relative)}">WysiQ</a></body></html>')
        target = fn('docs', lang)
        write(f'help/index-{lang}.html', f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=../{e(target)}"><link rel="canonical" href="{e(PUBLIC_BASE + target)}"><title>WysiQ</title></head><body><a href="../{e(target)}">WysiQ</a></body></html>')


def build():
    items, packs = store_data()
    releases = load_json('data/release-history.json')['releases']
    topics = manual_topics()
    configure_manual_groups(topics)
    do_config()
    do_index()
    keys = []
    for lang in LANGS:
        pages = [
            ('home', tr('home_title', lang), tr('home_sub', lang), p_home(lang), 'home'),
            ('world', tr('world_title', lang), tr('world_lead', lang), p_world(lang), 'editions'),
            ('enterprise', tr('ent_title', lang), tr('ent_lead', lang), p_enterprise(lang), 'editions'),
            ('editions', tr('nav_editions', lang) + ' — WysiQ', tr('editions_lead', lang), p_editions(lang), 'editions'),
            ('catalog', tr('cat_title', lang), tr('cat_lead', lang), p_catalog(lang), 'catalog'),
            ('features', tr('feat_title', lang), tr('feat_lead', lang), p_features(lang), 'features'),
            ('examples', tr('nav_examples', lang) + ' — WysiQ', tr('ex_lead', lang), p_examples(lang), 'examples'),
            ('docs', tr('doc_title', lang), tr('doc_lead', lang), p_docs(lang, topics), 'guides'),
            ('guides', tr('guide_title', lang), tr('guide_lead', lang), p_guides(lang, topics), 'guides'),
            ('downloads', tr('dl_title', lang), tr('dl_lead', lang), p_downloads(lang), 'downloads'),
            ('decision', tr('decp_title', lang) + ' — WysiQ', tr('dec_lead', lang), p_decision(lang), None),
            ('ai', tr('aip_title', lang) + ' — WysiQ', tr('aip_lead', lang), p_ai(lang), 'editions'),
            ('ecosystem', tr('eco_title', lang) + ' — WysiQ', tr('eco_lead', lang), p_ecosystem(lang), 'catalog'),
            ('legal', tr('leg_h1', lang) + ' — WysiQ', tr('leg_privacy_text', lang), p_legal(lang), None),
            ('store', tr('nav_store', lang) + ' — WysiQ', tr('store_lead', lang), p_store(lang, items, packs), 'catalog'),
            ('changes', C[lang]['changes_title'] + ' — WysiQ', C[lang]['changes_lead'], p_changes(lang, releases), 'guides'),
            ('papers', tr('pap_h1', lang) + ' — WysiQ', tr('pap_lead', lang), p_papers(lang), 'guides'),
            ('videos', tr('nav_videos', lang) + ' — WysiQ', C[lang]['benchmark_lead'], p_videos(lang), 'guides'),
            ('benchmarks', C[lang]['benchmark_title'] + ' — WysiQ', C[lang]['benchmark_lead'], p_bench(lang), 'guides'),
        ]
        for key, title, desc, body, active in pages:
            write(fn(key, lang), shell(lang, key, title, desc, body, active=active))
        for t in THEMES:
            k = 'theme:' + t['id']
            write(fn(k, lang), shell(lang, k, t['label'][lang] + ' — ' + tr('nav_catalog', lang) + ' WysiQ', t['scope'][lang], p_theme(lang, t), active='catalog'))
        for gkey, names in MANUAL_GROUPS:
            for n in names:
                if n not in topics[lang]:
                    continue
                title, html = topics[lang][n]
                k = 'manual:' + n
                write(fn(k, lang), shell(lang, k, title + ' — WysiQ', title, p_manual(lang, n, title, html, gkey), active='guides', depth=3))
        # legacy URLs kept alive
        redirect(f'world-{lang}.html', fn('world', lang), lang)
        redirect(f'versions-{lang}.html', fn('editions', lang), lang)
        redirect(f'connectors-{lang}.html', fn('catalog', lang), lang)
        redirect(f'vision-{lang}.html', fn('decision', lang), lang)
    keys = list(SLUG) + ['theme:' + t['id'] for t in THEMES] + ['manual:' + n for _, ns in MANUAL_GROUPS for n in ns if any(n in topics[l] for l in LANGS)]
    refresh_legacy_help(topics)
    do_sitemap(keys)
    n_manual = sum(1 for k in keys if k.startswith('manual:'))
    print(f'{sum(len(_TOPIC_LANGS.get(k[7:], LANGS)) if k.startswith("manual:") else len(LANGS) for k in keys)} pages = ({len(SLUG)} sections + {len(THEMES)} themes + {n_manual} manual topics) x {len(LANGS)} languages, plus redirects; base {PUBLIC_BASE}')


if __name__ == '__main__':
    build()
