"""Texts of the WysiQ site redesign (December 2026), in FR / EN / DE / ES / IT.

Every entry is built with L(fr, en, de, es, it). Page builders read them with
tr(key, lang). Interface labels of the application (Query, Metrics, Rules & Vars,
Scenario…) stay in English in every language, as in WysiQ itself.

Rules followed by these texts (from the redesign brief):
* never present the 1 000-producer objective as reached;
* never confuse producers, portals, datasets and connectors;
* no price, no availability date, no invented figure;
* separate what exists in the current sources from what is in development.
"""
from __future__ import annotations

LANGS = ('fr', 'en', 'de', 'es', 'it')


def L(fr, en, de, es, it):
    return {'fr': fr, 'en': en, 'de': de, 'es': es, 'it': it}


S: dict = {}

# ── Shell ────────────────────────────────────────────────────────────────────
S['langname'] = L('Français', 'English', 'Deutsch', 'Español', 'Italiano')
S['skip'] = L('Aller au contenu', 'Skip to content', 'Zum Inhalt', 'Ir al contenido', 'Vai al contenuto')
S['lang_label'] = L('Langue', 'Language', 'Sprache', 'Idioma', 'Lingua')
S['menu'] = L('Menu', 'Menu', 'Menü', 'Menú', 'Menu')
S['nav_home'] = L('Accueil', 'Home', 'Startseite', 'Inicio', 'Home')
S['nav_world'] = L('WysiQ World 1000', 'WysiQ World 1000', 'WysiQ World 1000', 'WysiQ World 1000', 'WysiQ World 1000')
S['nav_enterprise'] = L('WysiQ Enterprise', 'WysiQ Enterprise', 'WysiQ Enterprise', 'WysiQ Enterprise', 'WysiQ Enterprise')
S['nav_catalog'] = L('Catalogue de données', 'Data catalogue', 'Datenkatalog', 'Catálogo de datos', 'Catalogo dati')
S['nav_features'] = L('Fonctionnalités', 'Features', 'Funktionen', 'Funcionalidades', 'Funzionalità')
S['nav_examples'] = L('Exemples et analyses', 'Examples & analyses', 'Beispiele und Analysen', 'Ejemplos y análisis', 'Esempi e analisi')
S['nav_docs'] = L('Documentation', 'Documentation', 'Dokumentation', 'Documentación', 'Documentazione')
S['nav_download'] = L('Téléchargement', 'Download', 'Download', 'Descarga', 'Download')
S['nav_decision'] = L('De la donnée à la décision', 'From data to decision', 'Von Daten zur Entscheidung', 'Del dato a la decisión', 'Dal dato alla decisione')
S['nav_ai'] = L('IA locale et cloud', 'Local and cloud AI', 'Lokale und Cloud-KI', 'IA local y en la nube', 'IA locale e cloud')
S['nav_ecosystem'] = L('WysiNetData et écosystème', 'WysiNetData and ecosystem', 'WysiNetData und Ökosystem', 'WysiNetData y ecosistema', 'WysiNetData ed ecosistema')
S['nav_legal'] = L('Informations légales et licences', 'Legal information and licences', 'Rechtliche Hinweise und Lizenzen', 'Información legal y licencias', 'Note legali e licenze')
S['nav_producers'] = L('Mentions relatives aux producteurs', 'Data producer notices', 'Hinweise zu den Datenproduzenten', 'Menciones de los productores', 'Note sui produttori di dati')
S['nav_store'] = L('Modèles de connecteurs téléchargeables', 'Downloadable connector templates', 'Herunterladbare Konnektorvorlagen', 'Plantillas de conectores descargables', 'Modelli di connettori scaricabili')
S['nav_changes'] = L('Évolutions', 'Release history', 'Änderungen', 'Novedades', 'Novità')
S['nav_papers'] = L('Livres blancs', 'White papers', 'Whitepaper', 'Libros blancos', 'White paper')
S['nav_videos'] = L('Vidéos', 'Videos', 'Videos', 'Vídeos', 'Video')
S['nav_bench'] = L('Démonstrations mesurées', 'Measured demonstrations', 'Gemessene Demonstrationen', 'Demostraciones medidas', 'Dimostrazioni misurate')
S['footer_product'] = L('Produit', 'Product', 'Produkt', 'Producto', 'Prodotto')
S['footer_data'] = L('Données', 'Data', 'Daten', 'Datos', 'Dati')
S['footer_resources'] = L('Ressources', 'Resources', 'Ressourcen', 'Recursos', 'Risorse')
S['footer_info'] = L('Informations', 'Information', 'Informationen', 'Información', 'Informazioni')
S['footer_domains'] = L(
    'Domaine principal envisagé : www.wysiq.net. Les domaines wysiq.fr, wysiq.eu et wysiq.org y seront redirigés.',
    'Planned main domain: www.wysiq.net. The wysiq.fr, wysiq.eu and wysiq.org domains will redirect to it.',
    'Geplante Hauptdomain: www.wysiq.net. Die Domains wysiq.fr, wysiq.eu und wysiq.org werden dorthin umgeleitet.',
    'Dominio principal previsto: www.wysiq.net. Los dominios wysiq.fr, wysiq.eu y wysiq.org redirigirán a él.',
    'Dominio principale previsto: www.wysiq.net. I domini wysiq.fr, wysiq.eu e wysiq.org vi saranno reindirizzati.')
S['footer_data_note'] = L(
    'Les données appartiennent à leurs producteurs. WysiQ en facilite l’accès dans le respect de leurs licences et conditions d’utilisation.',
    'Data belongs to its producers. WysiQ makes it easier to access while respecting their licences and terms of use.',
    'Die Daten gehören ihren Produzenten. WysiQ erleichtert den Zugang unter Beachtung ihrer Lizenzen und Nutzungsbedingungen.',
    'Los datos pertenecen a sus productores. WysiQ facilita su acceso respetando sus licencias y condiciones de uso.',
    'I dati appartengono ai rispettivi produttori. WysiQ ne facilita l’accesso nel rispetto delle loro licenze e condizioni d’uso.')

# ── Calls to action ─────────────────────────────────────────────────────────
S['cta_try'] = L('Essayer WysiQ World 1000', 'Try WysiQ World 1000', 'WysiQ World 1000 ausprobieren', 'Probar WysiQ World 1000', 'Prova WysiQ World 1000')
S['cta_enterprise'] = L('Découvrir WysiQ Enterprise', 'Discover WysiQ Enterprise', 'WysiQ Enterprise entdecken', 'Descubrir WysiQ Enterprise', 'Scopri WysiQ Enterprise')
S['cta_catalog'] = L('Parcourir le catalogue', 'Browse the catalogue', 'Katalog durchsuchen', 'Explorar el catálogo', 'Sfoglia il catalogo')
S['cta_examples'] = L('Voir les exemples et analyses', 'See the examples and analyses', 'Beispiele und Analysen ansehen', 'Ver los ejemplos y análisis', 'Vedi esempi e analisi')
S['cta_decision'] = L('Lire l’exemple énergétique', 'Read the energy example', 'Das Energiebeispiel lesen', 'Leer el ejemplo energético', 'Leggi l’esempio energetico')
S['cta_features'] = L('Toutes les fonctionnalités', 'All features', 'Alle Funktionen', 'Todas las funcionalidades', 'Tutte le funzionalità')
S['cta_compare'] = L('Comparer World et Enterprise', 'Compare World and Enterprise', 'World und Enterprise vergleichen', 'Comparar World y Enterprise', 'Confronta World ed Enterprise')
S['cta_ecosystem'] = L('Comment le catalogue est construit', 'How the catalogue is built', 'Wie der Katalog entsteht', 'Cómo se construye el catálogo', 'Come viene costruito il catalogo')
S['cta_ai'] = L('Les extensions IA', 'The AI extensions', 'Die KI-Erweiterungen', 'Las extensiones de IA', 'Le estensioni IA')
S['cta_downloads'] = L('Voir les téléchargements', 'See downloads', 'Downloads ansehen', 'Ver las descargas', 'Vedi i download')

# ── Catalogue counters ──────────────────────────────────────────────────────
S['stat_qualified'] = L('Producteurs qualifiés', 'Qualified producers', 'Qualifizierte Datenproduzenten', 'Productores cualificados', 'Produttori qualificati')
S['stat_countries'] = L('Pays représentés', 'Countries represented', 'Vertretene Länder', 'Países representados', 'Paesi rappresentati')
S['stat_connectors'] = L('Connecteurs disponibles', 'Available connectors', 'Verfügbare Konnektoren', 'Conectores disponibles', 'Connettori disponibili')
S['stat_themes'] = L('Thèmes couverts', 'Themes covered', 'Abgedeckte Themen', 'Temas cubiertos', 'Temi coperti')
S['stat_pending'] = L('Qualification en cours', 'Qualification in progress', 'Qualifizierung läuft', 'Cualificación en curso', 'Qualificazione in corso')
S['stat_pending_note'] = L('Publié dès que WysiNetData sera opérationnel', 'Published once WysiNetData is operational', 'Wird veröffentlicht, sobald WysiNetData in Betrieb ist', 'Se publicará cuando WysiNetData esté operativo', 'Pubblicato quando WysiNetData sarà operativo')
S['stat_hist_note'] = L('Catalogue historique WysiQ, version {v}', 'Historical WysiQ catalogue, version {v}', 'Historischer WysiQ-Katalog, Version {v}', 'Catálogo histórico de WysiQ, versión {v}', 'Catalogo storico WysiQ, versione {v}')
S['stat_qual_note'] = L('Catalogue WysiNetData', 'WysiNetData catalogue', 'WysiNetData-Katalog', 'Catálogo WysiNetData', 'Catalogo WysiNetData')
S['stat_of'] = L('sur {n}', 'of {n}', 'von {n}', 'de {n}', 'su {n}')
S['stat_goal'] = L(
    'Objectif : au moins 1 000 producteurs de données distincts. Cet objectif n’est pas encore atteint.',
    'Objective: at least 1,000 distinct data producers. This objective has not been reached yet.',
    'Ziel: mindestens 1.000 verschiedene Datenproduzenten. Dieses Ziel ist noch nicht erreicht.',
    'Objetivo: al menos 1.000 productores de datos distintos. Este objetivo aún no se ha alcanzado.',
    'Obiettivo: almeno 1.000 produttori di dati distinti. Questo obiettivo non è ancora raggiunto.')
S['stat_defs_note'] = L(
    'Le catalogue historique comprend {defs} définitions de sites fournisseurs et {conn} connecteurs. Un site peut être un producteur ou un portail, et un seul producteur peut publier des centaines de jeux de données : ces nombres ne se comparent pas entre eux.',
    'The historical catalogue holds {defs} provider site definitions and {conn} connectors. A site may be a producer or a portal, and a single producer can publish hundreds of datasets: these numbers do not measure the same thing.',
    'Der historische Katalog umfasst {defs} Definitionen von Anbieterseiten und {conn} Konnektoren. Eine Seite kann ein Produzent oder ein Portal sein, und ein einzelner Produzent kann Hunderte Datensätze veröffentlichen: Diese Zahlen messen nicht dasselbe.',
    'El catálogo histórico contiene {defs} definiciones de sitios proveedores y {conn} conectores. Un sitio puede ser un productor o un portal, y un solo productor puede publicar cientos de conjuntos de datos: estas cifras no miden lo mismo.',
    'Il catalogo storico contiene {defs} definizioni di siti fornitori e {conn} connettori. Un sito può essere un produttore o un portale e un solo produttore può pubblicare centinaia di dataset: questi numeri non misurano la stessa cosa.')
S['stat_generated'] = L('Chiffres générés automatiquement depuis le catalogue le {date}.', 'Figures generated automatically from the catalogue on {date}.', 'Zahlen am {date} automatisch aus dem Katalog erzeugt.', 'Cifras generadas automáticamente a partir del catálogo el {date}.', 'Cifre generate automaticamente dal catalogo il {date}.')

# ── Glossary (never confuse the four notions) ───────────────────────────────
S['gloss_title'] = L('Quatre notions à ne pas confondre', 'Four notions not to confuse', 'Vier Begriffe, die man nicht verwechseln sollte', 'Cuatro nociones que no hay que confundir', 'Quattro nozioni da non confondere')
S['gloss'] = [
    (L('Producteur', 'Producer', 'Produzent', 'Productor', 'Produttore'),
     L('Organisation qui produit et publie des données : institut statistique, banque centrale, agence, centre de recherche.',
       'An organisation that produces and publishes data: statistical institute, central bank, agency, research centre.',
       'Eine Organisation, die Daten erzeugt und veröffentlicht: Statistikamt, Zentralbank, Behörde, Forschungszentrum.',
       'Organización que produce y publica datos: instituto estadístico, banco central, agencia, centro de investigación.',
       'Organizzazione che produce e pubblica dati: istituto statistico, banca centrale, agenzia, centro di ricerca.')),
    (L('Portail', 'Portal', 'Portal', 'Portal', 'Portale'),
     L('Site qui rassemble et redistribue les données de plusieurs producteurs.',
       'A site that gathers and redistributes the data of several producers.',
       'Eine Seite, die Daten mehrerer Produzenten sammelt und weiterverbreitet.',
       'Sitio que reúne y redistribuye los datos de varios productores.',
       'Sito che raccoglie e ridistribuisce i dati di più produttori.')),
    (L('Jeu de données', 'Dataset', 'Datensatz', 'Conjunto de datos', 'Dataset'),
     L('Ensemble cohérent publié par un producteur : une série, un tableau, un cube statistique.',
       'A coherent set published by a producer: a series, a table, a statistical cube.',
       'Eine zusammenhängende Veröffentlichung eines Produzenten: eine Reihe, eine Tabelle, ein statistischer Würfel.',
       'Conjunto coherente publicado por un productor: una serie, una tabla, un cubo estadístico.',
       'Insieme coerente pubblicato da un produttore: una serie, una tabella, un cubo statistico.')),
    (L('Connecteur', 'Connector', 'Konnektor', 'Conector', 'Connettore'),
     L('Définition qui permet à WysiQ de charger un jeu de données précis, avec ses paramètres et sa période.',
       'A definition that lets WysiQ load a specific dataset, with its parameters and period.',
       'Eine Definition, mit der WysiQ einen bestimmten Datensatz mit Parametern und Zeitraum lädt.',
       'Definición que permite a WysiQ cargar un conjunto de datos concreto, con sus parámetros y su periodo.',
       'Definizione che permette a WysiQ di caricare un dataset preciso, con i suoi parametri e il suo periodo.')),
]

# ── Status labels ───────────────────────────────────────────────────────────
S['st_implemented'] = L('Présent dans les sources actuelles', 'In the current sources', 'In den aktuellen Quellen vorhanden', 'Presente en las fuentes actuales', 'Presente nei sorgenti attuali')
S['st_dev'] = L('En développement', 'In development', 'In Entwicklung', 'En desarrollo', 'In sviluppo')
S['st_planned'] = L('Prévu', 'Planned', 'Geplant', 'Previsto', 'Previsto')
S['st_legend'] = L(
    '« Présent dans les sources actuelles » signifie que la fonction existe dans le code de WysiQ. Aucun exécutable de l’édition Enterprise n’est encore publié.',
    '“In the current sources” means that the function exists in the WysiQ code. No Enterprise edition executable has been published yet.',
    '„In den aktuellen Quellen vorhanden“ bedeutet, dass die Funktion im WysiQ-Code existiert. Es wurde noch keine ausführbare Datei der Enterprise-Edition veröffentlicht.',
    '«Presente en las fuentes actuales» significa que la función existe en el código de WysiQ. Todavía no se ha publicado ningún ejecutable de la edición Enterprise.',
    '«Presente nei sorgenti attuali» significa che la funzione esiste nel codice di WysiQ. Nessun eseguibile dell’edizione Enterprise è stato ancora pubblicato.')

