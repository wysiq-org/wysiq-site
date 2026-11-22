# WysiQ public site — deployment (2026-11-20)

This is a standalone static site intended for `wysiq-org/wysiq-site`. Keep the existing repository's `.git` folder: copy the CONTENTS of this directory into the GitHub Desktop clone, review, commit and push. Verify hosting separately. No deployment has been performed here.

See `README_REFONTE_SITE_20261120_FR.txt` for complete publication steps.

## Download safety

The supplied archives contained source code, not Windows/Linux/macOS binaries. The download links are intentionally disabled until the operator uploads real assets and explicitly sets their `status` to `published` and `url` to a verified location in `site-config.json`. Each edition/OS/architecture has an independent entry. SHA-256 is recommended.

## WWW connector presets

`addons/www/*.json` are WysiQ-importable declarative connector templates. The ZIP in that folder must be EXTRACTED and its JSON files imported individually using WWW Connection > Import connector JSON… (version 1.1.3). It is not an official signed catalogue-update ZIP and does not contain Python code or credentials. HTTP availability and licensing were not validated.

## Changelog provenance

`data/release-history.json` is the source of the shown change table and records source-code evidence for each entry. Older version allocations and dates (January, June and October 2026) are editorial reconstruction proposals, not verified release history. The 2026-11-20 date is the reviewed source state for version 1.1.3; it is not proof of a shipped installer. Keep the disclaimer visible until dated tags/releases can be linked.

## URLs and community

`community_ready` and `releases_ready` remain disabled until a real public community repository / release is ready. Do not publish the private `wysiq-org/wysiq` source tree. Do not claim tracking, cookies, registrations, license terms or public release availability not implemented by the site.

### Maintenir le journal de versions

Modifiez `data/release-history.json`, puis lancez `python site-tools/rebuild_changelog.py` : les pages `changes-fr.html` et `changes-en.html` sont régénérées ensemble. Les anciennes dates sont provisoires, ne les déclarez pas officielles sans preuve.

### Aides WWW

L’aide WWW est disponible en FR / EN / DE / ES / IT dans `help/<lang>/www_connection.html`.
