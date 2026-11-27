#!/usr/bin/env python3
"""Build the WysiQ public platform site with World as the sole presented version.

Usage from repository root: python site-tools/build_world_site.py
For launch on www.wysiq.net (after DNS + GitHub Pages configured):
    WYSIQ_PUBLIC_BASE=https://www.wysiq.net/ python site-tools/build_world_site.py

No product executable and no secret are generated. Older documentation stays intact.
The homepage covers the WysiQ data-access platform; Versions exposes World only.
"""
from __future__ import annotations
import hashlib
from html import escape
import json
import os
from pathlib import Path
from urllib.parse import urljoin
from zipfile import ZipFile, ZIP_DEFLATED

from world_content import C
from world_only_content import apply_world_only_content
apply_world_only_content(C)

ROOT = Path(__file__).resolve().parent.parent
LANGS = ['fr', 'en', 'de', 'es', 'it']
PUBLIC_BASE = os.environ.get('WYSIQ_PUBLIC_BASE', 'https://wysiq-org.github.io/wysiq-site/').strip().rstrip('/') + '/'
SITE_HOST = 'www.wysiq.net'

FILE_SLUGS = {
    'home': '{lang}.html',
    'versions': 'versions-{lang}.html',
    'store': 'store-{lang}.html',
    'downloads': 'downloads-{lang}.html',
    'benchmarks': 'benchmarks-{lang}.html',
    'changes': 'changes-{lang}.html',
    'videos': 'videos-{lang}.html',
    'papers': 'papers-{lang}.html',
    'vision': 'vision-{lang}.html',
    'help': 'help-{lang}.html',
}


def filename(page: str, lang: str):
    return FILE_SLUGS[page].format(lang=lang)


def e(v):
    return escape(str(v), quote=True)


def link(page: str, lang: str, text: str, css: str = ''):
    return f'<a class="{css}" href="{filename(page, lang)}">{e(text)}</a>'


def image(rel: str, alt: str, *, cls='', loading='lazy', w=None, h=None):
    size = (f' width="{w}"' if w else '') + (f' height="{h}"' if h else '')
    return f'<img class="{e(cls)}" src="{e(rel)}" alt="{e(alt)}" loading="{loading}" decoding="async"{size}>'


def page(lang: str, key: str, title: str, desc: str, main: str, active: str = 'home') -> str:
    t = C[lang]
    url = PUBLIC_BASE + filename(key, lang)
    langs = '\n'.join(f'<link rel="alternate" hreflang="{ll}" href="{e(PUBLIC_BASE + filename(key,ll))}">' for ll in LANGS)
    lang_links = ''.join(f'<a href="{filename(key,ll)}" lang="{ll}"' + (' aria-current="true"' if ll == lang else '') + f'>{C[ll]["langname"]}</a>' for ll in LANGS)
    navs = [('home','nav_explore'),('versions','nav_versions'),('store','nav_store'),('benchmarks','nav_bench'),('changes','nav_changes')]
    nav = ''.join(f'<a href="{filename(pg,lang)}"' + (' aria-current="page"' if pg == active else '') + f'>{e(t[name])}</a>' for pg,name in navs)
    main_nav = nav + f'<a href="{filename("help",lang)}">{e(t["nav_docs"])}</a>'
    mobile_nav = ''.join(f'<a href="{filename(pg,lang)}">{e(t[name])}</a>' for pg,name in navs) + f'<a href="{filename("help",lang)}">{e(t["nav_docs"])}</a><a href="{filename("downloads",lang)}">{e(t["nav_download"])}</a>'
    d = {'@context':'https://schema.org','@type':'WebSite','name':'WysiQ','url':PUBLIC_BASE,'inLanguage':LANGS,
         'description': 'Data access, scientific exploration, analytics and scenario simulation'}
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} — WysiQ</title>
<meta name="description" content="{e(desc)}"><meta name="theme-color" content="#07131c">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{e(url)}">
{langs}
<link rel="alternate" hreflang="x-default" href="{e(PUBLIC_BASE + 'index.html')}">
<meta property="og:type" content="website"><meta property="og:site_name" content="WysiQ">
<meta property="og:locale" content="{lang}"><meta property="og:title" content="{e(title)} — WysiQ">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{e(PUBLIC_BASE + 'assets/world-hero.webp')}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)} — WysiQ">
<link rel="icon" href="assets/favicon.ico"><link rel="stylesheet" href="assets/world.css?v=20261128v2">
<script type="application/ld+json">{json.dumps(d,ensure_ascii=False).replace('</','<\\/')}</script>
</head>
<body data-lang="{lang}" data-page="{key}">
<a class="skip" href="#main">{e(t['nav_explore'])}</a>
<header class="header"><div class="wrap">
 <a class="logo" href="{filename('home',lang)}" aria-label="WysiQ">{image('assets/wysiq-mark-64.png','',w=36,h=36)}<strong>WysiQ</strong></a>
 <nav class="nav" aria-label="{e(t['nav_docs'])}">{main_nav}</nav>
 <div class="head-controls">
 <details class="switcher"><summary aria-label="Language">{lang.upper()} ⌄</summary><div class="langs">{lang_links}</div></details>
 {link('downloads',lang,t['nav_download'],'btn primary compact')}
 <details class="menu"><summary>☰</summary><div class="menu-panel">{mobile_nav}</div></details>
 </div></div></header>
