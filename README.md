### Tests branch

# Analyse aléas des réseaux RATP Dev

Carte interactive des aléas qui pèsent sur les 90 réseaux exploités par RATP Dev et sur les réseaux visés par un appel d'offres en cours (« prospects ») :
- **aléas climatiques**, horizon 2026–2036, sous trois scénarios (SSP1-2.6, SSP2-4.5, SSP5-8.5) : chaleur et inondation pour tous les réseaux, feux de forêt pour les réseaux des États-Unis ;
- **aléas indépendants du climat** : séisme (pour l'instant le seul réseau Autolinee Toscane) et mouvements sociaux (réseaux français : manifestations qui perturbent les lignes de centre-ville).

Pour les réseaux français dont les tracés sont publiés en open data, la carte affiche aussi le plan des lignes et les tronçons exposés à chaque aléa, dont les tronçons historiquement perturbés par les manifestations. Chaque fiche réseau s'ouvre sur une fiche identité (client, modes, chiffre d'affaires, masse salariale, biens assurés, contrat, propriété des actifs ; **valeurs financières et contractuelles fictives** pour l'instant).

La page produite est un fichier HTML unique et autonome : les données, les bibliothèques JavaScript (Leaflet, Leaflet.markercluster, topojson-client) et les polices y sont intégrées, elle fonctionne donc entièrement hors ligne.

**Version 12** : l'outil devient « Analyse aléas » ; aléas feux de forêt (États-Unis), séisme (Autolinee Toscane) et mouvements sociaux (France, avec lieux de manifestation, tronçons perturbés et références historiques) ; fiche identité de chaque filiale ; calendrier de projet (préqualification, Bronze, Silver, Gold, offre rendue) dans la fiche de chaque prospect.

## Vue 3D des dépôts de Toulon (réseau Mistral)

Page séparée, `docs/toulon-depots-inondation.html`, autonome elle aussi (hors ligne) : maquette 3D des dépôts bus du réseau Mistral face au risque inondation.

- **Sites** : dépôt de Brunet (Toulon), dépôt de Brégaillon (La Seyne-sur-Mer) et futur SEMR de Sainte-Musse (projet BHNS, emprise indicative). Emprises cadastrales, bâtiments BD TOPO à leur hauteur réelle, relief RGE ALTI, photo aérienne BD ORTHO ou fond « maquette ».
- **Eau** : hauteurs d'eau des cartes du TRI Toulon-Hyères (débordement et submersion marine) pour quatre scénarios (fréquent, moyen, moyen + climat, extrême), avec animation de la montée des eaux.
- **Espaces à risque** : surface de l'emprise, aires de remisage et bâtiments du dépôt touchés ; un curseur « Rehausser l'eau » (test de sensibilité statique) montre les points bas atteints si le niveau montait.
- **Résultat** : aucun des trois sites n'est en zone inondable cartographiée. Brunet garde plus de 6 m de marge. Brégaillon est à 70 m du lit de crue de la Faveyrolles, avec 6 % de son emprise à moins de 50 cm du niveau d'eau voisin (exposition modérée). Le SEMR de Sainte-Musse est à 157 m de la zone de l'Eygoutier (exposition limitée). Le ruissellement urbain n'est pas couvert.
- **Impact financier et plan d'adaptation** : dommages de l'événement affiché (bâtiments, équipements et stocks, surfaces extérieures, bus remisés, jours d'indisponibilité du dépôt), calculés maille par maille à partir des hauteurs d'eau, et dommages annuels moyens (crues de 20, 100 et 1 000 ans). Mesures à cocher : boudins anti-inondation amovibles, muret ou clôture étanche (dessinés en 3D le long de l'emprise ; l'eau reste dehors tant qu'elle ne les dépasse pas), évacuation préventive des bus, mise hors d'eau des équipements. La page compare les coûts évités au coût annuel du plan (investissement, entretien, alertes). Nombre de bus, valeurs et coûts des mesures : **hypothèses fictives**, modifiables dans la page. Aux crues cartographiées, aucun dépôt n'est touché : le chiffrage prend son sens avec le curseur « Rehausser l'eau » (ruissellement, embâcle, crue plus forte).

```bash
python scripts/prepare_toulon_depots.py   # télécharge IGN et Géorisques → data/toulon_depots.json (numpy, shapely, pyproj, rasterio, scipy)
python build_toulon.py                    # écrit docs/toulon-depots-inondation.html
```

## Démarrage rapide

Double-cliquer sur `lancer.command` : il construit la page puis l'ouvre. Ou, dans un terminal :

```bash
python build.py                 # écrit docs/<version>.html (Python 3.9+, aucune dépendance)
open "docs/Alpha V0.26.11.30.3.html"   # le fichier porte le nom de la version affichée dans la page
```

## Version

La version affichée en haut de la page, à droite de l'année, suit la forme **Alpha V0.aa.mois.jour.n** (par exemple *Alpha V0.26.11.7.1*) :
- *aa.mois.jour* : date de la dernière mise à jour du code (`src/`, `data/`, `scripts/`, `build.py`), l'année sur deux chiffres (26 pour 2026) ;
- *n* : numéro de la mise à jour ce jour-là. Il augmente d'un cran chaque fois que la page officielle est reconstruite après une modification du code, et repart à 1 le jour suivant.

`build.py` compare une empreinte du code à celle notée dans `version.json` : reconstruire sans rien changer garde la même version. Une construction d'essai (`python build.py --out autre.html`) affiche la version suivante sans l'enregistrer. `version.json` est à versionner avec le reste, pour que la numérotation suive le dépôt.

Pour publier la carte avec GitHub Pages : *Settings → Pages → Deploy from a branch → `main` / `docs`*. GitHub Pages ouvre `index.html` à la racine du site : la page, nommée d'après sa version, se consulte alors à son adresse complète, ou il faut ajouter un `index.html` qui y redirige.

Pour vérifier la page (facultatif) :

```bash
pip install -r requirements-dev.txt
python scripts/check_page.py --chrome "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
# ou, sans Chrome installé : playwright install chromium && python scripts/check_page.py
```

Le test vérifie l'absence d'erreur JavaScript et de requête réseau, les 90 filiales actives et les prospects, la cohérence des données et des liens utiles, les plans de réseau masqués par défaut, les regroupements au zoom manuel, la vue détaillée après un clic sur une zone, les 25 plans de réseau, le fond de carte précis, les coûts et voyageurs perturbés de chaque réseau, la bascule du panneau, le format de la version, les polices de la charte, le changement de couleurs entre chaleur et inondation, les tronçons exposés affichés sur Lyon, la fiche identité de chaque filiale et les trois aléas limités à une partie des réseaux (périmètre, calculs, fiches, tronçons perturbés par les manifestations à Lyon).

## Charte graphique

La page applique la charte graphique RATP Dev 2026, adaptée à un outil interne de visualisation de données :
- **couleurs de l'interface** : Menthe en couleur dominante (bandeau de marque coupé en biais, choix actifs), Bleu institutionnel par touches (titres, texte posé sur le Menthe), Sapin pour les liens et commandes (le Menthe n'est pas assez contrasté sur fond blanc pour du texte), gris de la palette pour le reste. Pas de Vert jade, que la charte exclut quand le Menthe domine ;
- **typographies** : Montserrat pour les titres et libellés ; pour le texte, Parisine Office si elle est installée, sinon Calibri, sinon Carlito (équivalent libre de Calibri, intégré à la page). La taille du texte est harmonisée entre ces polices (`font-size-adjust`) ;
- **couleurs des données** : les codes usuels sont conservés, construits sur la palette. Chaleur du jaune au rouge (Or, Orange clair, Orange foncé, puis deux rouges plus sombres pour les classes les plus élevées) ; inondation et eau en bleus (Ciel → Bleu institutionnel, cours d'eau en Turquoise) ; scénarios en Turquoise, Praline et Framboise. Les cinq classes de risque restent distinguables pour les principales formes de daltonisme, en mode clair comme en mode sombre ;
- **logotype** : déposer le fichier officiel (SVG de préférence) dans `src/logo/` ; il s'affiche en haut à gauche, dans un cartouche blanc. Sans fichier, aucun logotype n'est affiché : il n'est jamais redessiné.

Les filets (cadres blancs) et le logotype groupe RATP ne sont pas utilisés : la charte les réserve aux communications externes.

## Structure

```
build.py                  assemble src/template.html + data/ + src/vendor/ → docs/<version>.html, gère la version
version.json              dernière version enregistrée (date, numéro du jour, empreinte du code)
lancer.command            construit puis ouvre la page (double-clic dans le Finder)
src/template.html         page : mise en page, styles, logique de la carte (Leaflet)
src/vendor/               Leaflet 1.9.4, Leaflet.markercluster 1.5.3, topojson-client 3.1.0, polices Montserrat et Carlito (licences dans LICENCES.md)
src/logo/                 emplacement du logotype officiel RATP Dev (voir LISEZMOI.md)
data/
  references_raw.json     fiches réseaux extraites du site ratpdev.com (« Nos réseaux »)
  networks.json           90 réseaux exploités, puis les prospects (scripts/prepare_networks.py, puis prepare_prospects.py)
  prospects.json          appels d'offres en cours, tenus à la main : périmètre, équipe, étape, sources, budget et fréquentation
  links.json              liens utiles de chaque fiche, tous testés (généré par scripts/prepare_links.py)
  finance.json            budget d'exploitation annuel estimé par réseau (généré par scripts/prepare_finance.py)
  ridership.json          fréquentation annuelle estimée par réseau (généré par scripts/prepare_ridership.py)
  corrections.json        corrections apportées aux fiches source, avec leur motif
  climate_raw.json        indicateurs climatiques par réseau (CCKP, CMIP6 0,25°)
  temp_grids.json         grilles mondiales de température (moyenne annuelle, jour le plus chaud), 0,5°, en PNG
  flood.json              inondation (Aqueduct, crue centennale, ~1 km), relief fin autour des réseaux, altitude des points
  wildfire.json           feux de forêt : aléa FEMA au comté de chaque réseau des États-Unis, carte des comtés (zones de feu
                          probable) et grands feux depuis 2000 à moins de 60 km (périmètres NIFC)
  seismic.json            séisme : zone sismique des communes desservies et séismes historiques (Autolinee Toscane)
  social.json             mouvements sociaux des réseaux français, tenu à la main : statut et population de la ville, lieux de
                          manifestation géocodés, perturbations relevées, références historiques locales et nationales
  ao_calendar.json        calendrier de gestion de projet des prospects : préqualification, revues Bronze, Silver et Gold,
                          offre rendue, décision du client — DATES FICTIVES, à remplacer par le calendrier réel
  identity.json           fiche identité des filiales : chiffre d'affaires, masse salariale, biens assurés, contrat, propriété
                          des dépôts et du matériel roulant — VALEURS FICTIVES, à remplacer par les données réelles
  water.json              fleuves, rivières et lacs Natural Earth (TopoJSON), source de basemap.json.gz
  basemap.json.gz         fond de carte : terres, cours d'eau et lacs, précisés autour des réseaux (généré par scripts/prepare_basemap.py)
  lines.json.gz           tracés de 25 réseaux français + exposition inondation par sommet
  geo/                    contours pays, États américains, régions et départements français (TopoJSON)
scripts/
  prepare_networks.py     data/references_raw.json → data/networks.json + data/corrections.json
  prepare_finance.py      data/networks.json → data/finance.json (hypothèses de budget par réseau)
  prepare_ridership.py    data/networks.json + finance.json → data/ridership.json (fréquentation par réseau)
  prepare_prospects.py    data/prospects.json → climat, inondation, relief, budget et fréquentation de chaque prospect
  prepare_basemap.py      fond de carte précis (IGN BD TOPO, Natural Earth 10m) → data/basemap.json.gz
  prepare_links.py        plans de prévention, plans climat, cartes d'aléas → data/links.json
  check_page.py           test de fumée de la page construite (Playwright)
docs/<version>.html       page construite, nommée d'après la version (ex. « Alpha V0.26.11.9.7.html »), seule la dernière est conservée
```

Pour modifier la carte, éditer `src/template.html` puis relancer `python build.py`. Le gabarit contient des marqueurs (`/*__DATA__*/`, `/*__FLOOD__*/`, etc.) remplacés par les données au moment de la construction.

## Performances

Choix qui gardent la page fluide, à préserver lors des évolutions :
- les plans de réseau ne sont construits que pour les réseaux à l'écran, à partir du zoom où ils s'affichent, et au plus une fois par image (curseur d'année, animation). La position de chaque sommet dans la grille des températures et sa correction d'altitude sont calculées une fois par réseau ;
- les cours d'eau et lacs (~300 000 sommets) ne sont créés qu'au premier affichage ;
- le masque de la mer est découpé à la vue : seule la partie visible est redessinée lors d'un déplacement ;
- les données compressées (fond de carte, tracés) sont décodées par le navigateur, sans bloquer l'affichage ; les températures n'apparaissent qu'avec le masque de la mer ;
- si le navigateur ne sait pas décompresser (versions anciennes), la page garde le fond mondial et fonctionne sans plans de réseau.

## Méthode (résumé)

La méthode complète est détaillée dans la page, rubrique « Méthode et sources ».

- **Chaleur** : score sur 100 par réseau, construit à partir des jours ≥ 35 °C, des nuits tropicales, des jours de chaleur humide et de la température maximale annuelle. La référence est 1995–2014. Les valeurs sont des médianes multi-modèles CMIP6 (Banque mondiale, CCKP).
- **Inondation** : le score combine la part de surface inondable dans un rayon de 10 km et la hauteur d'eau moyenne. Il porte sur la crue centennale (fluviale et submersion marine) et est corrigé de la topographie : un réseau situé au-dessus des zones inondées voit son score baisser.
- **Tronçons exposés** :
  - *Inondation* : un tronçon est exposé à partir de 0,1 m d'eau en crue centennale. L'exposition est précalculée par sommet, puis interpolée selon l'année et le scénario.
  - *Chaleur* : on prend la température du jour le plus chaud, corrigée de l'altitude du tracé (−0,65 °C par 100 m). Elle se lit de deux façons :
    - par seuils de température (32, 35, 38, 41 °C) ;
    - par écart à la médiane du réseau, pour repérer ses points chauds.
  - *Mouvements sociaux* : segment à moins de 120 m d'un parcours de cortège documenté, de 300 m d'un lieu de rassemblement documenté ou de 350 m d'un centre-ville présumé.
- **Feux de forêt (États-Unis)** : FEMA National Risk Index au comté du réseau (probabilité annuelle de feu, taux de perte des bâtiments et son rang national). La probabilité augmente de 40 % par °C de réchauffement du jour le plus chaud (hypothèse forfaitaire). Score : 60 % probabilité, 40 % rang national du taux de perte. Sur la carte : zones de feu probable (probabilité FEMA de chaque comté, aggravée selon le réchauffement local pour l'année et le scénario affichés) et grands feux depuis 2000 à moins de 60 km d'un réseau (périmètres NIFC, flamme dimensionnée selon la surface brûlée). Chaque fiche liste ces feux historiques. Hypothèses : constante `WF_HYP` de `src/template.html`.
- **Séisme (Autolinee Toscane)** : zone sismique de chacune des 273 communes de Toscane (classification régionale DGRT 421/2014), pondérée par la surface ; score selon l'accélération moyenne du sol (période de retour 475 ans) ; coût annuel attendu = 2,5 × pertes du séisme de référence ÷ 475. Séismes historiques des catalogues de l'INGV. Hypothèses : constante `SEIS_HYP`. Indépendant du climat : scénario et année grisés.
- **Mouvements sociaux (France)** : manifestations qui perturbent les lignes de centre-ville (les grèves du personnel ne sont pas couvertes). Score : statut de la ville (35 %), population (35 %), part des lignes qui passent par un lieu de manifestation (30 %, d'après les tracés GTFS). Environ 9 journées perturbantes par an en moyenne nationale 2016–2025, modulées selon le statut de la ville ; une journée coûte 25 % du coût journalier des lignes touchées. Lieux et références : `data/social.json` (presse locale, arrêtés municipaux, communiqués de préfecture, appels intersyndicaux, tous testés en novembre 2026 ; centres-villes présumés signalés comme tels). Hypothèses : constante `SOC_HYP`.
- **Fiche identité** : client, modes et chiffres clés de ratpdev.com ; données financières et contractuelles fictives (`data/identity.json`), hors de tout calcul de risque.
- **Scénarios** : SSP1-2.6 est approché par RCP4.5 pour l'inondation, car Aqueduct ne fournit que RCP4.5 et RCP8.5.
- **Risque financier** : ordre de grandeur du coût annuel de chaque aléa, en euros 2026, pour chaque année et chaque scénario.
  - *Assiette* : budget d'exploitation annuel estimé de chaque réseau, à partir des chiffres publiés (effectif × 95 k€, flotte, km de ligne, voyages ou population), corrigé d'un indice de coût du pays. Détail dans `scripts/prepare_finance.py`.
  - *Chaleur* : chaque jour ≥ 35 °C, nuit tropicale ou jour de chaleur humide coûte une part du budget journalier (énergie et climatisation, productivité du personnel, maintenance et incidents).
  - *Inondation* : dommages matériels et pertes d'exploitation de la crue centennale (valeur des actifs × part inondable × taux de dommage selon la hauteur d'eau), ramenés à un coût annuel attendu de 2 % de ces pertes.
  - Les coûts unitaires sont les constantes `FIN_HEAT` et `FIN_FLOOD` de `src/template.html`.
- **Voyageurs perturbés** : ordre de grandeur des voyages retardés, supprimés ou détournés par an (un aller-retour compte deux fois).
  - *Fréquentation* : chiffre publié sur ratpdev.com pour 40 réseaux ; sinon budget estimé ÷ coût moyen d'un voyage selon le mode (1,5 € en métro, 3,5 € en bus urbain, 8 € en autocar…). Détail dans `scripts/prepare_ridership.py`.
  - *Chaleur* : un jour ≥ 35 °C perturbe 3 % (bus) à 15 % (train) des voyages de la journée, taux réduit pour les réseaux déjà habitués aux fortes chaleurs.
  - *Inondation* : jours d'interruption × part du réseau touchée lors d'une crue centennale (hypothèses du risque financier), ramenés à une moyenne annuelle de 2 %.
  - Les hypothèses sont la constante `PAX` de `src/template.html`.

**Limites** :
- Les données sont simplifiées : un point et un rayon de 10 km par réseau, avec une maille de 0,25 à 0,5° pour le climat et d'environ 1 km pour l'inondation.
- Les digues et protections existantes ne sont pas prises en compte.
- Le ruissellement urbain et l'îlot de chaleur urbain ne sont pas modélisés.
- Sur la côte, les mailles mélangent terre et mer et sous-estiment les maxima de température.
- Le fond de carte est précis au mètre autour des réseaux français (BD TOPO). Autour des réseaux étrangers, il reprend Natural Earth au 1:10 M (quelques centaines de mètres d'écart), et ailleurs Natural Earth au 1:50 M.
- Les montants financiers et les voyageurs perturbés sont des ordres de grandeur (incertitude d'un facteur 2 à 3) : budgets et fréquentations estimés, hypothèses forfaitaires, sans inflation, sans croissance du trafic ni partage contractuel des risques. Les orages et le ruissellement urbain, causes fréquentes de perturbations, ne sont pas couverts.

## Sources et licences des données

| Données | Source | Licence |
|---|---|---|
| Fiches réseaux | [ratpdev.com — Nos réseaux](https://www.ratpdev.com/fr/nos-reseaux/) | contenu RATP Dev |
| Climat (CMIP6) | [Banque mondiale, Climate Change Knowledge Portal](https://climateknowledgeportal.worldbank.org/) | CC BY 4.0 |
| Inondation | [WRI Aqueduct Floods v2](https://www.wri.org/data/aqueduct-floods-hazard-maps) ; fichiers sur [aqueduct.wridata.org](https://aqueduct.wridata.org/AqueductFloods20/index.html) depuis la fermeture de l'ancien emplacement S3 en juillet 2026 | CC BY 4.0 |
| Prospects | Sources publiques citées dans `data/prospects.json` et dans chaque fiche | selon la source |
| Plans de prévention, risques des communes | [Géorisques](https://www.georisques.gouv.fr/) (API GASPAR) | Licence Ouverte |
| Plans climat français | ADEME, [Territoires & Climat](https://www.territoires-climat.ademe.fr/opendata) | données ouvertes |
| Aléas naturels hors de France | [ThinkHazard!](https://thinkhazard.org/) (GFDRR, Banque mondiale) | lien uniquement |
| Zones inondables aux États-Unis | [FEMA, National Flood Hazard Layer](https://www.fema.gov/flood-maps/national-flood-hazard-layer) | lien uniquement |
| Relief | [AWS Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) | attribution des sources (SRTM, etc.) |
| Cours d'eau, lacs, pays | [Natural Earth](https://www.naturalearthdata.com/) via [world-atlas](https://github.com/topojson/world-atlas), et Natural Earth 1:10 M autour des réseaux étrangers | domaine public |
| Trait de côte, cours d'eau et lacs autour des réseaux français | IGN, [BD TOPO](https://geoservices.ign.fr/bdtopo) via la [Géoplateforme](https://data.geopf.fr/) (WFS) | Licence Ouverte |
| États américains | US Census Bureau via [us-atlas](https://github.com/topojson/us-atlas) | domaine public |
| Régions, départements | IGN Admin Express via [france-geojson](https://github.com/gregoiredavid/france-geojson) | Licence Ouverte |
| Tracés GTFS (23 réseaux) | [transport.data.gouv.fr](https://transport.data.gouv.fr/) | Licence Ouverte ou ODbL selon le jeu |
| Métro, funiculaires, tramways TCL | [data.grandlyon.com](https://data.grandlyon.com/) | selon le jeu |
| Orlyval | [Île-de-France Mobilités](https://data.iledefrance-mobilites.fr/) | ODbL |
| Feux de forêt (États-Unis) | [FEMA, National Risk Index](https://hazards.fema.gov/nri/) (service ArcGIS « National_Risk_Index_Counties ») | domaine public |
| Grands feux historiques | [NIFC, historique interagences des périmètres de feux](https://data-nifc.opendata.arcgis.com/datasets/nifc::interagencyfireperimeterhistory-all-years-view) (couches 2000s, 2010s, 2020s) | domaine public |
| Comtés des États-Unis | US Census via [us-atlas](https://github.com/topojson/us-atlas) 3.0.1 (counties-10m), simplifiés | domaine public |
| Zones sismiques de Toscane | Regione Toscana, DGRT 421/2014, relevées sur [tuttitalia.it](https://www.tuttitalia.it/toscana/provincia-di-firenze/rischio-sismico/) | selon la source |
| Contours des communes italiennes | [openpolis, geojson-italy](https://github.com/openpolis/geojson-italy) | CC BY 4.0 (ISTAT) |
| Séismes historiques | [INGV, CPTI15](https://emidius.mi.ingv.it/CPTI15-DBMI15/) et [CFTI5Med](https://storing.ingv.it/cfti/cfti5/), Protezione Civile, rapports d'événements | selon la source |
| Lieux de manifestation | sources citées dans `data/social.json` ; géocodage [OpenStreetMap Nominatim](https://nominatim.openstreetmap.org/) | ODbL pour les coordonnées |

Les jeux sous ODbL imposent de citer la source et de partager à l'identique les données dérivées, ici `data/lines.json.gz`. Vérifier la licence de chaque jeu avant de rendre le dépôt public.

## Mise à jour des données

`scripts/prepare_networks.py` régénère la liste des réseaux à partir de `data/references_raw.json`.

**Ajouter ou retirer un prospect** : modifier `data/prospects.json` (le format est décrit en tête de `scripts/prepare_prospects.py`), puis lancer dans cet ordre `prepare_prospects.py`, `prepare_basemap.py`, `prepare_links.py` et `build.py`. Les prospects sont ajoutés après les 90 réseaux exploités, sans modifier ceux-ci. `python scripts/prepare_prospects.py --verifier` recalcule des réseaux existants pour contrôler que la recette redonne bien les valeurs en place. Après `prepare_networks.py`, `prepare_finance.py` ou `prepare_ridership.py`, relancer `prepare_prospects.py`, qui rajoute les prospects à la fin de ces fichiers.

**Liens utiles** : `scripts/prepare_links.py` teste chaque adresse et écarte celles qui ne répondent pas. Les plans d'adaptation propres à un réseau sont dans son tableau `CURATED`.

`scripts/prepare_finance.py` régénère les budgets estimés (`data/finance.json`), puis `scripts/prepare_ridership.py` la fréquentation (`data/ridership.json`) ; à relancer, dans cet ordre, si la liste des réseaux ou les hypothèses changent.

`scripts/prepare_basemap.py` régénère le fond de carte (`data/basemap.json.gz`) ; à relancer si des réseaux ou des tracés sont ajoutés. Il télécharge les données IGN et Natural Earth et demande `shapely` et `geopandas` (`pip install -r requirements-dev.txt`).

**Aléas limités à une partie des réseaux** : un réseau est évalué pour les feux de forêt, le séisme ou les mouvements sociaux s'il figure dans `data/wildfire.json`, `data/seismic.json` ou `data/social.json`, sous son nom affiché dans la carte (`nom` de `networks.json`, sinon la ville). Pour étendre le séisme à une autre filiale, y ajouter une entrée de même forme (contours TopoJSON des communes avec leur zone, séismes historiques). `build.py` refuse toute clé qui ne correspond à aucun réseau. La fiche identité (`data/identity.json`) suit la même règle : y remplacer les valeurs fictives par les données réelles, puis passer `fictif` à `false` pour retirer la mention « valeurs fictives ».

Les autres jeux (`temp_grids`, `water`, `lines`, `wildfire`, `seismic`, ainsi que `climate_raw` et `flood` pour les 90 réseaux exploités) ont été extraits une fois des sources ci-dessus et sont versionnés tels quels. Leur extraction n'est pas automatisée dans ce dépôt : la plupart des sources sont des services web ou des rasters volumineux.

## Historique

- **v1** : localisation des 90 réseaux.
- **v2** : risque chaleur par réseau, 2026–2036, trois scénarios.
- **v3** : calque des températures (moyenne annuelle, jour le plus chaud), variable selon l'année.
- **v4** : aléa inondation (crue centennale), cours d'eau et lacs, relief, correction topographique.
- **v5** : plans des réseaux français (GTFS) et tronçons exposés par aléa.
- **v6** : risque financier (coût annuel estimé, surcoût dû au réchauffement, cumul) pour la chaleur et l'inondation.
- **v7** : fond de carte précis autour des réseaux (côtes, fleuves et lacs de la BD TOPO en France, Natural Earth 1:10 M ailleurs).
- **v8** : voyageurs perturbés par aléa (fréquentation estimée par réseau, portefeuille, fiches, classement et export).
- **v9** : optimisation (page prête en 0,5 s au lieu de 0,8 s, changement d'année 2 à 3 fois plus rapide, déplacements sans à-coups, mémoire −40 % au démarrage), bibliothèques intégrées (fonctionnement hors ligne), export CSV téléchargé si la copie est refusée, version « Alpha V0.mois.jour.n ».
- **v10** : charte graphique RATP Dev (Menthe, Bleu institutionnel, gris de la palette, Montserrat et Parisine Office / Calibri, bandeau de marque, emplacement du logotype), couleurs des données sur la palette avec les codes usuels (chaleur du jaune au rouge, eau en bleus), polices intégrées (plus aucun appel à Internet), version « Alpha V0.aa.mois.jour.n ».
- **v11** : prospects en appel d'offres (Boston, Melbourne, Dublin), analysés comme les filiales et distingués par la couleur Framboise et une forme carrée ; regroupements inchangés au zoom manuel, tous les points et noms après un clic sur une zone ou le choix d'un pays ; plans de réseau affichés à la demande ; liens utiles dans chaque fiche.
- **v12** : « Risques climatiques » devient « Analyse aléas » ; feux de forêt pour les réseaux des États-Unis (FEMA), séisme pour Autolinee Toscane (zones sismiques des 273 communes, séismes historiques), mouvements sociaux pour les réseaux français (lieux de manifestation, tronçons de lignes historiquement perturbés, références) ; scénario et année grisés pour les aléas indépendants du climat ; fiche identité de chaque filiale (valeurs financières et contractuelles fictives), reprise dans les exports CSV ; calendrier de projet de chaque prospect (préqualification, revues Bronze, Silver et Gold, offre rendue, décision ; phase en cours déduite de la date du jour, dates fictives) ; feux de forêt : zones de feu probable par comté et grands feux historiques (NIFC) ; vue 3D des dépôts de Toulon : impact financier d'une inondation et coûts évités par un plan d'adaptation (boudins, muret, évacuation des bus, mise hors d'eau des équipements).