# ── Home ────────────────────────────────────────────────────────────────────
S['slogan'] = L('World — Your Source of Infinite Queries', 'World — Your Source of Infinite Queries', 'World — Your Source of Infinite Queries', 'World — Your Source of Infinite Queries', 'World — Your Source of Infinite Queries')
S['home_title'] = L('WysiQ — explorer, analyser et simuler les données du monde', 'WysiQ — explore, analyse and simulate the world’s data', 'WysiQ — die Daten der Welt erkunden, analysieren und simulieren', 'WysiQ — explorar, analizar y simular los datos del mundo', 'WysiQ — esplorare, analizzare e simulare i dati del mondo')
S['home_h1a'] = L('Le monde produit des données.', 'The world generates data.', 'Die Welt erzeugt Daten.', 'El mundo genera datos.', 'Il mondo genera dati.')
S['home_h1b'] = L('WysiQ vous permet de les comprendre.', 'WysiQ helps you understand it.', 'WysiQ hilft Ihnen, sie zu verstehen.', 'WysiQ le ayuda a comprenderlos.', 'WysiQ vi aiuta a comprenderli.')
S['home_sub'] = L(
    'Explorez les données du monde entier, croisez vos propres données, construisez vos analyses, visualisez les évolutions et simulez les scénarios de demain.',
    'Explore data from all over the world, combine it with your own data, build your analyses, visualise trends and simulate tomorrow’s scenarios.',
    'Erkunden Sie Daten aus aller Welt, verknüpfen Sie sie mit Ihren eigenen Daten, bauen Sie Ihre Analysen auf, machen Sie Entwicklungen sichtbar und simulieren Sie die Szenarien von morgen.',
    'Explore datos de todo el mundo, crúcelos con sus propios datos, construya sus análisis, visualice las evoluciones y simule los escenarios del mañana.',
    'Esplorate i dati di tutto il mondo, incrociateli con i vostri dati, costruite le vostre analisi, visualizzate le evoluzioni e simulate gli scenari di domani.')
S['home_audience'] = L(
    'Pour les particuliers, étudiants, chercheurs, analystes et entreprises. Aucune base de données à connecter, aucune programmation.',
    'For individuals, students, researchers, analysts and companies. No database to connect, no programming.',
    'Für Privatpersonen, Studierende, Forschende, Analysten und Unternehmen. Keine Datenbank anzubinden, keine Programmierung.',
    'Para particulares, estudiantes, investigadores, analistas y empresas. Sin base de datos que conectar, sin programación.',
    'Per privati, studenti, ricercatori, analisti e aziende. Nessun database da collegare, nessuna programmazione.')
S['hero_caption'] = L(
    'Capture réelle de WysiQ : douze séries RTE de production et de consommation d’électricité en France (2022–2025), un graphe détaché lié au graphe principal et la lecture des valeurs exactes.',
    'Real WysiQ screenshot: twelve RTE series of electricity production and consumption in France (2022–2025), a detached graph linked to the main graph, and exact value readouts.',
    'Echter WysiQ-Screenshot: zwölf RTE-Reihen zu Stromerzeugung und -verbrauch in Frankreich (2022–2025), ein abgelöster, mit dem Hauptgraphen verknüpfter Graph und exakte Wertanzeige.',
    'Captura real de WysiQ: doce series de RTE de producción y consumo eléctrico en Francia (2022–2025), un gráfico separado vinculado al principal y lectura de los valores exactos.',
    'Schermata reale di WysiQ: dodici serie RTE di produzione e consumo di elettricità in Francia (2022–2025), un grafico staccato collegato al grafico principale e la lettura dei valori esatti.')
S['counters_title'] = L('Le catalogue aujourd’hui', 'The catalogue today', 'Der Katalog heute', 'El catálogo hoy', 'Il catalogo oggi')

S['more_title'] = L('Bien plus que de beaux graphiques.', 'Much more than good-looking charts.', 'Viel mehr als schöne Grafiken.', 'Mucho más que gráficos bonitos.', 'Molto più che bei grafici.')
S['more_lead'] = L(
    'WysiQ sert à comprendre les phénomènes représentés, leurs relations et leurs évolutions. Le graphique est l’espace de travail, pas le résultat final.',
    'WysiQ is built to understand the phenomena behind the curves, how they relate and how they evolve. The graph is the workspace, not the end product.',
    'WysiQ dient dazu, die dargestellten Phänomene, ihre Zusammenhänge und ihre Entwicklung zu verstehen. Der Graph ist der Arbeitsraum, nicht das Endprodukt.',
    'WysiQ sirve para comprender los fenómenos representados, sus relaciones y su evolución. El gráfico es el espacio de trabajo, no el resultado final.',
    'WysiQ serve a comprendere i fenomeni rappresentati, le loro relazioni e la loro evoluzione. Il grafico è lo spazio di lavoro, non il risultato finale.')
S['caps'] = [
    (L('Graphiques dynamiques et interactifs', 'Dynamic, interactive graphs', 'Dynamische, interaktive Graphen', 'Gráficos dinámicos e interactivos', 'Grafici dinamici e interattivi'),
     L('Zoom, déplacement, plein écran, graphes détachables et liés, lecture de chaque valeur et de sa date.',
       'Zoom, pan, full screen, detachable and linked graphs, readout of every value and its date.',
       'Zoom, Verschieben, Vollbild, abtrennbare und verknüpfte Graphen, Anzeige jedes Werts mit Datum.',
       'Zoom, desplazamiento, pantalla completa, gráficos separables y vinculados, lectura de cada valor y su fecha.',
       'Zoom, spostamento, schermo intero, grafici staccabili e collegati, lettura di ogni valore e della sua data.')),
    (L('Plusieurs sources à la fois', 'Several sources at once', 'Mehrere Quellen gleichzeitig', 'Varias fuentes a la vez', 'Più fonti contemporaneamente'),
     L('Une même analyse superpose des séries issues de fichiers, de connecteurs WWW et de tables différentes.',
       'One analysis overlays series from files, WWW connectors and different tables.',
       'Eine Analyse überlagert Reihen aus Dateien, WWW-Konnektoren und verschiedenen Tabellen.',
       'Un mismo análisis superpone series procedentes de archivos, conectores WWW y tablas distintas.',
       'Un’unica analisi sovrappone serie provenienti da file, connettori WWW e tabelle diverse.')),
    (L('Séries temporelles et statistiques', 'Time series and statistics', 'Zeitreihen und Statistik', 'Series temporales y estadística', 'Serie temporali e statistica'),
     L('Alignement des dates, comparaisons entre périodes, tests statistiques, corrélations, identification de lois et ajustement de courbes.',
       'Date alignment, period comparisons, statistical tests, correlations, distribution identification and curve fitting.',
       'Datumsausrichtung, Periodenvergleiche, statistische Tests, Korrelationen, Verteilungserkennung und Kurvenanpassung.',
       'Alineación de fechas, comparación de periodos, pruebas estadísticas, correlaciones, identificación de leyes y ajuste de curvas.',
       'Allineamento delle date, confronti tra periodi, test statistici, correlazioni, identificazione di leggi e adattamento di curve.')),
    (L('Indicateurs et métriques', 'Indicators and metrics', 'Indikatoren und Metriken', 'Indicadores y métricas', 'Indicatori e metriche'),
     L('Vos propres séries calculées et métriques, construites à partir des observations et réutilisables.',
       'Your own calculated series and metrics, built from the observations and reusable.',
       'Eigene berechnete Reihen und Metriken, aus den Beobachtungen aufgebaut und wiederverwendbar.',
       'Sus propias series calculadas y métricas, construidas a partir de las observaciones y reutilizables.',
       'Le vostre serie calcolate e metriche, costruite a partire dalle osservazioni e riutilizzabili.')),
    (L('Règles, variables et seuils', 'Rules, variables and thresholds', 'Regeln, Variablen und Schwellenwerte', 'Reglas, variables y umbrales', 'Regole, variabili e soglie'),
     L('Les contraintes du monde réel deviennent explicites : bornes, capacités, seuils d’alerte.',
       'Real-world constraints become explicit: bounds, capacities, alert thresholds.',
       'Reale Einschränkungen werden explizit: Grenzen, Kapazitäten, Warnschwellen.',
       'Las restricciones del mundo real se vuelven explícitas: límites, capacidades, umbrales de alerta.',
       'I vincoli del mondo reale diventano espliciti: limiti, capacità, soglie di allerta.')),
    (L('Scénarios et simulations', 'Scenarios and simulations', 'Szenarien und Simulationen', 'Escenarios y simulaciones', 'Scenari e simulazioni'),
     L('Tracez une hypothèse, calculez ses conséquences et comparez-la à la réalité observée.',
       'Draw a hypothesis, compute its consequences and compare it with observed reality.',
       'Eine Hypothese zeichnen, ihre Folgen berechnen und mit der beobachteten Realität vergleichen.',
       'Trace una hipótesis, calcule sus consecuencias y compárela con la realidad observada.',
       'Tracciate un’ipotesi, calcolatene le conseguenze e confrontatela con la realtà osservata.')),
    (L('Exploration sans programmation', 'Exploration without programming', 'Erkunden ohne Programmierung', 'Exploración sin programación', 'Esplorazione senza programmazione'),
     L('Tout se fait dans l’interface. Le SQL reste accessible pour qui souhaite l’utiliser.',
       'Everything happens in the interface. SQL remains available to those who want it.',
       'Alles geschieht in der Oberfläche. SQL bleibt für alle verfügbar, die es nutzen möchten.',
       'Todo se hace en la interfaz. El SQL sigue disponible para quien quiera usarlo.',
       'Tutto avviene nell’interfaccia. L’SQL resta disponibile per chi vuole usarlo.')),
]
S['shot_catalog_title'] = L('Le catalogue WWW, dans le logiciel', 'The WWW catalogue, inside the software', 'Der WWW-Katalog in der Software', 'El catálogo WWW, dentro del programa', 'Il catalogo WWW, dentro il software')
S['shot_catalog_text'] = L(
    'Recherchez une source par thème, par site ou par mot-clé, testez le connecteur, choisissez la période et chargez la donnée dans une table de votre workspace.',
    'Search for a source by theme, site or keyword, test the connector, choose the period and load the data into a table of your workspace.',
    'Suchen Sie eine Quelle nach Thema, Seite oder Stichwort, testen Sie den Konnektor, wählen Sie den Zeitraum und laden Sie die Daten in eine Tabelle Ihres Workspace.',
    'Busque una fuente por tema, sitio o palabra clave, pruebe el conector, elija el periodo y cargue los datos en una tabla de su workspace.',
    'Cercate una fonte per tema, sito o parola chiave, testate il connettore, scegliete il periodo e caricate i dati in una tabella del vostro workspace.')
S['shot_catalog_cap'] = L('Capture réelle : la fenêtre WWW Connection, avec la recherche par thème et par site.', 'Real screenshot: the WWW Connection window, with search by theme and by site.', 'Echter Screenshot: das Fenster WWW Connection mit Suche nach Thema und Seite.', 'Captura real: la ventana WWW Connection, con búsqueda por tema y por sitio.', 'Schermata reale: la finestra WWW Connection, con ricerca per tema e per sito.')
S['shot_multi_title'] = L('Plusieurs graphes sur une même requête', 'Several graphs on one query', 'Mehrere Graphen auf einer Abfrage', 'Varios gráficos sobre una misma consulta', 'Più grafici sulla stessa query')
S['shot_multi_text'] = L(
    'Ouvrez un second graphe, détachez-le, liez-le au premier : chaque vue garde ses propres séries, échelles et zooms, sur les mêmes données.',
    'Open a second graph, detach it, link it to the first: each view keeps its own series, scales and zoom, on the same data.',
    'Öffnen Sie einen zweiten Graphen, lösen Sie ihn ab und verknüpfen Sie ihn mit dem ersten: Jede Ansicht behält eigene Reihen, Skalen und Zoom auf denselben Daten.',
    'Abra un segundo gráfico, sepárelo y vincúlelo al primero: cada vista conserva sus series, escalas y zoom, sobre los mismos datos.',
    'Aprite un secondo grafico, staccatelo e collegatelo al primo: ogni vista conserva le proprie serie, scale e zoom, sugli stessi dati.')
S['shot_multi_cap'] = L('Capture réelle : séries RTE 2022–2025, graphe principal et graphe détaché lié.', 'Real screenshot: RTE series 2022–2025, main graph and linked detached graph.', 'Echter Screenshot: RTE-Reihen 2022–2025, Hauptgraph und verknüpfter abgelöster Graph.', 'Captura real: series RTE 2022–2025, gráfico principal y gráfico separado vinculado.', 'Schermata reale: serie RTE 2022–2025, grafico principale e grafico staccato collegato.')
S['shot_rules_title'] = L('Des variables au cœur de l’analyse', 'Variables at the heart of the analysis', 'Variablen im Zentrum der Analyse', 'Variables en el centro del análisis', 'Variabili al centro dell’analisi')
S['shot_rules_text'] = L(
    'Les variables de la requête, comme les bornes de production nucléaire, s’affichent avec les séries ; une vue polaire superposée révèle les cycles saisonniers.',
    'Query variables, such as nuclear output bounds, are shown alongside the series; an overlaid polar view reveals seasonal cycles.',
    'Abfragevariablen wie die Grenzen der Kernkraftproduktion erscheinen neben den Reihen; eine überlagerte Polaransicht zeigt saisonale Zyklen.',
    'Las variables de la consulta, como los límites de producción nuclear, se muestran junto a las series; una vista polar superpuesta revela los ciclos estacionales.',
    'Le variabili della query, come i limiti della produzione nucleare, compaiono accanto alle serie; una vista polare sovrapposta rivela i cicli stagionali.')
S['shot_rules_cap'] = L('Capture réelle : données RTE/EDF 2022–2025, variables de la requête et vue polaire superposée.', 'Real screenshot: RTE/EDF data 2022–2025, query variables and overlaid polar view.', 'Echter Screenshot: RTE/EDF-Daten 2022–2025, Abfragevariablen und überlagerte Polaransicht.', 'Captura real: datos RTE/EDF 2022–2025, variables de la consulta y vista polar superpuesta.', 'Schermata reale: dati RTE/EDF 2022–2025, variabili della query e vista polare sovrapposta.')

S['shot_polar_title'] = L('Séries, statistiques et vue polaire', 'Series, statistics and polar view', 'Reihen, Statistik und Polaransicht', 'Series, estadísticas y vista polar', 'Serie, statistiche e vista polare')
S['shot_polar_text'] = L(
    'Chaque série garde ses paramètres, la table affiche ses statistiques, et la vue polaire enroule le temps pour faire apparaître le cycle annuel.',
    'Each series keeps its settings, the table shows its statistics, and the polar view wraps time around to reveal the annual cycle.',
    'Jede Reihe behält ihre Einstellungen, die Tabelle zeigt ihre Statistik, und die Polaransicht wickelt die Zeit auf, um den Jahreszyklus sichtbar zu machen.',
    'Cada serie conserva sus parámetros, la tabla muestra sus estadísticas y la vista polar enrolla el tiempo para hacer visible el ciclo anual.',
    'Ogni serie conserva i propri parametri, la tabella ne mostra le statistiche e la vista polare avvolge il tempo per far emergere il ciclo annuale.')
S['shot_polar_cap'] = L(
    'Capture réelle : palette Series, table des statistiques par série (nombre, somme, moyenne, minimum, maximum) et vue polaire des données RTE/EDF 2022–2025.',
    'Real screenshot: Series palette, per-series statistics table (count, sum, mean, minimum, maximum) and polar view of RTE/EDF data 2022–2025.',
    'Echter Screenshot: Series-Palette, Statistiktabelle pro Reihe (Anzahl, Summe, Mittelwert, Minimum, Maximum) und Polaransicht der RTE/EDF-Daten 2022–2025.',
    'Captura real: paleta Series, tabla de estadísticas por serie (número, suma, media, mínimo, máximo) y vista polar de los datos RTE/EDF 2022–2025.',
    'Schermata reale: tavolozza Series, tabella delle statistiche per serie (numero, somma, media, minimo, massimo) e vista polare dei dati RTE/EDF 2022–2025.')