<main id="main">{main}</main>
<footer class="footer"><div class="wrap"><div class="footer-inner">
 <div><a class="logo" href="{filename('home',lang)}">{image('assets/wysiq-mark-64.png','',w=36,h=36)}<strong>WysiQ</strong></a><p>{e(t['footer_position'])}</p><p class="small">{e(t['footer_domains'])}</p></div>
 <div><h4>{e(t['nav_explore'])}</h4><div class="footer-links">
 {link('versions',lang,t['nav_versions'])}{link('store',lang,t['nav_store'])}{link('benchmarks',lang,t['nav_bench'])}{link('downloads',lang,t['nav_download'])}</div></div>
 <div><h4>{e(t['nav_docs'])}</h4><div class="footer-links">{link('changes',lang,t['nav_changes'])}{link('papers',lang,t['nav_papers'])}{link('videos',lang,t['nav_videos'])}{link('help',lang,t['nav_help'])}</div></div>
 </div><div class="footer-bottom">© 2026 WysiQ · {e(t['footer_note'])}</div></div></footer>
<script defer src="assets/world.js?v=20261128v2"></script>
</body></html>'''


def intro(lang, eyebrow, title, desc, tags=()):
    pills = ''.join(f'<span class="tag aqua">{e(k)}</span>' for k in tags)
    return f'<section class="page-hero"><div class="wrap"><div class="eyebrow">{e(eyebrow)}</div><h1>{e(title)}</h1><p class="lead">{e(desc)}</p><div class="pill-row">{pills}</div></div></section>'


def home(lang):
    t = C[lang]
    steps = ''.join(f'<li><span class="number">{i:02d}</span><b>{e(n)}</b><small>{e(t["step_notes"][i-1])}</small></li>' for i,n in enumerate(t['step_names'],1))
    feats = []
    imgdata = [('assets/world-catalog.webp',t['feature_first_caption']),('assets/world-overlay.webp',t['feature_second_caption']),('assets/world-polar.webp',t['feature_third_caption'])]
    for i,n in enumerate(('first','second','third')):
        p = lambda suffix: t[f'feature_{n}_{suffix}']
        pts = ''.join(f'<li>{e(x)}</li>' for x in p('points'))
        vis = f'<figure class="feature-visual">{image(imgdata[i][0],imgdata[i][1],w=(1288 if i==0 else 1600))}<figcaption>{e(imgdata[i][1])} · {e(t["source_real"])}</figcaption></figure>'
        feats.append(f'<article class="feature-row {"flip" if i == 1 else ""}"><div class="feature-copy"><span class="eyebrow">{e(p("k"))}</span><h2>{e(p("title"))}</h2><p>{e(p("desc"))}</p><ul>{pts}</ul></div>{vis}</article>')
    names=['Query','Metrics','Statistical Tests','Identity','Signals','Area','Rules & Vars','Scenario']
    modules=''.join(f'<div class="module"><span class="code">{i:02d} / WYSIQ</span><h3>{e(name)}</h3><p>{e(t["module_desc"][i-1])}</p></div>' for i,name in enumerate(names,1))
    logic=''.join(f'<div class="logic-line"><span>0{i}</span><b>{e(s)}</b></div>' for i,s in enumerate(t['case_steps'],1))
    return f'''
<section class="hero"><div class="wrap">
 <div class="hero-intro"><div class="eyebrow">{e(t['home_tagline'])}</div><h1>WysiQ<span class="second">{e(t['home_headline'])}</span></h1>
 <p class="lead">{e(t['home_intro'])}</p><div class="btn-row">{link('versions',lang,t['home_versions_cta'],'btn primary')}{link('store',lang,t['hero_cta2'],'btn outline')}</div>
 <p class="hero-claim"><span>Every Point Matters.</span> &nbsp; Data Integrity · Native Resolution · Interactive Exploration</p></div>
 <figure class="hero-image"><div class="screen-toolbar"><i></i><i></i><i></i><span>{e(t['screen_title'])}</span></div>
 {image('assets/world-hero.webp',t['screen_caption'],loading='eager',w=1600,h=958)}
 <figcaption class="img-caption">{e(t['screen_caption'])}</figcaption></figure>
 <div class="signal-strip"><div class="signal-stat"><span class="num">379</span><b>{e(t['count_registered'])}</b><small>Global V3 · manifest 69</small></div><div class="signal-stat"><span class="num">169</span><b>{e(t['count_providers'])}</b><small>Global V3 · {e(t['store_qualify'].split('.')[0])}.</small></div><div class="signal-stat"><span class="num">14</span><b>{e(t['count_download'])}</b><small>{e(t['store_packs_desc'].split('.')[0])}.</small></div></div>
 <div class="notice" style="margin-top:22px"><p>{e(t['catalog_warning'])}</p></div>
