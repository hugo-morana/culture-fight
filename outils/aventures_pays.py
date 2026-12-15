"""Aventures du Grand Atlas : tous les pays du monde, région par région (tâche 234).

Palais mental : chaque région est une salle de l'aile de son continent au Grand Atlas (Mappemondie). Chaque pays y
occupe un emplacement numéroté selon le schéma de pièce d'Hugo (emplacements 1 à 9 sur le mur ouest, 10 à 19 sur la
diagonale nord-ouest), dans l'ordre d'un parcours géographique de proche en proche. Pour chaque pays : son nom, sa
place (ses voisins) et sa capitale, avec une image mnémotechnique qui relie le nom du pays à celui de sa capitale.

196 pays : les 193 États membres de l'ONU, le Vatican, le Kosovo et la Palestine (reconnus par la France).
Noms et capitales : liste officielle française (ministère de l'Europe et des Affaires étrangères).

Usage : python3 outils/aventures_pays.py   (remplace les aventures « grand-atlas-* » dans aventures.json)
"""
import json
import pathlib
import unicodedata

RACINE = pathlib.Path(__file__).resolve().parent.parent
FICHIER = RACINE / "CultureFight.swiftpm" / "Resources" / "aventures.json"

LISTE = "https://www.diplomatie.gouv.fr/IMG/pdf/denomination_pays_habitants_2019_cle0e391e.pdf"
LISTE_2026 = "https://www.culture.gouv.fr/en/mc/content/download/396373/pdf_file/Toponymie_A5_2026_SP-03-11-26.pdf?version=5"
GITEGA = "https://www.universalis.fr/encyclopedie/gitega/"
BIRMANIE = "https://www.diplomatie.gouv.fr/fr/information-par-pays/birmanie/presentation-de-la-birmanie"
PALESTINE = "https://www.vie-publique.fr/en-bref/299680-une-reconnaissance-prochaine-par-la-france-de-letat-de-palestine"