S['themes_title'] = L('Vingt univers de données à explorer.', 'Twenty data universes to explore.', 'Zwanzig Datenwelten zum Erkunden.', 'Veinte universos de datos para explorar.', 'Venti universi di dati da esplorare.')
S['themes_lead'] = L(
    'Le nombre indiqué à côté de chaque univers est celui des définitions de sites du catalogue historique. Les univers sans nombre sont en cours de constitution : aucune donnée n’y est encore annoncée.',
    'The number next to each universe is the count of site definitions in the historical catalogue. Universes without a number are being built: no data is announced for them yet.',
    'Die Zahl neben jeder Datenwelt ist die Anzahl der Seitendefinitionen im historischen Katalog. Welten ohne Zahl befinden sich im Aufbau: Für sie werden noch keine Daten angekündigt.',
    'El número junto a cada universo es el de definiciones de sitios del catálogo histórico. Los universos sin número están en construcción: todavía no se anuncia ningún dato para ellos.',
    'Il numero accanto a ogni universo è quello delle definizioni di siti del catalogo storico. Gli universi senza numero sono in costruzione: per ora non vi è annunciato alcun dato.')
S['theme_building'] = L('en constitution', 'being built', 'im Aufbau', 'en construcción', 'in costruzione')

S['dec_title'] = L('Observer. Comprendre. Simuler. Décider.', 'Observe. Understand. Simulate. Decide.', 'Beobachten. Verstehen. Simulieren. Entscheiden.', 'Observar. Comprender. Simular. Decidir.', 'Osservare. Comprendere. Simulare. Decidere.')
S['dec_lead'] = L(
    'WysiQ n’est ni un simple logiciel de Business Intelligence ni un générateur de tableaux de bord. Derrière les graphiques vivants se trouvent les données, les relations statistiques, les règles métier et les contraintes du monde réel.',
    'WysiQ is neither a plain Business Intelligence tool nor a dashboard generator. Behind the living graphs lie the data, the statistical relationships, the business rules and the constraints of the real world.',
    'WysiQ ist weder ein einfaches Business-Intelligence-Werkzeug noch ein Dashboard-Generator. Hinter den lebendigen Graphen stehen die Daten, die statistischen Zusammenhänge, die Geschäftsregeln und die Grenzen der realen Welt.',
    'WysiQ no es un simple programa de Business Intelligence ni un generador de cuadros de mando. Detrás de los gráficos vivos están los datos, las relaciones estadísticas, las reglas de negocio y las restricciones del mundo real.',
    'WysiQ non è un semplice software di Business Intelligence né un generatore di dashboard. Dietro i grafici vivi ci sono i dati, le relazioni statistiche, le regole di business e i vincoli del mondo reale.')
S['dec_steps'] = [
    (L('De l’acquisition à l’exploration', 'From acquisition to exploration', 'Von der Erfassung zur Erkundung', 'De la adquisición a la exploración', 'Dall’acquisizione all’esplorazione'),
     L('Chargez une source publique ou un fichier, puis parcourez toutes ses valeurs, de la vue d’ensemble au point isolé.',
       'Load a public source or a file, then browse all its values, from the overview down to a single point.',
       'Laden Sie eine öffentliche Quelle oder eine Datei und durchlaufen Sie alle Werte, von der Gesamtansicht bis zum einzelnen Punkt.',
       'Cargue una fuente pública o un archivo y recorra todos sus valores, desde la vista general hasta el punto aislado.',
       'Caricate una fonte pubblica o un file, poi percorrete tutti i suoi valori, dalla vista d’insieme al singolo punto.')),
    (L('De l’exploration à la compréhension', 'From exploration to understanding', 'Von der Erkundung zum Verständnis', 'De la exploración a la comprensión', 'Dall’esplorazione alla comprensione'),
     L('Comparez les périodes, mesurez, testez les relations entre séries et identifiez les cycles.',
       'Compare periods, measure, test the relationships between series and identify cycles.',
       'Vergleichen Sie Zeiträume, messen Sie, testen Sie Zusammenhänge zwischen Reihen und erkennen Sie Zyklen.',
       'Compare periodos, mida, pruebe las relaciones entre series e identifique los ciclos.',
       'Confrontate i periodi, misurate, verificate le relazioni tra le serie e identificate i cicli.')),
    (L('De la compréhension aux règles', 'From understanding to rules', 'Vom Verständnis zu Regeln', 'De la comprensión a las reglas', 'Dalla comprensione alle regole'),
     L('Formalisez ce que les données ont révélé : limites, capacités, seuils, variables.',
       'Formalise what the data revealed: limits, capacities, thresholds, variables.',
       'Halten Sie fest, was die Daten gezeigt haben: Grenzen, Kapazitäten, Schwellenwerte, Variablen.',
       'Formalice lo que los datos han revelado: límites, capacidades, umbrales, variables.',
       'Formalizzate ciò che i dati hanno rivelato: limiti, capacità, soglie, variabili.')),
    (L('Des règles à la simulation', 'From rules to simulation', 'Von Regeln zur Simulation', 'De las reglas a la simulación', 'Dalle regole alla simulazione'),
     L('Construisez des scénarios qui respectent ces règles et comparez-les à la réalité.',
       'Build scenarios that respect these rules and compare them with reality.',
       'Bauen Sie Szenarien, die diese Regeln einhalten, und vergleichen Sie sie mit der Realität.',
       'Construya escenarios que respeten esas reglas y compárelos con la realidad.',
       'Costruite scenari che rispettano queste regole e confrontateli con la realtà.')),
    (L('De la simulation à l’aide à la décision', 'From simulation to decision support', 'Von der Simulation zur Entscheidungshilfe', 'De la simulación a la ayuda a la decisión', 'Dalla simulazione al supporto decisionale'),
     L('Mettez côte à côte les futurs possibles et leurs conséquences avant de choisir.',
       'Set possible futures and their consequences side by side before choosing.',
       'Stellen Sie mögliche Zukünfte und ihre Folgen nebeneinander, bevor Sie entscheiden.',
       'Ponga lado a lado los futuros posibles y sus consecuencias antes de elegir.',
       'Mettete a confronto i futuri possibili e le loro conseguenze prima di scegliere.')),
]

S['ex_title'] = L('Explorez le monde avec WysiQ.', 'Explore the world with WysiQ.', 'Erkunden Sie die Welt mit WysiQ.', 'Explore el mundo con WysiQ.', 'Esplorate il mondo con WysiQ.')
S['ex_lead'] = L(
    'Des questions concrètes plutôt que des discours. Chaque exemple montre ce que l’on peut comprendre, et quelles sources du catalogue permettent d’y répondre.',
    'Concrete questions rather than sales talk. Each example shows what can be understood, and which catalogue sources can answer it.',
    'Konkrete Fragen statt Werbesprache. Jedes Beispiel zeigt, was sich verstehen lässt und welche Katalogquellen die Antwort liefern.',
    'Preguntas concretas en lugar de discursos comerciales. Cada ejemplo muestra lo que se puede comprender y qué fuentes del catálogo permiten responder.',
    'Domande concrete invece di discorsi commerciali. Ogni esempio mostra cosa si può comprendere e quali fonti del catalogo permettono di rispondere.')

S['ed_title'] = L('Deux éditions complémentaires.', 'Two complementary editions.', 'Zwei sich ergänzende Editionen.', 'Dos ediciones complementarias.', 'Due edizioni complementari.')
S['ed_world'] = L(
    'Découverte, exploration et analyse des données publiques et personnelles. Un produit autonome, destiné à une large diffusion. Sa configuration de base pourra être proposée gratuitement ; les conditions de licence ne sont pas encore arrêtées.',
    'Discovery, exploration and analysis of public and personal data. A standalone product, meant for wide distribution. Its basic configuration may be offered free of charge; the licence terms have not been set yet.',
    'Entdecken, Erkunden und Analysieren öffentlicher und persönlicher Daten. Ein eigenständiges Produkt für eine breite Verbreitung. Die Basiskonfiguration kann kostenlos angeboten werden; die Lizenzbedingungen stehen noch nicht fest.',
    'Descubrimiento, exploración y análisis de datos públicos y personales. Un producto autónomo, pensado para una amplia difusión. Su configuración básica podrá ofrecerse gratuitamente; las condiciones de licencia aún no están fijadas.',
    'Scoperta, esplorazione e analisi di dati pubblici e personali. Un prodotto autonomo, destinato a un’ampia diffusione. La configurazione di base potrà essere offerta gratuitamente; le condizioni di licenza non sono ancora definite.')
S['ed_enterprise'] = L(
    'La plateforme complète d’analyse des données de l’entreprise. Elle reprend WysiQ World et rapproche vos ventes, coûts, consommations ou production des données économiques, industrielles, climatiques et démographiques du monde.',
    'The complete platform for analysing company data. It includes WysiQ World and brings your sales, costs, consumption or production alongside the world’s economic, industrial, climate and demographic data.',
    'Die vollständige Plattform zur Analyse von Unternehmensdaten. Sie enthält WysiQ World und stellt Umsätze, Kosten, Verbräuche oder Produktion neben die wirtschaftlichen, industriellen, klimatischen und demografischen Daten der Welt.',
    'La plataforma completa de análisis de los datos de la empresa. Incluye WysiQ World y sitúa sus ventas, costes, consumos o producción junto a los datos económicos, industriales, climáticos y demográficos del mundo.',
    'La piattaforma completa per l’analisi dei dati aziendali. Include WysiQ World e affianca vendite, costi, consumi o produzione ai dati economici, industriali, climatici e demografici del mondo.')

S['net_title'] = L('Un catalogue indépendant, vérifié pas à pas.', 'An independent catalogue, checked step by step.', 'Ein unabhängiger Katalog, Schritt für Schritt geprüft.', 'Un catálogo independiente, verificado paso a paso.', 'Un catalogo indipendente, verificato passo dopo passo.')
S['net_text'] = L(
    'La promesse est simple : vous donner accès à des données progressivement vérifiées, documentées et exploitables. Les données restent la propriété de leurs producteurs ; WysiQ respecte leurs licences, leurs conditions d’accès et leurs obligations d’attribution.',
    'The promise is simple: give you access to data that is progressively verified, documented and usable. Data remains the property of its producers; WysiQ respects their licences, access conditions and attribution requirements.',
    'Das Versprechen ist einfach: Zugang zu Daten, die schrittweise geprüft, dokumentiert und nutzbar gemacht werden. Die Daten bleiben Eigentum ihrer Produzenten; WysiQ beachtet deren Lizenzen, Zugangsbedingungen und Namensnennungspflichten.',
    'La promesa es sencilla: darle acceso a datos progresivamente verificados, documentados y utilizables. Los datos siguen siendo propiedad de sus productores; WysiQ respeta sus licencias, condiciones de acceso y obligaciones de atribución.',
    'La promessa è semplice: darvi accesso a dati progressivamente verificati, documentati e utilizzabili. I dati restano di proprietà dei produttori; WysiQ rispetta le loro licenze, condizioni di accesso e obblighi di attribuzione.')
S['ai_title'] = L('L’IA en option, locale ou dans le cloud.', 'AI as an option, local or in the cloud.', 'KI als Option, lokal oder in der Cloud.', 'La IA como opción, local o en la nube.', 'L’IA come opzione, locale o nel cloud.')
S['ai_text'] = L(
    'WysiQ World fonctionne entièrement sans intelligence artificielle. Les extensions IA, en développement, aideront à découvrir des sources, créer des connecteurs et interpréter les séries.',
    'WysiQ World works entirely without artificial intelligence. The AI extensions, in development, will help discover sources, create connectors and interpret series.',
    'WysiQ World funktioniert vollständig ohne künstliche Intelligenz. Die KI-Erweiterungen, die sich in Entwicklung befinden, sollen beim Finden von Quellen, beim Erstellen von Konnektoren und beim Deuten von Reihen helfen.',
    'WysiQ World funciona completamente sin inteligencia artificial. Las extensiones de IA, en desarrollo, ayudarán a descubrir fuentes, crear conectores e interpretar series.',
    'WysiQ World funziona interamente senza intelligenza artificiale. Le estensioni IA, in sviluppo, aiuteranno a scoprire fonti, creare connettori e interpretare le serie.')
S['end_title'] = L('Pas de données ? Le monde vous en offre.', 'No data of your own? The world offers plenty.', 'Keine eigenen Daten? Die Welt bietet genug.', '¿Sin datos propios? El mundo le ofrece muchos.', 'Nessun dato vostro? Il mondo ne offre tantissimi.')
S['end_text'] = L(
    'Installez WysiQ World, choisissez un univers et chargez une première série publique depuis le catalogue intégré.',
    'Install WysiQ World, choose a universe and load a first public series from the built-in catalogue.',
    'Installieren Sie WysiQ World, wählen Sie eine Datenwelt und laden Sie eine erste öffentliche Reihe aus dem integrierten Katalog.',
    'Instale WysiQ World, elija un universo y cargue una primera serie pública desde el catálogo integrado.',
    'Installate WysiQ World, scegliete un universo e caricate una prima serie pubblica dal catalogo integrato.')
S['closing'] = L('WysiQ — From World Data to Business Intelligence.', 'WysiQ — From World Data to Business Intelligence.', 'WysiQ — From World Data to Business Intelligence.', 'WysiQ — From World Data to Business Intelligence.', 'WysiQ — From World Data to Business Intelligence.')

# ── World 1000 page ─────────────────────────────────────────────────────────
S['world_title'] = L('WysiQ World 1000 : le monde à portée de données', 'WysiQ World 1000: the world within reach of data', 'WysiQ World 1000: die Welt in Datenreichweite', 'WysiQ World 1000: el mundo al alcance de los datos', 'WysiQ World 1000: il mondo a portata di dati')
S['world_h1'] = L('Le monde à portée de données.', 'The world within reach of data.', 'Die Welt in Datenreichweite.', 'El mundo al alcance de los datos.', 'Il mondo a portata di dati.')
S['world_lead'] = L(
    'WysiQ World est un produit à part entière, et non une version de démonstration de WysiQ Enterprise. Explorez les données publiées par des instituts statistiques, des organisations internationales, des administrations et des centres de recherche, puis croisez-les avec vos propres fichiers.',
    'WysiQ World is a product in its own right, not a demo version of WysiQ Enterprise. Explore the data published by statistical institutes, international organisations, public administrations and research centres, then combine it with your own files.',
    'WysiQ World ist ein vollwertiges Produkt und keine Demoversion von WysiQ Enterprise. Erkunden Sie die Daten von Statistikämtern, internationalen Organisationen, Verwaltungen und Forschungszentren und verknüpfen Sie sie mit Ihren eigenen Dateien.',
    'WysiQ World es un producto por derecho propio, no una versión de demostración de WysiQ Enterprise. Explore los datos publicados por institutos estadísticos, organizaciones internacionales, administraciones y centros de investigación, y crúcelos con sus propios archivos.',
    'WysiQ World è un prodotto a sé stante, non una versione dimostrativa di WysiQ Enterprise. Esplorate i dati pubblicati da istituti statistici, organizzazioni internazionali, amministrazioni e centri di ricerca, poi incrociateli con i vostri file.')
S['world_1000_title'] = L('Ce que signifie « 1000 »', 'What “1000” means', 'Was „1000“ bedeutet', 'Qué significa «1000»', 'Che cosa significa «1000»')
S['world_1000_text'] = L(
    'Nous construisons un catalogue international indépendant avec un objectif d’au moins 1 000 producteurs de données distincts. Il ne s’agit ni de 1 000 adresses web ni de 1 000 connecteurs : un seul producteur peut proposer des centaines de jeux de données. Le catalogue historique de WysiQ fait actuellement l’objet d’une importante campagne d’extension et de qualification internationale.',
    'We are building an independent international catalogue with the objective of at least 1,000 distinct data producers. This means neither 1,000 web addresses nor 1,000 connectors: a single producer can offer hundreds of datasets. The historical WysiQ catalogue is currently going through a major international extension and qualification campaign.',
    'Wir bauen einen unabhängigen internationalen Katalog auf, mit dem Ziel von mindestens 1.000 verschiedenen Datenproduzenten. Gemeint sind weder 1.000 Webadressen noch 1.000 Konnektoren: Ein einzelner Produzent kann Hunderte Datensätze anbieten. Der historische WysiQ-Katalog durchläuft derzeit eine umfangreiche internationale Erweiterungs- und Qualifizierungskampagne.',
    'Estamos construyendo un catálogo internacional independiente con el objetivo de al menos 1.000 productores de datos distintos. No se trata de 1.000 direcciones web ni de 1.000 conectores: un solo productor puede ofrecer cientos de conjuntos de datos. El catálogo histórico de WysiQ está inmerso en una importante campaña internacional de ampliación y cualificación.',
    'Stiamo costruendo un catalogo internazionale indipendente con l’obiettivo di almeno 1.000 produttori di dati distinti. Non si tratta né di 1.000 indirizzi web né di 1.000 connettori: un solo produttore può offrire centinaia di dataset. Il catalogo storico di WysiQ è attualmente oggetto di un’importante campagna internazionale di ampliamento e qualificazione.')