</div></section>
<section class="section data-access-section" id="data-access"><div class="wrap">
 <div class="section-head"><div class="eyebrow">{e(t['data_access_k'])}</div><h2>{e(t['data_access_title'])}</h2><p>{e(t['data_access_intro'])}</p></div>
 <div class="source-grid">
   <article class="source-card"><span class="source-number">01 / FILES</span><h3>{e(t['access_files_title'])}</h3><p>{e(t['access_files_text'])}</p><div class="data-tech">CSV · XLSX · Parquet</div></article>
   <article class="source-card"><span class="source-number">02 / WWW</span><h3>{e(t['access_www_title'])}</h3><p>{e(t['access_www_text'])}</p><div class="data-tech">API · JSON · Time series</div></article>
   <article class="source-card future"><span class="source-number">03 / REMOTE DB</span><h3>{e(t['access_remote_title'])}</h3><p>{e(t['access_remote_text'])}</p><div class="data-tech">Oracle · SQL Server · PostgreSQL · MySQL</div></article>
 </div><p class="data-access-note">{e(t['data_access_note'])} {link('versions',lang,t['nav_versions'])}</p>
</div></section>
<span id="journey" class="anchor-alias" aria-hidden="true"></span><section class="section" id="parcours"><div class="wrap"><div class="section-head"><div class="eyebrow">WysiQ · Data exploration</div><h2>{e(t['pathway'])}</h2><p>{e(t['pathway_lead'])}</p></div><ol class="journey">{steps}</ol></div></section>
<section class="section alt" id="features"><div class="wrap">{''.join(feats)}</div></section>
<section class="section" id="analysis"><div class="wrap"><div class="section-head"><span class="eyebrow">{e(t['analysis_k'])}</span><h2>{e(t['analysis_title'])}</h2><p>{e(t['analysis_desc'])}</p></div><div class="module-grid">{modules}</div></div></section>
<section class="section alt"><div class="wrap"><div class="case-study"><div><span class="eyebrow">{e(t['case_k'])}</span><h2 style="margin-top:15px">{e(t['case_title'])}</h2><p class="super">{e(t['case_desc'])}</p><p class="note">{e(t['case_note'])}</p></div><div class="case-logic">{logic}</div></div></div></section>
<section class="section" id="world"><div class="wrap"><div class="section-head"><div class="eyebrow">{e(t['nav_versions'])}</div><h2>{e(t['home_version_title'])}</h2><p>{e(t['home_version_lead'])}</p></div>
 <article class="edition-card featured world-only-panel"><span class="tag aqua">{e(t['world_pill'])}</span><h3>WysiQ World</h3><p>{e(t['home_world_desc'])}</p><div class="btn-row">{link('versions',lang,t['home_versions_cta'],'btn primary')}{link('downloads',lang,t['nav_download'],'btn outline')}</div></article></div></section>
<div class="wrap"><p class="quote">{e(t['quote_first'])}<br><em>{e(t['quote_second'])}</em></p></div>
<section class="cta"><div class="wrap"><h2>{e(t['end_title'])}</h2><p>{e(t['end_desc'])}</p><div class="btn-row">{link('store',lang,t['end_button'],'btn primary')}{link('benchmarks',lang,t['nav_bench'],'btn outline')}</div></div></section>'''


PLATFORMS = [
 ('windows_x64', 'Windows', 'Intel / AMD · x86-64', False),
 ('windows_arm64','Windows', 'Qualcomm Snapdragon · ARM64',True),
 ('linux_x64','Linux','Intel / AMD · x86-64',False),
 ('linux_arm64','Linux','ARM64 / AArch64',True),
 ('macos_arm64','macOS','Apple Silicon · ARM64',False),
 ('macos_x64','macOS','Intel · x86-64',False),
]


def platform_cards(lang):
    """A single source of platform architecture labels shared by Versions and Downloads."""
    t=C[lang]
    cards=[]
    for oskey,system,arch,planned in PLATFORMS:
        key=f'world_{oskey}'
        note=t['status_planned'] if planned else t['status_unpublished']
        cards.append(f'''<article class="platform"><span class="eyebrow">{e(system)}</span><h3>{e(arch)}</h3>
        <span class="status" data-download-status="{key}">{e(note)}</span>
        <a data-download="{key}" class="btn disabled compact" role="link" aria-disabled="true" tabindex="-1">{e(t['download_soon'])}</a></article>''')
    return '<div class="platform-grid">'+''.join(cards)+'</div>'


def versions(lang):
    t=C[lang]
    included=''.join(f'<li>{e(x)}</li>' for x in t['world_only_points'])
    return intro(lang,t['nav_versions'],t['versions_title'],t['versions_lead'],('WysiQ World','Files + WWW','Windows / Linux / macOS'))+f'''
<section class="content-section" id="world"><div class="wrap">
 <div class="section-head"><span class="eyebrow">{e(t['versions_current'])}</span><h2>WysiQ World</h2><p>{e(t['world_only_intro'])}</p></div>
 <div class="version-scope"><article class="scope-card"><span class="source-number">FILES</span><h3>{e(t['world_files_title'])}</h3><p>{e(t['world_files_desc'])}</p></article>
 <article class="scope-card"><span class="source-number">WWW</span><h3>{e(t['world_www_title'])}</h3><p>{e(t['world_www_desc'])}</p></article></div>
 <div class="workspace-notice"><h3>{e(t['world_workspace_title'])}</h3><p>{e(t['world_workspace_desc'])}</p><p>{e(t['world_no_db'])}</p></div>
 <div class="world-capabilities"><h3>{e(t['world_features_title'])}</h3><ul class="checks">{included}</ul></div>