# (pays, capitale, place, image, note sourcée ou None)
# note = (texte, source) : précision ajoutée aux faits de l'aventure.
REGIONS = [
    # ------------------------------------------------------------------ AFRIQUE
    ("afrique-du-nord", "l'Afrique du Nord", "afrique", [
        ("Maroc", "Rabat", "à l'angle nord-ouest de l'Afrique, face à l'Espagne par le détroit de Gibraltar",
         "un crocodile au bord d'une mare (la « mare aux crocs », Maroc) qui rabote une planche (Rabat)", None),
        ("Algérie", "Alger", "à l'est du Maroc, le plus grand pays d'Afrique",
         "une algue qui rit (Algérie) enroulée autour d'un phare de port : Alger, presque le même nom", None),
        ("Tunisie", "Tunis", "petit pays entre l'Algérie et la Libye, sur la Méditerranée",
         "un thon qui nie tout (Tunisie) ; sa capitale porte presque le même nom : Tunis", None),
        ("Libye", "Tripoli", "à l'est de la Tunisie, en plein Sahara",
         "un livre (Libye) plié en trois (tri-) et poli comme un miroir (Tripoli)", None),
        ("Égypte", "Le Caire", "à l'angle nord-est, traversée par le Nil jusqu'à la Méditerranée",
         "une pyramide qui s'aplatit en un carré parfait (Le Caire)", None),
        ("Soudan", "Khartoum", "au sud de l'Égypte, là où le Nil Blanc et le Nil Bleu se rejoignent",
         "un soudeur (Soudan) qui soude un quart (khar-) de tome (-toum) de dictionnaire", None),
    ]),
    ("afrique-de-l-ouest", "l'Afrique de l'Ouest", "afrique", [
        ("Mauritanie", "Nouakchott", "au nord-ouest, entre le Sahara et le fleuve Sénégal",
         "une marmotte qui rit (Mauritanie) en mangeant des nouilles au chocolat (Nouakchott)", None),
        ("Sénégal", "Dakar", "à la pointe ouest de l'Afrique, au sud de la Mauritanie",
         "un serveur de gala (Sénégal) qui répond à tout « D'accord ! » (Dakar)", None),
        ("Gambie", "Banjul", "mince pays enclavé dans le Sénégal, le long du fleuve Gambie",
         "une jambe (Gambie) qui joue du banjo (Banjul)", None),
        ("Guinée-Bissau", "Bissau", "au sud du Sénégal, sur l'Atlantique",
         "une guenon (Guinée) qui crie « bis ! » en sautant dans un seau (Bissau)", None),
        ("Guinée", "Conakry", "au sud de la Guinée-Bissau, la plus grande des Guinées de la côte",
         "la même guenon qui tient un cornet de glace qui crie (Conakry)", None),
        ("Sierra Leone", "Freetown", "au sud de la Guinée, sur l'Atlantique",
         "un lion (leone) sur une montagne (sierra) qui distribue des billets gratuits, free (Freetown)", None),
        ("Liberia", "Monrovia", "au sud-est de la Sierra Leone",
         "un prisonnier libéré (Liberia) qui s'écrie « Mon ravioli ! » (Monrovia)", None),
        ("Côte d'Ivoire", "Yamoussoukro", "à l'est du Liberia, sur le golfe de Guinée",
         "une côte en ivoire (Côte d'Ivoire) où un yak mousse (yamou-) dans un sucre (-soukro)",
         ("Yamoussoukro est la capitale politique de la Côte d'Ivoire ; Abidjan en est la plus grande ville.", "https://www.britannica.com/place/Cote-dIvoire")),
        ("Ghana", "Accra", "à l'est de la Côte d'Ivoire, sur le golfe de Guinée",
         "un gars nain (Ghana) accroché à un crochet (Accra)", None),
        ("Togo", "Lomé", "étroite bande de terre entre le Ghana et le Bénin",
         "un homme (Lomé) drapé dans une toge (Togo)", None),
        ("Bénin", "Porto-Novo", "entre le Togo et le Nigeria",
         "un bénitier (Bénin) posé sur un porte-avions tout neuf (Porto-Novo)",
         ("Porto-Novo est la capitale du Bénin ; le gouvernement siège surtout à Cotonou.", "https://www.britannica.com/place/Benin")),
        ("Nigeria", "Abuja", "à l'est du Bénin, le pays le plus peuplé d'Afrique",
         "un nid géant (Nigeria) d'où une abeille jaillit (Abuja)", None),
        ("Niger", "Niamey", "au nord du Nigeria, grand pays du Sahel traversé par le fleuve Niger",
         "un nid gercé (Niger) où dorment mes amis (Niamey)", None),
        ("Burkina Faso", "Ouagadougou", "à l'ouest du Niger, au nord du Ghana, sans accès à la mer",
         "un burger (Burkina) posé sur un wagon plein de doudous (Ouagadougou)", None),
        ("Mali", "Bamako", "au nord du Burkina Faso, traversé par le fleuve Niger",
         "une malle (Mali) remplie de baume à la noix de coco (Bamako)", None),
        ("Cap-Vert", "Praia", "archipel de l'Atlantique, au large du Sénégal",
         "un cap tout vert (Cap-Vert) bordé d'une plage (praia veut dire plage en portugais)", None),
    ]),
    ("afrique-centrale", "l'Afrique centrale", "afrique", [
        ("Tchad", "N'Djamena", "au nord, dans le Sahel, autour du lac Tchad",
         "un chat (Tchad) qui refuse sa pâtée en criant « N'jamais, na ! » (N'Djamena)", None),
        ("Cameroun", "Yaoundé", "au sud-ouest du Tchad, sur le golfe de Guinée",
         "un camée tout rond (Cameroun) qui joue au yo-yo avec un dé (Yaoundé)", None),
        ("Centrafrique", "Bangui", "au centre exact de l'Afrique, à l'est du Cameroun",
         "un banc (ban-) couvert de gui (-gui) planté au centre d'une cible (Centrafrique)", None),
        ("Guinée équatoriale", "Malabo", "sur l'équateur, entre le Cameroun et le Gabon ; sa capitale est sur une île",
         "une guenon en équilibre sur la ligne de l'équateur, qui a mal au bout du doigt (Malabo)", None),
        ("Sao Tomé-et-Principe", "Sao Tomé", "petit archipel du golfe de Guinée, à l'ouest du Gabon",
         "un seau de tomates (Sao Tomé) offert à un prince (Principe)", None),
        ("Gabon", "Libreville", "sur l'équateur, au sud de la Guinée équatoriale",
         "un gars bon (Gabon) qui libère une ville entière (Libreville)", None),
        ("Congo", "Brazzaville", "à l'est du Gabon, sur la rive droite du fleuve Congo",
         "un congre (Congo) qui serre une ville dans ses bras (Brazzaville)",
         ("Brazzaville et Kinshasa se font face, de part et d'autre du fleuve Congo.", "https://www.britannica.com/place/Brazzaville")),
        ("République démocratique du Congo", "Kinshasa", "immense pays du bassin du Congo, en face de Brazzaville",
         "un congre géant avec un roi-chat couronné sur la tête : king, chat (Kinshasa)", None),
        ("Angola", "Luanda", "au sud des deux Congos, sur l'Atlantique",
         "un ange (Angola) assis sur la lune (Luanda)", None),
    ]),
    ("afrique-de-l-est", "l'Afrique de l'Est", "afrique", [
        ("Soudan du Sud", "Djouba", "au sud du Soudan, sans accès à la mer ; le plus jeune pays d'Afrique",
         "un soudeur du sud (Soudan du Sud) qui souffle des bulles de jus (Djouba)", None),
        ("Érythrée", "Asmara", "sur la mer Rouge, au nord de l'Éthiopie",
         "un hérisson qui rit (Érythrée) en trouvant des as dans sa mare (Asmara)", None),
        ("Djibouti", "Djibouti", "minuscule pays à l'entrée de la mer Rouge",
         "un djinn qui tient un bout de tissu (Djibouti) : même nom pour le pays et sa capitale", None),
        ("Éthiopie", "Addis-Abeba", "haut plateau à l'ouest de Djibouti, sans accès à la mer",
         "une pie rangée dans un étui (Éthiopie), à qui une abeille a dit bonjour (Addis-Abeba)", None),
        ("Somalie", "Mogadiscio", "la corne de l'Afrique, longue côte sur l'océan Indien",
         "un sommelier (Somalie) qui passe un disque en criant « Mon gars, disque ! » (Mogadiscio)", None),
        ("Kenya", "Nairobi", "au sud de l'Éthiopie et de la Somalie, traversé par l'équateur",
         "une quenouille (Kenya) qui tisse une robe noire (Nairobi)", None),
        ("Ouganda", "Kampala", "à l'ouest du Kenya, au bord du lac Victoria",
         "une montagne de ouate (Ouganda) sur laquelle on plante un camp (Kampala)", None),
        ("Rwanda", "Kigali", "petit pays des mille collines, au sud-ouest de l'Ouganda",
         "une roue qui dévale mille collines (Rwanda) en criant « Qui gagne ? Ali ! » (Kigali)", None),
        ("Burundi", "Gitega", "au sud du Rwanda, au bord du lac Tanganyika",
         "un bureau où l'on dîne (Burundi) en jouant de la guitare (Gitega)",
         ("Gitega est redevenue la capitale politique du Burundi ; Bujumbura reste sa capitale économique.", GITEGA)),
        ("Tanzanie", "Dodoma", "sur l'océan Indien, avec le Kilimandjaro et l'île de Zanzibar",
         "une tente (Tanzanie) où l'on fait dodo (Dodoma)", None),
        ("Seychelles", "Victoria", "archipel de l'océan Indien, au large du Kenya",
         "des échelles (Seychelles) que grimpe une reine victorieuse (Victoria)", None),
        ("Comores", "Moroni", "archipel du canal du Mozambique, entre l'Afrique et Madagascar",
         "un cormoran (Comores) qui avale des macaronis (Moroni)", None),
        ("Madagascar", "Antananarivo", "très grande île de l'océan Indien, au sud des Comores",
         "une dame dans un car (Madagascar) qui crie « En tas, nana, arrive ! » (Antananarivo)", None),
        ("Maurice", "Port-Louis", "île de l'océan Indien, à l'est de Madagascar",
         "un morse (Maurice) qui porte un louis d'or (Port-Louis)", None),
    ]),
    ("afrique-australe", "l'Afrique australe", "afrique", [
        ("Zambie", "Lusaka", "au nord, sans accès à la mer ; les chutes Victoria à sa frontière",
         "un zèbre ami (Zambie) qui porte un lourd sac (Lusaka)", None),
        ("Malawi", "Lilongwe", "étroit pays le long du lac Malawi, à l'est de la Zambie",
         "une malle qui dit oui (Malawi) d'où sort un lilas très long (Lilongwe)", None),
        ("Mozambique", "Maputo", "longue côte sur l'océan Indien, face à Madagascar",
         "une mosaïque (Mozambique) qui forme une carte, une map, lue très tôt le matin (Maputo)", None),
        ("Zimbabwe", "Harare", "entre la Zambie et l'Afrique du Sud, sans accès à la mer",
         "un zèbre qui bave (Zimbabwe) en riant « Ha ! Ha ! Ré ! » (Harare)", None),
        ("Botswana", "Gaborone", "au centre de l'Afrique australe, autour du désert du Kalahari",
         "une botte (Botswana) portée par un gars tout rond (Gaborone)", None),
        ("Namibie", "Windhoek", "sur l'Atlantique, le long du désert du Namib",
         "un nain mi-abeille (Namibie) emporté par le vent, wind, jusqu'à un crochet, hook (Windhoek)", None),
        ("Afrique du Sud", "Pretoria", "à la pointe sud du continent",
         "un prêtre qui rit (Pretoria) tout au bout de l'Afrique",
         ("L'Afrique du Sud a trois capitales : Pretoria (gouvernement), Le Cap (Parlement) et Bloemfontein (justice).",
          "https://www.britannica.com/place/South-Africa")),
        ("Lesotho", "Maseru", "royaume de montagnes entièrement enclavé dans l'Afrique du Sud",
         "les sabots (Lesotho) de ma sœur (Maseru) qui grimpe la montagne", None),
        ("Eswatini", "Mbabane", "petit royaume entre l'Afrique du Sud et le Mozambique, l'ancien Swaziland",
         "un essuie-tout (Eswatini) enroulé autour d'une banane (Mbabane)", None),
    ]),
    # ------------------------------------------------------------------ EUROPE
    ("europe-du-nord", "l'Europe du Nord", "europe", [
        ("Islande", "Reykjavik", "île volcanique du nord de l'Atlantique",
         "un roi en kayak (Reykjavik) qui pagaie lentement autour d'une île (Islande)",
         ("Reykjavik est la capitale d'État la plus au nord du monde.", "https://www.britannica.com/place/Reykjavik")),
        ("Norvège", "Oslo", "côte ouest de la péninsule scandinave, découpée de fjords",
         "un os (Oslo) géant planté au nord, tout en haut (Norvège)", None),
        ("Suède", "Stockholm", "à l'est de la Norvège",
         "un homme en sueur (Suède) qui range son stock (Stockholm)", None),
        ("Finlande", "Helsinki", "à l'est de la Suède, pays des mille lacs",
         "au bout, à la fin de la lande (Finlande), un elfe qui compte jusqu'à cinq (Helsinki)", None),
        ("Estonie", "Tallinn", "la plus au nord des trois pays baltes",
         "un talon (Tallinn) planté à l'est (Estonie)", None),
        ("Lettonie", "Riga", "au milieu des trois pays baltes",
         "une lettre (Lettonie) qui rigole (Riga)", None),
        ("Lituanie", "Vilnius", "la plus au sud des pays baltes",
         "un lit (Lituanie) où dort une ville toute nue (Vilnius)", None),
        ("Danemark", "Copenhague", "au sud de la Norvège et de la Suède, entre mer du Nord et Baltique",
         "une dame qui marque (Danemark) un copain avec une bague (Copenhague)", None),
    ]),
    ("europe-de-l-ouest", "l'Europe de l'Ouest", "europe", [
        ("Irlande", "Dublin", "île à l'ouest de la Grande-Bretagne",
         "un iris dans la lande (Irlande), tissé en double lin (Dublin)", None),
        ("Royaume-Uni", "Londres", "l'île de Grande-Bretagne et le nord de l'Irlande",
         "un roi uni à sa reine (Royaume-Uni) qui fait des ondes dans l'eau (Londres)", None),
        ("France", "Paris", "au cœur de l'Europe de l'Ouest, entre l'Atlantique et la Méditerranée",
         "un coq qui fait un pari (Paris)", None),
        ("Monaco", "Monaco", "minuscule principauté sur la Méditerranée, enclavée dans la France",
         "« Mon coco ! » (Monaco) : même nom pour le pays et sa ville", None),
        ("Suisse", "Berne", "au cœur des Alpes, sans accès à la mer",
         "un ours qui berne (Berne) une saucisse suisse", None),
        ("Liechtenstein", "Vaduz", "minuscule principauté entre la Suisse et l'Autriche",
         "un lit qui tinte (Liechtenstein) où l'on va dormir à douze (Vaduz)",
         ("Le Liechtenstein est l'un des deux seuls pays doublement enclavés : ses voisins n'ont pas non plus d'accès à la mer.",
          "https://www.britannica.com/place/Liechtenstein")),
        ("Allemagne", "Berlin", "au centre de l'Europe, le pays le plus peuplé de l'Union européenne",
         "une allée de manèges (Allemagne) où un ours berce du lin (Berlin)", None),
        ("Luxembourg", "Luxembourg", "petit grand-duché entre l'Allemagne, la France et la Belgique",
         "un bourg de luxe (Luxembourg) : même nom pour le pays et sa capitale", None),
        ("Belgique", "Bruxelles", "entre la France et les Pays-Bas, sur la mer du Nord",
         "une belle gigue (Belgique) dansée bruyamment sur des ailes (Bruxelles)", None),
        ("Pays-Bas", "Amsterdam", "au nord de la Belgique, un pays tout plat sur la mer du Nord",
         "un hamster (Amster-) sur une dame (-dam) au milieu d'un pays très bas (Pays-Bas)",
         ("Amsterdam est la capitale des Pays-Bas ; le gouvernement siège à La Haye.", "https://www.britannica.com/place/Netherlands")),
    ]),
    ("europe-du-sud", "l'Europe du Sud et de la Méditerranée", "europe", [
        ("Portugal", "Lisbonne", "à l'ouest de la péninsule Ibérique, sur l'Atlantique",
         "un porc en tenue de gala (Portugal) qui lisse sa bonne robe (Lisbonne)", None),
        ("Espagne", "Madrid", "la plus grande partie de la péninsule Ibérique",
         "un épagneul (Espagne) qui tire sur ma bride (Madrid)", None),
        ("Andorre", "Andorre-la-Vieille", "petite principauté des Pyrénées, entre la France et l'Espagne",
         "une vieille dame qui dort (Andorre-la-Vieille) au sommet de la montagne", None),
        ("Italie", "Rome", "longue péninsule en forme de botte",
         "une botte (Italie) que l'on remplit de romarin (Rome)", None),
        ("Vatican", "Vatican", "le plus petit État du monde, enclavé dans la ville de Rome",
         "un vase posé sur quatre cannes (Vatican), au milieu d'une place ronde", None),
        ("Saint-Marin", "Saint-Marin", "micro-État enclavé dans l'Italie, au sommet d'une montagne",
         "un saint en tenue de marin (Saint-Marin) en haut d'un rocher : même nom pour la ville", None),
        ("Malte", "La Valette", "archipel au sud de la Sicile, en pleine Méditerranée",
         "une malle (Malte) portée par un petit valet (La Valette)", None),
    ]),
    ("europe-centrale", "l'Europe centrale", "europe", [
        ("Pologne", "Varsovie", "au nord, sur la Baltique, à l'est de l'Allemagne",
         "un polo qui grogne (Pologne) : « Va, sauve ta vie ! » (Varsovie)", None),
        ("Tchéquie", "Prague", "au sud de la Pologne, sans accès à la mer",
         "un chèque (Tchéquie) qui pousse dans un pré, en forme de bague (Prague)", None),
        ("Slovaquie", "Bratislava", "à l'est de la Tchéquie, au nord de la Hongrie",
         "un slow (Slovaquie) dansé bras dessus, bras dessous, avant de se laver (Bratislava)", None),
        ("Hongrie", "Budapest", "au sud de la Slovaquie, dans la plaine du Danube",
         "un ogre qui rit (Hongrie) et qui boude (Buda) face à une peste (Pest), de l'autre côté du Danube",
         ("Budapest est née de l'union de Buda et de Pest, de part et d'autre du Danube.",
          "https://www.britannica.com/place/Budapest")),
        ("Autriche", "Vienne", "au sud-ouest de la Hongrie, dans les Alpes",
         "une autruche (Autriche) qui viendra (Vienne) danser la valse", None),
        ("Slovénie", "Ljubljana", "au sud de l'Autriche, avec une petite côte sur l'Adriatique",
         "un slow (Slovénie) dansé en lisant un livre tout blanc (Ljubljana)", None),
    ]),
    ("balkans", "les Balkans et la Méditerranée orientale", "europe", [
        ("Croatie", "Zagreb", "longue côte en croissant sur l'Adriatique",
         "un croissant (Croatie) dévoré par un zèbre gris (Zagreb)", None),
        ("Bosnie-Herzégovine", "Sarajevo", "au cœur des Balkans, presque entourée par la Croatie",
         "une bosse (Bosnie) sur laquelle Sarah lance un javelot (Sarajevo)", None),
        ("Serbie", "Belgrade", "à l'est de la Bosnie-Herzégovine, sur le Danube",
         "un cerf (Serbie) qui porte un beau grade de général (Belgrade)", None),
        ("Monténégro", "Podgorica", "petit pays de l'Adriatique, au sud de la Bosnie-Herzégovine",
         "un mont tout noir (Monténégro) au sommet duquel un gorille dort dans un pot (Podgorica)", None),
        ("Kosovo", "Pristina", "au sud de la Serbie, sans accès à la mer",
         "un cosaque à vélo (Kosovo) qui prie sa sœur Tina (Pristina)",
         ("Le Kosovo figure dans la liste officielle française des États, avec Pristina pour capitale ; il n'est pas membre de l'ONU.", LISTE)),
        ("Albanie", "Tirana", "sur l'Adriatique, au sud du Monténégro",
         "un album (Albanie) dont on tire les pages en criant « Tire, Anna ! » (Tirana)", None),
        ("Macédoine du Nord", "Skopje", "au nord de la Grèce, sans accès à la mer",
         "une macédoine de légumes (Macédoine) servie à un scout pressé (Skopje)", None),
        ("Grèce", "Athènes", "au sud des Balkans, avec des milliers d'îles",
         "une chouette qui glisse sur de la graisse (Grèce) : l'oiseau d'Athéna (Athènes)", None),
        ("Bulgarie", "Sofia", "au nord-est de la Grèce, sur la mer Noire",
         "une bulle (Bulgarie) où l'on a installé un sofa (Sofia)", None),
        ("Roumanie", "Bucarest", "au nord de la Bulgarie, entre le Danube et la mer Noire",
         "une roue qu'on manie (Roumanie) et un bouc qui reste dessus (Bucarest)", None),
        ("Chypre", "Nicosie", "île de la Méditerranée orientale, au sud de la Turquie",
         "un cyprès (Chypre) dans lequel niche une scie (Nicosie)", None),
    ]),
    ("europe-de-l-est", "l'Europe de l'Est", "europe", [
        ("Biélorussie", "Minsk", "à l'est de la Pologne, sans accès à la mer",
         "un biberon russe (Biélorussie) tout mince (Minsk)", None),
        ("Ukraine", "Kyiv", "au sud de la Biélorussie, sur la mer Noire ; le plus grand pays entièrement européen",
         "une sentinelle de blé qui crie « Qui vive ? » (Kyiv)",
         ("La forme française officielle de la capitale de l'Ukraine est désormais Kyiv (anciennement Kiev).", LISTE_2026)),
        ("Moldavie", "Chisinau", "entre la Roumanie et l'Ukraine, sans accès à la mer",
         "un mollusque à vis (Moldavie) qui chine dans une brocante en criant « Qui chine, oh ! » (Chisinau)", None),
        ("Russie", "Moscou", "le plus grand pays du monde, de l'Europe au Pacifique",
         "un ours rusé (Russie) avec une mouche sur le cou (Moscou)", None),
    ]),
    # ------------------------------------------------------------------ ASIE
    ("proche-orient", "le Caucase et le Proche-Orient", "asie", [
        ("Turquie", "Ankara", "à cheval sur l'Europe et l'Asie, entre la mer Noire et la Méditerranée",
         "une dinde, turkey en anglais (Turquie), qui jette l'ancre (Ankara)",
         ("Ankara est la capitale de la Turquie ; Istanbul en est la plus grande ville.", "https://www.britannica.com/place/Turkey")),
        ("Géorgie", "Tbilissi", "dans le Caucase, sur la mer Noire",
         "une gorge (Géorgie) qui avale des billes (Tbilissi)", None),
        ("Arménie", "Erevan", "au sud de la Géorgie, au pied du mont Ararat, sans accès à la mer",
         "une armée (Arménie) qui rêve en avançant (Erevan)", None),
        ("Azerbaïdjan", "Bakou", "sur la mer Caspienne, à l'est de l'Arménie",
         "un zèbre qui bâille (Azerbaïdjan) au fond d'un bac (Bakou)", None),
        ("Iran", "Téhéran", "grand plateau entre la mer Caspienne et le golfe Persique",
         "un iris bien rangé (Iran) : « T'es rangé ! » (Téhéran)", None),
        ("Irak", "Bagdad", "à l'ouest de l'Iran, entre le Tigre et l'Euphrate",
         "un rat qui rit (Irak) et qui passe une bague à son dada (Bagdad)", None),
        ("Syrie", "Damas", "au nord-ouest de l'Irak, avec une côte sur la Méditerranée",
         "une cerise (Syrie) posée sur un tissu damassé (Damas)", None),
        ("Liban", "Beyrouth", "petite côte méditerranéenne entre la Syrie et Israël, le cèdre sur son drapeau",
         "un lit blanc (Liban) sous un cèdre, sur lequel on étale du beurre (Beyrouth)", None),
        ("Israël", "Jérusalem", "au sud du Liban, sur la Méditerranée",
         "la mer Morte, si salée qu'on y flotte sans nager, au pied de remparts de pierre dorée",
         ("Israël a fixé sa capitale à Jérusalem ; en l'absence d'accord international, la plupart des ambassades, "
          "dont celle de la France, sont à Tel-Aviv.", LISTE)),
        ("Palestine", "Jérusalem-Est (revendiquée)", "la Cisjordanie et la bande de Gaza",
         "un olivier centenaire dans une colline de pierre",
         ("La France a reconnu l'État de Palestine ; il revendique Jérusalem-Est comme capitale, "
          "et l'Autorité palestinienne siège à Ramallah.", PALESTINE)),
        ("Jordanie", "Amman", "à l'est d'Israël et de la Palestine, la cité de Petra",
         "un jardin (Jordanie) qu'une maman arrose (Amman)", None),
    ]),
    ("peninsule-arabique", "la péninsule Arabique", "asie", [
        ("Koweït", "Koweït", "au fond du golfe Persique, entre l'Irak et l'Arabie saoudite",
         "un coq qui compte jusqu'à huit (Koweït) : même nom pour la ville", None),
        ("Arabie saoudite", "Riyad", "la plus grande partie de la péninsule Arabique",
         "un grand arbre (Arabie) qui rit à gorge déployée (Riyad)", None),
        ("Bahreïn", "Manama", "petit archipel du golfe, relié à l'Arabie saoudite par un pont",
         "une île-baignoire (Bahreïn) où une maman a mal au dos (Manama)", None),
        ("Qatar", "Doha", "presqu'île du golfe Persique",
         "une guitare (Qatar) qui ne joue que la note do (Doha)", None),
        ("Émirats arabes unis", "Abou Dabi", "sept émirats sur le golfe, dont Dubaï et Abou Dabi",
         "un émir qui fait un dab au bout d'une tour (Abou Dabi)", None),
        ("Oman", "Mascate", "à l'est de la péninsule, sur la mer d'Oman",
         "une maman (Oman) qui porte un masque (Mascate)", None),
        ("Yémen", "Sanaa", "au sud-ouest de la péninsule, entre la mer Rouge et le golfe d'Aden",
         "un yéti (Yémen) qui pense « Ça n'a pas de sens ! » (Sanaa)", None),
    ]),
    ("asie-centrale", "l'Asie centrale", "asie", [
        ("Kazakhstan", "Astana", "immense steppe, le plus grand pays sans accès à la mer",
         "une casaque (Kazakhstan) d'astronaute (Astana)",
         ("Le Kazakhstan est le plus grand pays du monde sans accès à la mer.", "https://www.britannica.com/place/Kazakhstan")),
        ("Ouzbékistan", "Tachkent", "au sud du Kazakhstan, au bord de la mer d'Aral",
         "un oiseau au long bec (Ouzbékistan) couvert de cent taches (Tachkent)", None),
        ("Turkménistan", "Achgabat", "au sud-ouest de l'Ouzbékistan, sur la mer Caspienne",
         "un ménestrel (Turkménistan) qui coupe un gâteau à la hache (Achgabat)", None),
        ("Kirghizistan", "Bichkek", "dans les montagnes du Tian Shan, à l'est de l'Ouzbékistan",
         "une biche (Bichkek) qui fait son numéro dans un cirque (Kirghizistan)", None),
        ("Tadjikistan", "Douchanbé", "dans les montagnes du Pamir, au sud du Kirghizistan",
         "un tas de jeux (Tadjikistan) oubliés sous la douche (Douchanbé)", None),
    ]),
    ("asie-du-sud", "l'Asie du Sud", "asie", [
        ("Afghanistan", "Kaboul", "dans les montagnes de l'Hindou Kouch, sans accès à la mer",
         "un gant (Afghanistan) qui lance une boule (Kaboul)", None),
        ("Pakistan", "Islamabad", "au sud-est de l'Afghanistan, dans la vallée de l'Indus",
         "un paquet (Pakistan) qui débarque sur une île, isle en anglais (Islamabad)", None),
        ("Inde", "New Delhi", "le grand sous-continent, entre la mer d'Oman et le golfe du Bengale",
         "un nouveau délice au curry (New Delhi) qu'on déguste au milieu du sous-continent", None),
        ("Népal", "Katmandou", "dans l'Himalaya, entre l'Inde et la Chine, avec l'Everest",
         "un nez pâle (Népal) réchauffé par quatre mains douces (Katmandou)", None),
        ("Bhoutan", "Thimphou", "petit royaume de l'Himalaya, à l'est du Népal",
         "un bout (Bhoutan) de timbre fou (Thimphou)", None),
        ("Bangladesh", "Dacca", "dans le delta du Gange, presque entouré par l'Inde",
         "un banc glacé (Bangladesh) où tout le monde dit « D'accord ! » (Dacca)", None),
        ("Sri Lanka", "Sri Jayewardenepura Kotte", "île au sud-est de l'Inde",
         "un sourire (Sri) qui garde la côte (Kotte)",
         ("Sri Jayewardenepura Kotte est la capitale du Sri Lanka ; Colombo en est la plus grande ville.", "https://www.britannica.com/place/Sri-Lanka")),
        ("Maldives", "Malé", "archipel de l'océan Indien, au sud-ouest de l'Inde, très peu au-dessus de la mer",
         "une malle de divas (Maldives) pleine de mâles (Malé)", None),
    ]),
    ("asie-de-l-est", "l'Asie de l'Est", "asie", [
        ("Mongolie", "Oulan-Bator", "entre la Russie et la Chine, terre de steppes, sans accès à la mer",
         "une hulotte qui pilote un bateau (Oulan-Bator) sur un mont joli (Mongolie)", None),
        ("Chine", "Pékin", "immense pays de l'Asie de l'Est",
         "une chaîne (Chine) qui pique (Pékin)", None),
        ("Corée du Nord", "Pyongyang", "le nord de la péninsule coréenne",
         "un corps tout raide (Corée) qui joue au ping-pong (Pyongyang), au nord", None),
        ("Corée du Sud", "Séoul", "le sud de la péninsule coréenne",
         "le même corps raide, au sud, qui se sent bien seul (Séoul)", None),
        ("Japon", "Tokyo", "archipel à l'est de la Corée",
         "un jambon (Japon) coiffé d'une toque (Tokyo)", None),
    ]),
    ("asie-du-sud-est", "l'Asie du Sud-Est", "asie", [
        ("Birmanie", "Naypyidaw", "à l'ouest de la Thaïlande, sur le golfe du Bengale",
         "un nid de pie (Naypyidaw) qu'on manie avec soin (Birmanie)",
         ("Naypyidaw (Nay Pyi Taw) a remplacé Rangoun comme capitale de la Birmanie.", BIRMANIE)),
        ("Thaïlande", "Bangkok", "au centre de la péninsule indochinoise",
         "une lande taillée (Thaïlande) où un banc de coqs (Bangkok) chante", None),
        ("Laos", "Vientiane", "le long du Mékong, sans accès à la mer",
         "un lasso (Laos) qui attrape un ami : « Viens, tiens ! » (Vientiane)", None),
        ("Cambodge", "Phnom Penh", "au sud du Laos, avec les temples d'Angkor",
         "un caméléon qui bouge (Cambodge) dans un pain (Phnom Penh)", None),
        ("Vietnam", "Hanoï", "longue bande en forme de S le long de la mer de Chine",
         "un vieux nain (Vietnam) qui trouve une noix : « Ah, noix ! » (Hanoï)", None),
        ("Malaisie", "Kuala Lumpur", "une péninsule et le nord de l'île de Bornéo",
         "un koala (Kuala) mal à l'aise (Malaisie) dans une lumière pure (Lumpur)", None),
        ("Singapour", "Singapour", "cité-État à la pointe de la péninsule malaise",
         "un singe prêt à tout pour (Singapour) une banane : même nom pour la ville", None),
        ("Indonésie", "Jakarta", "le plus grand archipel du monde, de Sumatra à la Nouvelle-Guinée",
         "un indice caché (Indonésie) dans la carte que tient Jacques (Jakarta)", None),
        ("Brunei", "Bandar Seri Begawan", "petit sultanat sur l'île de Bornéo, enclavé dans la Malaisie",
         "un nez tout brun (Brunei) serré dans un bandeau (Bandar Seri) fleuri de bégonias (Begawan)", None),
        ("Philippines", "Manille", "archipel de milliers d'îles, à l'est de la mer de Chine",
         "des fils et des épingles (Philippines) accrochés à une manivelle (Manille)", None),
        ("Timor oriental", "Dili", "moitié est de l'île de Timor, au nord de l'Australie",
         "un timon de charrette tourné vers l'est (Timor oriental) posé sur un lit (Dili)", None),
    ]),
    # ------------------------------------------------------------------ AMÉRIQUES
    ("amerique-du-nord-et-centrale", "l'Amérique du Nord et centrale", "ameriques", [
        ("Canada", "Ottawa", "le nord de l'Amérique, deuxième plus grand pays du monde",
         "un canard (Canada) qui monte dans une auto en criant « Auto, wa ! » (Ottawa)", None),
        ("États-Unis", "Washington", "de l'Atlantique au Pacifique, au sud du Canada",
         "un lave-linge, washing machine, qui fait tourner des étoiles et des bandes (Washington)", None),
        ("Mexique", "Mexico", "au sud des États-Unis",
         "un sombrero géant : Mexico est le nom espagnol du pays et de sa capitale", None),
        ("Guatemala", "Guatemala", "au sud-est du Mexique",
         "un gars tout mal à l'aise (Guatemala) : même nom pour la capitale", None),
        ("Belize", "Belmopan", "sur la mer des Caraïbes, à l'est du Guatemala",
         "une belle (Belize) qui fait « pan ! » avec un beau mot (Belmopan)", None),
        ("Salvador", "San Salvador", "le plus petit pays d'Amérique centrale, sur le Pacifique",
         "un sauveur (Salvador) devenu saint (San Salvador)", None),
        ("Honduras", "Tegucigalpa", "au nord du Nicaragua, sur la mer des Caraïbes",
         "un cheval aux ondulations dures (Honduras) qui galope (Tegucigalpa)", None),
        ("Nicaragua", "Managua", "le plus grand pays d'Amérique centrale, avec ses grands lacs",
         "un nid (Nicaragua) rempli d'eau, agua, de manne (Managua)", None),
        ("Costa Rica", "San José", "entre le Nicaragua et le Panama",
         "une côte riche (Costa Rica) où se repose saint José (San José)", None),
        ("Panama", "Panama", "l'isthme et son canal entre deux océans",
         "un chapeau panama posé sur le canal : même nom pour la ville", None),
    ]),
    ("caraibes", "les Caraïbes", "ameriques", [
        ("Bahamas", "Nassau", "archipel au sud-est de la Floride",
         "des bas accrochés à des mâts (Bahamas) au-dessus d'une nasse et d'un seau (Nassau)", None),
        ("Cuba", "La Havane", "la plus grande île des Caraïbes, au sud des Bahamas",
         "un cube (Cuba) qui lance une vanne (La Havane)", None),
        ("Jamaïque", "Kingston", "île au sud de Cuba",
         "un roi d'une tonne, king-ton (Kingston), qui crie « J'ai mon hic ! » (Jamaïque)", None),
        ("Haïti", "Port-au-Prince", "l'ouest de l'île d'Hispaniola, à l'est de Cuba",
         "un « Aïe ! » (Haïti) poussé par un prince qu'on porte (Port-au-Prince)", None),
        ("République dominicaine", "Saint-Domingue", "l'est de l'île d'Hispaniola",
         "un domino (dominicaine) tenu par un saint (Saint-Domingue)", None),
        ("Saint-Christophe-et-Niévès", "Basseterre", "deux petites îles au nord des Petites Antilles",
         "un saint qui porte un enfant sur ses épaules (Saint-Christophe) et marche sur une terre basse (Basseterre)", None),
        ("Antigua-et-Barbuda", "Saint John's", "deux îles au nord-est des Petites Antilles",
         "une antiquité (Antigua) barbue (Barbuda) qui s'appelle saint Jean (Saint John's)", None),
        ("Dominique", "Roseau", "île des Petites Antilles, entre la Guadeloupe et la Martinique",
         "un domino unique (Dominique) caché dans les roseaux (Roseau)", None),
        ("Sainte-Lucie", "Castries", "île au sud de la Martinique",
         "une sainte (Sainte-Lucie) qui casse un œuf en riant (Castries)", None),
        ("Saint-Vincent-et-les-Grenadines", "Kingstown", "une île et un chapelet d'îlots au sud de Sainte-Lucie",
         "un saint qui sert vingt sirops de grenadine au roi de la ville, la king town (Kingstown)", None),
        ("Barbade", "Bridgetown", "île la plus à l'est des Petites Antilles",
         "une barbe (Barbade) qui sert de pont, bridge, à une ville (Bridgetown)", None),
        ("Grenade", "Saint-Georges", "île au sud de Saint-Vincent-et-les-Grenadines",
         "une grenade (le fruit) tenue par saint Georges (Saint-Georges)", None),
        ("Trinité-et-Tobago", "Port-d'Espagne", "deux îles au large du Venezuela",
         "trois toboggans (Trinité-et-Tobago) qui glissent jusqu'au port d'Espagne (Port-d'Espagne)", None),
    ]),
    ("amerique-du-sud", "l'Amérique du Sud", "ameriques", [
        ("Colombie", "Bogota", "au nord-ouest, sur la mer des Caraïbes et le Pacifique",
         "une colombe (Colombie) chaussée de bottes (Bogota)", None),
        ("Venezuela", "Caracas", "à l'est de la Colombie, sur la mer des Caraïbes",
         "une carapace (Caracas) qui crie « Venez, là ! » (Venezuela)", None),
        ("Guyana", "Georgetown", "à l'est du Venezuela, sur l'Atlantique",
         "une branche de gui (Guyana) offerte à la ville de George (Georgetown)", None),
        ("Suriname", "Paramaribo", "entre le Guyana et la Guyane française",
         "un âne souriant (Suriname) sous un parapluie, avec son mari beau (Paramaribo)", None),
        ("Brésil", "Brasilia", "le plus grand pays d'Amérique du Sud, avec l'Amazonie",
         "une braise (Brésil) qui brasille dans la nuit (Brasilia)", None),
        ("Uruguay", "Montevideo", "au sud du Brésil, sur l'Atlantique",
         "un hurluberlu gai (Uruguay) qui monte une vidéo (Montevideo)", None),
        ("Argentine", "Buenos Aires", "au sud de l'Uruguay, jusqu'à la Terre de Feu",
         "de l'argenterie (Argentine) qui sèche au bon air (Buenos Aires)", None),
        ("Chili", "Santiago", "longue bande entre les Andes et le Pacifique",
         "un piment chili (Chili) chaussé de santiags (Santiago)", None),
        ("Paraguay", "Assomption", "au nord de l'Argentine, sans accès à la mer",
         "un parapluie gai (Paraguay) qui s'élève vers le ciel (Assomption)", None),
        ("Bolivie", "Sucre", "dans les Andes, au nord du Paraguay, sans accès à la mer",
         "un bol (Bolivie) rempli de sucre (Sucre)",
         ("Sucre est la capitale constitutionnelle de la Bolivie ; le gouvernement siège à La Paz.", "https://www.britannica.com/place/Bolivia")),
        ("Pérou", "Lima", "sur le Pacifique, au nord-ouest de la Bolivie, avec le Machu Picchu",
         "un père roux (Pérou) qui se lime les ongles (Lima)", None),
        ("Équateur", "Quito", "sur le Pacifique, traversé par la ligne de l'équateur",
         "la ligne de l'équateur (Équateur) sur laquelle on joue à quitte ou double (Quito)", None),
    ]),
    # ------------------------------------------------------------------ OCÉANIE
    ("oceanie", "l'Océanie", "oceanie", [
        ("Australie", "Canberra", "un pays-continent entre l'océan Indien et le Pacifique",
         "un kangourou qui saute avec une canne (Canberra) sous le soleil austral (Australie)", None),
        ("Papouasie-Nouvelle-Guinée", "Port Moresby", "l'est de la Nouvelle-Guinée, au nord de l'Australie",
         "un papa (Papouasie) qui porte un mors de cheval (Port Moresby)", None),
        ("Salomon", "Honiara", "archipel à l'est de la Papouasie-Nouvelle-Guinée",
         "un saumon (Salomon) qui hennit en riant (Honiara)", None),
        ("Vanuatu", "Port-Vila", "archipel au sud-est des Salomon",
         "un van (Vanuatu) qui porte une villa (Port-Vila)", None),
        ("Fidji", "Suva", "archipel à l'est du Vanuatu",
         "un fil (Fidji) qui demande « Ça va ? » (Suva)", None),
        ("Nouvelle-Zélande", "Wellington", "deux grandes îles au sud-est de l'Australie",
         "une nouvelle zélée (Nouvelle-Zélande) en bottes de pluie, des wellingtons (Wellington)", None),
        ("Tonga", "Nuku'alofa", "archipel à l'est des Fidji",
         "un tango (Tonga) dansé nuque contre nuque (Nuku'alofa)", None),
        ("Samoa", "Apia", "archipel au nord-est des Tonga",
         "« Ça m'va ! » (Samoa), dit un apiculteur (Apia)", None),
        ("Tuvalu", "Vaiaku", "minuscules atolls au nord des Fidji",
         "« Tu vas lu ? » (Tuvalu) – « Vas-y à cou ! » (Vaiaku)",
         ("Vaiaku est le chef-lieu de Tuvalu, sur l'atoll de Funafuti.", "https://www.britannica.com/place/Tuvalu")),
        ("Kiribati", "Bairiki", "atolls de part et d'autre de l'équateur, au centre du Pacifique",
         "un kiwi qui bâtit (Kiribati) une baie riquiqui (Bairiki)",
         ("Bairiki, sur l'atoll de Tarawa, est la capitale de Kiribati.", "https://www.britannica.com/place/Kiribati")),
        ("Nauru", "Yaren", "minuscule île à l'ouest de Kiribati",
         "un nain roux (Nauru) qui cherche partout et dit « Y a rien ! » (Yaren)",
         ("Nauru n'a pas de capitale officielle ; le gouvernement siège dans le district de Yaren.", "https://www.britannica.com/place/Nauru")),
        ("Marshall", "Delap-Uliga-Darrit", "atolls au nord de Kiribati",
         "un maréchal (Marshall) au garde-à-vous sur un atoll en forme d'anneau",
         ("La capitale des îles Marshall, Delap-Uliga-Darrit, se trouve sur l'atoll de Majuro.", "https://www.britannica.com/place/Marshall-Islands")),
        ("Micronésie", "Palikir", "des centaines de petites îles à l'ouest des Marshall",
         "un micro (Micronésie) qui pâlit et crie (Palikir)", None),
        ("Palaos", "Melekeok", "archipel à l'ouest de la Micronésie",
         "une pelle à os (Palaos) qui mêle les coqs (Melekeok)", None),
    ]),
]