S['world_contains'] = L('Ce que contient WysiQ World', 'What WysiQ World includes', 'Was WysiQ World enthält', 'Qué incluye WysiQ World', 'Cosa include WysiQ World')
S['world_items'] = [
    L('Les connecteurs WWW du catalogue international', 'The WWW connectors of the international catalogue', 'Die WWW-Konnektoren des internationalen Katalogs', 'Los conectores WWW del catálogo internacional', 'I connettori WWW del catalogo internazionale'),
    L('Les fichiers CSV et Excel', 'CSV and Excel files', 'CSV- und Excel-Dateien', 'Los archivos CSV y Excel', 'I file CSV ed Excel'),
    L('Les tables DuckDB et Parquet', 'DuckDB and Parquet tables', 'DuckDB- und Parquet-Tabellen', 'Las tablas DuckDB y Parquet', 'Le tabelle DuckDB e Parquet'),
    L('Les données sur disque local ou dans des répertoires partagés', 'Data on local disks or in shared folders', 'Daten auf lokalen Laufwerken oder in freigegebenen Ordnern', 'Los datos en disco local o en carpetas compartidas', 'I dati su disco locale o in cartelle condivise'),
    L('Les analyses statistiques', 'Statistical analysis', 'Statistische Analysen', 'Los análisis estadísticos', 'Le analisi statistiche'),
    L('Les graphiques interactifs', 'Interactive graphs', 'Interaktive Graphen', 'Los gráficos interactivos', 'I grafici interattivi'),
    L('Les métriques, règles et variables', 'Metrics, rules and variables', 'Metriken, Regeln und Variablen', 'Las métricas, reglas y variables', 'Le metriche, regole e variabili'),
    L('Les scénarios et simulations', 'Scenarios and simulations', 'Szenarien und Simulationen', 'Los escenarios y simulaciones', 'Gli scenari e le simulazioni'),
    L('La sauvegarde des analyses et des workspaces', 'Saving analyses and workspaces', 'Speichern von Analysen und Workspaces', 'El guardado de análisis y workspaces', 'Il salvataggio di analisi e workspace'),
]
S['world_excluded'] = L(
    'WysiQ World ne propose pas les connexions natives aux bases de données distantes de l’entreprise. Elles relèvent de WysiQ Enterprise.',
    'WysiQ World does not offer native connections to the company’s remote databases. They belong to WysiQ Enterprise.',
    'WysiQ World bietet keine nativen Verbindungen zu entfernten Unternehmensdatenbanken. Diese gehören zu WysiQ Enterprise.',
    'WysiQ World no ofrece conexiones nativas a las bases de datos remotas de la empresa. Corresponden a WysiQ Enterprise.',
    'WysiQ World non offre connessioni native ai database remoti dell’azienda. Fanno parte di WysiQ Enterprise.')
S['world_no_ai'] = L(
    'L’intelligence artificielle n’est pas nécessaire pour utiliser WysiQ World.',
    'Artificial intelligence is not needed to use WysiQ World.',
    'Für die Nutzung von WysiQ World ist keine künstliche Intelligenz nötig.',
    'La inteligencia artificial no es necesaria para usar WysiQ World.',
    'L’intelligenza artificiale non è necessaria per usare WysiQ World.')
S['world_licence'] = L(
    'Conditions de diffusion : WysiQ World doit être largement diffusé et sa configuration de base pourra être proposée gratuitement. Aucun prix ni aucune licence définitive ne sont encore publiés.',
    'Distribution terms: WysiQ World is meant for wide distribution and its basic configuration may be offered free of charge. No price and no final licence have been published yet.',
    'Vertriebsbedingungen: WysiQ World soll breit verbreitet werden, und die Basiskonfiguration kann kostenlos angeboten werden. Weder Preis noch endgültige Lizenz sind bisher veröffentlicht.',
    'Condiciones de difusión: WysiQ World está pensado para una amplia difusión y su configuración básica podrá ofrecerse gratuitamente. Todavía no se ha publicado ningún precio ni licencia definitiva.',
    'Condizioni di diffusione: WysiQ World è destinato a un’ampia diffusione e la configurazione di base potrà essere offerta gratuitamente. Non sono ancora stati pubblicati né prezzi né licenza definitiva.')
S['platforms_title'] = L('Systèmes prévus', 'Planned systems', 'Geplante Systeme', 'Sistemas previstos', 'Sistemi previsti')
S['download_notice'] = L(
    'Aucun exécutable n’est encore publié sur ce site. Chaque bouton s’activera lorsque le fichier, sa version et son empreinte SHA-256 auront été publiés.',
    'No executable has been published on this site yet. Each button will become active once the file, its version and its SHA-256 fingerprint have been published.',
    'Auf dieser Website ist noch keine ausführbare Datei veröffentlicht. Jede Schaltfläche wird aktiv, sobald die Datei, ihre Version und ihr SHA-256-Fingerabdruck veröffentlicht sind.',
    'Todavía no se ha publicado ningún ejecutable en este sitio. Cada botón se activará cuando se publiquen el archivo, su versión y su huella SHA-256.',
    'Su questo sito non è ancora pubblicato alcun eseguibile. Ogni pulsante si attiverà quando il file, la sua versione e la sua impronta SHA-256 saranno pubblicati.')
S['status_unpublished'] = L('Pas encore publié', 'Not published yet', 'Noch nicht veröffentlicht', 'Aún no publicado', 'Non ancora pubblicato')
S['status_planned'] = L('Compilation à qualifier', 'Build to be qualified', 'Build noch zu qualifizieren', 'Compilación por cualificar', 'Build da qualificare')
S['download_soon'] = L('Publication à venir', 'Coming', 'Folgt', 'Próximamente', 'In arrivo')
S['download_btn'] = L('Télécharger', 'Download', 'Herunterladen', 'Descargar', 'Scarica')

# ── Compare table ───────────────────────────────────────────────────────────
S['cmp_title'] = L('World et Enterprise, ligne par ligne', 'World and Enterprise, line by line', 'World und Enterprise im Detail', 'World y Enterprise, línea por línea', 'World ed Enterprise, riga per riga')
S['cmp_feature'] = L('Capacité', 'Capability', 'Funktion', 'Capacidad', 'Funzionalità')
S['cmp_included'] = L('Inclus', 'Included', 'Enthalten', 'Incluido', 'Incluso')
S['cmp_not'] = L('Non inclus', 'Not included', 'Nicht enthalten', 'No incluido', 'Non incluso')
S['cmp_rows'] = [
    # (label, world, enterprise)  world/enterprise in {'yes','no','impl','dev','planned'}
    (L('Connecteurs WWW du catalogue international', 'WWW connectors of the international catalogue', 'WWW-Konnektoren des internationalen Katalogs', 'Conectores WWW del catálogo internacional', 'Connettori WWW del catalogo internazionale'), 'yes', 'yes'),
    (L('Fichiers CSV, Excel, tables DuckDB et Parquet', 'CSV, Excel files, DuckDB and Parquet tables', 'CSV-, Excel-Dateien, DuckDB- und Parquet-Tabellen', 'Archivos CSV, Excel, tablas DuckDB y Parquet', 'File CSV, Excel, tabelle DuckDB e Parquet'), 'yes', 'yes'),
    (L('Disque local et répertoires partagés', 'Local disk and shared folders', 'Lokales Laufwerk und freigegebene Ordner', 'Disco local y carpetas compartidas', 'Disco locale e cartelle condivise'), 'yes', 'yes'),
    (L('Graphiques, statistiques, métriques, règles, scénarios', 'Graphs, statistics, metrics, rules, scenarios', 'Graphen, Statistik, Metriken, Regeln, Szenarien', 'Gráficos, estadística, métricas, reglas, escenarios', 'Grafici, statistica, metriche, regole, scenari'), 'yes', 'yes'),
    (L('Sauvegarde des analyses et des workspaces', 'Saving analyses and workspaces', 'Speichern von Analysen und Workspaces', 'Guardado de análisis y workspaces', 'Salvataggio di analisi e workspace'), 'yes', 'yes'),
    (L('Connexions aux bases de données distantes', 'Connections to remote databases', 'Verbindungen zu entfernten Datenbanken', 'Conexiones a bases de datos remotas', 'Connessioni a database remoti'), 'no', 'impl'),
    (L('Analyse croisée des données internes et externes', 'Cross-analysis of internal and external data', 'Kreuzanalyse interner und externer Daten', 'Análisis cruzado de datos internos y externos', 'Analisi incrociata di dati interni ed esterni'), 'no', 'impl'),
    (L('Données temps réel', 'Real-time data', 'Echtzeitdaten', 'Datos en tiempo real', 'Dati in tempo reale'), 'no', 'dev'),
    (L('Communication et intégration', 'Communication and integration', 'Kommunikation und Integration', 'Comunicación e integración', 'Comunicazione e integrazione'), 'no', 'dev'),
    (L('Fonctions avancées d’intelligence artificielle', 'Advanced artificial intelligence functions', 'Erweiterte KI-Funktionen', 'Funciones avanzadas de inteligencia artificial', 'Funzioni avanzate di intelligenza artificiale'), 'no', 'dev'),
    (L('Intégration aux processus métier', 'Integration with business processes', 'Integration in Geschäftsprozesse', 'Integración en los procesos de negocio', 'Integrazione nei processi aziendali'), 'no', 'planned'),
]

# ── Enterprise page ─────────────────────────────────────────────────────────
S['ent_title'] = L('WysiQ Enterprise : les données de l’entreprise face au monde', 'WysiQ Enterprise: company data meets the world', 'WysiQ Enterprise: Unternehmensdaten treffen auf die Welt', 'WysiQ Enterprise: los datos de la empresa frente al mundo', 'WysiQ Enterprise: i dati aziendali di fronte al mondo')
S['ent_h1'] = L('Les données de votre entreprise, face aux données du monde.', 'Your company’s data, set against the world’s data.', 'Die Daten Ihres Unternehmens im Spiegel der Weltdaten.', 'Los datos de su empresa, frente a los datos del mundo.', 'I dati della vostra azienda, a confronto con i dati del mondo.')
S['ent_lead'] = L(
    'WysiQ Enterprise reprend toutes les capacités de WysiQ World et y ajoute l’accès aux systèmes d’information de l’entreprise. Son principal intérêt : rapprocher vos données internes des données du monde extérieur.',
    'WysiQ Enterprise includes every capability of WysiQ World and adds access to the company’s information systems. Its main benefit: bringing your internal data together with data from the outside world.',
    'WysiQ Enterprise enthält alle Funktionen von WysiQ World und ergänzt den Zugriff auf die Informationssysteme des Unternehmens. Der Hauptnutzen: interne Daten mit Daten aus der Außenwelt zusammenzuführen.',
    'WysiQ Enterprise incluye todas las capacidades de WysiQ World y añade el acceso a los sistemas de información de la empresa. Su principal interés: acercar sus datos internos a los datos del mundo exterior.',
    'WysiQ Enterprise include tutte le funzionalità di WysiQ World e aggiunge l’accesso ai sistemi informativi aziendali. Il suo principale vantaggio: avvicinare i dati interni ai dati del mondo esterno.')
S['ent_example_title'] = L('Un exemple', 'An example', 'Ein Beispiel', 'Un ejemplo', 'Un esempio')
S['ent_example'] = L(
    'Une entreprise compare ses ventes, ses coûts, sa consommation énergétique ou sa production avec les données économiques, industrielles, climatiques et démographiques internationales. Les deux mondes se superposent dans la même requête, sur le même graphe.',
    'A company compares its sales, costs, energy consumption or production with international economic, industrial, climate and demographic data. Both worlds overlay in the same query, on the same graph.',
    'Ein Unternehmen vergleicht Umsätze, Kosten, Energieverbrauch oder Produktion mit internationalen Wirtschafts-, Industrie-, Klima- und Bevölkerungsdaten. Beide Welten liegen in derselben Abfrage auf demselben Graphen übereinander.',
    'Una empresa compara sus ventas, costes, consumo energético o producción con los datos económicos, industriales, climáticos y demográficos internacionales. Ambos mundos se superponen en la misma consulta, en el mismo gráfico.',
    'Un’azienda confronta vendite, costi, consumi energetici o produzione con i dati economici, industriali, climatici e demografici internazionali. I due mondi si sovrappongono nella stessa query, sullo stesso grafico.')
S['ent_caps_title'] = L('Ce qu’Enterprise ajoute à World', 'What Enterprise adds to World', 'Was Enterprise zu World hinzufügt', 'Lo que Enterprise añade a World', 'Cosa aggiunge Enterprise a World')
S['ent_caps'] = [
    (L('Connexions aux bases de données distantes', 'Connections to remote databases', 'Verbindungen zu entfernten Datenbanken', 'Conexiones a bases de datos remotas', 'Connessioni a database remoti'), 'impl',
     L('Adaptateurs Oracle, SQL Server, PostgreSQL, MySQL, SAP HANA, Snowflake, Amazon Redshift, Databricks SQL, Amazon Athena, Google BigQuery et ODBC, ainsi que des sources REST, OData et MongoDB.',
       'Adapters for Oracle, SQL Server, PostgreSQL, MySQL, SAP HANA, Snowflake, Amazon Redshift, Databricks SQL, Amazon Athena, Google BigQuery and ODBC, plus REST, OData and MongoDB sources.',
       'Adapter für Oracle, SQL Server, PostgreSQL, MySQL, SAP HANA, Snowflake, Amazon Redshift, Databricks SQL, Amazon Athena, Google BigQuery und ODBC sowie REST-, OData- und MongoDB-Quellen.',
       'Adaptadores para Oracle, SQL Server, PostgreSQL, MySQL, SAP HANA, Snowflake, Amazon Redshift, Databricks SQL, Amazon Athena, Google BigQuery y ODBC, además de fuentes REST, OData y MongoDB.',
       'Adattatori per Oracle, SQL Server, PostgreSQL, MySQL, SAP HANA, Snowflake, Amazon Redshift, Databricks SQL, Amazon Athena, Google BigQuery e ODBC, oltre a sorgenti REST, OData e MongoDB.')),
    (L('Exploitation des données des systèmes d’information', 'Use of information-system data', 'Nutzung von Daten aus Informationssystemen', 'Explotación de los datos de los sistemas de información', 'Utilizzo dei dati dei sistemi informativi'), 'impl',
     L('Les tables distantes sont lues ou rafraîchies dans le workspace, puis analysées comme n’importe quelle table.',
       'Remote tables are read or refreshed in the workspace, then analysed like any other table.',
       'Entfernte Tabellen werden im Workspace gelesen oder aktualisiert und dann wie jede andere Tabelle analysiert.',
       'Las tablas remotas se leen o actualizan en el workspace y se analizan como cualquier otra tabla.',
       'Le tabelle remote vengono lette o aggiornate nel workspace, poi analizzate come qualsiasi altra tabella.')),
    (L('Analyse croisée des données internes et externes', 'Cross-analysis of internal and external data', 'Kreuzanalyse interner und externer Daten', 'Análisis cruzado de datos internos y externos', 'Analisi incrociata di dati interni ed esterni'), 'impl',
     L('Tables de l’entreprise et connecteurs WWW se combinent dans une même requête multi-tables.',
       'Company tables and WWW connectors combine in a single multi-table query.',
       'Unternehmenstabellen und WWW-Konnektoren werden in einer Multi-Tabellen-Abfrage kombiniert.',
       'Las tablas de la empresa y los conectores WWW se combinan en una misma consulta multitabla.',
       'Le tabelle aziendali e i connettori WWW si combinano in un’unica query multi-tabella.')),
    (L('Données temps réel', 'Real-time data', 'Echtzeitdaten', 'Datos en tiempo real', 'Dati in tempo reale'), 'dev',
     L('Sources actualisées en continu qui alimentent directement les graphes.',
       'Continuously updated sources feeding the graphs directly.',
       'Laufend aktualisierte Quellen, die die Graphen direkt speisen.',
       'Fuentes actualizadas de forma continua que alimentan directamente los gráficos.',
       'Fonti aggiornate in continuo che alimentano direttamente i grafici.')),
    (L('Mécanismes de communication et d’intégration', 'Communication and integration mechanisms', 'Kommunikations- und Integrationsmechanismen', 'Mecanismos de comunicación e integración', 'Meccanismi di comunicazione e integrazione'), 'dev',
     L('Diffusion des résultats et restitution des tables calculées vers les fichiers et les systèmes de l’entreprise.',
       'Sharing results and returning calculated tables to the company’s files and systems.',
       'Weitergabe von Ergebnissen und Rückgabe berechneter Tabellen an Dateien und Systeme des Unternehmens.',
       'Difusión de resultados y devolución de las tablas calculadas a los archivos y sistemas de la empresa.',
       'Diffusione dei risultati e restituzione delle tabelle calcolate ai file e ai sistemi aziendali.')),
    (L('Fonctions avancées d’intelligence artificielle', 'Advanced artificial intelligence functions', 'Erweiterte KI-Funktionen', 'Funciones avanzadas de inteligencia artificial', 'Funzioni avanzate di intelligenza artificiale'), 'dev',
     L('Assistance à l’analyse, avec des modèles locaux ou cloud selon le choix de l’entreprise.',
       'Analysis assistance, with local or cloud models as the company chooses.',
       'Analyseunterstützung mit lokalen oder Cloud-Modellen nach Wahl des Unternehmens.',
       'Asistencia al análisis, con modelos locales o en la nube según elija la empresa.',
       'Assistenza all’analisi, con modelli locali o cloud a scelta dell’azienda.')),
    (L('Intégration aux processus métier', 'Integration with business processes', 'Integration in Geschäftsprozesse', 'Integración en los procesos de negocio', 'Integrazione nei processi aziendali'), 'planned',
     L('Inscrire les analyses, règles et simulations dans les processus de décision de l’entreprise.',
       'Embedding analyses, rules and simulations into the company’s decision processes.',
       'Analysen, Regeln und Simulationen in die Entscheidungsprozesse des Unternehmens einbinden.',
       'Integrar análisis, reglas y simulaciones en los procesos de decisión de la empresa.',
       'Inserire analisi, regole e simulazioni nei processi decisionali dell’azienda.')),
]
S['ent_avail'] = L(
    'Aucun exécutable de WysiQ Enterprise n’est encore publié, et aucun prix ni aucune date de disponibilité ne sont annoncés.',
    'No WysiQ Enterprise executable has been published yet, and no price or availability date is announced.',
    'Es ist noch keine ausführbare Datei von WysiQ Enterprise veröffentlicht, und weder Preis noch Verfügbarkeitsdatum sind angekündigt.',
    'Todavía no se ha publicado ningún ejecutable de WysiQ Enterprise, y no se anuncia ni precio ni fecha de disponibilidad.',
    'Nessun eseguibile di WysiQ Enterprise è ancora pubblicato e non sono annunciati né prezzi né date di disponibilità.')