</div></section>
<section class="content-section alt" id="platforms"><div class="wrap"><div class="section-head"><span class="eyebrow">WysiQ World</span><h2>{e(t['versions_download_title'])}</h2><p>{e(t['downloads_lead'])}</p></div>
{platform_cards(lang)}<p class="footnote">{e(t['download_notice'])}</p></div></section>
<section class="cta"><div class="wrap"><h2>WysiQ World</h2><p>{e(t['home_world_desc'])}</p><div class="btn-row">{link('store',lang,t['nav_store'],'btn primary')}{link('downloads',lang,t['nav_download'],'btn outline')}</div></div></section>'''


def downloads(lang):
    t=C[lang]
    return intro(lang,'WysiQ World / Windows / Linux / macOS',t['downloads_title'],t['downloads_lead'],('Windows x86-64 / ARM64','Linux x86-64 / ARM64','macOS Intel / Apple Silicon'))+f'''
<section class="content-section" id="world"><div class="wrap"><div class="section-head"><span class="eyebrow">WysiQ World</span><h2>{e(t['versions_download_title'])}</h2><p>{e(t['world_files_desc'])} {e(t['world_www_desc'])}</p></div>
{platform_cards(lang)}
<div class="notice" style="margin-top:28px"><p>{e(t['download_notice'])}</p></div><p class="footnote">{e(t['platform_desc'])}</p><div class="btn-row" style="margin-top:20px">{link('versions',lang,t['nav_versions'],'btn outline')}</div></div></section>
<section class="cta"><div class="wrap"><h2>{e(t['installation'])}</h2><p>{e(t['download_help'])}</p><div class="btn-row">{link('store',lang,t['nav_store'],'btn primary')}{link('help',lang,t['nav_docs'],'btn outline')}</div></div></section>'''

REGIONS={
 'fr':{'fr':'France','en':'France','de':'Frankreich','es':'Francia','it':'Francia'},
 'eu':{'fr':'Europe','en':'Europe','de':'Europa','es':'Europa','it':'Europa'},
 'us':{'fr':'États-Unis','en':'United States','de':'USA','es':'Estados Unidos','it':'Stati Uniti'},
 'global':{'fr':'Monde','en':'Global','de':'Weltweit','es':'Global','it':'Globale'},
}
SECTORS={
 'energy':{'fr':'Énergie','en':'Energy','de':'Energie','es':'Energía','it':'Energia'},
 'weather':{'fr':'Météo / climat','en':'Weather / Climate','de':'Wetter / Klima','es':'Meteorología / clima','it':'Meteo / clima'},
 'economy':{'fr':'Économie','en':'Economy','de':'Wirtschaft','es':'Economía','it':'Economia'},
 'pensions':{'fr':'Retraites','en':'Pensions','de':'Renten','es':'Pensiones','it':'Pensioni'},
 'environment':{'fr':'Environnement','en':'Environment','de':'Umwelt','es':'Medioambiente','it':'Ambiente'},
 'finance':{'fr':'Finance','en':'Finance','de':'Finanzen','es':'Finanzas','it':'Finanza'},
 'science':{'fr':'Sciences','en':'Science','de':'Wissenschaft','es':'Ciencia','it':'Scienza'},
}
PROVIDER_REGION = {
 'odre_eco2mix':'fr','entsoe':'eu','open_meteo':'global','nasa_power':'us',
 'insee':'fr','eurostat':'eu','cnav_pensions':'fr','drees_pensions':'fr',
 'usgs_earthquakes':'us','frankfurter_fx':'eu','owid':'global',
 'hubeau_hydrometry':'fr','world_bank':'global','noaa_space_weather':'us',
}
CATEGORY_SECTOR={'Energy':'energy','Weather':'weather','Economy':'economy','Pensions':'pensions','Environment':'environment','Finance':'finance','Science':'science'}


def get_items():
    data=json.loads((ROOT/'data/www-addons.json').read_text(encoding='utf8'))
    for item in data['items']:
        if item['provider'] not in PROVIDER_REGION:
            raise ValueError('Unknown provider: '+item['provider'])
        f=ROOT/item['path']
        actual=hashlib.sha256(f.read_bytes()).hexdigest()
        if actual != item['sha256']:
            raise ValueError(f'Checksum mismatch on existing template {f}')
    return data['items']

PACKS={
 'france':('fr',['fr'],[]),
 'europe':('eu',['eu'],[]),
 'usa':('us',['us'],[]),
 'world':('global',['global'],[]),
 'energy':('energy',[],['energy']),
 'economy':('economy',[],['economy','finance']),
 'environment':('environment',[],['weather','environment','science']),
 'pensions':('pensions',[],['pensions']),
}
PACK_LABELS={
 'france':{l:REGIONS['fr'][l] for l in LANGS},
 'europe':{l:REGIONS['eu'][l] for l in LANGS},
 'usa':{l:REGIONS['us'][l] for l in LANGS},
 'world':{l:REGIONS['global'][l] for l in LANGS},
 'energy':{l:SECTORS['energy'][l] for l in LANGS},
 'economy':{l:SECTORS['economy'][l] for l in LANGS},
 'environment':{l:SECTORS['environment'][l] for l in LANGS},
 'pensions':{l:SECTORS['pensions'][l] for l in LANGS},
}


def build_packs(items):
    pdir=ROOT/'addons/packs';pdir.mkdir(parents=True,exist_ok=True)
    result=[]
    for key,(_,regions,sectors) in PACKS.items():
        subset=[item for item in items if (PROVIDER_REGION[item['provider']] in regions) or (CATEGORY_SECTOR[item['category_en']] in sectors)]
        zipname=f'WysiQ_WWW_Starter_{key}_20261127.zip'
        manifest={'pack':key,'date':'2026-11-27','type':'starter','templates':len(subset),
                  'qualification':'Template packages only; individual live APIs not retested for this site build',
                  'files':[{'file':Path(x['path']).name,'sha256':x['sha256'],'provider':x['provider']} for x in subset]}
        readme=(f'# WysiQ WWW Starter Pack — {key}\n\n'
        'FR : modèles JSON provenant du lot WWW du 20/11/2026, sélectionnés par région ou domaine. '
        'Ce pack ne prouve pas le fonctionnement des APIs. Importez les JSON avec « Add connector… ». '
        'Aucune clé d’API ni donnée personnelle ne sont incluses.\n\n'
        'EN: JSON templates extracted from the November 20 WysiQ WWW add-on set and grouped by region or field. '
        'These files are not evidence that live APIs have been retested. Import through “Add connector…”. '
        'No API keys or personal data are included.\n')
        with ZipFile(pdir/zipname,'w',ZIP_DEFLATED,compresslevel=8) as z:
            z.writestr('README.md',readme)
            z.writestr('manifest.json',json.dumps(manifest,indent=2,ensure_ascii=False))
            for item in subset:
                z.write(ROOT/item['path'],Path(item['path']).name)
        result.append({'id':key,'path':f'addons/packs/{zipname}','count':len(subset),'sha256':hashlib.sha256((pdir/zipname).read_bytes()).hexdigest()})
    (ROOT/'data/store-packs.json').write_text(json.dumps({'source':'14 existing WWW JSON templates verified by checksum','packs':result},indent=2,ensure_ascii=False)+'\n',encoding='utf8')
    return result


def store(lang,items,packs):
    t=C[lang]
    metrics=f'<div class="metric-row"><div class="metric-card"><strong>379</strong><span>{e(t["store_manifest"])}</span><small>Version 69 · 169 {e(t["count_providers"]).lower()}</small></div><div class="metric-card"><strong>{len(items)}</strong><span>{e(t["store_qualified"])}</span><small>{e(t["count_download"])}</small></div><div class="metric-card"><strong>500</strong><span>{e(t["store_target"])}</span><small>{e(t["status_planned"])}</small></div></div>'
    packhtml=''
    for p in packs:
        packhtml+=f'<article class="pack-card"><span class="pack-qty">{p["count"]} JSON</span><h3>{e(PACK_LABELS[p["id"]][lang])}</h3><p>{e(t["store_packs_desc"].split(".")[0])}.</p><a href="{e(p["path"])}" download>{e(t["store_pack"])} ↗</a></article>'
    options_region=''.join(f'<option value="{r}">{e(names[lang])}</option>' for r,names in REGIONS.items())
    options_sector=''.join(f'<option value="{s}">{e(names[lang])}</option>' for s,names in SECTORS.items())
    cards=[]
    for x in items:
        reg=PROVIDER_REGION[x['provider']];sect=CATEGORY_SECTOR[x['category_en']]
        name=x['name_fr'] if lang=='fr' else x['name_en']
        cards.append(f'<article class="store-card" data-region="{reg}" data-sector="{sect}" data-search="{e(x["provider"]+" "+x["resource"]+" "+x["name_en"]+" "+x["name_fr"]+" "+REGIONS[reg][lang]+" "+SECTORS[sect][lang])}">'
        f'<span class="provider">{e(x["provider"])}</span><h3>{e(name)}</h3><p class="meta">{e(t["store_country"])}: {e(REGIONS[reg][lang])} · {e(t["store_sectorlabel"])}: {e(SECTORS[sect][lang])}</p>'
        f'<p class="meta">{e(x["resource"])} · JSON · {x["bytes"]} B</p>'
        f'<a class="btn outline compact" download href="{e(x["path"])}">{e(t["store_download"])}</a></article>')
    return intro(lang,'WysiQ World / WWW',t['store_title'],t['store_lead'],('Global V3','API / JSON','Worldwide Data')) + f'''
