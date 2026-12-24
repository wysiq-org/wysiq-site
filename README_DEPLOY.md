# WysiQ — déploiement du site (refonte Discover, 7 décembre 2026)

Ce dépôt contient **le site public statique WysiQ**, pas le code de l'application.
Porte d'entrée : **WysiQ Discover**. Deux éditions de base : Discover et Enterprise ; extension Expert AI envisagée pour chacune.

## 1. Publier sur GitHub Pages

1. Sauvegarder le clone local de `wysiq-org/wysiq-site`.
2. Copier **le contenu** du dossier `wysiq-site/` livré à la racine du clone (ne pas créer un sous-dossier).
3. Préserver `.git/` et `.github/` du clone.
4. GitHub Desktop : vérifier les fichiers, **Commit to main**, puis **Push origin**.
5. Contrôler `https://wysiq-org.github.io/wysiq-site/` puis `fr.html`, `discover-fr.html`, `editions-fr.html`, `catalog-fr.html`, `guides-fr.html`, `help-fr.html`.

Site entièrement statique : ni serveur, ni base de données, ni clé, ni cookie, ni script tiers.
Les polices (Source Serif 4, Source Sans 3, licence SIL OFL) sont servies depuis `assets/fonts/`.

## 2. Domaine wysiq.net

Objectif : `https://www.wysiq.net/` en domaine principal ; `wysiq.fr`, `wysiq.eu`, `wysiq.org` redirigés (HTTP 301).
**Ne pas créer de fichier `CNAME` avant que le DNS et GitHub Pages soient prêts.** Ensuite :

```bash
WYSIQ_PUBLIC_BASE=https://www.wysiq.net/ python site-tools/build_world_site.py
```

(régénère URL canoniques, `hreflang`, Open Graph, `sitemap.xml`, `robots.txt`), puis créer `CNAME` avec `www.wysiq.net`.

## 3. Régénérer le site

```bash
python site-tools/build_world_site.py
```

Python 3.10+ (bibliothèque standard uniquement). Une seule architecture pour les cinq langues :

| Fichier | Rôle |
|---|---|
| `site-tools/build_world_site.py` | générateur de toutes les pages (FR, EN, DE, ES, IT) |
| `site-tools/site_i18n.py` | textes des nouvelles pages ; `python site-tools/site_i18n.py` vérifie qu'aucune langue ne manque |
| `site-tools/world_content.py`, `world_only_content.py` | textes conservés (évolutions, démonstrations mesurées, modèles téléchargeables) |
| `site-tools/help_source/<lang>/*.txt` | aide intégrée de WysiQ (copie de `xiquery/help_standard`), convertie en `docs/manual/<lang>/*.html` |
| `site-tools/catalog_stats.py` | produit les chiffres du catalogue |
| `data/themes.json` | les 20 univers (5 langues) et leur correspondance avec les thèmes historiques |
| `data/catalog-stats.json`, `data/catalog-providers.json` | chiffres et liste des sites fournisseurs, générés |
| `assets/wysiq.css`, `assets/wysiq.js` | style et scripts du nouveau site |
| `site-tools/archive/build_world_site_20261128.py` | ancien générateur, conservé pour référence |

Pages générées : 17 rubriques + 20 pages d'univers + 48 pages de manuel, chacune en 5 langues (425 pages),
plus les redirections des anciennes adresses (`versions-*`, `editions-*`, `connectors-*`, `vision-*`).

## 4. Mettre à jour les chiffres du catalogue

Les chiffres ne sont **jamais saisis à la main** dans les pages.

Aujourd'hui, depuis le catalogue historique livré avec WysiQ :

```bash
python site-tools/catalog_stats.py --www-assets C:/WysiQ/SRCNEW3/xiquery/assets/www
python site-tools/build_world_site.py
```

Résultat au 3 décembre 2026 : 1 037 connecteurs, 162 définitions de sites, 13 univers sur 20 couverts.
« Producteurs qualifiés » et « Pays représentés » restent **en attente** (valeur `null`) : le catalogue historique ne
distingue pas producteurs et portails, et sa couverture est un texte libre.

Quand WysiNetData sera opérationnel, fournir un export `wysinetdata.public-stats/1` (format décrit en tête de
`catalog_stats.py`) :

```bash
python site-tools/catalog_stats.py --wysinetdata wysinetdata_public.json
python site-tools/build_world_site.py
```

Les compteurs sont aussi relus par le navigateur depuis `data/catalog-stats.json` : remplacer ce seul fichier met
à jour les compteurs affichés, même sans régénérer les pages (les pages d'univers, elles, demandent une régénération).

L'étiquette historique `religion_culture` (OWID, Eurostat) n'est volontairement associée ni à « Culture et
patrimoine » ni à « Religions » : la répartition doit être faite lors de la qualification.

## 5. Activer un téléchargement

Tous les boutons restent inactifs. Pour chaque build réel, renseigner `site-config.json > downloads > <clé>`
(`world_windows_x64`, `enterprise_macos_arm64`, …) :

```json
{"version": "<version réelle>", "status": "published",
 "url": "https://github.com/ORGANISATION/DEPOT/releases/download/TAG/FICHIER.zip",
 "sha256": "<64 caractères hexadécimaux>", "size": "<taille>", "published_at": "<AAAA-MM-JJ>"}
```

Le bouton ne s'active que si `status=published`, l'URL est en HTTPS et le SHA-256 complet.

## 6. Informations légales

`site-config.json > publisher` (`name`, `address`, `contact`, `registration`) est vide : la page
`legal-*.html` indique que ces informations seront publiées avant l'ouverture de www.wysiq.net.
Les compléter avant la mise en ligne sur le domaine définitif, puis régénérer.

## 7. Contrôles avant publication

- Liens internes : aucun lien cassé (contrôle effectué à la livraison : 619 fichiers HTML, 0 lien cassé).
- Accueil, World, Enterprise, Catalogue, un univers vide (ex. `theme-religions-fr.html`), Téléchargement :
  sur mobile et grand écran, dans les cinq langues.
- Modèles téléchargeables : recherche « NASA » → 1 modèle ; région France → 5 ; domaine Retraites → 2.
- Aucun lien vers un exécutable tant qu'il n'est pas publié dans `site-config.json`.

## Guides illustrés

Les onze guides anglais fournis sont dans `docs/guides/`, avec leurs images et CSV. Le répertoire est généré dans les cinq langues par `site-tools/illustrated_guides.py`. Les 48 rubriques du manuel par langue restent disponibles. Aucun changement aux exécutables.