# Pays qu'on peut aussi ranger dans la région selon les découpages : jamais proposés comme intrus au quiz.
AMBIGUS = {
    "afrique-du-nord": {"Mauritanie", "Sahara"},
    "afrique-de-l-ouest": {"Cameroun", "Tchad"},
    "afrique-centrale": {"Soudan du Sud", "Zambie", "Rwanda", "Burundi", "Ouganda"},
    "afrique-de-l-est": {"Zambie", "Malawi", "Mozambique", "Zimbabwe", "Soudan", "République démocratique du Congo"},
    "afrique-australe": {"Angola", "Madagascar", "Maurice", "Comores", "Tanzanie"},
    "europe-du-nord": {"Royaume-Uni", "Irlande", "Russie"},
    "europe-de-l-ouest": {"Autriche", "Danemark"},
    "europe-du-sud": {"France", "Monaco", "Slovénie", "Croatie", "Grèce", "Chypre", "Albanie", "Monténégro",
                      "Bosnie-Herzégovine", "Turquie"},
    "europe-centrale": {"Allemagne", "Suisse", "Liechtenstein", "Croatie", "Roumanie", "Ukraine", "Lituanie"},
    "balkans": {"Slovénie", "Turquie", "Hongrie", "Moldavie", "Malte", "Italie"},
    "europe-de-l-est": {"Pologne", "Roumanie", "Bulgarie", "Lituanie", "Lettonie", "Estonie", "Hongrie",
                        "Slovaquie", "Tchéquie", "Géorgie", "Arménie", "Azerbaïdjan", "Kazakhstan"},
    "proche-orient": {"Égypte", "Chypre", "Arabie saoudite", "Koweït", "Bahreïn", "Qatar", "Émirats arabes unis",
                      "Oman", "Yémen", "Russie", "Turkménistan"},
    "peninsule-arabique": {"Irak", "Jordanie", "Iran"},
    "asie-centrale": {"Afghanistan", "Mongolie", "Iran", "Russie"},
    "asie-du-sud": {"Iran", "Birmanie", "Tadjikistan", "Turkménistan"},
    "asie-de-l-est": {"Russie", "Kazakhstan", "Kirghizistan"},
    "asie-du-sud-est": {"Papouasie-Nouvelle-Guinée", "Bangladesh", "Inde", "Chine"},
    "amerique-du-nord-et-centrale": {"Cuba", "Bahamas", "Jamaïque", "Haïti", "République dominicaine",
                                     "Saint-Christophe-et-Niévès", "Antigua-et-Barbuda", "Dominique", "Sainte-Lucie",
                                     "Saint-Vincent-et-les-Grenadines", "Barbade", "Grenade", "Trinité-et-Tobago",
                                     "Colombie"},
    "caraibes": {"Belize", "Guyana", "Suriname", "Colombie", "Venezuela", "Honduras", "Nicaragua", "Panama",
                 "Costa Rica", "Guatemala", "Mexique"},
    "amerique-du-sud": {"Trinité-et-Tobago", "Panama"},
    "oceanie": {"Timor oriental", "Indonésie"},
}

