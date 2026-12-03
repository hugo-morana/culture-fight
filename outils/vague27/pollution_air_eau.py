"""Fiche « Pollution de l'air et de l'eau » (Smogre) — volet marées noires et pollution des mers.
Le budget de recherche web de la vague étant épuisé, cette fiche ne couvre que la pollution des mers
par les hydrocarbures (marées noires, plateformes, conséquences, suites judiciaires) : le smog, les
particules fines et les pluies acides restent à traiter dans une fiche complémentaire.
Déjà posés ailleurs et évités : Torrey Canyon et macareux (manchots-oiseaux-marins), tortue de Kemp
et Deepwater Horizon (tortues), première mention des pluies acides (moussons-pluies), lichens et
dioxyde de soufre, couche d'ozone et protocole de Montréal.
Points délicats : les tonnages varient beaucoup d'une source à l'autre (Amoco Cadiz : 220 000 à
230 000 t ; Erika : 15 000 à 30 000 t ; Deepwater Horizon : de 12 000 t mesurées en mai 2010 à plus
de 600 000 t) : aucune question ne porte sur un tonnage. Les dates retenues sont celles sur
lesquelles toutes les sources consultées s'accordent."""
from ajouts_vivant import q, rel

CE = ("https://www.connaissancedesenergies.org/questions-et-reponses-energies/"
      "transport-maritime-quelles-sont-les-plus-grandes-marees-noires-des-dernieres-decennies")
NP = "https://www.notre-planete.info/environnement/eau/maree-noire.php"
FD = "https://www.futura-sciences.com/planete/definitions/terre-maree-noire-3826/"
FQ = "https://www.futura-sciences.com/planete/questions-reponses/pollution-quantite-petrole-deversee-lors-marees-noires-1075/"
UA = "https://www.universalis.fr/encyclopedie/maree-noire-de-l-amoco-cadiz/"
WW = "https://assets.wwf.org.uk/downloads/tankerincidents.pdf"
PH = "https://phys.org/news/2018-01-oil-disasters-years.pdf"

SOURCES_GENERALES = [
    ("Quelles sont les plus grandes marées noires des dernières décennies ? (Connaissance des énergies)", CE),
    ("Marées noires (notre-planete.info)", NP),
    ("Marée noire, définition (Futura)", FD),
    ("Quantité de pétrole déversée lors des marées noires (Futura)", FQ),
    ("Marée noire de l'Amoco Cadiz (Encyclopædia Universalis)", UA),
    ("Tanker incidents (WWF)", WW),
    ("Oil disasters over the years (Phys.org, AFP)", PH),
]

LIEUX = rel("Où a eu lieu cette marée noire : {x} ?", "{x} : c'était au large de (ou en, au) {y}.",
        [("le naufrage de l'Amoco Cadiz", "Bretagne",
          "Le pétrolier s'est échoué devant Portsall, dans le nord du Finistère.", UA),
         ("le naufrage de l'Erika", "Bretagne", "Le pétrolier s'est brisé en deux le 12 décembre ; près de 400 km de côtes ont été souillés.", WW),
         ("l'accident du Tanio", "Bretagne", "Le pétrolier a sombré au nord de l'île de Batz, dans le Finistère.", NP),
         ("l'échouement du Torrey Canyon", "Angleterre",
          "Il a heurté le récif des Seven Stones, et la nappe s'est étendue jusqu'en France.", WW),
         ("l'échouement de l'Exxon Valdez", "Alaska", "Il a heurté des rochers dans la baie du Prince-William.", NP),
         ("le naufrage du Prestige", "Galice", "Les côtes espagnoles, portugaises et françaises ont été touchées.", CE),
         ("l'échouement de l'Aegean Sea", "Galice", "Ce pétrolier grec s'est brisé en deux près de La Corogne.", WW),
         ("la collision de l'Atlantic Empress et de l'Aegean Captain", "Trinité-et-Tobago",
          "Les deux pétroliers grecs ont pris feu ; trente marins sont morts.", PH),
         ("l'explosion de l'ABT Summer", "Angola", "Le navire a brûlé pendant trois jours avant de couler.", PH),
         ("l'incendie du Castillo de Bellver", "Afrique du Sud", "Ce pétrolier espagnol a pris feu au large du Cap.", WW),
         ("l'échouement du Sea Empress", "pays de Galles",
          "Il s'est échoué près de Milford Haven ; des milliers d'oiseaux sont morts.", CE),
         ("l'échouement du Braer", "Shetland", "Environ 70 % de sa cargaison s'est évaporée ou dispersée naturellement.", WW),
         ("l'incendie du Haven", "Italie",
          "Il a coulé dans le golfe de Gênes ; la Ligurie et la Provence ont été polluées.", PH),
         ("l'accident du Hebei Spirit", "Corée du Sud", "Une grue flottante a percuté le pétrolier, en mer Jaune.", CE),
         ("le naufrage du Sanchi", "Chine", "Ce pétrolier iranien a coulé en mer de Chine orientale, au large de Shanghai.", CE),
         ("l'échouement de l'Argo Merchant", "États-Unis",
          "Il s'est échoué au large de Nantucket ; la nappe a mesuré environ 160 km de long.", WW),
         ("la collision de l'Othello", "Suède", "L'accident a eu lieu dans la baie de Tralhavet.", WW),
         ("la collision du Nagasaki Spirit", "détroit de Malacca",
          "Ce pétrolier a heurté un porte-conteneurs, l'Ocean Blessing.", WW),
         ("le sabotage du terminal de Mina al-Ahmadi", "Koweït",
          "Pendant la guerre du Golfe, en 1991, les troupes irakiennes ont déversé le pétrole koweïtien.", FQ),
         ("l'éruption du puits Ixtoc I", "golfe du Mexique",
          "Il a fallu neuf mois pour colmater cette fuite d'une plateforme de la compagnie Pemex.", PH)])
