#!/usr/bin/env python3
"""Rebuild the static FR/EN changelog from ../data/release-history.json.

One source of truth for corrections: add release/items to JSON, run this script,
review both output pages, publish only verified release dates.
No third-party dependencies. The original site CSS and scripts are untouched.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HISTORY = ROOT / 'data' / 'release-history.json'


def generate(lang: str, history: dict) -> str:
    result = []
    for rel in history['releases']:
        v = html.escape(rel['version'], quote=True)
        date = html.escape(rel['date'])
        label = html.escape(rel[lang])
        desc = ('État du code du 20/11/2026' if rel['certainty'] == 'source' else 'Historique proposé · date estimée') if lang == 'fr' else ('Code snapshot · 20 Nov 2026' if rel['certainty'] == 'source' else 'Proposed history · estimated date')
        count = f"{len(rel['items'])} entrées" if lang == 'fr' else f"{len(rel['items'])} entries"
        rows = []
        for item in rel['items']:
            kind = 'fix' if item[0] == 'Fix' else 'improvement'
            kind_label = ('Correctif' if kind == 'fix' else 'Amélioration') if lang == 'fr' else ('Fix' if kind == 'fix' else 'Improvement')
            area = html.escape(item[1])
            body = html.escape(item[2 if lang == 'fr' else 3])
            rows.append(f'<tr data-version="{v}" data-type="{kind}"><td><span class="change-type {kind}">{kind_label}</span></td><td class="change-area">{area}</td><td>{body}</td></tr>')
        result.append(f'<section class="change-release" data-release-section="{v}"><div class="release-heading"><div><div class="release-kicker"><span class="release-version">v{v}</span><span class="release-date">{date}</span></div><h2>{label}</h2><p>{desc}</p></div><span class="release-count">{count}</span></div><div class="table-scroll"><table class="changes-table"><thead><tr><th>{"Type" if lang == "fr" else "Type"}</th><th>{"Domaine" if lang == "fr" else "Area"}</th><th>{"Correction / amélioration" if lang == "fr" else "Fix / improvement"}</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div></section>')
    return ''.join(result)


def main():
    history = json.loads(HISTORY.read_text(encoding='utf-8'))
    releases = history['releases']
    assert len({x['version'] for x in releases}) == len(releases), 'duplicate versions'
    for rel in releases:
        assert rel['certainty'] in ('source', 'draft', 'verified')
        for item in rel['items']:
            assert len(item) == 5, f"bad history record {item}"
            assert item[0] in ('Fix','Improvement')
    for lang in ('fr','en'):
        path = ROOT / f'changes-{lang}.html'
        source = path.read_text(encoding='utf-8')
        block = f'<!-- CHANGELOG_BEGIN -->{generate(lang,history)}<!-- CHANGELOG_END -->'
        if '<!-- CHANGELOG_BEGIN -->' in source and '<!-- CHANGELOG_END -->' in source:
            new, n = re.subn(r'<!-- CHANGELOG_BEGIN -->.*?<!-- CHANGELOG_END -->', lambda m:block, source, count=1, flags=re.S)
            assert n == 1
        else:
            pat = r'(?:<section class="change-release"\s+data-release-section="[^"]+">.*?</section>)+'
            new, n = re.subn(pat, lambda m:block, source, count=1, flags=re.S)
            assert n == 1, f"No changelog block found: {path.name}"
        path.write_text(new,encoding='utf-8')
        print(f'Updated {path.name}: {len(releases)} releases / {sum(len(r["items"]) for r in releases)} changes')

if __name__ == '__main__':
    main()