GARDIENS = {"afrique": "afrodecapitator", "europe": "eurodecapitator", "asie": "asiadecapitator",
            "ameriques": "bogotador", "oceanie": "hakapitale"}
AILES = {"afrique": "l'aile africaine", "europe": "l'aile européenne", "asie": "l'aile asiatique",
         "ameriques": "l'aile des Amériques", "oceanie": "l'aile océanienne"}
ENCLAVES = {"Gambie", "Lesotho", "Eswatini", "Monaco", "Liechtenstein", "Vatican", "Saint-Marin", "Andorre",
            "Luxembourg", "Brunei", "Singapour", "Djibouti", "Bahreïn", "Nauru", "Tuvalu"}
SURFACES = ["mur ouest", "diagonale nord-ouest", "mur nord"]
NOMBRES = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze",
           "treize", "quatorze", "quinze", "seize"]

GARDIEN_PHRASES = {
    "afrodecapitator": "Qui se trompe de capitale y laisse sa tête… enfin, son chapeau.",
    "eurodecapitator": "J'ai fait chacune de ces portes en train de nuit. Suivez-moi sans traîner.",
    "asiadecapitator": "Chaque porte est éclairée d'une lanterne. Ne vous perdez pas dans l'ombre.",
    "bogotador": "¡Olé ! Chaque capitale brille sur ma muleta. Regardez bien.",
    "hakapitale": "Avant d'entrer, un haka ! Puis on traverse l'océan, île après île.",
}