# ── Catalogue page ──────────────────────────────────────────────────────────
S['cat_title'] = L('Catalogue de données WysiQ World 1000', 'WysiQ World 1000 data catalogue', 'WysiQ World 1000 Datenkatalog', 'Catálogo de datos WysiQ World 1000', 'Catalogo dati WysiQ World 1000')
S['cat_h1'] = L('Un catalogue de données du monde entier.', 'A catalogue of data from all over the world.', 'Ein Katalog mit Daten aus aller Welt.', 'Un catálogo de datos de todo el mundo.', 'Un catalogo di dati da tutto il mondo.')
S['cat_lead'] = L(
    'Producteurs de données, portails et connecteurs, organisés en vingt univers. Le catalogue s’étend et se qualifie progressivement ; ses chiffres sont produits automatiquement.',
    'Data producers, portals and connectors, organised into twenty universes. The catalogue grows and is qualified progressively; its figures are produced automatically.',
    'Datenproduzenten, Portale und Konnektoren, geordnet in zwanzig Datenwelten. Der Katalog wächst und wird schrittweise qualifiziert; seine Zahlen werden automatisch erzeugt.',
    'Productores de datos, portales y conectores, organizados en veinte universos. El catálogo se amplía y se cualifica progresivamente; sus cifras se generan automáticamente.',
    'Produttori di dati, portali e connettori, organizzati in venti universi. Il catalogo si amplia e si qualifica progressivamente; le sue cifre sono prodotte automaticamente.')
S['cat_hist_title'] = L('Le catalogue historique', 'The historical catalogue', 'Der historische Katalog', 'El catálogo histórico', 'Il catalogo storico')
S['cat_hist_text'] = L(
    'Le catalogue livré avec WysiQ contient {defs} définitions de sites fournisseurs et {conn} connecteurs. Ces définitions décrivent des producteurs et des portails ; elles ne sont pas encore requalifiées selon les critères de WysiNetData. Les pages d’univers les présentent telles qu’elles figurent dans le catalogue.',
    'The catalogue shipped with WysiQ contains {defs} provider site definitions and {conn} connectors. These definitions describe producers and portals; they have not yet been requalified against the WysiNetData criteria. Universe pages present them as they appear in the catalogue.',
    'Der mit WysiQ ausgelieferte Katalog enthält {defs} Definitionen von Anbieterseiten und {conn} Konnektoren. Diese Definitionen beschreiben Produzenten und Portale; sie sind noch nicht nach den WysiNetData-Kriterien requalifiziert. Die Seiten der Datenwelten zeigen sie so, wie sie im Katalog stehen.',
    'El catálogo incluido con WysiQ contiene {defs} definiciones de sitios proveedores y {conn} conectores. Estas definiciones describen productores y portales; todavía no se han recualificado según los criterios de WysiNetData. Las páginas de cada universo las presentan tal como figuran en el catálogo.',
    'Il catalogo fornito con WysiQ contiene {defs} definizioni di siti fornitori e {conn} connettori. Queste definizioni descrivono produttori e portali; non sono ancora riqualificate secondo i criteri di WysiNetData. Le pagine degli universi le presentano così come compaiono nel catalogo.')
S['cat_templates'] = L(
    'Des modèles de connecteurs au format JSON peuvent aussi être téléchargés depuis ce site et importés dans WysiQ, sans nouvelle installation.',
    'JSON connector templates can also be downloaded from this site and imported into WysiQ, with no new installation.',
    'JSON-Konnektorvorlagen können auch von dieser Website heruntergeladen und ohne Neuinstallation in WysiQ importiert werden.',
    'También se pueden descargar desde este sitio plantillas de conectores en JSON e importarlas en WysiQ, sin nueva instalación.',
    'Si possono anche scaricare da questo sito modelli di connettori in JSON e importarli in WysiQ, senza nuova installazione.')
S['cat_rights'] = L(
    'WysiQ ne revendique pas la propriété des données des producteurs. Chaque source reste soumise à sa licence, à ses conditions d’accès et à ses obligations d’attribution.',
    'WysiQ does not claim ownership of producers’ data. Each source remains subject to its licence, access conditions and attribution requirements.',
    'WysiQ beansprucht kein Eigentum an den Daten der Produzenten. Jede Quelle unterliegt weiterhin ihrer Lizenz, ihren Zugangsbedingungen und Namensnennungspflichten.',
    'WysiQ no reivindica la propiedad de los datos de los productores. Cada fuente sigue sujeta a su licencia, condiciones de acceso y obligaciones de atribución.',
    'WysiQ non rivendica la proprietà dei dati dei produttori. Ogni fonte resta soggetta alla propria licenza, alle condizioni di accesso e agli obblighi di attribuzione.')

# ── Theme pages ─────────────────────────────────────────────────────────────
S['th_scope'] = L('Ce que couvre cet univers', 'What this universe covers', 'Was diese Datenwelt umfasst', 'Qué abarca este universo', 'Cosa copre questo universo')
S['th_providers'] = L('Producteurs et portails du catalogue historique', 'Producers and portals in the historical catalogue', 'Produzenten und Portale im historischen Katalog', 'Productores y portales del catálogo histórico', 'Produttori e portali del catalogo storico')
S['th_providers_note'] = L(
    'Liste issue du catalogue historique WysiQ (version {v}). Ces définitions ne sont pas encore requalifiées dans WysiNetData. Le nombre de connecteurs porte sur l’ensemble du site, tous univers confondus.',
    'List taken from the historical WysiQ catalogue (version {v}). These definitions have not yet been requalified in WysiNetData. The connector count covers the whole site, across all universes.',
    'Liste aus dem historischen WysiQ-Katalog (Version {v}). Diese Definitionen sind in WysiNetData noch nicht requalifiziert. Die Konnektorenzahl bezieht sich auf die gesamte Seite über alle Datenwelten.',
    'Lista procedente del catálogo histórico de WysiQ (versión {v}). Estas definiciones aún no se han recualificado en WysiNetData. El número de conectores se refiere a todo el sitio, en todos los universos.',
    'Elenco tratto dal catalogo storico WysiQ (versione {v}). Queste definizioni non sono ancora riqualificate in WysiNetData. Il numero di connettori riguarda l’intero sito, in tutti gli universi.')
S['th_col_name'] = L('Site', 'Site', 'Seite', 'Sitio', 'Sito')
S['th_col_cov'] = L('Couverture déclarée', 'Declared coverage', 'Angegebene Abdeckung', 'Cobertura declarada', 'Copertura dichiarata')
S['th_col_conn'] = L('Connecteurs', 'Connectors', 'Konnektoren', 'Conectores', 'Connettori')
S['th_col_lic'] = L('Licence', 'Licence', 'Lizenz', 'Licencia', 'Licenza')
S['th_visit'] = L('Site du producteur', 'Producer website', 'Website des Produzenten', 'Sitio del productor', 'Sito del produttore')
S['th_empty_title'] = L('Univers en cours de constitution', 'Universe being built', 'Datenwelt im Aufbau', 'Universo en construcción', 'Universo in costruzione')
S['th_empty_text'] = L(
    'Aucun producteur de cet univers n’est encore publié dans le catalogue. Les producteurs apparaîtront ici après leur qualification ; aucune donnée n’est annoncée d’ici là.',
    'No producer of this universe has been published in the catalogue yet. Producers will appear here after qualification; no data is announced until then.',
    'Für diese Datenwelt ist noch kein Produzent im Katalog veröffentlicht. Produzenten erscheinen hier nach ihrer Qualifizierung; bis dahin werden keine Daten angekündigt.',
    'Todavía no se ha publicado en el catálogo ningún productor de este universo. Los productores aparecerán aquí tras su cualificación; hasta entonces no se anuncia ningún dato.',
    'Nessun produttore di questo universo è ancora pubblicato nel catalogo. I produttori compariranno qui dopo la qualificazione; fino ad allora non è annunciato alcun dato.')
S['th_related'] = L('Exemples liés', 'Related examples', 'Zugehörige Beispiele', 'Ejemplos relacionados', 'Esempi collegati')
S['th_all'] = L('Tous les univers', 'All universes', 'Alle Datenwelten', 'Todos los universos', 'Tutti gli universi')
S['th_count'] = L('{n} définitions de sites', '{n} site definitions', '{n} Seitendefinitionen', '{n} definiciones de sitios', '{n} definizioni di siti')
S['th_count1'] = L('1 définition de site', '1 site definition', '1 Seitendefinition', '1 definición de sitio', '1 definizione di sito')
S['th_shot_cap'] = L('Capture réelle de WysiQ sur des séries énergétiques RTE.', 'Real WysiQ screenshot on RTE energy series.', 'Echter WysiQ-Screenshot mit RTE-Energiereihen.', 'Captura real de WysiQ con series energéticas de RTE.', 'Schermata reale di WysiQ su serie energetiche RTE.')

# ── Features page ───────────────────────────────────────────────────────────
S['feat_title'] = L('Fonctionnalités de WysiQ', 'WysiQ features', 'Funktionen von WysiQ', 'Funcionalidades de WysiQ', 'Funzionalità di WysiQ')
S['feat_h1'] = L('Tout ce qu’il faut pour passer des données à la compréhension.', 'Everything you need to go from data to understanding.', 'Alles, um von Daten zum Verständnis zu gelangen.', 'Todo lo necesario para pasar de los datos a la comprensión.', 'Tutto ciò che serve per passare dai dati alla comprensione.')
S['feat_lead'] = L(
    'Une seule application, portable, qui réunit l’accès aux données, les graphiques, l’analyse statistique, les règles et la simulation. Les libellés de l’interface sont en anglais dans toutes les langues.',
    'A single portable application that brings together data access, graphs, statistical analysis, rules and simulation. Interface labels are in English in every language.',
    'Eine einzige portable Anwendung, die Datenzugriff, Graphen, statistische Analyse, Regeln und Simulation vereint. Die Bezeichnungen der Oberfläche sind in allen Sprachen englisch.',
    'Una sola aplicación portable que reúne el acceso a los datos, los gráficos, el análisis estadístico, las reglas y la simulación. Las etiquetas de la interfaz están en inglés en todos los idiomas.',
    'Un’unica applicazione portabile che riunisce accesso ai dati, grafici, analisi statistica, regole e simulazione. Le etichette dell’interfaccia sono in inglese in tutte le lingue.')
