WysiQ — Site public, refonte du 20 novembre 2026
================================================
Dossier livrable : wysiq-site/ (fichiers statiques HTML/CSS/JS/JSON).

1. POSITIONNEMENT CONFIRME PAR LES SOURCES
-------------------------------------------
La version publique indiquée dans xiquery/edition.py est 1.1.3.
WysiQ FREE / LITE : fichiers locaux, WWW, graphiques et analyses ;
                     pas de bases externes, Live étendu, IA, MCP ou Share.
WysiQ STANDARD : fichiers, WWW, bases de données externes SQL/NoSQL,
                  acquisition Live et toutes les analyses ; pas IA/MCP/Share.
WysiQ EXPERT : analyse, WWW, IA/MCP/Share ; pas de bases externes.
WysiQ ENTERPRISE : capacités réunies (hors MQTT/WysiBroker distinct).
Les Help restent multi-versions ; choisir sa distribution avant de suivre
une fonction propre à Expert/Enterprise.

2. TELECHARGEMENTS WINDOWS / LINUX / MACOS
-----------------------------------------
Pages : downloads-fr.html, downloads-en.html.
Les archives source jointes ne contenaient AUCUN binaire Win, Linux, macOS.
Les boutons de téléchargement sont donc désactivés dans le site livré.
Cela évite des liens trompeurs ou le téléchargement de sources à la place
 d'un installateur.

Pour publier un vrai build après validation :
  a. Produire et tester la distribution réelle (ex. Standard Windows x64).
  b. Placer le fichier sur GitHub Releases public ou sous downloads/ du site.
  c. Calculer son SHA-256 et conserver le résultat.
  d. Éditer site-config.json -> downloads -> standard_windows_x64 :
      "status": "published",
      "url": "https://github.com/.../releases/download/.../WysiQ...exe",
      "version": "1.1.3", "size": "... Mo", "sha256": "...",
      "published_at": "2026-..."
  e. Publier site-config.json avec le binaire. Le JS valide l'URL et active
     uniquement ce bouton, sans changer les autres systèmes ou éditions.
Autres clés : standard_linux_x64, standard_macos_arm64, standard_macos_x64,
free_*, expert_*, enterprise_*.
Ne jamais marquer « published » avant d'avoir vérifié l'asset.

3. COMPLEMENTS WWW
------------------
Page : connectors-fr.html / connectors-en.html.
14 JSON portables générés à partir des templates et définitions
xiquery/assets/www/(connectors,www_type) joints, et vérifiés avec le parseur
xiquery.www.connector_exchange.inspect(). Pas d'API testée en HTTP réel.
Les fichiers sont disponibles sous addons/www/ et dans
addons/www/WysiQ_WWW_Connecteurs_20261120.zip.
IMPORTANT : le ZIP est une collection de connecteurs JSON à extraire ;
ce n'est PAS une mise à jour de catalogue signée. L'import se fait JSON
par JSON dans WWW Connection > Import connector JSON..., WysiQ 1.1.3.
Le téléchargement d'un nouveau modèle ne garantit pas le droit d'usage,
la disponibilité du fournisseur ni un accès sans clé API.

4. CORRECTIFS ET AMELIORATIONS
------------------------------
Page : changes-fr.html / changes-en.html.
35 entrées archivées dans data/release-history.json (type, thème, texte FR,
texte EN, source fichier ou test d'où le point a été extrait).
Les dates de 1.1.0 (janvier), 1.1.1 (juin), 1.1.2 (octobre) ET l'affectation
des patchs à ces anciennes versions sont une CHRONOLOGIE RECONSTITUEE :
elles doivent être confirmées avant affichage comme dates réelles de sortie.
Pour 1.1.3, le 20/11/2026 est la date des sources, pas la preuve de sortie
publique d'une distribution.
Ne pas produire d'« historique officiel » fictif. Remplacer les dates par
les véritables tags ou changelogs une fois retrouvés.

5. MISE EN LIGNE GITHUB DESKTOP
------------------------------
Le ZIP livré ne contient pas .git. C'est intentionnel.
Sur le Dell, ouvrir dans GitHub Desktop le clone wysiq-org/wysiq-site.
Copier LE CONTENU du dossier wysiq-site/ du ZIP DANS le clone existant,
sans supprimer .git. Vérifier les changements, commit, puis Push.
Contrôler GitHub Pages / la publication effective avant d'annoncer les liens.
Aucune connexion GitHub ni déploiement OVH n'a été effectué ici.
Ne jamais publier les sources applicatives privées xiquery/ dans le site.

6. TEST LOCAL / OBSERVATIONS
---------------------------
Pour un test complet (site-config.json est chargé via fetch, pas file://) :
  cd <racine_du_site>
  python -m http.server 8000
  ouvrir http://localhost:8000/fr.html
Le CSS reste autonome hormis les polices Google (fallback système inclus).
Les sous-pages FR/EN, les modèles WWW et les liens internes sont inclus.

7. SUITE DE LA PUBLICATION
-------------------------
- Ajouter les 3/4 builds Standard, Free, Expert, Enterprise réellement validés.
- Revoir la politique commerciale, les licences et la durée des bêta avant
  de publier une promesse de gratuité.
- Vérifier sur Windows / macOS / Linux la transparence des fenêtres natives.
- Faire correspondre les lignes de l'historique aux tags source réels.

8. MISE A JOUR DES CORRECTIFS SANS TOUCHER AU HTML
---------------------------------------------------
Fichier unique de données : data/release-history.json.
Après ajout/correction d'une entrée (type, domaine, description FR/EN,
référence source) :
   python site-tools/rebuild_changelog.py
Le script reconstruit les tableaux FR+EN de changes-fr/en.html et leurs
compteurs. Consulter les deux pages avant publication. Ne remplacer les
marqueurs "Historique proposé" que si les vraies dates sont retrouvées.

9. AIDES DU SITE
----------------
Les aides générales existantes sont disponibles en FR/EN.
L'aide contextuelle nouvelle des WWW tables est disponible sur le site
en FR, EN, DE, ES et IT, depuis help/<lang>/www_connection.html.
129 références relatives cassées dans les anciennes pages
"docs/legacy-pages" ont été corrigées pour leurs guides et médias.

10. VERIFICATION DE LA REFONTE
------------------------------
Les 10 pages majeures FR/EN ont été rendues dans Chromium en injectant
le HTML/CSS local (la politique du navigateur de test interdit de
naviguer vers localhost/file://). Recherche connecteurs (14 -> 1 CNAV),
filtres historique (35), menus mobiles et liens désactivés vérifiés.
L'ensemble des liens/fichiers locaux de 386+ pages a été contrôlé :
aucune référence locale manquante après réparation de l'héritage.
Les tests n'équivalent pas à une publication GitHub Pages réelle.