def slug(texte):
    s = unicodedata.normalize("NFD", texte.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return "".join(c if c.isalnum() else "-" for c in s).strip("-")


def de(region):
    """« de » + région : « de l'Afrique du Nord », « des Balkans et de la Méditerranée orientale »."""
    s = ("de " + region).replace("de le ", "du ").replace("de les ", "des ")
    return s.replace(" et la ", " et de la ").replace(" et le ", " et du ").replace(" et les ", " et des ")


def surface(k):
    return SURFACES[k // 10] if k // 10 < len(SURFACES) else "mur nord"


def avec_article(region):
    return region[0].upper() + region[1:]


def aventure(i, cle, region, continent, pays):
    gardien = GARDIENS[continent]
    salle = f"la salle {de(region)}"
    n = len(pays)
    a_enclaves = any(p[0] in ENCLAVES for p in pays)
    combattants = [gardien, "frontiero"] + (["enclavalier"] if a_enclaves else [])
    cases = [{
        "lieu": "Le Grand Atlas",
        "narration": (f"Au Grand Atlas, {AILES[continent]} s'ouvre sur {salle}. Sur la porte, une carte vivante montre "
                      f"{n} pays qui s'allument un à un. Chaque pays a son emplacement dans la pièce : on entre, on "
                      f"commence au mur ouest et on avance de voisin en voisin."),
        "bulles": [
            {"combattant": gardien, "texte": f"{n} pays, {n} capitales. {GARDIEN_PHRASES[gardien]}"},
            {"combattant": "frontiero", "texte": "Et moi, je vous dis qui touche qui. Un pays, ça se retient avec ses voisins."},
        ],
    }]
    for debut in range(0, n, 2):
        duo = list(enumerate(pays[debut:debut + 2], start=debut + 1))
        k1 = duo[0][0]
        mur = surface(k1)
        images = " ".join(f"Emplacement {k} : {p[3]}." for k, p in duo)
        bulles = []
        for k, p in duo:
            bulles.append({"combattant": gardien,
                           "texte": f"Emplacement {k} : {p[0]}. Capitale : {p[1]}."})
        bulles.append({"combattant": "frontiero",
                       "texte": " ".join(f"{p[0]} : {p[2]}." for _, p in duo)})
        for _, p in duo:
            if p[0] in ENCLAVES:
                bulles.append({"combattant": "enclavalier",
                               "texte": f"{p[0]}, c'est mon domaine : un tout petit pays qu'on oublie trop souvent. Pas moi !"})
        cases.append({"lieu": "Le Grand Atlas", "narration": f"{mur[0].upper()}{mur[1:]} de la salle. {images}",
                      "bulles": bulles})
    ordre = ", ".join(p[0] for p in pays)
    capitales = ", ".join(p[1] for p in pays)
    cases.append({
        "lieu": "Le Grand Atlas",
        "narration": "Retour à la porte. On refait le tour de la salle les yeux fermés, image après image.",
        "bulles": [
            {"combattant": "frontiero", "texte": f"Dans l'ordre de la visite : {ordre}."},
            {"combattant": gardien, "texte": f"Et leurs capitales : {capitales}. Toutes à leur place !"},
        ],
    })
    faits = []
    for p in pays:
        faits.append({"texte": f"{p[0]} : capitale {p[1]}.", "source": LISTE_2026 if p[1] in ("Kyiv", "Melekeok") else LISTE})
        if p[4]:
            faits.append({"texte": p[4][0], "source": p[4][1]})
    for f in faits:
        if f["texte"].startswith("Birmanie :") or f["texte"].startswith("Burundi :") or f["texte"].startswith("Palestine :"):
            f["source"] = {"Bir": BIRMANIE, "Bur": GITEGA, "Pal": PALESTINE}[f["texte"][:3]]
    return {
        "id": f"grand-atlas-{cle}",
        "titre": f"Les {NOMBRES[n] if n < len(NOMBRES) else n} portes {de(region)}",
        "type": "palais",
        "objectif": f"Retenir les {n} pays {de(region)}, leur place et leur capitale, rangés dans une salle du Grand Atlas",
        "pays": "mappemondie",
        "lieu": "Le Grand Atlas",
        "ordre": 4 + i,
        "combattants": combattants,
        "deblocage": {"victoires": 13 + 3 * i},
        "cases": cases,
        "faits": faits,
    }


def quiz(i, cle, region, pays, autres_regions):
    """3 questions : une capitale, un pays d'après sa capitale, un pays de la région parmi d'autres."""
    n = len(pays)
    # Questions tournantes pour varier d'un chapitre à l'autre, sur les pays aux capitales simples (pas « revendiquée »).
    candidats = [p for p in pays if "(" not in p[1] and p[0] != p[1]]
    a = candidats[(i * 3) % len(candidats)]
    b = candidats[(i * 3 + 1) % len(candidats)]
    if b == a:
        b = candidats[(i * 3 + 2) % len(candidats)]
    ka, kb = pays.index(a) + 1, pays.index(b) + 1
    autres_caps = [p[1] for p in candidats if p is not a][:3]
    autres_pays = [p[0] for p in candidats if p is not b][-3:]
    c = pays[(i * 5 + 2) % n]
    kc = pays.index(c) + 1
    intrus = autres_regions[:3]
    src = lambda p: GITEGA if p[0] == "Burundi" else BIRMANIE if p[0] == "Birmanie" else LISTE
    return [
        {"enonce": f"Quelle est la capitale de ce pays : {a[0]} ?", "bonne": a[1], "faux": autres_caps,
         "explication": f"Dans la salle, c'est l'emplacement {ka} : {a[3]}. Ce pays se trouve {a[2]}.",
         "source": src(a)},
        {"enonce": f"Quel pays a pour capitale {b[1]} ?", "bonne": b[0], "faux": autres_pays,
         "explication": f"Emplacement {kb} de la salle : {b[3]}. Pour le situer : {b[2]}.",
         "source": src(b)},
        {"enonce": f"Lequel de ces pays fait partie {de(region)} ?", "bonne": c[0], "faux": intrus,
         "explication": f"{c[0]} occupe l'emplacement {kc} de la salle ({c[2]}) ; sa capitale est {c[1]}.",
         "source": src(c)},
    ]


def construire():
    tous = [p for _, _, _, ps in REGIONS for p in ps]
    noms = [p[0] for p in tous]
    assert len(noms) == len(set(noms)) == 196, (len(noms), len(set(noms)))
    sortie = []
    for i, (cle, region, continent, pays) in enumerate(REGIONS):
        a = aventure(i, cle, region, continent, pays)
        # Intrus : pays d'autres régions du même continent, sinon d'ailleurs.
        exclus = AMBIGUS.get(cle, set())
        voisins = [p[0] for c2, r2, cont2, ps in REGIONS if c2 != cle and cont2 == continent for p in ps
                   if p[0] not in exclus]
        loin = [p[0] for c2, r2, cont2, ps in REGIONS if cont2 != continent for p in ps if p[0] not in exclus]
        decal = (i * 7) % max(1, len(voisins))
        intrus = (voisins[decal:] + voisins[:decal] + loin)[::5][:3] if len(voisins) >= 15 else (voisins + loin)[:3]
        a["quiz"] = quiz(i, cle, region, pays, intrus)
        sortie.append(a)
    return sortie


if __name__ == "__main__":
    existantes = json.loads(FICHIER.read_text(encoding="utf-8"))
    gardees = [a for a in existantes if not a["id"].startswith("grand-atlas-")]
    nouvelles = construire()
    FICHIER.write_text(json.dumps(gardees + nouvelles, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(nouvelles)} aventures du Grand Atlas ({sum(len(r[3]) for r in REGIONS)} pays) ; "
          f"{sum(len(a['cases']) for a in nouvelles)} cases")
