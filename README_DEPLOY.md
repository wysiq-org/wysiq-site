# WysiQ World — déploiement du site (révision 27 novembre 2026)

Ce dépôt contient **le site public statique WysiQ**, pas le code source Python de l'application.

## 1. Publier d'abord sur GitHub Pages

1. Sauvegarder le clone local du dépôt `wysiq-org/wysiq-site`.
2. Décompresser l'archive livrée, puis copier **le contenu** de son dossier `wysiq-site/` dans le clone, et non le dossier complet comme un sous-dossier.
3. Préserver `.git/` et `.github/` du clone. Les fichiers `.github/workflows/videos-index.yml` fournis peuvent être fusionnés, pas supprimés.
4. Contrôler les fichiers en attente dans GitHub Desktop, faire **Commit to main**, puis **Push origin**.
5. Contrôler la page `https://wysiq-org.github.io/wysiq-site/`, ainsi que les pages `fr.html`, `en.html`, `de.html`, `es.html`, `it.html`, `store-fr.html`, `editions-fr.html` et `downloads-fr.html`.
6. Contrôler l'onglet Actions / déploiement GitHub Pages. Le domaine principal actuel de préproduction reste GitHub Pages, tant que les DNS n'ont pas été configurés.

La compilation du site est **entièrement statique**. Aucune base de données, aucun serveur Python et aucune clé privée ne sont nécessaires pour l'héberger.

## 2. Noms de domaine : ne pas casser le site actuellement en ligne

Objectif : `https://www.wysiq.net/` comme domaine principal ; `wysiq.fr`, `wysiq.eu` et `wysiq.org` redirigés vers lui.

**Ne pas déposer de fichier `CNAME` et ne pas changer les URL canoniques avant que le DNS et GitHub Pages ne soient prêts.**

Quand la configuration du domaine est prête :

1. Configurer `www.wysiq.net` dans **GitHub > Settings > Pages > Custom domain** et mettre en place le CNAME DNS demandé par GitHub Pages.
2. Configurer au besoin le domaine nu `wysiq.net` selon la documentation GitHub Pages.
3. Activer HTTPS et vérifier l'accès au site par `https://www.wysiq.net/`.
4. Régénérer les pages et le sitemap avec :

   ```bash
   WYSIQ_PUBLIC_BASE=https://www.wysiq.net/ python site-tools/build_world_site.py
   ```

5. À ce moment uniquement, créer `CNAME` contenant `www.wysiq.net`, si GitHub Pages ne l'a pas déjà créé à travers ses paramètres.
6. Faire des **redirections HTTP 301** depuis les trois autres domaines chez le registrar/hébergeur, de préférence en conservant le chemin.
7. Vérifier les URL canoniques, `robots.txt`, `sitemap.xml`, les balises `hreflang` et les URLs des images OG.

**Important :** cette livraison n'effectue aucune configuration DNS ou GitHub à distance. `www.wysiq.net` est affiché comme **domaine prévu**, pas comme site déjà opérationnel.

## 3. Mises à jour et reconstruction locale

Les **50 pages publiques** (10 rubriques × 5 langues), les redirections de compatibilité `connectors-*.html`, le sitemap et les packs sont générés par :

```bash
python site-tools/build_world_site.py
```

Prérequis pour la génération des pages : Python 3.10+ standard library. Les traductions sont dans `site-tools/world_content.py` ; les données téléchargeables de base sont dans `data/www-addons.json` et `addons/www/*.json`.

Pour recréer les copies WebP à partir des captures **réelles** de WysiQ :

```bash
python -m pip install pillow
python site-tools/optimize_screens.py
```

Ne pas remplacer les captures de l'application par des illustrations de dashboards ou des graphiques inventés.

## 4. Activation des vrais téléchargements de WysiQ

Les pages de téléchargement proposent **World** et **Enterprise** sur Windows, Linux et macOS, avec plusieurs architectures.

