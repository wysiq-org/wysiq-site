"""WysiQ Discover / Enterprise / Expert AI and guides-site localization.

This file overrides December 3 World 1000 positioning without losing the
historical source copy. All new public UI strings have five translations.
"""


def apply(S, L, languages):
    def put(key, fr, en, de, es, it):
        S[key] = L(fr, en, de, es, it)

    # Rename obsolete product copy in existing content while retaining the
    # underlying feature descriptions and still-unpublished licensing status.
    for key in (
        'nav_world', 'cta_try', 'world_lead', 'world_contains',
        'world_excluded', 'world_no_ai', 'world_licence', 'ent_lead',
        'ent_caps_title', 'ai_text', 'end_text', 'aip_lead', 'dl_h1',
        'leg_software_text', 'pap_next', 'cat_title',
    ):
        v = S.get(key)
        if isinstance(v, dict):
            S[key] = {lg: text.replace('WysiQ World 1000', 'WysiQ Discover').replace('WysiQ World', 'WysiQ Discover')
                      for lg, text in v.items()}

    put('nav_world', 'Discover', 'Discover', 'Discover', 'Discover', 'Discover')
    put('nav_editions', 'Éditions', 'Editions', 'Editionen', 'Ediciones', 'Edizioni')
    put('nav_guides', 'Guides', 'Guides', 'Anleitungen', 'Guías', 'Guide')
    put('cta_try', 'Découvrir WysiQ', 'Explore WysiQ', 'WysiQ entdecken', 'Descubrir WysiQ', 'Scopri WysiQ')
    put('cta_editions', 'Comparer les éditions', 'Compare editions', 'Editionen vergleichen', 'Comparar ediciones', 'Confronta le edizioni')
    put('cta_guides', 'Explorer les guides', 'Explore guides', 'Anleitungen entdecken', 'Explorar guías', 'Esplora le guide')
    put('cta_discover', 'Voir Discover', 'Explore Discover', 'Discover ansehen', 'Ver Discover', 'Scopri Discover')
    put('cta_ai_option', 'Découvrir Expert AI', 'Explore Expert AI', 'Expert AI entdecken', 'Descubrir Expert AI', 'Scopri Expert AI')
    put('slogan', 'What You See Is Your Query', 'What You See Is Your Query', 'What You See Is Your Query', 'What You See Is Your Query', 'What You See Is Your Query')
    put('home_title', 'WysiQ — découvrir, analyser et simuler les données', 'WysiQ — discover, analyse and simulate data', 'WysiQ — Daten entdecken, analysieren und simulieren', 'WysiQ — descubrir, analizar y simular datos', 'WysiQ — scoprire, analizzare e simulare i dati')
    put('home_audience', 'Pour les particuliers, étudiants, chercheurs, analystes et entreprises. Commencez avec vos fichiers et les sources WWW ; connectez les bases distantes avec Enterprise.',
        'For individuals, students, researchers, analysts and companies. Start with files and WWW sources; connect remote databases with Enterprise.',
        'Für Privatpersonen, Studierende, Forschende, Analysten und Unternehmen. Beginnen Sie mit Dateien und WWW-Quellen; verbinden Sie entfernte Datenbanken mit Enterprise.',
        'Para particulares, estudiantes, investigadores, analistas y empresas. Empiece con archivos y fuentes WWW; conecte bases remotas con Enterprise.',
        'Per privati, studenti, ricercatori, analisti e aziende. Inizia con file e fonti WWW; collega database remoti con Enterprise.')
    put('ed_title', 'Trois évolutions, un même espace d’analyse.', 'Three paths, one analytical workspace.', 'Drei Wege, ein Analyse-Arbeitsplatz.', 'Tres opciones, un espacio de análisis.', 'Tre percorsi, un unico ambiente di analisi.')
    put('ed_world', 'Découvrez les données publiques et vos propres fichiers : CSV, Excel, Parquet, et les tables du workspace DuckDB. Analyse, visualisation, règles et simulations, sans connexion à une base distante.',
        'Discover public data and your own files: CSV, Excel, Parquet and DuckDB workspace tables. Analysis, visualisation, rules and simulation, without remote database access.',
        'Entdecken Sie öffentliche Daten und eigene Dateien: CSV, Excel, Parquet und Tabellen im DuckDB-Workspace. Analyse, Visualisierung, Regeln und Simulation – ohne externe Datenbankverbindung.',
        'Descubra datos públicos y archivos propios: CSV, Excel, Parquet y tablas del workspace DuckDB. Análisis, visualización, reglas y simulación, sin bases de datos remotas.',
        'Scopri dati pubblici e file personali: CSV, Excel, Parquet e tabelle nel workspace DuckDB. Analisi, grafici, regole e simulazioni, senza database remoti.')
    put('ed_enterprise', 'Toutes les fonctions Discover, plus les connexions aux bases distantes et aux systèmes de données de l’entreprise (selon les connecteurs validés).',
        'Everything in Discover, plus connections to remote databases and enterprise information systems (subject to verified adapters).',
        'Alle Discover-Funktionen plus Anbindungen an entfernte Datenbanken und Unternehmenssysteme (je nach geprüftem Adapter).',
        'Todas las funciones Discover, más conexiones a bases remotas y sistemas empresariales (según los conectores validados).',
        'Tutte le funzioni Discover, più connessioni a database remoti e sistemi aziendali (secondo i connettori verificati).')
    put('ed_ai', 'Expert AI est une extension facultative : elle peut enrichir Discover ou Enterprise, sans imposer de connexion à une base de données d’entreprise. Offre et livraison en préparation.',
        'Expert AI is an optional extension: it can enhance Discover or Enterprise without requiring an enterprise database connection. Offering and release are in preparation.',
        'Expert AI ist eine optionale Erweiterung für Discover oder Enterprise, ohne Pflicht zur Verbindung mit Unternehmensdatenbanken. Angebot und Veröffentlichung in Vorbereitung.',
        'Expert AI es una extensión opcional para Discover o Enterprise, sin necesidad de conectar una base empresarial. Oferta y publicación en preparación.',
        'Expert AI è un’estensione facoltativa per Discover o Enterprise, senza obbligo di collegare un database aziendale. Offerta e rilascio in preparazione.')
    put('ed_ai_label', 'Extension optionnelle', 'Optional extension', 'Optionale Erweiterung', 'Extensión opcional', 'Estensione facoltativa')
    put('ed_ai_combos', 'Discover + Expert AI   ou   Enterprise + Expert AI', 'Discover + Expert AI   or   Enterprise + Expert AI', 'Discover + Expert AI   oder   Enterprise + Expert AI', 'Discover + Expert AI   o   Enterprise + Expert AI', 'Discover + Expert AI   oppure   Enterprise + Expert AI')
    put('world_title', 'WysiQ Discover — explorez les données à votre façon', 'WysiQ Discover — explore data your way', 'WysiQ Discover — Daten auf Ihre Weise erkunden', 'WysiQ Discover — explore los datos a su manera', 'WysiQ Discover — esplora i dati a modo tuo')
    put('world_h1', 'Explorez les données. Découvrez ce qu’elles révèlent.', 'Explore data. Discover what it reveals.', 'Daten erkunden. Zusammenhänge entdecken.', 'Explore los datos. Descubra qué revelan.', 'Esplora i dati. Scopri cosa rivelano.')
    put('world_lead', 'WysiQ Discover est une véritable application d’exploration, pas une démonstration d’Enterprise. Croisez les fichiers locaux et partagés avec les sources WWW du catalogue et analysez vos séries, règles et scénarios.',
        'WysiQ Discover is a full exploration application, not an Enterprise demo. Combine local and shared files with catalogue WWW sources to analyse series, rules and scenarios.',
        'WysiQ Discover ist eine vollständige Anwendung, keine Enterprise-Demo. Kombinieren Sie lokale und freigegebene Dateien mit WWW-Quellen aus dem Katalog und analysieren Sie Zeitreihen, Regeln und Szenarien.',
        'WysiQ Discover es una aplicación completa, no una demo de Enterprise. Combine archivos locales y compartidos con fuentes WWW para analizar series, reglas y escenarios.',
        'WysiQ Discover è un’applicazione completa, non una demo Enterprise. Combina file locali e condivisi con fonti WWW per analizzare serie, regole e scenari.')
    put('world_1000_title', 'Un catalogue réel, en développement', 'A real catalogue, still growing', 'Ein realer Katalog, der weiter wächst', 'Un catálogo real, en desarrollo', 'Un catalogo reale, in crescita')
    put('world_1000_text', 'Le catalogue distingue les sites fournisseurs, les définitions de connecteurs et les producteurs de données. Le nombre de connecteurs ne mesure pas le nombre de sites. Nous publions les chiffres connus et signalons les producteurs non encore qualifiés : l’objectif à long terme de 1 000 producteurs n’est pas présenté comme acquis.',
        'The catalogue distinguishes provider sites, connector definitions and data producers. Connector counts are not site counts. We publish known figures and flag producers not yet qualified; the long-term goal of 1,000 producers is not presented as achieved.',
        'Der Katalog trennt Anbieter-Websites, Konnektordefinitionen und Datenproduzenten. Die Zahl der Konnektoren entspricht nicht der Zahl der Websites. Wir veröffentlichen belegte Zahlen und kennzeichnen ungeprüfte Produzenten; das langfristige Ziel von 1.000 Produzenten gilt nicht als erreicht.',
        'El catálogo distingue sitios proveedores, conectores y productores de datos. El número de conectores no equivale al de sitios. Publicamos cifras contrastadas y señalamos productores sin verificar; la meta de 1.000 productores no se presenta como alcanzada.',
        'Il catalogo distingue siti fornitori, definizioni dei connettori e produttori di dati. I connettori non equivalgono ai siti. Pubblichiamo le cifre verificate e segnaliamo i produttori non ancora qualificati; l’obiettivo di 1.000 produttori non è raggiunto.')
    put('world_no_ai', 'WysiQ Discover s’utilise sans IA. Expert AI pourra être ajouté séparément, sans base distante.',
        'WysiQ Discover works without AI. Expert AI can be added separately, without a remote database.',
        'WysiQ Discover funktioniert ohne KI. Expert AI kann später unabhängig von entfernten Datenbanken ergänzt werden.',
        'WysiQ Discover funciona sin IA. Expert AI podrá añadirse sin base de datos remota.',
        'WysiQ Discover funziona senza IA. Expert AI potrà essere aggiunto senza database remoti.')
    put('world_licence', 'La diffusion large de Discover est envisagée ; gratuité, prix et licence définitive restent à décider.',
        'Discover is intended for broad distribution; free access, prices and final licence terms remain undecided.',
        'Discover soll breit verfügbar werden; kostenloser Zugang, Preise und Lizenzbedingungen sind noch offen.',
        'Se prevé una amplia distribución de Discover; gratuidad, precios y licencia final aún no están decididos.',
        'Si prevede una diffusione ampia di Discover; gratuità, prezzi e licenza definitiva sono ancora da definire.')
    put('world_contains', 'Ce que contient WysiQ Discover', 'What WysiQ Discover includes', 'Funktionen von WysiQ Discover', 'Qué incluye WysiQ Discover', 'Cosa include WysiQ Discover')
    put('cmp_title', 'Discover et Enterprise : quelles différences ?', 'Discover and Enterprise: what differs?', 'Discover und Enterprise im Vergleich', 'Discover y Enterprise: diferencias', 'Discover ed Enterprise: le differenze')
    put('cta_compare', 'Comparer les éditions', 'Compare editions', 'Editionen vergleichen', 'Comparar ediciones', 'Confronta le edizioni')
    put('ent_caps_title', 'Ce qu’Enterprise ajoute à Discover', 'What Enterprise adds to Discover', 'Was Enterprise zu Discover ergänzt', 'Qué añade Enterprise a Discover', 'Cosa aggiunge Enterprise a Discover')
    put('ai_title', 'Expert AI : une option, deux éditions possibles.', 'Expert AI: one option, two possible editions.', 'Expert AI: eine Option für beide Editionen.', 'Expert AI: una opción para ambas ediciones.', 'Expert AI: un’opzione per entrambe le edizioni.')
    put('ai_text', 'Expert AI pourra enrichir aussi bien Discover qu’Enterprise, avec des modèles locaux ou cloud configurés par l’utilisateur. La publication commerciale reste en préparation.',
        'Expert AI can enhance either Discover or Enterprise with user-configured local or cloud models. A public release has not been announced.',
        'Expert AI kann Discover oder Enterprise mit lokal oder in der Cloud konfigurierten Modellen erweitern. Eine öffentliche Veröffentlichung ist noch nicht angekündigt.',
        'Expert AI podrá ampliar Discover o Enterprise con modelos locales o en la nube configurados por el usuario. Su publicación sigue en preparación.',
        'Expert AI potrà arricchire Discover o Enterprise con modelli locali o cloud configurati dall’utente. Il rilascio pubblico è in preparazione.')
    put('aip_title', 'WysiQ Expert AI — extension optionnelle', 'WysiQ Expert AI — optional extension', 'WysiQ Expert AI — optionale Erweiterung', 'WysiQ Expert AI — extensión opcional', 'WysiQ Expert AI — estensione facoltativa')
    put('aip_h1', 'L’IA complète l’analyse, sans la remplacer.', 'AI extends your analysis, without replacing it.', 'KI ergänzt die Analyse, ohne sie zu ersetzen.', 'La IA amplía el análisis, sin sustituirlo.', 'L’IA amplia l’analisi, senza sostituirla.')
    put('aip_lead', 'Expert AI est envisagé en complément de Discover comme d’Enterprise. L’IA locale ou cloud reste facultative ; aucune version Expert AI n’est encore annoncée en téléchargement.',
        'Expert AI is planned as an option for either Discover or Enterprise. Local or cloud AI remains optional; no Expert AI download has been announced.',
        'Expert AI ist als Ergänzung für Discover und Enterprise geplant. Lokale oder Cloud-KI bleibt optional; ein Download wurde noch nicht angekündigt.',
        'Expert AI se prevé como complemento de Discover o Enterprise. La IA local o cloud es opcional; aún no se anuncia ninguna descarga.',
        'Expert AI è previsto come opzione per Discover o Enterprise. L’IA locale o cloud resta facoltativa; non è stato annunciato alcun download.')
    put('dl_h1', 'Télécharger WysiQ Discover ou Enterprise', 'Download WysiQ Discover or Enterprise', 'WysiQ Discover oder Enterprise herunterladen', 'Descargar WysiQ Discover o Enterprise', 'Scarica WysiQ Discover o Enterprise')
    put('pap_next', 'Un nouveau livre blanc sur Discover, Enterprise et Expert AI sera publié après relecture.',
        'A new white paper on Discover, Enterprise and Expert AI will be published after review.',
        'Ein Whitepaper zu Discover, Enterprise und Expert AI folgt nach Überprüfung.',
        'Tras la revisión se publicará un nuevo libro blanco de Discover, Enterprise y Expert AI.',
        'Un nuovo white paper su Discover, Enterprise ed Expert AI sarà pubblicato dopo la revisione.')
    put('closing', 'WysiQ — Explore. Analyze. Understand. Simulate.', 'WysiQ — Explore. Analyze. Understand. Simulate.', 'WysiQ — Explore. Analyze. Understand. Simulate.', 'WysiQ — Explore. Analyze. Understand. Simulate.', 'WysiQ — Explore. Analyze. Understand. Simulate.')

    # Editions and guides use their own complete translations.
    put('editions_h1', 'Du premier graphique à l’analyse assistée par IA.', 'From your first chart to AI-assisted analysis.', 'Vom ersten Diagramm bis zur KI-gestützten Analyse.', 'Del primer gráfico al análisis asistido por IA.', 'Dal primo grafico all’analisi assistita dall’IA.')
    put('editions_lead', 'Discover et Enterprise partagent le même environnement graphique et scientifique. Expert AI est une extension envisageable sur chacune des deux éditions.',
        'Discover and Enterprise share the same graphical and scientific environment. Expert AI is an optional extension planned for either edition.',
        'Discover und Enterprise nutzen dieselbe grafische und wissenschaftliche Umgebung. Expert AI ist für beide Editionen als Option geplant.',
        'Discover y Enterprise comparten el mismo entorno gráfico y científico. Expert AI es una extensión prevista para ambas ediciones.',
        'Discover ed Enterprise condividono lo stesso ambiente grafico e scientifico. Expert AI è previsto come opzione per entrambe.')
    put('editions_base', 'Deux éditions de base', 'Two base editions', 'Zwei Basiseditionen', 'Dos ediciones base', 'Due edizioni di base')
    put('editions_ai', 'Une intelligence en option', 'An optional AI layer', 'Eine optionale KI-Ebene', 'Una capa de IA opcional', 'Un livello IA facoltativo')
    put('editions_table', 'Capacités par édition', 'Features by edition', 'Funktionen je Edition', 'Funciones por edición', 'Funzioni per edizione')
    put('editions_footer', 'Les fonctions présentes dans les sources ne constituent pas une annonce de téléchargement. Les exécutables et les licences seront publiés uniquement après validation.',
        'Features found in source code are not a download announcement. Binaries and licence terms will be published only after validation.',
        'Im Quellcode vorhandene Funktionen sind keine Ankündigung einer Download-Version. Programme und Lizenzen werden erst nach Prüfung veröffentlicht.',
        'La presencia de funciones en el código no anuncia su descarga. Los ejecutables y las licencias se publicarán tras su validación.',
        'Le funzioni presenti nel codice non equivalgono a un download annunciato. Eseguibili e licenze saranno pubblicati solo dopo la verifica.')
    put('editions_matrix_ai', 'Expert AI ne dépend pas des connexions aux bases distantes : c’est une extension de l’édition choisie.',
        'Expert AI does not depend on remote database connectors: it extends whichever edition you choose.',
        'Expert AI setzt keine entfernten Datenbankverbindungen voraus: Es erweitert die gewählte Edition.',
        'Expert AI no depende de conectores a bases remotas: amplía la edición que elija.',
        'Expert AI non richiede connettori a database remoti: amplia l’edizione scelta.')
    put('guide_title', 'Guides de WysiQ — apprendre chaque module', 'WysiQ guides — learn each module', 'WysiQ-Anleitungen — Module kennenlernen', 'Guías de WysiQ — aprender cada módulo', 'Guide WysiQ — conoscere ogni modulo')
    put('guide_h1', 'Des guides pour chaque étape de votre analyse.', 'Guides for every step of your analysis.', 'Anleitungen für jeden Schritt Ihrer Analyse.', 'Guías para cada etapa de su análisis.', 'Guide per ogni fase dell’analisi.')
    put('guide_lead', 'Retrouvez les aides HTML des modules WysiQ, lisibles directement sur le site. Une page par sujet, avec un accès au manuel complet.',
        'Browse WysiQ module help in HTML on the website. One page per topic, with access to the full manual.',
        'Lesen Sie die HTML-Hilfen der WysiQ-Module direkt auf der Website. Eine Seite je Thema und Zugang zum vollständigen Handbuch.',
        'Consulte las ayudas HTML de los módulos WysiQ directamente en el sitio. Una página por tema y acceso al manual completo.',
        'Consulta le guide HTML dei moduli WysiQ direttamente sul sito. Una pagina per argomento, con accesso al manuale completo.')
    put('guide_highlights', 'Commencer par un module', 'Start with a module', 'Mit einem Modul beginnen', 'Empezar por un módulo', 'Inizia da un modulo')
    put('guide_full', 'Toutes les rubriques du manuel', 'All manual topics', 'Alle Handbuchthemen', 'Todos los temas del manual', 'Tutti gli argomenti del manuale')
    put('guide_search', 'Chercher un module ou un outil', 'Search modules or tools', 'Modul oder Werkzeug suchen', 'Buscar módulo o herramienta', 'Cerca modulo o strumento')
    put('guide_empty', 'Aucun guide ne correspond à la recherche.', 'No guide matches your search.', 'Keine passende Anleitung gefunden.', 'No hay guías para esa búsqueda.', 'Nessuna guida corrisponde alla ricerca.')
    put('guide_note', 'Les pages sont en HTML : vous pouvez utiliser la traduction automatique de votre navigateur. Les fichiers ODT pourront être mis à disposition séparément, sans gonfler les exécutables WysiQ.',
        'These pages are HTML: you can use your browser’s translation feature. ODT documents may be offered separately without increasing WysiQ executable sizes.',
        'Die Seiten sind HTML und können im Browser übersetzt werden. ODT-Dateien können separat angeboten werden, ohne die WysiQ-Programme zu vergrößern.',
        'Las páginas HTML se pueden traducir con el navegador. Los archivos ODT podrán ofrecerse aparte sin aumentar el tamaño del ejecutable.',
        'Le pagine HTML possono essere tradotte nel browser. I file ODT potranno essere offerti separatamente senza ingrandire gli eseguibili.')
    put('guide_more', 'Consulter la documentation intégrale', 'Browse complete documentation', 'Vollständige Dokumentation lesen', 'Consultar documentación completa', 'Consulta la documentazione completa')
    put('guide_count_suffix', ' rubriques disponibles', ' available topics', ' verfügbare Themen', ' temas disponibles', ' argomenti disponibili')
    put('guide_category_start', 'Premiers pas', 'Getting started', 'Erste Schritte', 'Primeros pasos', 'Primi passi')
    put('guide_category_data', 'Fichiers et tables', 'Files and tables', 'Dateien und Tabellen', 'Archivos y tablas', 'File e tabelle')
    put('guide_category_www', 'Sources et connecteurs WWW', 'WWW sources and connectors', 'WWW-Quellen und Konnektoren', 'Fuentes y conectores WWW', 'Fonti e connettori WWW')
    put('guide_category_query', 'Queries et visualisation', 'Queries and visualisation', 'Queries und Visualisierung', 'Queries y visualización', 'Query e visualizzazione')
    put('guide_category_analysis', 'Statistiques, règles et simulation', 'Statistics, rules and simulation', 'Statistik, Regeln und Simulation', 'Estadística, reglas y simulación', 'Statistiche, regole e simulazione')
    put('guide_category_enterprise', 'Bases de données d’entreprise', 'Enterprise databases', 'Unternehmensdatenbanken', 'Bases de datos empresariales', 'Database aziendali')
    put('guide_edition_hint', 'Ce guide décrit un module de l’édition Enterprise.', 'This guide covers an Enterprise-edition module.', 'Diese Anleitung beschreibt ein Enterprise-Modul.', 'Esta guía trata un módulo de Enterprise.', 'Questa guida descrive un modulo Enterprise.')
    put('guide_expert_hint', 'Les manuels reproduisent les sources actuelles, y compris les fonctions IA et les variantes Standard et Free. Leur présence ne signifie pas que ces fonctions sont disponibles dans chaque édition commerciale.',
        'Manuals reproduce current sources, including AI and Standard/Free variants. Documentation does not imply availability in every commercial edition.',
        'Die Handbücher folgen den aktuellen Quellen, einschließlich KI und Standard/Free. Nicht alle Funktionen sind in jeder kommerziellen Edition verfügbar.',
        'Los manuales reproducen las fuentes actuales, incluidas IA y las variantes Standard/Free. No todas las funciones están disponibles en cada edición comercial.',
        'I manuali riproducono le fonti attuali, inclusi IA e varianti Standard/Free. Non tutte le funzioni sono disponibili in ogni edizione commerciale.')
    put('doc_lead', 'Aide HTML issue des modules WysiQ, organisée par fonction et disponible en cinq langues. Vous pouvez également utiliser la traduction automatique du navigateur.',
        'HTML help from WysiQ modules, grouped by function and available in five languages. Browser translation is also available.',
        'HTML-Hilfe zu WysiQ-Modulen, nach Funktion geordnet und in fünf Sprachen verfügbar. Auch die Browserübersetzung ist möglich.',
        'Ayuda HTML de los módulos WysiQ, organizada por función y disponible en cinco idiomas. También puede usar la traducción del navegador.',
        'Aiuto HTML dei moduli WysiQ, organizzato per funzione e disponibile in cinque lingue. È possibile usare anche la traduzione del browser.')

    # Keep the existing technical comparison: AI is never an Enterprise-only
    # base feature. It has its own explanatory section on the editions page.
    S['cmp_rows'] = [row for row in S['cmp_rows'] if 'artificial intelligence' not in row[0]['en'].lower()]
    S['ent_caps'] = [row for row in S['ent_caps'] if 'artificial intelligence' not in row[0]['en'].lower()]