LIEUX["recouvrements"] = [["Alaska", "États-Unis"]]

FICHE = {"id": "pollution-air-eau", "relations": [
    # 0 — lieu de la marée noire
    LIEUX,
    # 1 — année de la marée noire
    rel("En quelle année a eu lieu cette marée noire : {x} ?", "{x} : c'était en {y}.",
        [("le Torrey Canyon", "1967", "Le pétrolier s'est échoué le 18 mars.", WW),
         ("l'Othello", "1970", "La collision a eu lieu le 20 mars, en Suède.", WW),
         ("le Sea Star", "1972", "Il est entré en collision avec un pétrolier brésilien, le Horta Barbosa.", WW),
         ("l'Argo Merchant", "1976", "La nappe atteignait environ 97 km de large.", WW),
         ("l'Hawaiian Patriot", "1977", "Le pétrolier a pris feu dans le Pacifique Nord, au large d'Hawaï.", WW),
         ("l'Amoco Cadiz", "1978", "Le naufrage a eu lieu le soir du 16 mars.", UA),
         ("le Castillo de Bellver", "1983", "L'incendie s'est déclaré le 6 août.", WW),
         ("l'Odyssey", "1988", "Le navire britannique a coulé à environ 1 300 km du Canada avec ses 27 marins.", PH),
         ("l'Exxon Valdez", "1989", "Le pétrolier s'est échoué le 24 mars.", NP),
         ("le Braer", "1993", "Il s'est échoué à Garth Ness, dans les Shetland.", WW),
         ("le Sea Empress", "1996", "Ce fut la plus grande marée noire de la région de Milford Haven.", WW),
         ("le Pallas", "1998", "Le navire a pris feu au large d'Esbjerg, au Danemark.", WW),
         ("l'Erika", "1999", "Le pétrolier a sombré le 12 décembre.", NP),
         ("le Prestige", "2002", "Le navire, endommagé par une tempête, a coulé en novembre.", CE),
         ("le Hebei Spirit", "2007", "Le nettoyage des plages a duré plusieurs années.", CE),
         ("Deepwater Horizon", "2010", "L'explosion de la plateforme a eu lieu le 20 avril.", NP),
         ("le Sanchi", "2018", "Il transportait un condensat ultraléger, très inflammable.", CE)],
        inverse="Quelle marée noire a eu lieu en {y} ?"),
], "questions": [
    q("Après quel naufrage un journaliste a-t-il inventé l'expression « marée noire » ?", "Celui du Torrey Canyon, en 1967",
      ["Celui du Titanic, en 1912", "Celui de l'Erika, en 1999", "Celui de l'Amoco Cadiz, en 1978"],
      "L'expression désigne une pollution massive de la mer et des côtes par des hydrocarbures.", source=FD),
    q("Devant quel petit port du Finistère l'Amoco Cadiz s'est-il échoué ?", "Portsall",
      ["Concarneau", "Douarnenez", "Saint-Malo"],
      "Une avarie de l'appareil à gouverner avait rendu le navire ingouvernable.", source=UA),
    q("Dans quelle ville s'est tenu le procès de la marée noire de l'Amoco Cadiz ?", "Chicago",
      ["Brest", "Paris", "Londres"],
      "La compagnie Amoco y avait son siège ; le jugement est tombé en 1992, après 14 ans.", source=UA),
    q("Combien de mètres de plus que le Titanic mesurait l'Amoco Cadiz ?", "Environ 65 m",
      ["Environ 6 m", "Environ 650 m", "Il était plus court"],
      "Il jaugeait aussi cinq fois le volume du paquebot.", source=WW),
    q("Combien d'oiseaux de mer sont morts à cause de la marée noire de l'Amoco Cadiz ?",
      "Entre 19 000 et 37 000", ["Une centaine", "Environ 500", "Plus de 10 millions"],
      "Des centaines de millions d'invertébrés et de poissons ont aussi péri.", source=UA),
    q("Quel organisme, devenu l'Ifremer, fut chargé d'étudier l'impact écologique de l'Amoco Cadiz ?", "Le Cnexo",
      ["Le CNES", "Météo-France", "L'Inserm"],
      "Le ministère de l'Environnement lui a confié cette mission dès le 17 mars 1978.", source=UA),
    q("Comment s'appelait le remorqueur arrivé le premier au secours de l'Amoco Cadiz ?", "Le Pacific",
      ["L'Abeille Flandre", "Le Titan", "Le Neptune"],
      "Un remorqueur plus puissant, le Simpson, est arrivé une demi-heure trop tard.", source=UA),
    q("Combien de temps a-t-il fallu pour boucher le puits de Deepwater Horizon ?", "87 jours",
      ["87 minutes", "87 heures", "87 ans"],
      "Le puits se trouvait sous 1 500 m d'eau.", source=CE),
    q("Combien de personnes l'explosion de la plateforme Deepwater Horizon a-t-elle tuées ?", "11",
      ["Aucune", "110", "1 100"],
      "La plateforme était exploitée par la compagnie BP.", source=PH),
    q("Quelle longueur de côtes la marée noire de Deepwater Horizon a-t-elle souillée ?", "Plus de 2 000 km",
      ["Moins de 2 km", "Environ 20 km", "Plus de 200 000 km"],
      "La plateforme se trouvait à environ 70 km des côtes de la Louisiane.", source=CE),
    q("Quelle compagnie pétrolière exploitait la plateforme Ixtoc I, dans la baie de Campeche ?", "Pemex",
      ["BP", "Total", "Shell"],
      "C'est la compagnie publique du Mexique.", source=PH),
    q("Qu'a permis de faire reconnaître la condamnation de Total dans l'affaire de l'Erika ?", "Le préjudice écologique",
      ["Le droit de grève des marins", "La pêche à pied", "Le statut de port franc"],
      "Plus de 700 marées noires ont été recensées dans le monde depuis ce naufrage.", source=NP),
    q("Combien de pétrole restait encore sur les côtes vingt ans après la marée noire de l'Exxon Valdez ?",
      "Environ 75 000 litres", ["Pas une goutte", "Environ 75 litres", "Environ 75 milliards de litres"],
      "Plus de 2 000 km de littoral avaient été touchés.", source=NP),
    q("Quel organisme recense depuis la fin des années 1960 les déversements accidentels de pétrole ?", "L'ITOPF",
      ["L'OMS", "L'Unesco", "La FIFA"],
      "Cette fédération d'armateurs classe les fuites en trois tailles : moins de 7 t, de 7 à 700 t, au-delà.", source=CE),
    q("Combien de grandes marées noires dues à des navires a-t-on comptées dans les années 2010, contre 245 dans les années 1970 ?",
      "18", ["180", "1 800", "Aucune"],
      "Le transport maritime a pourtant continué de croître.", source=CE),
    q("Pourquoi les oiseaux mazoutés sont-ils en danger ?", "Ils ne peuvent plus voler ni se protéger du froid",
      ["Ils deviennent aveugles", "Ils perdent leur bec", "Ils changent de couleur pour toujours"],
      "Le pétrole peut aussi rester des années dans les sédiments.", source=CE),
    q("Quel pays les troupes irakiennes ont-elles visé en libérant d'énormes quantités de pétrole en 1991 ?",
      "Le Koweït", ["L'Arabie saoudite", "L'Iran", "La Jordanie"],
      "Elles ont aussi mis le feu aux puits de pétrole koweïtiens.", source=PH),
    q("Quelle cargaison particulière transportait le Sanchi, coulé en 2018 ?", "Du condensat ultraléger",
      ["Du charbon", "Du blé", "Des voitures"],
      "Ce produit volatil et très inflammable a compliqué le nettoyage.", source=CE),
    q("Contre quoi le Hebei Spirit a-t-il été percuté, en 2007 ?", "Une grue flottante",
      ["Un iceberg", "Un sous-marin", "Une baleine"],
      "La pollution a touché les plages, la pêche et le tourisme de la côte ouest de la Corée du Sud.", source=CE),
    q("Combien de temps l'ABT Summer a-t-il brûlé avant de couler au large de l'Angola ?", "Trois jours",
      ["Trois minutes", "Trois mois", "Trois ans"],
      "Il naviguait sous pavillon libérien.", source=PH),
    q("Quelle réserve naturelle californienne la marée noire de l'American Trader a-t-elle polluée en 1990 ?",
      "Bolsa Chica", ["Yosemite", "Death Valley", "Big Sur"],
      "La nappe mesurait environ 22 km de long.", source=WW),
    q("Quel autre navire, chargé de produits chimiques, a coulé dans la Manche dix mois après l'Erika ?", "Le Ievoli Sun",
      ["Le Titanic", "Le Queen Mary", "Le Calypso"],
      "Il a sombré au nord-ouest d'Aurigny (Alderney) avec 6 000 t de produits chimiques.", source=WW),
    q("À quoi un double coque mal entretenu peut-il mener, selon notre-planete.info ?",
      "À un navire aussi dangereux qu'un simple coque", ["À un navire insubmersible",
                                                          "À une marée noire impossible",
                                                          "À une vitesse doublée"],
      "Selon le site, il peut devenir dangereux au bout d'une quinzaine d'années.", source=NP),
]}
