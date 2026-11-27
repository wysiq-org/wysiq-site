# Refonte WysiQ : plateforme et onglet Versions (28 novembre 2026)

## Principes de présentation

1. **L'accueil décrit WysiQ comme plateforme**, avec trois familles d'accès : fichiers, WWW et bases de données distantes. Les connexions aux bases distantes sont mentionnées comme faisant partie du périmètre global, et **ne sont pas disponibles dans la version World proposée aujourd'hui**.
2. Le nouvel onglet **Versions** (FR/EN/DE/ES/IT) ne présente que **WysiQ World**. Les anciennes pages `editions-*.html` redirigent vers `versions-*.html#world` pour conserver les anciens liens.
3. **WysiQ World** : sources *Files + WWW* (CSV, XLSX, Parquet, fichiers locaux/partagés et catalogues API WWW). La seule base de données locale utilisée est celle du **workspace courant**. Les connexions à d'autres fichiers DuckDB locaux ou à des serveurs Oracle, SQL Server, PostgreSQL, MySQL ne sont pas proposées par World.
4. La page Versions décrit toutes les fonctionnalités graphiques et analytiques, puis affiche les **six architectures** : Windows x86-64, Windows ARM64, Linux x86-64, Linux ARM64, macOS Apple Silicon ARM64, macOS Intel x86-64.
5. **Apple Silicon** est indiqué sans nom de génération de puce (ni M1, ni M2, etc.).
6. Les téléchargements des applications restent **inactifs** jusqu'à la publication d'un fichier réel validé (version, URL HTTPS, SHA-256) dans `site-config.json`.
7. Le catalogue WWW est inchangé. Une aide explique qu'à l'importation d'un ZIP, on choisit le modèle `.json` et non `manifest.json`.

## Installation dans GitHub Desktop

Décompresser le patch. Copier le **contenu** du dossier `wysiq-site` de l'archive à la racine du dépôt local :

`C:\WysiQ\SITE WYSIQ\wysiq-site`

Accepter le remplacement des fichiers et ne pas modifier `.git`. Dans GitHub Desktop, inspecter les modifications, puis **Commit to main** et **Push origin**. Les nouveaux fichiers `versions-fr.html`, `versions-en.html`, `versions-de.html`, `versions-es.html`, `versions-it.html` doivent apparaître.

## Vérifications

- `fr.html` : nouvelle accroche WysiQ, les trois familles d'accès, et le bouton Versions.
- `versions-fr.html` : World comme seule version, sources incluses/exclues, puis téléchargements par OS.
- `downloads-fr.html` : Apple Silicon sans générations M.
- `editions-fr.html` : redirection vers `versions-fr.html#world`.
- `fr.html#parcours` : ancre conservée.
- Les mêmes chemins existent pour les cinq langues.

Le site n'est **pas envoyé automatiquement** sur GitHub ; le Push doit être effectué sur le poste de développement. Pour régénérer les pages modifiées :

`python site-tools/build_world_site.py`

Après régénération, le script peut recréer les packs ZIP de démonstration (archive ZIP possiblement différente alors que les modèles JSON sont identiques) ; ne publier ces packs que s'ils ont été revalidés.
