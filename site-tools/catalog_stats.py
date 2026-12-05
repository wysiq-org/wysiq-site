#!/usr/bin/env python3
"""Refresh the public catalogue figures of the WysiQ site.

Two sources are accepted; nothing is ever typed by hand into the pages.

1. The historical WysiQ catalogue shipped with the application
   (``xiquery/assets/www``: ``www_type/*.json`` = provider/site definitions,
   ``connectors/*.json`` = usable dataset connectors)::

       python site-tools/catalog_stats.py --www-assets C:/WysiQ/SRC/xiquery/assets/www

   It yields the number of connectors, of provider/site definitions and of
   themes covered. It does NOT yield qualified producers nor countries:
   a site definition can be a producer or a portal and its coverage field is
   free text. Those two counters stay "pending" (null) until WysiNetData.

2. A WysiNetData public export (format ``wysinetdata.public-stats/1``)::

       python site-tools/catalog_stats.py --wysinetdata wysinetdata_public.json

   Expected content (one entry per distinct producer or portal)::

       {"format": "wysinetdata.public-stats/1",
        "generated_at": "2027-01-15T10:00:00Z",
        "catalog_version": "…",
        "producers": [
          {"id": "insee", "name": "INSEE", "kind": "producer",      # or "portal"
           "status": "qualified",                                  # or candidate/rejected
           "countries": ["FR"],                                    # ISO 3166-1 alpha-2
           "themes": ["economy_trade", "demography"],              # ids of data/themes.json
           "connectors": 12, "datasets": 340,
           "homepage": "https://www.insee.fr/", "licence": "Licence Ouverte 2.0",
           "coverage": "France", "topics": "…"}]}

   Counters then become: qualified producers (kind=producer, status=qualified),
   distinct countries of those producers, connectors and themes of qualified
   entries. Portals are counted separately and never added to producers.

Outputs: ``data/catalog-stats.json`` (counters, per-theme figures) and
``data/catalog-providers.json`` (the list shown on theme pages).
Rebuild the pages afterwards with ``python site-tools/build_world_site.py``;
the counters are also refreshed in the browser from catalog-stats.json.
Standard library only.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import glob
import json
import os
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET_PRODUCERS = 1000

# English category labels of the historical catalogue -> historical theme ids
LEGACY_CATEGORY = {
    'Agriculture & food': 'agriculture_food', 'Demography': 'demography',
    'Economy & trade': 'economy_trade', 'Education & research': 'education_research',
    'Employment & pensions': 'employment_pensions', 'Energy': 'energy',
    'Environment & water': 'environment_water', 'Finance & markets': 'finance_markets',
    'Health': 'health', 'Industry & raw materials': 'industry_raw_materials',
    'Religion & culture': 'religion_culture', 'Society': 'society',
    'Transport': 'transport', 'Weather & climate': 'weather_climate',
}


def load_themes():
    data = json.loads((ROOT / 'data/themes.json').read_text(encoding='utf8'))
    return data['themes']


def _text(v):
    if isinstance(v, (list, tuple)):
        return ', '.join(str(x) for x in v)
    return str(v or '').strip()


def _licence_name(lic):
    if isinstance(lic, dict):
        return str(lic.get('name') or '').strip()
    return str(lic or '').strip()


def from_www_assets(path: str):
    base = Path(path)
    types_dir, conn_dir = base / 'www_type', base / 'connectors'
    if not types_dir.is_dir() or not conn_dir.is_dir():
        raise SystemExit(f'Not a WysiQ assets/www folder: {base}')
    themes = load_themes()
    legacy_to_new = {}
    for th in themes:
        for old in th['legacy']:
            legacy_to_new.setdefault(old, []).append(th['id'])
    conn_by_provider = Counter()
    n_conn = 0
    for f in glob.glob(str(conn_dir / '*.json')):
        d = json.loads(Path(f).read_text(encoding='utf8'))
        conn_by_provider[d.get('provider', '')] += 1
        n_conn += 1
    providers = []
    for f in sorted(glob.glob(str(types_dir / '*.json'))):
        d = json.loads(Path(f).read_text(encoding='utf8'))
        old = list(d.get('themes') or [])
        if not old and d.get('category') in LEGACY_CATEGORY:
            old = [LEGACY_CATEGORY[d['category']]]
        new = sorted({n for o in old for n in legacy_to_new.get(o, [])})
        providers.append({
            'id': d['id'], 'name': d.get('name', d['id']),
            'kind': 'site_definition', 'status': 'historical',
            'coverage': _text(d.get('coverage')), 'topics': _text(d.get('topics')),
            'homepage': d.get('homepage', ''), 'docs_url': d.get('docs_url', ''),
            'licence': _licence_name(d.get('licence')),
            'auth': (d.get('auth') or {}).get('kind', ''),
            'connectors': conn_by_provider.get(d['id'], 0),
            'themes': new, 'legacy_themes': old,
        })
    manifest = {}
    if (base / 'manifest.json').exists():
        manifest = json.loads((base / 'manifest.json').read_text(encoding='utf8'))
    # Connectors are not theme-tagged one by one (one Eurostat definition carries
    # hundreds of connectors across many themes), so only site definitions are
    # counted per theme. Summing connectors per theme would double count.
    per_theme = {th['id']: {'site_definitions': 0} for th in themes}
    for p in providers:
        for t in p['themes']:
            per_theme[t]['site_definitions'] += 1
    covered = sum(1 for v in per_theme.values() if v['site_definitions'])
    stats = {
        'format': 'wysiq.site.catalog-stats/1',
        'generated_at': _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat(),
        'source': {'kind': 'historical_catalog', 'catalog_version': manifest.get('catalog_version'),
                   'path_hint': 'xiquery/assets/www'},
        'target_producers': TARGET_PRODUCERS,
        'counters': {
            'qualified_producers': {'value': None, 'status': 'pending'},
            'countries': {'value': None, 'status': 'pending'},
            'connectors': {'value': n_conn, 'status': 'historical'},
            'themes': {'value': covered, 'of': len(themes), 'status': 'historical'},
            'site_definitions': {'value': len(providers), 'status': 'historical'},
        },
        'themes': per_theme,
        'unmapped_legacy_themes': sorted({o for p in providers for o in p['legacy_themes'] if o not in legacy_to_new}),
    }
    return stats, providers


def from_wysinetdata(path: str):
    raw = json.loads(Path(path).read_text(encoding='utf8'))
    if raw.get('format') != 'wysinetdata.public-stats/1':
        raise SystemExit('Unexpected WysiNetData export format: ' + str(raw.get('format')))
    themes = load_themes()
    ids = {t['id'] for t in themes}
    rows = raw.get('producers') or []
    providers, countries = [], set()
    per_theme = {t: {'site_definitions': 0, 'qualified_producers': 0} for t in ids}
    n_prod = n_portal = n_conn = 0
    for r in rows:
        if r.get('status') != 'qualified':
            continue
        kind = r.get('kind', 'producer')
        th = [t for t in r.get('themes', []) if t in ids]
        c = int(r.get('connectors') or 0)
        n_conn += c
        if kind == 'producer':
            n_prod += 1
            countries.update(x.upper() for x in r.get('countries', []) if isinstance(x, str) and len(x) == 2)
        else:
            n_portal += 1
        for t in th:
            per_theme[t]['site_definitions'] += 1
            if kind == 'producer':
                per_theme[t]['qualified_producers'] += 1
        providers.append({'id': r.get('id'), 'name': r.get('name', r.get('id')), 'kind': kind,
                          'status': 'qualified', 'coverage': r.get('coverage', ''),
                          'topics': r.get('topics', ''), 'homepage': r.get('homepage', ''),
                          'docs_url': r.get('docs_url', ''), 'licence': r.get('licence', ''),
                          'connectors': c, 'themes': th, 'countries': r.get('countries', [])})
    stats = {
        'format': 'wysiq.site.catalog-stats/1',
        'generated_at': raw.get('generated_at') or _dt.datetime.now(_dt.timezone.utc).isoformat(),
        'source': {'kind': 'wysinetdata', 'catalog_version': raw.get('catalog_version')},
        'target_producers': TARGET_PRODUCERS,
        'counters': {
            'qualified_producers': {'value': n_prod, 'status': 'qualified'},
            'countries': {'value': len(countries), 'status': 'qualified'},
            'connectors': {'value': n_conn, 'status': 'qualified'},
            'themes': {'value': sum(1 for v in per_theme.values() if v['site_definitions']), 'of': len(themes), 'status': 'qualified'},
            'site_definitions': {'value': n_prod + n_portal, 'status': 'qualified', 'portals': n_portal},
        },
        'themes': per_theme,
    }
    return stats, providers


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--www-assets', help='path to xiquery/assets/www (historical catalogue)')
    g.add_argument('--wysinetdata', help='WysiNetData public export (wysinetdata.public-stats/1)')
    a = ap.parse_args(argv)
    stats, providers = from_www_assets(a.www_assets) if a.www_assets else from_wysinetdata(a.wysinetdata)
    (ROOT / 'data/catalog-stats.json').write_text(json.dumps(stats, indent=2, ensure_ascii=False) + '\n', encoding='utf8')
    (ROOT / 'data/catalog-providers.json').write_text(json.dumps({'format': 'wysiq.site.catalog-providers/1', 'source': stats['source'], 'providers': providers}, indent=1, ensure_ascii=False) + '\n', encoding='utf8')
    c = stats['counters']
    print('connectors', c['connectors']['value'], '| site definitions', c['site_definitions']['value'],
          '| themes', c['themes']['value'], '/', c['themes']['of'],
          '| qualified producers', c['qualified_producers']['value'], '| countries', c['countries']['value'])
    if stats.get('unmapped_legacy_themes'):
        print('Historical theme ids not mapped to the 20 themes:', ', '.join(stats['unmapped_legacy_themes']))


if __name__ == '__main__':
    main()