S['feat_groups'] = [
    (L('Données', 'Data', 'Daten', 'Datos', 'Dati'), [
        L('Connecteurs WWW vers les producteurs du catalogue, avec test, période et historique de chargement', 'WWW connectors to catalogue producers, with test, period and load history', 'WWW-Konnektoren zu den Katalogproduzenten, mit Test, Zeitraum und Ladehistorie', 'Conectores WWW a los productores del catálogo, con prueba, periodo e historial de carga', 'Connettori WWW verso i produttori del catalogo, con test, periodo e cronologia di caricamento'),
        L('Fichiers CSV, Excel et Parquet, tables DuckDB', 'CSV, Excel and Parquet files, DuckDB tables', 'CSV-, Excel- und Parquet-Dateien, DuckDB-Tabellen', 'Archivos CSV, Excel y Parquet, tablas DuckDB', 'File CSV, Excel e Parquet, tabelle DuckDB'),
        L('Disques locaux et répertoires partagés', 'Local disks and shared folders', 'Lokale Laufwerke und freigegebene Ordner', 'Discos locales y carpetas compartidas', 'Dischi locali e cartelle condivise'),
        L('Contrôle à l’import et catalogue des tables du workspace', 'Import checks and a catalogue of workspace tables', 'Prüfung beim Import und Katalog der Workspace-Tabellen', 'Control en la importación y catálogo de tablas del workspace', 'Controllo all’importazione e catalogo delle tabelle del workspace'),
    ]),
    (L('Graphiques', 'Graphs', 'Graphen', 'Gráficos', 'Grafici'), [
        L('Plusieurs graphes par requête, fenêtres détachables et graphes liés', 'Several graphs per query, detachable windows and linked graphs', 'Mehrere Graphen pro Abfrage, abtrennbare Fenster und verknüpfte Graphen', 'Varios gráficos por consulta, ventanas separables y gráficos vinculados', 'Più grafici per query, finestre staccabili e grafici collegati'),
        L('Vues cartésienne et polaire, superposition transparente de graphes', 'Cartesian and polar views, transparent overlay of graphs', 'Kartesische und polare Ansicht, transparente Überlagerung von Graphen', 'Vistas cartesiana y polar, superposición transparente de gráficos', 'Viste cartesiana e polare, sovrapposizione trasparente di grafici'),
        L('Zoom, déplacement, plein écran et lecture des valeurs exactes', 'Zoom, pan, full screen and exact value readout', 'Zoom, Verschieben, Vollbild und exakte Wertanzeige', 'Zoom, desplazamiento, pantalla completa y lectura de valores exactos', 'Zoom, spostamento, schermo intero e lettura dei valori esatti'),
        L('Export des graphes en image et des données calculées', 'Export of graphs as images and of calculated data', 'Export der Graphen als Bild und der berechneten Daten', 'Exportación de gráficos como imagen y de los datos calculados', 'Esportazione dei grafici come immagine e dei dati calcolati'),
    ]),
    (L('Analyse', 'Analysis', 'Analyse', 'Análisis', 'Analisi'), [
        L('Séries calculées, combinaisons et métriques réutilisables', 'Calculated series, combinations and reusable metrics', 'Berechnete Reihen, Kombinationen und wiederverwendbare Metriken', 'Series calculadas, combinaciones y métricas reutilizables', 'Serie calcolate, combinazioni e metriche riutilizzabili'),
        L('Tests statistiques, recherche de la meilleure corrélation, notebooks de tests lisibles', 'Statistical tests, best-correlation search, readable test notebooks', 'Statistische Tests, Suche nach der besten Korrelation, lesbare Test-Notebooks', 'Pruebas estadísticas, búsqueda de la mejor correlación, notebooks de pruebas legibles', 'Test statistici, ricerca della migliore correlazione, notebook di test leggibili'),
        L('Identification de lois statistiques et ajustement de courbes', 'Identification of statistical distributions and curve fitting', 'Erkennung statistischer Verteilungen und Kurvenanpassung', 'Identificación de leyes estadísticas y ajuste de curvas', 'Identificazione di leggi statistiche e adattamento di curve'),
        L('Signaux, zones d’analyse et analyse en composantes principales', 'Signals, analysis areas and principal component analysis', 'Signale, Analysebereiche und Hauptkomponentenanalyse', 'Señales, zonas de análisis y análisis de componentes principales', 'Segnali, aree di analisi e analisi delle componenti principali'),
    ]),
    (L('Règles et simulation', 'Rules and simulation', 'Regeln und Simulation', 'Reglas y simulación', 'Regole e simulazione'), [
        L('Variables de requête et catalogue de variables', 'Query variables and a variables catalogue', 'Abfragevariablen und Variablenkatalog', 'Variables de consulta y catálogo de variables', 'Variabili di query e catalogo delle variabili'),
        L('Seuils et règles appliqués aux séries', 'Thresholds and rules applied to series', 'Schwellenwerte und Regeln für Reihen', 'Umbrales y reglas aplicados a las series', 'Soglie e regole applicate alle serie'),
        L('Scénarios : courbes cibles dessinées, calculées puis converties en séries', 'Scenarios: target curves drawn, computed, then converted into series', 'Szenarien: Zielkurven zeichnen, berechnen und in Reihen umwandeln', 'Escenarios: curvas objetivo dibujadas, calculadas y convertidas en series', 'Scenari: curve obiettivo disegnate, calcolate e convertite in serie'),
    ]),
    (L('Organisation du travail', 'Organising your work', 'Arbeitsorganisation', 'Organización del trabajo', 'Organizzazione del lavoro'), [
        L('Workspaces portables qui regroupent tables, requêtes, métriques et scénarios', 'Portable workspaces grouping tables, queries, metrics and scenarios', 'Portable Workspaces mit Tabellen, Abfragen, Metriken und Szenarien', 'Workspaces portables que agrupan tablas, consultas, métricas y escenarios', 'Workspace portabili che raggruppano tabelle, query, metriche e scenari'),
        L('Catalogues de requêtes, de tables, de métriques et de variables', 'Catalogues of queries, tables, metrics and variables', 'Kataloge für Abfragen, Tabellen, Metriken und Variablen', 'Catálogos de consultas, tablas, métricas y variables', 'Cataloghi di query, tabelle, metriche e variabili'),
        L('Aucune écriture dans le registre, aucun droit administrateur requis', 'No registry writes, no administrator rights required', 'Keine Registry-Einträge, keine Administratorrechte nötig', 'Sin escrituras en el registro, sin derechos de administrador', 'Nessuna scrittura nel registro, nessun diritto di amministratore richiesto'),
    ]),
]
S['feat_modules'] = L('Les modules d’analyse', 'The analysis modules', 'Die Analysemodule', 'Los módulos de análisis', 'I moduli di analisi')
S['feat_manual'] = L('Chaque module est décrit dans la documentation, en cinq langues.', 'Each module is described in the documentation, in five languages.', 'Jedes Modul ist in der Dokumentation in fünf Sprachen beschrieben.', 'Cada módulo se describe en la documentación, en cinco idiomas.', 'Ogni modulo è descritto nella documentazione, in cinque lingue.')

# ── Decision page ───────────────────────────────────────────────────────────
S['decp_title'] = L('De la donnée à la décision', 'From data to decision', 'Von Daten zur Entscheidung', 'Del dato a la decisión', 'Dal dato alla decisione')
S['decp_energy_title'] = L('Un exemple : le système électrique', 'An example: the electricity system', 'Ein Beispiel: das Stromsystem', 'Un ejemplo: el sistema eléctrico', 'Un esempio: il sistema elettrico')
S['decp_energy'] = [
    L('Observer. Chargez les séries de production et de consommation d’électricité : nucléaire, hydraulique, éolien, solaire, consommation, échanges aux frontières. Plusieurs années à pas horaire restent lisibles point par point.',
      'Observe. Load electricity production and consumption series: nuclear, hydro, wind, solar, consumption, cross-border exchanges. Several years at hourly resolution remain readable point by point.',
      'Beobachten. Laden Sie Reihen zu Stromerzeugung und -verbrauch: Kernkraft, Wasserkraft, Wind, Solar, Verbrauch, grenzüberschreitender Austausch. Mehrere Jahre in Stundenauflösung bleiben Punkt für Punkt lesbar.',
      'Observar. Cargue las series de producción y consumo eléctrico: nuclear, hidráulica, eólica, solar, consumo, intercambios fronterizos. Varios años con resolución horaria siguen siendo legibles punto por punto.',
      'Osservare. Caricate le serie di produzione e consumo di elettricità: nucleare, idroelettrico, eolico, solare, consumi, scambi alle frontiere. Diversi anni a risoluzione oraria restano leggibili punto per punto.'),
    L('Comprendre. Les cycles quotidiens et saisonniers apparaissent ; les échanges révèlent les limites des capacités d’importation et d’exportation ; la production pilotable montre ses bornes réelles.',
      'Understand. Daily and seasonal cycles appear; exchanges reveal the limits of import and export capacities; dispatchable production shows its real bounds.',
      'Verstehen. Tages- und Jahreszyklen werden sichtbar; der Austausch zeigt die Grenzen der Import- und Exportkapazitäten; die steuerbare Erzeugung zeigt ihre realen Grenzen.',
      'Comprender. Aparecen los ciclos diarios y estacionales; los intercambios revelan los límites de las capacidades de importación y exportación; la producción gestionable muestra sus límites reales.',
      'Comprendere. Emergono i cicli giornalieri e stagionali; gli scambi rivelano i limiti delle capacità di importazione ed esportazione; la produzione programmabile mostra i suoi limiti reali.'),
    L('Formaliser. Ces limites deviennent des variables et des règles : production nucléaire minimale et maximale, capacité d’échange, décalage vers une année cible.',
      'Formalise. These limits become variables and rules: minimum and maximum nuclear output, exchange capacity, offset towards a target year.',
      'Formalisieren. Diese Grenzen werden zu Variablen und Regeln: minimale und maximale Kernkraftleistung, Austauschkapazität, Verschiebung auf ein Zieljahr.',
      'Formalizar. Esos límites se convierten en variables y reglas: producción nuclear mínima y máxima, capacidad de intercambio, desplazamiento hacia un año objetivo.',
      'Formalizzare. Questi limiti diventano variabili e regole: produzione nucleare minima e massima, capacità di scambio, spostamento verso un anno obiettivo.'),
    L('Simuler. Modifiez le mix énergétique dans un scénario : plus de solaire, moins de nucléaire, une autre consommation. Les règles métier restent respectées pendant la simulation, et les conséquences se lisent sur les mêmes graphes que la réalité.',
      'Simulate. Change the energy mix in a scenario: more solar, less nuclear, a different consumption. The business rules remain respected during the simulation, and the consequences are read on the same graphs as reality.',
      'Simulieren. Ändern Sie den Energiemix in einem Szenario: mehr Solar, weniger Kernkraft, ein anderer Verbrauch. Die Geschäftsregeln bleiben während der Simulation gewahrt, und die Folgen erscheinen auf denselben Graphen wie die Realität.',
      'Simular. Modifique el mix energético en un escenario: más solar, menos nuclear, otro consumo. Las reglas de negocio se respetan durante la simulación y las consecuencias se leen en los mismos gráficos que la realidad.',
      'Simulare. Modificate il mix energetico in uno scenario: più solare, meno nucleare, un consumo diverso. Le regole di business restano rispettate durante la simulazione e le conseguenze si leggono sugli stessi grafici della realtà.'),
]
S['decp_note'] = L(
    'Cette page décrit une démarche. Elle ne publie aucun résultat de simulation.',
    'This page describes an approach. It does not publish any simulation result.',
    'Diese Seite beschreibt ein Vorgehen. Sie veröffentlicht keine Simulationsergebnisse.',
    'Esta página describe un método. No publica ningún resultado de simulación.',
    'Questa pagina descrive un approccio. Non pubblica alcun risultato di simulazione.')
S['decp_polar_cap'] = L('Capture réelle : les mêmes séries en vue polaire, qui fait ressortir le cycle annuel.', 'Real screenshot: the same series in polar view, which brings out the annual cycle.', 'Echter Screenshot: dieselben Reihen in Polaransicht, die den Jahreszyklus hervorhebt.', 'Captura real: las mismas series en vista polar, que resalta el ciclo anual.', 'Schermata reale: le stesse serie in vista polare, che mette in evidenza il ciclo annuale.')

# ── Examples page ───────────────────────────────────────────────────────────
S['exp_h1'] = L('Des analyses concrètes, avec les données du monde.', 'Concrete analyses, with the world’s data.', 'Konkrete Analysen mit den Daten der Welt.', 'Análisis concretos, con los datos del mundo.', 'Analisi concrete, con i dati del mondo.')
S['exp_understand'] = L('Ce que l’on peut comprendre', 'What you can understand', 'Was sich verstehen lässt', 'Lo que se puede comprender', 'Cosa si può comprendere')
S['exp_sources'] = L('Sources du catalogue historique', 'Sources in the historical catalogue', 'Quellen im historischen Katalog', 'Fuentes del catálogo histórico', 'Fonti del catalogo storico')
S['exp_nosource'] = L('Producteurs en cours d’identification.', 'Producers being identified.', 'Produzenten werden ermittelt.', 'Productores en proceso de identificación.', 'Produttori in corso di identificazione.')
S['exp_status_illustrated'] = L('Démarche illustrée avec de vraies captures, sur la France', 'Approach illustrated with real screenshots, for France', 'Vorgehen mit echten Screenshots illustriert, für Frankreich', 'Método ilustrado con capturas reales, para Francia', 'Approccio illustrato con schermate reali, per la Francia')
S['exp_status_prep'] = L('Analyse en préparation', 'Analysis in preparation', 'Analyse in Vorbereitung', 'Análisis en preparación', 'Analisi in preparazione')
S['exp_workspace'] = L(
    'À terme, chaque exemple sera accompagné de son workspace téléchargeable pour reproduire, modifier et enrichir l’analyse. Aucun workspace n’est encore publié.',
    'Each example will eventually come with a downloadable workspace to reproduce, modify and extend the analysis. No workspace has been published yet.',
    'Künftig wird jedes Beispiel mit einem herunterladbaren Workspace geliefert, um die Analyse nachzuvollziehen, zu ändern und zu erweitern. Noch ist kein Workspace veröffentlicht.',
    'Con el tiempo, cada ejemplo irá acompañado de su workspace descargable para reproducir, modificar y ampliar el análisis. Todavía no se ha publicado ningún workspace.',
    'In futuro ogni esempio sarà accompagnato dal suo workspace scaricabile per riprodurre, modificare e arricchire l’analisi. Nessun workspace è ancora pubblicato.')