<section class="content-section"><div class="wrap"><h2>{e(t['store_status'])}</h2>{metrics}<div class="notice"><p>{e(t['store_qualify'])}</p></div></div></section>
<section class="content-section" style="background:#0c202a"><div class="wrap"><div class="section-head"><h2>{e(t['store_packs_title'])}</h2><p>{e(t['store_packs_desc'])}</p></div><div class="pack-grid">{packhtml}</div></div></section>
<section class="content-section"><div class="wrap"><div class="panel"><div class="eyebrow">Roadmap</div><h3 style="margin:10px 0">{e(t['store_future_title'])}</h3><p>{e(t['store_future_regions'])}</p><p>{e(t['store_future_sectors'])}</p><p class="note">{e(t['store_future_facets'])}</p></div></div></section>
<section class="content-section"><div class="wrap"><div class="section-head"><h2>{e(t['store_browse'])}</h2><p>{e(t['store_import'])}</p></div>
<div class="filters"><label class="visually-hidden" for="store-search">{e(t['store_search'])}</label><input id="store-search" type="search" autocomplete="off" placeholder="{e(t['store_search'])}"><label class="visually-hidden" for="store-region">{e(t['store_region'])}</label><select id="store-region"><option value="all">{e(t['store_region'])}</option>{options_region}</select><label class="visually-hidden" for="store-sector">{e(t['store_sector'])}</label><select id="store-sector"><option value="all">{e(t['store_sector'])}</option>{options_sector}</select></div>
<p class="note" aria-live="polite" id="store-count">{len(items)} {e(t['store_results'])}</p><div class="store-grid" id="store-grid" style="margin-top:20px">{''.join(cards)}</div><p class="empty" id="store-empty" hidden>{e(t['store_no'])}</p></div></section>'''


def benchmarks(lang):
    t=C[lang]
    stats=''.join(f'<div class="metric-card"><strong>{n}</strong><span>{e(l)}</span></div>' for n,l in [('14',t['bench_years']),('250k',t['bench_dates']),('2.5M',t['bench_values'])])
    videos=''.join(f'<article class="roadmap-card"><span class="index">{i:02d} / {e(t["bench_pending"])}</span><h3>{e(title)}</h3><p>{e(t["bench_descriptions"][i-1])}</p></article>' for i,title in enumerate(t['bench_slots'],1))
    rules=''.join(f'<li>{e(r)}</li>' for r in t['bench_rules'])
    return intro(lang,'Every Point Matters · Real Data',t['benchmark_title'],t['benchmark_lead'],('Dell Precision 5770','RTE 2012–2025','4K'))+f'''
