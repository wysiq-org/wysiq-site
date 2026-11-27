# WysiQ World — site public à édition unique (27 novembre 2026)

Une seule édition est désormais annoncée : **WysiQ World**.

- Navigation, page d'accueil, catalogue WWW, téléchargements, documentation et livre blanc de présentation sont consacrés exclusivement à World.
- Le comparatif de produits a été retiré. Les anciennes URLs `editions-*.html` redirigent vers la section World de la page d'accueil et sont exclues du sitemap.
- Les téléchargements n'ont que les 6 plateformes World ; les liens restent inactifs sans binaire publié et empreinte SHA-256.
- L'historique technique original est conservé en JSON, mais les deux entrées concernant les anciennes éditions ne sont plus affichées publiquement.
- `fr.html#parcours` est maintenant un ancrage explicite ; `#journey` continue d'exister comme alias pour les anciens liens.
- La régénération passe toujours par `python site-tools/build_world_site.py`, qui charge aussi `world_only_content.py`.

Le site reste compatible avec son déploiement GitHub Pages actuel. Aucune configuration DNS n'est changée.