S['examples'] = [
    {'id': 'europe-electricity', 'themes': ['energy'], 'status': 'illustrated',
     'providers': ['entsoe', 'energy_charts', 'odre_eco2mix', 'rte_data', 'smard', 'es_redata', 'elexon', 'fingrid'],
     'title': L('Évolution de la production électrique en Europe', 'Electricity production in Europe over time', 'Entwicklung der Stromerzeugung in Europa', 'Evolución de la producción eléctrica en Europa', 'Evoluzione della produzione elettrica in Europa'),
     'text': L('Comment le mix de production évolue selon les saisons et les années, quand les échanges entre pays deviennent indispensables et où se situent les limites des capacités.',
               'How the production mix shifts with seasons and years, when exchanges between countries become essential and where capacity limits lie.',
               'Wie sich der Erzeugungsmix mit Jahreszeiten und Jahren verschiebt, wann der Austausch zwischen Ländern unverzichtbar wird und wo die Kapazitätsgrenzen liegen.',
               'Cómo cambia el mix de producción según las estaciones y los años, cuándo los intercambios entre países se vuelven indispensables y dónde están los límites de capacidad.',
               'Come cambia il mix produttivo secondo stagioni e anni, quando gli scambi tra paesi diventano indispensabili e dove si trovano i limiti di capacità.')},
    {'id': 'world-economies', 'themes': ['economy_trade'], 'status': 'prep',
     'providers': ['world_bank', 'imf', 'oecd', 'wb_economy_series', 'un_data_sdmx'],
     'title': L('Comparaison des économies mondiales', 'Comparing the world’s economies', 'Vergleich der Volkswirtschaften der Welt', 'Comparación de las economías mundiales', 'Confronto tra le economie mondiali'),
     'text': L('Quels pays convergent, lesquels divergent, et quels chocs communs se lisent dans les séries de production, d’investissement et de dette.',
               'Which countries converge, which diverge, and which shared shocks show up in output, investment and debt series.',
               'Welche Länder konvergieren, welche auseinanderlaufen und welche gemeinsamen Schocks sich in Produktions-, Investitions- und Schuldenreihen zeigen.',
               'Qué países convergen, cuáles divergen y qué choques comunes se leen en las series de producción, inversión y deuda.',
               'Quali paesi convergono, quali divergono e quali shock comuni si leggono nelle serie di produzione, investimenti e debito.')},
    {'id': 'purchasing-power', 'themes': ['economy_trade', 'employment_pensions'], 'status': 'prep',
     'providers': ['insee', 'eurostat', 'bls', 'oecd'],
     'title': L('Évolution du pouvoir d’achat', 'Purchasing power over time', 'Entwicklung der Kaufkraft', 'Evolución del poder adquisitivo', 'Evoluzione del potere d’acquisto'),
     'text': L('Comment les prix et les revenus évoluent l’un par rapport à l’autre, et quelles dépenses pèsent le plus selon les périodes.',
               'How prices and incomes move relative to each other, and which spending weighs most in each period.',
               'Wie sich Preise und Einkommen zueinander entwickeln und welche Ausgaben in welchen Zeiträumen am stärksten ins Gewicht fallen.',
               'Cómo evolucionan los precios y los ingresos entre sí y qué gastos pesan más según los periodos.',
               'Come evolvono prezzi e redditi l’uno rispetto all’altro e quali spese pesano di più nei diversi periodi.')},
    {'id': 'automotive', 'themes': ['manufactured_products', 'industry_raw_materials'], 'status': 'prep', 'providers': [],
     'title': L('Production et ventes automobiles', 'Car production and sales', 'Automobilproduktion und -absatz', 'Producción y ventas de automóviles', 'Produzione e vendite di automobili'),
     'text': L('Comment production et immatriculations réagissent aux crises, aux prix de l’énergie et aux changements de motorisation.',
               'How production and registrations react to crises, energy prices and powertrain changes.',
               'Wie Produktion und Zulassungen auf Krisen, Energiepreise und Antriebswechsel reagieren.',
               'Cómo reaccionan la producción y las matriculaciones a las crisis, a los precios de la energía y a los cambios de motorización.',
               'Come produzione e immatricolazioni reagiscono alle crisi, ai prezzi dell’energia e ai cambi di motorizzazione.')},
    {'id': 'climate', 'themes': ['weather_climate'], 'status': 'prep',
     'providers': ['nasa_power', 'open_meteo', 'dwd_climate', 'meteoswiss', 'owid'],
     'title': L('Évolution du climat', 'Climate change over time', 'Entwicklung des Klimas', 'Evolución del clima', 'Evoluzione del clima'),
     'text': L('Comment températures et précipitations s’écartent des moyennes de long terme, et à quelle vitesse selon les régions et les saisons.',
               'How temperature and precipitation deviate from long-term averages, and how fast depending on region and season.',
               'Wie Temperatur und Niederschlag von langjährigen Mitteln abweichen und wie schnell je nach Region und Jahreszeit.',
               'Cómo se apartan la temperatura y la precipitación de las medias a largo plazo, y a qué velocidad según regiones y estaciones.',
               'Come temperature e precipitazioni si discostano dalle medie di lungo periodo, e con quale rapidità secondo regioni e stagioni.')},
    {'id': 'world-population', 'themes': ['demography'], 'status': 'prep',
     'providers': ['world_bank', 'owid', 'un_population', 'insee', 'statistics_canada', 'it_istat'],
     'title': L('Démographie mondiale', 'World demography', 'Weltbevölkerung', 'Demografía mundial', 'Demografia mondiale'),
     'text': L('Quand la croissance démographique ralentit, comment évoluent l’âge moyen et l’espérance de vie, et ce que cela implique pour l’emploi et les retraites.',
               'When population growth slows, how average age and life expectancy change, and what that implies for employment and pensions.',
               'Wann sich das Bevölkerungswachstum verlangsamt, wie sich Durchschnittsalter und Lebenserwartung entwickeln und was das für Arbeit und Renten bedeutet.',
               'Cuándo se frena el crecimiento demográfico, cómo evolucionan la edad media y la esperanza de vida, y qué implica para el empleo y las pensiones.',
               'Quando rallenta la crescita demografica, come evolvono età media e speranza di vita e cosa comporta per lavoro e pensioni.')},
    {'id': 'international-trade', 'themes': ['economy_trade'], 'status': 'prep',
     'providers': ['eurostat_comext', 'un_comtrade', 'wto', 'imf'],
     'title': L('Commerce international', 'International trade', 'Internationaler Handel', 'Comercio internacional', 'Commercio internazionale'),
     'text': L('Quels flux d’échanges dominent, comment ils se déplacent entre partenaires et comment ils réagissent aux crises.',
               'Which trade flows dominate, how they shift between partners and how they react to crises.',
               'Welche Handelsströme dominieren, wie sie sich zwischen Partnern verschieben und wie sie auf Krisen reagieren.',
               'Qué flujos comerciales dominan, cómo se desplazan entre socios y cómo reaccionan a las crisis.',
               'Quali flussi commerciali dominano, come si spostano tra partner e come reagiscono alle crisi.')},
    {'id': 'sports', 'themes': ['sports_competitions'], 'status': 'prep', 'providers': [],
     'title': L('Performances et résultats sportifs', 'Sports performance and results', 'Sportliche Leistungen und Ergebnisse', 'Rendimiento y resultados deportivos', 'Prestazioni e risultati sportivi'),
     'text': L('Comment les performances progressent au fil des décennies et quels écarts séparent disciplines, pays et générations.',
               'How performance improves over the decades and which gaps separate disciplines, countries and generations.',
               'Wie sich Leistungen über Jahrzehnte verbessern und welche Abstände Disziplinen, Länder und Generationen trennen.',
               'Cómo progresan los rendimientos a lo largo de las décadas y qué diferencias separan disciplinas, países y generaciones.',
               'Come progrediscono le prestazioni nei decenni e quali scarti separano discipline, paesi e generazioni.')},
    {'id': 'technology', 'themes': ['technology_digital'], 'status': 'prep',
     'providers': ['wb_society_series', 'openalex', 'wikimedia_pageviews'],
     'title': L('Évolution des technologies', 'How technologies evolve', 'Entwicklung der Technologien', 'Evolución de las tecnologías', 'Evoluzione delle tecnologie'),
     'text': L('À quel rythme les usages numériques se diffusent, et comment recherche, publications et intérêt du public évoluent ensemble.',
               'How fast digital usage spreads, and how research, publications and public interest move together.',
               'Wie schnell sich digitale Nutzung verbreitet und wie Forschung, Publikationen und öffentliches Interesse gemeinsam verlaufen.',
               'A qué ritmo se difunden los usos digitales y cómo evolucionan juntos la investigación, las publicaciones y el interés del público.',
               'A che ritmo si diffondono gli usi digitali e come evolvono insieme ricerca, pubblicazioni e interesse del pubblico.')},
    {'id': 'natural-resources', 'themes': ['industry_raw_materials', 'energy'], 'status': 'prep',
     'providers': ['bgs_minerals', 'world_bank_commodity_prices', 'eia_international', 'faostat'],
     'title': L('Analyse des ressources naturelles', 'Analysing natural resources', 'Analyse natürlicher Ressourcen', 'Análisis de los recursos naturales', 'Analisi delle risorse naturali'),
     'text': L('Où se concentrent la production de minerais, d’énergie et de produits agricoles, et comment les prix réagissent aux tensions d’offre.',
               'Where the production of minerals, energy and agricultural goods is concentrated, and how prices react to supply tensions.',
               'Wo sich die Produktion von Mineralien, Energie und Agrarprodukten konzentriert und wie Preise auf Angebotsengpässe reagieren.',
               'Dónde se concentra la producción de minerales, energía y productos agrícolas, y cómo reaccionan los precios a las tensiones de oferta.',
               'Dove si concentra la produzione di minerali, energia e prodotti agricoli e come reagiscono i prezzi alle tensioni dell’offerta.')},
]

# ── AI page ─────────────────────────────────────────────────────────────────
S['aip_title'] = L('Intelligence artificielle locale et cloud', 'Local and cloud artificial intelligence', 'Lokale und Cloud-basierte künstliche Intelligenz', 'Inteligencia artificial local y en la nube', 'Intelligenza artificiale locale e cloud')
S['aip_h1'] = L('Une IA qui assiste, sans jamais devenir obligatoire.', 'AI that assists, without ever becoming mandatory.', 'KI, die unterstützt, ohne je Pflicht zu werden.', 'Una IA que asiste, sin volverse nunca obligatoria.', 'Un’IA che assiste, senza mai diventare obbligatoria.')
S['aip_lead'] = L(
    'Les extensions IA de WysiQ sont en développement. Elles resteront optionnelles : WysiQ World s’utilise pleinement sans elles.',
    'The WysiQ AI extensions are in development. They will remain optional: WysiQ World is fully usable without them.',
    'Die KI-Erweiterungen von WysiQ befinden sich in Entwicklung. Sie bleiben optional: WysiQ World ist ohne sie voll nutzbar.',
    'Las extensiones de IA de WysiQ están en desarrollo. Seguirán siendo opcionales: WysiQ World se puede usar plenamente sin ellas.',
    'Le estensioni IA di WysiQ sono in sviluppo. Resteranno facoltative: WysiQ World si usa pienamente senza di esse.')
S['aip_goals_title'] = L('Ce que l’IA doit progressivement faciliter', 'What AI is meant to make easier, step by step', 'Was die KI schrittweise erleichtern soll', 'Lo que la IA debe facilitar progresivamente', 'Cosa l’IA dovrà facilitare progressivamente')
S['aip_goals'] = [
    L('La découverte de nouvelles sources', 'Discovering new sources', 'Neue Quellen entdecken', 'El descubrimiento de nuevas fuentes', 'La scoperta di nuove fonti'),
    L('La compréhension des jeux de données', 'Understanding datasets', 'Datensätze verstehen', 'La comprensión de los conjuntos de datos', 'La comprensione dei dataset'),
    L('La création de connecteurs', 'Creating connectors', 'Konnektoren erstellen', 'La creación de conectores', 'La creazione di connettori'),
    L('L’interprétation des séries', 'Interpreting series', 'Reihen deuten', 'La interpretación de las series', 'L’interpretazione delle serie'),
    L('La proposition de graphiques et d’analyses', 'Suggesting graphs and analyses', 'Graphen und Analysen vorschlagen', 'La propuesta de gráficos y análisis', 'La proposta di grafici e analisi'),
    L('La formulation de règles métier', 'Formulating business rules', 'Geschäftsregeln formulieren', 'La formulación de reglas de negocio', 'La formulazione di regole di business'),
]
S['aip_local_title'] = L('Des modèles locaux pour garder la maîtrise de ses données', 'Local models to stay in control of your data', 'Lokale Modelle, um die Kontrolle über die eigenen Daten zu behalten', 'Modelos locales para conservar el control de sus datos', 'Modelli locali per mantenere il controllo dei propri dati')
S['aip_local'] = L(
    'Les modèles exécutés sur votre propre poste n’envoient rien à l’extérieur. Pour qui préfère un service cloud, le choix du fournisseur restera le vôtre.',
    'Models running on your own computer send nothing outside. If you prefer a cloud service, the choice of provider will remain yours.',
    'Modelle, die auf Ihrem eigenen Rechner laufen, senden nichts nach außen. Wer einen Cloud-Dienst bevorzugt, wählt den Anbieter selbst.',
    'Los modelos que se ejecutan en su propio equipo no envían nada al exterior. Si prefiere un servicio en la nube, la elección del proveedor seguirá siendo suya.',
    'I modelli eseguiti sul vostro computer non inviano nulla all’esterno. Per chi preferisce un servizio cloud, la scelta del fornitore resterà vostra.')
S['aip_limits_title'] = L('Ce que l’IA ne remplace pas', 'What AI does not replace', 'Was KI nicht ersetzt', 'Lo que la IA no sustituye', 'Cosa l’IA non sostituisce')
S['aip_limits'] = L(
    'L’IA peut contribuer à la découverte et à la qualification des données, mais elle ne remplace ni les preuves d’acquisition réelle ni les contrôles déterministes. Une source n’entre au catalogue qu’après avoir été effectivement chargée et vérifiée.',
    'AI can help discover and qualify data, but it replaces neither proof of real acquisition nor deterministic checks. A source enters the catalogue only after it has actually been loaded and verified.',
    'KI kann beim Finden und Qualifizieren von Daten helfen, ersetzt aber weder den Nachweis einer tatsächlichen Erfassung noch deterministische Prüfungen. Eine Quelle kommt erst in den Katalog, wenn sie tatsächlich geladen und geprüft wurde.',
    'La IA puede contribuir al descubrimiento y la cualificación de los datos, pero no sustituye ni las pruebas de adquisición real ni los controles deterministas. Una fuente solo entra en el catálogo tras haber sido efectivamente cargada y verificada.',
    'L’IA può contribuire alla scoperta e alla qualificazione dei dati, ma non sostituisce né le prove di acquisizione reale né i controlli deterministici. Una fonte entra nel catalogo solo dopo essere stata effettivamente caricata e verificata.')

# ── Ecosystem page ──────────────────────────────────────────────────────────
S['eco_title'] = L('Notre catalogue indépendant WysiNetData', 'Our independent catalogue, WysiNetData', 'Unser unabhängiger Katalog WysiNetData', 'Nuestro catálogo independiente WysiNetData', 'Il nostro catalogo indipendente WysiNetData')
S['eco_h1'] = L('Des données ouvertes, découvertes, vérifiées, puis exploitables.', 'Open data: discovered, verified, then usable.', 'Offene Daten: entdeckt, geprüft, dann nutzbar.', 'Datos abiertos: descubiertos, verificados y luego utilizables.', 'Dati aperti: scoperti, verificati, poi utilizzabili.')
S['eco_lead'] = L(
    'Derrière le catalogue de WysiQ se trouve un travail continu de découverte et de qualification des données ouvertes. Vous n’avez pas besoin de connaître cette architecture pour utiliser le logiciel.',
    'Behind the WysiQ catalogue lies continuous work to discover and qualify open data. You do not need to know this architecture to use the software.',
    'Hinter dem WysiQ-Katalog steht eine fortlaufende Arbeit zur Entdeckung und Qualifizierung offener Daten. Um die Software zu nutzen, müssen Sie diese Architektur nicht kennen.',
    'Detrás del catálogo de WysiQ hay un trabajo continuo de descubrimiento y cualificación de datos abiertos. No necesita conocer esta arquitectura para usar el programa.',
    'Dietro il catalogo di WysiQ c’è un lavoro continuo di scoperta e qualificazione dei dati aperti. Non è necessario conoscere questa architettura per usare il software.')
S['eco_chain_title'] = L('L’écosystème WysiAI', 'The WysiAI ecosystem', 'Das WysiAI-Ökosystem', 'El ecosistema WysiAI', 'L’ecosistema WysiAI')
S['eco_chain'] = [
    ('WysiDiscover', L('Découverte internationale des producteurs et des sources de données.', 'International discovery of producers and data sources.', 'Internationale Entdeckung von Produzenten und Datenquellen.', 'Descubrimiento internacional de productores y fuentes de datos.', 'Scoperta internazionale di produttori e fonti di dati.')),
    ('WysiConnect', L('Acquisition et qualification technique des données.', 'Acquisition and technical qualification of the data.', 'Erfassung und technische Qualifizierung der Daten.', 'Adquisición y cualificación técnica de los datos.', 'Acquisizione e qualificazione tecnica dei dati.')),
    ('WysiNetData', L('Catalogue indépendant des producteurs et des connecteurs qualifiés.', 'Independent catalogue of qualified producers and connectors.', 'Unabhängiger Katalog qualifizierter Produzenten und Konnektoren.', 'Catálogo independiente de productores y conectores cualificados.', 'Catalogo indipendente di produttori e connettori qualificati.')),
    ('WysiQ', L('Exploitation, analyse, visualisation et simulation.', 'Use, analysis, visualisation and simulation.', 'Nutzung, Analyse, Visualisierung und Simulation.', 'Explotación, análisis, visualización y simulación.', 'Utilizzo, analisi, visualizzazione e simulazione.')),
]
S['eco_principles_title'] = L('Nos principes', 'Our principles', 'Unsere Grundsätze', 'Nuestros principios', 'I nostri principi')
S['eco_principles'] = [
    L('Une source est qualifiée après une acquisition réelle et des contrôles déterministes, pas sur une simple déclaration.', 'A source is qualified after a real acquisition and deterministic checks, not on a mere declaration.', 'Eine Quelle wird nach einer tatsächlichen Erfassung und deterministischen Prüfungen qualifiziert, nicht aufgrund einer bloßen Angabe.', 'Una fuente se cualifica tras una adquisición real y controles deterministas, no por una simple declaración.', 'Una fonte viene qualificata dopo un’acquisizione reale e controlli deterministici, non su semplice dichiarazione.'),
    L('L’intelligence artificielle aide à découvrir et à qualifier ; elle ne remplace pas ces preuves.', 'Artificial intelligence helps discover and qualify; it does not replace this proof.', 'Künstliche Intelligenz hilft beim Entdecken und Qualifizieren; sie ersetzt diese Nachweise nicht.', 'La inteligencia artificial ayuda a descubrir y cualificar; no sustituye estas pruebas.', 'L’intelligenza artificiale aiuta a scoprire e qualificare; non sostituisce queste prove.'),
    L('La provenance de chaque source est conservée.', 'The provenance of every source is kept.', 'Die Herkunft jeder Quelle wird festgehalten.', 'Se conserva la procedencia de cada fuente.', 'La provenienza di ogni fonte viene conservata.'),
    L('Les données restent la propriété de leurs producteurs. Licences, conditions d’accès et obligations d’attribution sont respectées.', 'Data remains the property of its producers. Licences, access conditions and attribution requirements are respected.', 'Die Daten bleiben Eigentum ihrer Produzenten. Lizenzen, Zugangsbedingungen und Namensnennungspflichten werden beachtet.', 'Los datos siguen siendo propiedad de sus productores. Se respetan las licencias, condiciones de acceso y obligaciones de atribución.', 'I dati restano di proprietà dei produttori. Licenze, condizioni di accesso e obblighi di attribuzione vengono rispettati.'),
]
S['eco_status'] = L(
    'WysiNetData n’est pas encore opérationnel. Les chiffres publiés sur ce site proviennent aujourd’hui du catalogue historique de WysiQ ; ils basculeront automatiquement sur WysiNetData dès sa mise en service.',
    'WysiNetData is not operational yet. The figures on this site currently come from the historical WysiQ catalogue; they will switch to WysiNetData automatically once it goes live.',
    'WysiNetData ist noch nicht in Betrieb. Die Zahlen auf dieser Website stammen derzeit aus dem historischen WysiQ-Katalog; sie werden automatisch auf WysiNetData umgestellt, sobald es in Betrieb geht.',
    'WysiNetData todavía no está operativo. Las cifras de este sitio proceden hoy del catálogo histórico de WysiQ; pasarán automáticamente a WysiNetData en cuanto entre en servicio.',
    'WysiNetData non è ancora operativo. Le cifre di questo sito provengono oggi dal catalogo storico di WysiQ; passeranno automaticamente a WysiNetData appena entrerà in servizio.')