<section class="content-section"><div class="wrap"><div class="section-head"><h2>{e(t['bench_spec'])}</h2><p>{e(t['bench_warning'])}</p></div><div class="metric-row">{stats}</div><div class="benchmark-card"><div><span class="eyebrow">RTE / 2012–2025</span><h3>Every Point Matters</h3><p>{e(t['feature_third_desc'])}</p><p style="margin-top:16px" class="note">{e(t['bench_noresults'])}</p></div><figure class="feature-visual">{image('assets/world-hero.webp',t['screen_caption'],w=1600)}<figcaption>{e(t['screen_caption'])}</figcaption></figure></div></div></section>
<section class="content-section" style="background:#0c202a"><div class="wrap"><div class="section-head"><h2>{e(t['bench_video'])}</h2><p>{e(t['bench_noresults'])}</p></div><div class="roadmap-grid">{videos}</div></div></section>
<section class="content-section"><div class="wrap"><h2>{e(t['bench_protocol'])}</h2><div class="panel" style="margin-top:20px"><ul class="checks">{rules}</ul></div><div class="btn-row" style="margin-top:26px">{link('videos',lang,t['nav_videos'],'btn primary')}{link('downloads',lang,t['nav_download'],'btn outline')}</div></div></section>'''


def video_page(lang):
    t=C[lang]
    return intro(lang,t['nav_videos'],t['bench_video'],t['benchmark_lead']) + f'<section class="content-section"><div class="wrap"><div class="notice"><p>{e(t["bench_noresults"])}</p></div><div id="videos" style="margin-top:30px" class="video-collection"></div><div class="btn-row" style="margin-top:24px">{link("benchmarks",lang,t["nav_bench"],"btn primary")}</div></div></section>'


def changes(lang,releases):
    t=C[lang]
    filteropts=''.join(f'<option value="{e(a["version"])}">{e(a["version"])}</option>' for a in releases)
    blocks=[];cnt=0
    for r in releases:
        rows=[]
        for typ,cat,frtxt,entxt,*_ in r['items']:
            if any(term in (frtxt + ' ' + entxt).casefold() for term in ('standard', 'free /', 'expert /', 'enterprise', 'lite /')):
                continue
            txt=frtxt if lang=='fr' else entxt
            kind=t['changes_fix'] if typ=='Fix' else t['changes_improvement']
            rows.append(f'<li data-change-type="{e(typ)}"><span class="kind {"fix" if typ=="Fix" else ""}">{e(kind)}</span><span class="category">{e(cat)}</span><span>{e(txt)}</span></li>')
            cnt+=1
        note=' · PROVISIONAL' if r['certainty']!='source' else ''
        title=t['release_113_title'] if r['version']=='1.1.3' else (r['fr'] if lang=='fr' else r['en'])
        blocks.append(f'<section class="release" data-version="{e(r["version"])}"><div class="release-head"><h2>WysiQ {e(r["version"])}</h2><small>{e(r["date"])}{note} · {e(title)}</small></div><ul class="release-list">{"".join(rows)}</ul></section>')
    fallback = '' if lang in ('fr','en') else '<p class="footnote">Historical detailed release-note descriptions remain in English while localization is being completed.</p>'
    return intro(lang,'Release history · WysiQ',t['changes_title'],t['changes_lead'],('1.1.0 → 1.1.3',)) + f'''