Chaque binaire doit être construit et validé indépendamment. Aucun exécutable n'était fourni dans les archives de départ. Par conséquent, tous les liens sont désactivés dans `site-config.json`.

Pour chaque build réel, renseigner `site-config.json > downloads > world_windows_x64` (ou autre clé), en complétant **tous** les champs essentiels :

```json
{
  "version": "<version réelle du build>",
  "status": "published",
  "url": "https://github.com/ORGANISATION/REPOSITORY/releases/download/RELEASE/ACTUAL-FILE.zip",
  "sha256": "<64 chiffres hexadécimaux réels>",
  "size": "<taille vérifiée>",
  "published_at": "<AAAA-MM-JJ>"
}
```

Le JavaScript du site ne rend le lien actif que si `status=published`, l'URL est valable et la somme SHA-256 est complète. **Ne jamais recopier un ancien binaire Free/Standard en le renommant World** sans recompiler et valider ses capacités.

Les éditions IA/MCP/MQTT ne sont **pas** présentées comme publiées.

## 5. Global Data Store et catalogue V3

- D'après l'état projet fourni, Global V3 (manifest v69) référence **379 modèles de connexion de 169 fournisseurs**, encore en qualification.
- **500 modèles** reste l'objectif de lancement.
- Les **14 fichiers JSON** issus du lot du 20 novembre sont effectivement présents dans `addons/www/` et leur empreinte SHA-256 est contrôlée lors de la génération du site.
- Les **8 packs ZIP starter** (France, Europe, États-Unis, monde, énergie, économie, environnement, retraites) sont construits depuis ces 14 fichiers existants. Ces packs sont des regroupements de modèles, pas des certificats de validité des API en temps réel.
- Le manifeste complet Global V3 et ses 379 définitions **ne figurent pas dans les sources remises pour cette refonte**. Ne pas les afficher comme téléchargeables avant d'avoir reçu leurs fichiers, établi un inventaire et effectué les tests.

Fichiers : `data/catalog-status.json`, `data/www-addons.json`, `data/store-packs.json`.

La recherche actuelle filtre les modèles publiés par **région, fournisseur/texte et domaine** ; les filtres sur les fréquences, unités et périodes seront ajoutés à l'import du catalogue complet qualifié.

## 6. Correctifs, vidéos, livres blancs

- L'historique `data/release-history.json` garde 35 entrées (1.1.0–1.1.3). Les dates antérieures à 1.1.3 sont **rétrospectives et provisoires**. La page publique signale ce statut.
- Les benchmarks RTE sont **un protocole et des vidéos futures**, pas une mesure publiée. Ne pas inventer de chronométrages.
- Le dossier `videos/` et `.github/workflows/videos-index.yml` sont conservés. La page `videos-*.html` lit `videos/index.json` pour afficher les fichiers MP4/WebM lorsqu'ils existent.
- Un **nouveau document de vision en HTML, en cinq langues**, est disponible via `papers-*.html` et `vision-*.html`.
- Les anciens PDF/DOCX d'octobre 2026 sont conservés et **clairement identifiés comme archives** : leurs éditions et messages ne correspondent plus forcément au positionnement actuel.
- Le gros de la documentation technique historique reste en anglais, même si le site principal et les parcours sont désormais en cinq langues. Voir `help-*.html`.

## 7. Contrôles de publication

- Vérifier la navigation et l'absence de liens locaux cassés.
- Ouvrir sur mobile et écran 4K les cinq accueils, le store, les éditions, les téléchargements et les benchmarks.
- Sur le store : recherche NASA → 1 modèle, région France → 5 modèles, domaine Retraites → 2 modèles.
- Sur les téléchargements : **aucun lien vers un exécutable** tant qu'il n'est pas activé dans le JSON.
- Vérifier les huit ZIP packs et les quatorze JSON.
- Contrôler que l'ancienne version est bien archivée avant publication si une restauration peut être nécessaire.