# ── Downloads page ──────────────────────────────────────────────────────────
S['dl_title'] = L('Télécharger WysiQ', 'Download WysiQ', 'WysiQ herunterladen', 'Descargar WysiQ', 'Scarica WysiQ')
S['dl_h1'] = L('Télécharger WysiQ World et WysiQ Enterprise.', 'Download WysiQ World and WysiQ Enterprise.', 'WysiQ World und WysiQ Enterprise herunterladen.', 'Descargar WysiQ World y WysiQ Enterprise.', 'Scarica WysiQ World e WysiQ Enterprise.')
S['dl_lead'] = L(
    'Une version par système et par architecture. Chaque fichier sera publié avec sa version, sa taille, sa date et son empreinte SHA-256.',
    'One build per system and architecture. Each file will be published with its version, size, date and SHA-256 fingerprint.',
    'Ein Build pro System und Architektur. Jede Datei wird mit Version, Größe, Datum und SHA-256-Fingerabdruck veröffentlicht.',
    'Una versión por sistema y arquitectura. Cada archivo se publicará con su versión, tamaño, fecha y huella SHA-256.',
    'Una versione per sistema e architettura. Ogni file sarà pubblicato con versione, dimensione, data e impronta SHA-256.')
S['dl_portable'] = L(
    'WysiQ est portable : aucune écriture dans le registre, aucun droit administrateur, aucun Python à installer.',
    'WysiQ is portable: no registry writes, no administrator rights, no Python to install.',
    'WysiQ ist portabel: keine Registry-Einträge, keine Administratorrechte, kein Python zu installieren.',
    'WysiQ es portable: sin escrituras en el registro, sin derechos de administrador, sin Python que instalar.',
    'WysiQ è portabile: nessuna scrittura nel registro, nessun diritto di amministratore, nessun Python da installare.')
S['dl_templates'] = L('Les modèles de connecteurs JSON sont déjà téléchargeables.', 'JSON connector templates can already be downloaded.', 'JSON-Konnektorvorlagen können bereits heruntergeladen werden.', 'Las plantillas de conectores JSON ya se pueden descargar.', 'I modelli di connettori JSON sono già scaricabili.')

# ── Docs hub ────────────────────────────────────────────────────────────────
S['doc_title'] = L('Documentation de WysiQ', 'WysiQ documentation', 'WysiQ-Dokumentation', 'Documentación de WysiQ', 'Documentazione di WysiQ')
S['doc_h1'] = L('Documentation', 'Documentation', 'Dokumentation', 'Documentación', 'Documentazione')
S['doc_lead'] = L(
    'Le manuel ci-dessous reprend l’aide intégrée au logiciel, dans votre langue. Les libellés de l’interface restent en anglais, comme dans WysiQ.',
    'The manual below is the help built into the software, in your language. Interface labels stay in English, as in WysiQ.',
    'Das folgende Handbuch entspricht der in die Software integrierten Hilfe, in Ihrer Sprache. Die Bezeichnungen der Oberfläche bleiben englisch, wie in WysiQ.',
    'El manual siguiente reproduce la ayuda integrada en el programa, en su idioma. Las etiquetas de la interfaz siguen en inglés, como en WysiQ.',
    'Il manuale seguente riprende la guida integrata nel software, nella vostra lingua. Le etichette dell’interfaccia restano in inglese, come in WysiQ.')
S['doc_manual'] = L('Manuel de l’application', 'Application manual', 'Anwendungshandbuch', 'Manual de la aplicación', 'Manuale dell’applicazione')
S['doc_more'] = L('Autres ressources', 'Other resources', 'Weitere Ressourcen', 'Otros recursos', 'Altre risorse')
S['doc_groups'] = {
    'start': L('Prise en main', 'Getting started', 'Erste Schritte', 'Primeros pasos', 'Primi passi'),
    'data': L('Tables et fichiers', 'Tables and files', 'Tabellen und Dateien', 'Tablas y archivos', 'Tabelle e file'),
    'www': L('Connecteurs WWW', 'WWW connectors', 'WWW-Konnektoren', 'Conectores WWW', 'Connettori WWW'),
    'query': L('Requêtes et séries', 'Queries and series', 'Abfragen und Reihen', 'Consultas y series', 'Query e serie'),
    'analysis': L('Analyse et simulation', 'Analysis and simulation', 'Analyse und Simulation', 'Análisis y simulación', 'Analisi e simulazione'),
    'enterprise': L('Bases de données distantes (Enterprise)', 'Remote databases (Enterprise)', 'Entfernte Datenbanken (Enterprise)', 'Bases de datos remotas (Enterprise)', 'Database remoti (Enterprise)'),
}
S['doc_res'] = [
    ('help/index-{lang}.html', L('Aide WWW Connection', 'WWW Connection help', 'Hilfe zu WWW Connection', 'Ayuda de WWW Connection', 'Guida WWW Connection')),
    ('how-to-use/index-en.html', L('Guide « How to use » (anglais)', '“How to use” guide', 'Leitfaden „How to use“ (Englisch)', 'Guía «How to use» (inglés)', 'Guida «How to use» (inglese)')),
    ('how-to-use/index-fr.html', L('Guide « How to use » (français)', '“How to use” guide (French)', 'Leitfaden „How to use“ (Französisch)', 'Guía «How to use» (francés)', 'Guida «How to use» (francese)')),
]
S['manual_back'] = L('Retour à la documentation', 'Back to documentation', 'Zurück zur Dokumentation', 'Volver a la documentación', 'Torna alla documentazione')
S['manual_note'] = L('Aide intégrée de WysiQ', 'WysiQ built-in help', 'Integrierte WysiQ-Hilfe', 'Ayuda integrada de WysiQ', 'Guida integrata di WysiQ')

# ── Store (templates) ───────────────────────────────────────────────────────
S['store_h1'] = L('Modèles de connecteurs à télécharger.', 'Connector templates to download.', 'Konnektorvorlagen zum Herunterladen.', 'Plantillas de conectores para descargar.', 'Modelli di connettori da scaricare.')
S['store_lead'] = L(
    'Des définitions JSON à importer dans WysiQ avec « Add connector… », sans nouvelle installation. Elles ne contiennent ni clé d’API ni donnée personnelle.',
    'JSON definitions to import into WysiQ with “Add connector…”, with no new installation. They contain no API key and no personal data.',
    'JSON-Definitionen zum Import in WysiQ über „Add connector…“, ohne Neuinstallation. Sie enthalten weder API-Schlüssel noch personenbezogene Daten.',
    'Definiciones JSON para importar en WysiQ con «Add connector…», sin nueva instalación. No contienen claves de API ni datos personales.',
    'Definizioni JSON da importare in WysiQ con «Add connector…», senza nuova installazione. Non contengono chiavi API né dati personali.')
S['store_qualify'] = L(
    'Ces modèles proviennent du lot WWW livré avec WysiQ le 20 novembre 2026. Leur présence ici ne prouve pas que chaque API a été retestée ; le catalogue complet est intégré au logiciel.',
    'These templates come from the WWW set shipped with WysiQ on 20 November 2026. Their presence here does not prove that each API has been retested; the full catalogue is built into the software.',
    'Diese Vorlagen stammen aus dem WWW-Paket, das am 20. November 2026 mit WysiQ ausgeliefert wurde. Ihr Vorhandensein beweist nicht, dass jede API erneut getestet wurde; der vollständige Katalog ist in die Software integriert.',
    'Estas plantillas proceden del lote WWW incluido con WysiQ el 20 de noviembre de 2026. Su presencia aquí no prueba que cada API se haya vuelto a probar; el catálogo completo está integrado en el programa.',
    'Questi modelli provengono dal lotto WWW fornito con WysiQ il 20 novembre 2026. La loro presenza qui non prova che ogni API sia stata ritestata; il catalogo completo è integrato nel software.')

# ── Legal page ──────────────────────────────────────────────────────────────
S['leg_h1'] = L('Informations légales et licences', 'Legal information and licences', 'Rechtliche Hinweise und Lizenzen', 'Información legal y licencias', 'Note legali e licenze')
S['leg_publisher'] = L('Éditeur du site', 'Site publisher', 'Herausgeber der Website', 'Editor del sitio', 'Editore del sito')
S['leg_publisher_pending'] = L(
    'Les informations d’identification de l’éditeur seront publiées ici avant l’ouverture du domaine www.wysiq.net.',
    'The publisher’s identification details will be published here before the www.wysiq.net domain opens.',
    'Die Angaben zum Herausgeber werden hier vor der Freischaltung der Domain www.wysiq.net veröffentlicht.',
    'Los datos de identificación del editor se publicarán aquí antes de la apertura del dominio www.wysiq.net.',
    'I dati identificativi dell’editore saranno pubblicati qui prima dell’apertura del dominio www.wysiq.net.')
S['leg_hosting'] = L('Hébergement', 'Hosting', 'Hosting', 'Alojamiento', 'Hosting')
S['leg_hosting_text'] = L(
    'Le site est actuellement servi par GitHub Pages (GitHub, Inc.). Il est entièrement statique.',
    'The site is currently served by GitHub Pages (GitHub, Inc.). It is entirely static.',
    'Die Website wird derzeit über GitHub Pages (GitHub, Inc.) bereitgestellt. Sie ist vollständig statisch.',
    'El sitio se sirve actualmente mediante GitHub Pages (GitHub, Inc.). Es completamente estático.',
    'Il sito è attualmente servito da GitHub Pages (GitHub, Inc.). È interamente statico.')
S['leg_privacy'] = L('Confidentialité', 'Privacy', 'Datenschutz', 'Privacidad', 'Riservatezza')
S['leg_privacy_text'] = L(
    'Ce site n’utilise ni cookie, ni outil de mesure d’audience, ni script tiers. Les polices de caractères sont servies depuis le site lui-même.',
    'This site uses no cookies, no audience measurement and no third-party scripts. Fonts are served from the site itself.',
    'Diese Website verwendet keine Cookies, keine Reichweitenmessung und keine Skripte Dritter. Die Schriften werden von der Website selbst geladen.',
    'Este sitio no utiliza cookies, ni herramientas de medición de audiencia, ni scripts de terceros. Las tipografías se sirven desde el propio sitio.',
    'Questo sito non usa cookie, strumenti di misurazione dell’audience né script di terzi. I caratteri tipografici sono serviti dal sito stesso.')
S['leg_software'] = L('Licence du logiciel', 'Software licence', 'Softwarelizenz', 'Licencia del programa', 'Licenza del software')
S['leg_software_text'] = L(
    'Les conditions de licence de WysiQ World et de WysiQ Enterprise ne sont pas encore arrêtées. Elles seront publiées avec les premiers exécutables.',
    'The licence terms of WysiQ World and WysiQ Enterprise have not been set yet. They will be published with the first executables.',
    'Die Lizenzbedingungen von WysiQ World und WysiQ Enterprise stehen noch nicht fest. Sie werden mit den ersten ausführbaren Dateien veröffentlicht.',
    'Las condiciones de licencia de WysiQ World y WysiQ Enterprise aún no están fijadas. Se publicarán con los primeros ejecutables.',
    'Le condizioni di licenza di WysiQ World e WysiQ Enterprise non sono ancora definite. Saranno pubblicate con i primi eseguibili.')
S['leg_fonts'] = L(
    'Polices : Source Serif 4 et Source Sans 3 (Adobe), sous licence SIL Open Font License 1.1.',
    'Fonts: Source Serif 4 and Source Sans 3 (Adobe), under the SIL Open Font License 1.1.',
    'Schriften: Source Serif 4 und Source Sans 3 (Adobe), unter der SIL Open Font License 1.1.',
    'Tipografías: Source Serif 4 y Source Sans 3 (Adobe), con licencia SIL Open Font License 1.1.',
    'Caratteri: Source Serif 4 e Source Sans 3 (Adobe), con licenza SIL Open Font License 1.1.')
S['leg_producers_text'] = L(
    'WysiQ ne revendique la propriété d’aucune donnée de producteur. Chaque source est soumise à sa propre licence et à ses conditions d’utilisation, que l’utilisateur doit respecter, y compris les obligations d’attribution et les restrictions d’usage commercial. La liste ci-dessous reprend les licences déclarées dans le catalogue historique ; seule la page du producteur fait foi.',
    'WysiQ claims ownership of no producer data. Each source is subject to its own licence and terms of use, which the user must respect, including attribution requirements and restrictions on commercial use. The list below shows the licences declared in the historical catalogue; only the producer’s own page is authoritative.',
    'WysiQ beansprucht an keinen Produzentendaten Eigentum. Jede Quelle unterliegt ihrer eigenen Lizenz und ihren Nutzungsbedingungen, die der Nutzer einhalten muss, einschließlich Namensnennung und Beschränkungen der kommerziellen Nutzung. Die folgende Liste zeigt die im historischen Katalog angegebenen Lizenzen; maßgeblich ist allein die Seite des Produzenten.',
    'WysiQ no reivindica la propiedad de ningún dato de productor. Cada fuente está sujeta a su propia licencia y condiciones de uso, que el usuario debe respetar, incluidas las obligaciones de atribución y las restricciones de uso comercial. La lista siguiente recoge las licencias declaradas en el catálogo histórico; solo la página del productor da fe.',
    'WysiQ non rivendica la proprietà di alcun dato dei produttori. Ogni fonte è soggetta alla propria licenza e condizioni d’uso, che l’utente deve rispettare, compresi gli obblighi di attribuzione e le restrizioni all’uso commerciale. L’elenco seguente riporta le licenze dichiarate nel catalogo storico; fa fede solo la pagina del produttore.')

# ── Papers ──────────────────────────────────────────────────────────────────
S['pap_h1'] = L('Livres blancs et documents', 'White papers and documents', 'Whitepaper und Dokumente', 'Libros blancos y documentos', 'White paper e documenti')
S['pap_lead'] = L(
    'La vision de WysiQ, de la donnée mondiale à la décision.',
    'The WysiQ vision, from world data to decision.',
    'Die Vision von WysiQ, von Weltdaten zur Entscheidung.',
    'La visión de WysiQ, del dato mundial a la decisión.',
    'La visione di WysiQ, dal dato mondiale alla decisione.')
S['pap_next'] = L(
    'Un nouveau livre blanc consacré à WysiQ World 1000 et à WysiQ Enterprise sera publié ici après relecture.',
    'A new white paper on WysiQ World 1000 and WysiQ Enterprise will be published here after review.',
    'Ein neues Whitepaper zu WysiQ World 1000 und WysiQ Enterprise wird hier nach Prüfung veröffentlicht.',
    'Aquí se publicará, tras su revisión, un nuevo libro blanco dedicado a WysiQ World 1000 y WysiQ Enterprise.',
    'Un nuovo white paper dedicato a WysiQ World 1000 e WysiQ Enterprise sarà pubblicato qui dopo la revisione.')
S['pap_inprep'] = L('En préparation', 'In preparation', 'In Vorbereitung', 'En preparación', 'In preparazione')

# Public edition and guides naming introduced on 7 December 2026. Preserve
# historical strings above for reviewing the original content, but publish
# the explicit five-language Discover / Enterprise / Expert AI copy.
from edition_content import apply as apply_edition_content
apply_edition_content(S, L, LANGS)


def tr(key: str, lang: str):
    v = S[key]
    if isinstance(v, dict) and lang in v:
        return v[lang]
    return v


def check():
    """Every L() entry must have the five languages and no empty string."""
    problems = []

    def walk(v, path):
        if isinstance(v, dict) and set(v) == set(LANGS):
            for k in LANGS:
                if not isinstance(v[k], str) or not v[k].strip():
                    problems.append(path + '.' + k)
        elif isinstance(v, dict):
            for k, x in v.items():
                walk(x, f'{path}.{k}')
        elif isinstance(v, (list, tuple)):
            for i, x in enumerate(v):
                walk(x, f'{path}[{i}]')
    for k, v in S.items():
        walk(v, k)
    return problems


if __name__ == '__main__':
    p = check()
    print('OK' if not p else p)