<section class="content-section"><div class="wrap"><div class="notice"><p>{e(t['changes_note'])}</p></div>{fallback}<div class="filters"><label class="visually-hidden" for="change-version">{e(t['changes_filter'])}</label><select id="change-version"><option value="all">{e(t['changes_filter'])}</option>{filteropts}</select><label class="visually-hidden" for="change-type">{e(t['changes_alltypes'])}</label><select id="change-type"><option value="all">{e(t['changes_alltypes'])}</option><option value="Fix">{e(t['changes_fix'])}</option><option value="Improvement">{e(t['changes_improvement'])}</option></select></div><p class="note" aria-live="polite" id="change-count">{cnt} {e(t['changes_count'])}</p>{''.join(blocks)}</div></section>'''


def papers(lang):
    t=C[lang]
    return intro(lang,t['nav_papers'],t['papers_title'],t['papers_lead'])+f'''
<section class="content-section"><div class="wrap"><div class="two-cards"><article class="edition-card featured"><span class="tag aqua">WysiQ World</span><h3>{e(t['vision_title'])}</h3><p>{e(t['vision_intro'])}</p>{link('vision',lang,t['papers_read'],'btn primary')}</article><article class="edition-card"><span class="tag warm">{e(t['paper_pending'])}</span><h3>{e(t['papers_old'])}</h3><p>{e(t['papers_old_warn'])}</p></article></div></div></section>'''


def vision(lang):
    t=C[lang]
    parts=''.join(f'<section><h2>{e(h)}</h2><p>{e(txt)}</p></section>' for h,txt in t['vision_sections'])
    return intro(lang,t['papers_new'],t['vision_title'],t['vision_intro'],('World','Every Point Matters','2026-11-27'))+f'''
<section class="content-section"><div class="wrap"><article class="article"><blockquote>Connect · Explore · Combine · Analyze · Understand · Simulate · Visualize</blockquote>{parts}<div class="notice" style="margin-top:32px"><p>{e(t['catalog_warning'])}</p></div><div class="btn-row" style="margin-top:25px">{link('store',lang,t['nav_store'],'btn primary')}{link('papers',lang,t['nav_papers'],'btn outline')}</div></article></div></section>'''

HELP_FILES=['docs/installation.html','docs/graph-workspace.html','docs/wysiquery.html','docs/metrics.html','docs/tests.html','docs/signals.html','docs/scenarios.html','docs/workspaces.html']


def help_page(lang):
    t=C[lang]
    rows=''.join(f'<a href="{f}" hreflang="en">{e(t["help_sections"][i])} · EN ↗</a>' for i,f in enumerate(HELP_FILES))
    # Existing narrow help in 5 languages can continue to serve WWW-specific information.
    additional=f'<a href="help/index-{lang}.html">WWW Connection · {lang.upper()} ↗</a>' if (ROOT/f'help/index-{lang}.html').exists() else ''
    return intro(lang,t['nav_docs'],t['help_title'],t['help_lead'])+f'<section class="content-section"><div class="wrap"><div class="notice"><p>{e(t["help_old"])}</p></div><div class="content-grid" style="margin-top:30px"><article class="info-card"><h3>WWW / World</h3><p>{e(t["feature_first_desc"])}</p><div class="links-list" style="margin-top:16px">{additional}{link("store",lang,t["store_title"])}</div></article><article class="info-card"><h3>WysiQ · Reference</h3><div class="links-list">{rows}</div></article><article class="info-card"><h3>{e(t["nav_papers"])}</h3><p>{e(t["vision_intro"])}</p>{link("papers",lang,t["papers_title"],"btn outline")}</article></div></div></section>'


def write_page(name,txt):
    (ROOT/name).write_text(txt,encoding='utf8')


def redirect_legacy_alias(lang):
    target=filename('store',lang)
    old=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>WysiQ WWW Connectors — Global Data Store</title><link rel="canonical" href="{e(PUBLIC_BASE+target)}"><meta http-equiv="refresh" content="0;url={target}"></head><body><p><a href="{target}">WysiQ Global Data Store</a></p></body></html>'''
    write_page(f'connectors-{lang}.html',old)


def retired_editions_redirect(lang):
    target = filename('versions',lang) + '#world'
    old=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<meta name="robots" content="noindex,follow"><link rel="canonical" href="{e(PUBLIC_BASE+target)}">
<meta http-equiv="refresh" content="0;url={e(target)}"><title>WysiQ World</title></head>
<body><p><a href="{e(target)}">WysiQ World</a></p></body></html>'''
    write_page(f'editions-{lang}.html',old)


def do_index():
    links=''.join(f'<a href="{filename("home",l)}" lang="{l}">{e(C[l]["langname"])}</a> · ' for l in LANGS)
    # navigator.languages preference first; .fr/.eu/.org domains do NOT force language (all redirect to .net later).
    text='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>WysiQ — Explore, Analyze and Simulate Data</title><meta name="description" content="Worldwide data exploration, full-screen graphs, statistics, rules and scenario simulation."><link rel="icon" href="assets/favicon.ico"><script>(function(){var list=navigator.languages||[navigator.language||"en"];var codes=["fr","en","de","es","it"];var chosen="en";for(var i=0;i<list.length;i++){var k=String(list[i]).split("-")[0].toLowerCase();if(codes.indexOf(k)>=0){chosen=k;break}}location.replace(chosen+".html"+location.search+location.hash)})();</script><noscript><meta http-equiv="refresh" content="0;url=en.html"></noscript><style>body{background:#07131c;color:#eef7f5;font:1.2rem system-ui;margin:12vh auto;padding:20px;max-width:680px}a{color:#8ce8d8}</style></head><body><h1>WysiQ</h1><p>Connect · Explore · Analyze · Simulate</p><p>'''+links+'</p></body></html>'
    write_page('index.html',text)


def do_config():
    f=ROOT/'site-config.json'
    old=json.loads(f.read_text(encoding='utf8'))
    legacy=ROOT/'data/site-config-legacy-20261120.json'
    if not legacy.exists():
        legacy.write_text(json.dumps(old,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    statuses={}
    for edition in ('world',):
        for plat,_,_,planned in PLATFORMS:
            key=f'{edition}_{plat}'
            previously=old.get('downloads',{}).get(key,{})
            # Publish World only after validating each native binary for its architecture.
            if previously.get('status')=='published':
                statuses[key]=previously
            else:
                statuses[key]={'version':'','status':'planned' if planned else 'unpublished', 'url':'','sha256':'','size':'','published_at':''}
    new={
       'site_repo':'wysiq-org/wysiq-site','site_branch':'main','product_name':'WysiQ World','product_family':'WysiQ',
       'public_base':PUBLIC_BASE,'planned_primary_domain':'www.wysiq.net',
       'secondary_domains':['wysiq.fr','wysiq.eu','wysiq.org'],
       'current_source_version':'1.1.3','world_public_license':'pending_decision',
       'site_revision':'2026-11-28',
       'release_policy':'No installed binary was supplied; every link stays disabled until manually published, qualified and hashed.',
       'downloads':statuses,'legacy_config_archive':'data/site-config-legacy-20261120.json'
    }
    f.write_text(json.dumps(new,indent=2,ensure_ascii=False)+'\n',encoding='utf8')


def do_metadata():
    status={'catalogue':'Global V3', 'manifest_version':69,'definitions_listed':379,'providers_listed':169,'target_for_launch':500,
       'source':'user-supplied WysiQ Global V3 recap, 2026-11-27','qualification':'in_progress',
       'list_of_379_templates_included':False,'downloadable_starter_templates':14,
       'note':'The Global V3 manifest was not in the supplied website and 2026-11-20 source archives. Counts are project-provided, not audited against all 379 JSON files.'}
    (ROOT/'data/catalog-status.json').write_text(json.dumps(status,indent=2,ensure_ascii=False)+'\n',encoding='utf8')


def do_sitemap():
    import xml.sax.saxutils as sx
    entries=[]
    for key in FILE_SLUGS:
        for lang in LANGS:
            url=PUBLIC_BASE+filename(key,lang)
            alts=''.join(f'<xhtml:link rel="alternate" hreflang="{ll}" href="{sx.escape(PUBLIC_BASE+filename(key,ll))}" />' for ll in LANGS)
            entries.append(f'<url><loc>{sx.escape(url)}</loc><lastmod>2026-11-27</lastmod>{alts}</url>')
    xml='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+'\n'.join(entries)+'\n</urlset>\n'
    (ROOT/'sitemap.xml').write_text(xml,encoding='utf8')
    (ROOT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+PUBLIC_BASE+'sitemap.xml\n',encoding='utf8')


def build():
    items=get_items()
    packs=build_packs(items)
    releases=json.loads((ROOT/'data/release-history.json').read_text(encoding='utf8'))['releases']
    do_config();do_metadata();do_index()
    for lang in LANGS:
        t=C[lang]
        specs=[
          ('home',t['home_headline'],t['home_intro'],home(lang),'home'),
          ('versions',t['versions_title'],t['versions_lead'],versions(lang),'versions'),
          ('downloads',t['downloads_title'],t['downloads_lead'],downloads(lang),'downloads'),
          ('store',t['store_title'],t['store_lead'],store(lang,items,packs),'store'),
          ('benchmarks',t['benchmark_title'],t['benchmark_lead'],benchmarks(lang),'benchmarks'),
          ('videos',t['bench_video'],t['benchmark_lead'],video_page(lang),'benchmarks'),
          ('changes',t['changes_title'],t['changes_lead'],changes(lang,releases),'changes'),
          ('papers',t['papers_title'],t['papers_lead'],papers(lang),'papers'),
          ('vision',t['vision_title'],t['vision_intro'],vision(lang),'papers'),
          ('help',t['help_title'],t['help_lead'],help_page(lang),'help'),
        ]
        for key,title,desc,body,active in specs:
            write_page(filename(key,lang),page(lang,key,title,desc,body,active))
        redirect_legacy_alias(lang)
        retired_editions_redirect(lang)
    do_sitemap()
    print(f'Generated {len(FILE_SLUGS)*len(LANGS)} WysiQ pages (World only in Versions) + index + legacy redirects; {len(items)} JSON templates; {len(packs)} real starter ZIPs.')
    print('Canonical base:',PUBLIC_BASE)

if __name__=='__main__':
    build()
