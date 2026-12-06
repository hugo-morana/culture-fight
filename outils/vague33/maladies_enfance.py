"""Fiche « Maladies de l'enfance » (Boutonnier) : rougeole, rubéole, oreillons, varicelle, scarlatine,
cinquième et sixième maladies, numérotation des maladies éruptives et vaccin ROR.
Déjà posés ailleurs et évités : composition du vaccin ROR et du vaccin contre la varicelle, R0 de la
rougeole, calendrier vaccinal français, dates d'autorisation des vaccins, vaccination des garçons contre la
rubéole, épidémie française de 2008-2012, Rhazès, les personnalités mortes ou devenues sourdes.
Bretonneau (scarlatine et diphtérie) est laissé à la fiche « grands-medecins-francais ».
Faits de culture générale et d'histoire uniquement : aucun conseil médical. Les chiffres américains du
Manuel MSD sont donnés comme tels."""
from ajouts_vivant import q, rel

MSDV = ("https://www.msdmanuals.com/fr/accueil/problèmes-de-santé-infantiles/"
        "infections-virales-fréquentes-chez-les-nourrissons-et-les-enfants/"
        "présentation-des-infections-virales-chez-les-enfants")
MSDT = ("https://www.merckmanuals.com/fr-ca/accueil/multimedia/table/"
        "certaines-infections-virales-provoquant-une-éruption-cutanée-chez-lenfant")
ROR = ("https://www.msdmanuals.com/fr/accueil/infections/immunisation/"
       "vaccin-contre-la-rougeole-les-oreillons-et-la-rubéole")
MRO = ("https://www.msdmanuals.com/fr/accueil/problèmes-de-santé-infantiles/"
       "infections-virales-fréquentes-chez-les-nourrissons-et-les-enfants/rougeole")
MOR = ("https://www.msdmanuals.com/fr/accueil/problèmes-de-santé-infantiles/"
       "infections-virales-fréquentes-chez-les-nourrissons-et-les-enfants/oreillons")
MRU = ("https://www.msdmanuals.com/fr/accueil/problèmes-de-santé-infantiles/"
       "infections-virales-fréquentes-chez-les-nourrissons-et-les-enfants/rubéole")
MVA = "https://www.msdmanuals.com/fr/accueil/infections/infections-à-herpèsvirus/varicelle"
EX = "https://en.wikipedia.org/wiki/Exanthem"
L2 = "https://litfl.com/second-disease/"
L5 = "https://litfl.com/fifth-disease/"
L6 = "https://litfl.com/sixth-disease/"

SOURCES_GENERALES = [
    ("Présentation des infections virales chez les enfants (Manuel MSD, grand public)", MSDV),
    ("Certaines infections virales provoquant une éruption cutanée chez l'enfant (Manuel Merck)", MSDT),
    ("Rougeole, oreillons, rubéole, varicelle (Manuel MSD, grand public)", MRO),
    ("Vaccin contre la rougeole, les oreillons et la rubéole (Manuel MSD, grand public)", ROR),
    ("Exanthem (Wikipédia anglophone)", EX),
    ("Second, fifth and sixth disease (Life in the Fast Lane, eponymes médicaux)", L2),
]

FICHE = {"id": "maladies-enfance", "relations": [
    # 0 — numérotation des maladies éruptives
    rel("Quel numéro porte cette maladie dans la liste classique des maladies éruptives de l'enfance : {x} ?",
        "{x} : la {y}.",
        [("la rougeole", "première maladie", "Elle ouvre la liste dressée par Clement Dukes en 1900.", EX),
         ("la scarlatine", "deuxième maladie", "Elle est associée à une bactérie, et non à un virus.", EX),
         ("la rubéole", "troisième maladie", "On l'a identifiée comme une maladie à part en 1881.", EX),
         ("la maladie de Dukes", "quatrième maladie",
          "Décrite en 1900, son existence est aujourd'hui peu admise.", EX),
         ("le mégalérythème épidémique", "cinquième maladie",
          "Léon Cheinisse l'ajoute à la liste en 1905.", EX),
         ("la roséole infantile", "sixième maladie",
          "On l'appelle aussi exanthème subit.", EX)],
        inverse="Quelle maladie éruptive de l'enfance appelle-t-on la {y} ?"),
    # 1 — microbes responsables
    rel("Quel microbe cause cette maladie de l'enfance : {x} ?", "{x} : {y}.",
        [("la scarlatine", "Streptococcus pyogenes, un streptocoque du groupe A",
          "Rebecca Lancefield a identifié le streptocoque du groupe A en 1928.", L2),
         ("le mégalérythème épidémique", "le parvovirus B19",
          "C'est le seul parvovirus connu qui infecte l'être humain.", L5),
         ("la varicelle", "le virus varicelle-zona",
          "C'est un herpèsvirus, dit de type 3.", MVA),
         ("la roséole infantile", "l'herpèsvirus humain 6 (HHV-6)",
          "L'HHV-7 en est une cause plus rare.", L6)],
        inverse="Quelle maladie de l'enfance cause {y} ?"),
    # 2 — signes caractéristiques
    rel("Quelle maladie annonce ou accompagne ce signe : {x} ?", "{x} : {y}.",
        [("les taches de Koplik dans la bouche", "la rougeole",
          "Ces petits points à centre blanc apparaissent avant l'éruption.", MRO),
         ("les taches de Forchheimer au fond du palais", "la rubéole",
          "Ces taches rouges sont indolores.", MRU),
         ("les lignes de Pastia dans les plis de la peau", "la scarlatine",
          "Constantin Pastia les a décrites en 1910.", L2),
         ("des joues très rouges, comme giflées", "le mégalérythème épidémique",
          "Une éruption en dentelle gagne ensuite le tronc et les membres.", MSDT),
         ("une éruption qui suit la chute d'une forte fièvre", "la roséole infantile",
          "Les boutons, plats et rouges, ne démangent pas.", MSDT),
         ("des vésicules très prurigineuses qui finissent en croûtes", "la varicelle",
          "Elles apparaissent par poussées successives.", MVA),
         ("le gonflement douloureux des glandes salivaires", "les oreillons",
          "Il survient dans les 12 à 24 heures après les premiers symptômes.", MOR)],
        inverse="Quel signe associe-t-on à cette maladie : {y} ?"),
], "questions": [
    # Rougeole
    q("À quoi compare-t-on parfois les taches de Koplik de la rougeole ?", "À des grains de sable",
      ["À des taches de rousseur", "À des gouttes d'eau", "À des piqûres de moustique"],
      "Elles sont rouge vif avec un centre blanc ou blanc bleuté.", source=MRO),
    q("Par où commence l'éruption de la rougeole ?", "Derrière les oreilles et sur le côté du cou",
      ["Sur les pieds", "Sur le ventre", "Sur les mains"],
      "Elle gagne ensuite le tronc, les membres, les paumes et les plantes des pieds.", source=MSDT),
    q("Quelle complication rare de la rougeole peut apparaître 7 à 10 ans après l'infection ?",
      "La panencéphalite sclérosante subaiguë", ["Le zona", "La scarlatine", "L'otite chronique"],
      "Le risque est plus élevé quand la rougeole a eu lieu avant 5 ans.", source=MRO),
    q("Quelle vitamine le Manuel MSD cite-t-il dans la prise en charge des enfants atteints de rougeole ?",
      "La vitamine A", ["La vitamine C", "La vitamine K", "La vitamine B12"],
      "Il n'existe pas de traitement antiviral contre la rougeole.", source=MRO),
    q("Quelle efficacité le Manuel MSD attribue-t-il à deux doses de vaccin ROR contre la rougeole ?",
      "96 %", ["50 %", "70 %", "30 %"],
      "Selon le même manuel, le vaccin a fait baisser les cas de 99 % aux États-Unis.", source=MRO),
    q("En quelle année les États-Unis ont-ils adopté un calendrier à deux doses contre la rougeole ?",
      "1989", ["1939", "1963", "2009"],
      "Avant la vaccination, des épidémies y survenaient tous les 2 à 3 ans.", source=MRO),
    q("Combien de temps avant l'éruption la rougeole est-elle déjà contagieuse, selon le Manuel MSD ?",
      "Environ 4 jours", ["Un mois", "Une heure", "Elle ne l'est jamais avant"],
      "Elle le reste jusqu'à environ 4 jours après l'apparition de l'éruption.", source=MRO),
    q("Comment la rougeole se transmet-elle surtout ?", "Par des gouttelettes expulsées en toussant",
      ["Par les piqûres de moustique", "Par l'eau du robinet", "Par les aliments crus"],
      "Le contact avec des surfaces contaminées est beaucoup plus rare.", source=MRO),
    # Oreillons
    q("Quelle part des personnes infectées par les oreillons n'a aucun symptôme ?", "Environ 25 à 30 %",
      ["Aucune", "Environ 90 %", "Environ 1 %"],
      "Les autres ont souvent de la fièvre puis un gonflement des glandes salivaires.", source=MOR),
    q("Avant quel âge les oreillons sont-ils rares ?", "2 ans", ["10 ans", "15 ans", "6 ans"],
      "Ils sont encore plus rares avant 1 an.", source=MOR),
    q("Combien de temps après l'infection les symptômes des oreillons apparaissent-ils ?",
      "12 à 24 jours", ["Quelques heures", "2 à 3 jours", "Plusieurs années"],
      "Frissons, maux de tête et fièvre précèdent le gonflement.", source=MOR),
    q("Le vaccin contre les oreillons seul existe-t-il encore, selon le Manuel MSD ?",
      "Non, on utilise le vaccin combiné ROR", ["Oui, c'est le seul disponible", "Oui, en comprimés",
                                                 "Il n'a jamais existé de vaccin"],
      "Le ROR protège contre la rougeole, les oreillons et la rubéole.", source=MOR),
    # Rubéole
    q("Quels surnoms donnait-on autrefois à la rubéole ?", "« Rougeole allemande » et « rougeole de 3 jours »",
      ["« Fièvre jaune » et « fièvre des foins »", "« Mal des ardents » et « feu de saint Antoine »",
       "« Grippe espagnole » et « mal français »"],
      "On l'appelle aussi « troisième maladie ».", source=MRU),
    q("Où les ganglions gonflent-ils typiquement dans la rubéole ?", "Dans le cou et à l'arrière de la tête",
      ["Dans les genoux", "Sous les pieds", "Dans le dos"],
      "Des taches rouges peuvent aussi apparaître au fond du palais.", source=MRU),
    q("Combien de temps les nouveau-nés atteints de rubéole congénitale peuvent-ils rester contagieux ?",
      "Plusieurs mois", ["Une heure", "Une journée", "Toute leur vie"],
      "Chez les autres malades, la contagion dure environ une semaine après l'éruption.", source=MSDT),
    q("En quoi l'éruption de la rubéole diffère-t-elle de celle de la rougeole ?",
      "Elle est moins rouge et ne forme pas de grandes plaques", ["Elle forme des cloques", "Elle est bleue",
                                                                   "Elle ne touche que les pieds"],
      "Elle dure en général 3 à 5 jours.", source=MSDT),
    # Varicelle
    q("Combien de jours avant l'éruption la varicelle est-elle déjà contagieuse ?", "2 jours",
      ["2 semaines", "2 mois", "Elle ne l'est pas avant l'éruption"],
      "La contagion dure jusqu'à ce que toutes les vésicules soient en croûtes.", source=MVA),
    q("Pourquoi voit-on des boutons à des stades différents dans la varicelle ?", "L'éruption procède par poussées",
      ["Le virus change de forme", "Plusieurs virus agissent ensemble", "Les boutons changent de couleur au soleil"],
      "Les boutons deviennent des vésicules en 6 à 8 heures.", source=MVA),
    q("Sous quelle forme le virus de la varicelle peut-il se réveiller des années plus tard ?", "Le zona",
      ["La rougeole", "Les oreillons", "La scarlatine"],
      "Le virus reste endormi dans l'organisme après la varicelle.", source=MVA),
    q("Quel syndrome rare mais grave est associé à la prise d'aspirine pendant une varicelle chez l'enfant ?",
      "Le syndrome de Reye", ["Le syndrome de Down", "Le syndrome de Stendhal", "Le syndrome de Stockholm"],
      "Il touche presque uniquement des moins de 18 ans.", source=MVA),
    q("Combien de cas de varicelle les États-Unis comptaient-ils chaque année avant la vaccination ?",
      "Environ 4 millions", ["Environ 4 000", "Environ 400", "Environ 40 millions"],
      "On y comptait alors 100 à 150 décès par an.", source=MVA),
    q("Vers quel jour la plupart des boutons de varicelle sont-ils en croûte ?", "Vers le 6e jour",
      ["Dès la première heure", "Au bout de trois mois", "Après un an"],
      "La plupart disparaissent en moins de 20 jours.", source=MVA),
    # Scarlatine
    q("Qui donna en 1553 la première grande description médicale de la scarlatine ?",
      "Giovanni Filippo Ingrassia", ["Thomas Sydenham", "Hippocrate", "Ambroise Paré"],
      "Il la distinguait de la rougeole et de la varicelle.", source=L2),
    q("Quel médecin anglais popularisa le mot « scarlatina » en 1675 ?", "Thomas Sydenham",
      ["William Harvey", "Edward Jenner", "Richard Bright"],
      "Il distinguait lui aussi la scarlatine de la rougeole.", source=L2),
    q("Quel couple de médecins américains mit au point en 1923 un test de la scarlatine ?",
      "George et Gladys Dick", ["Pierre et Marie Curie", "Carl et Gerty Cori", "William et Charles Mayo"],
      "Ils confirmèrent le rôle de la toxine du streptocoque.", source=L2),
    q("Qui donna son nom à Streptococcus pyogenes, en 1884 ?", "Julius Friedrich Rosenbach",
      ["Robert Koch", "Louis Pasteur", "Theodor Billroth"],
      "Billroth avait décrit les streptocoques dix ans plus tôt.", source=L2),
    q("Quel célèbre diariste anglais parle de la « Scarlett fevour » en 1664 ?", "Samuel Pepys",
      ["John Evelyn", "Daniel Defoe", "Jonathan Swift"],
      "Il emploie dans son journal le nom populaire de la maladie.", source=L2),
    q("Quel signe de la scarlatine porte le nom du pédiatre Filatov ?", "Une pâleur autour de la bouche",
      ["Une langue noire", "Des taches bleues sur les ongles", "Une perte de cheveux"],
      "Les joues, elles, sont rouges : on parle de « masque de Filatov ».", source=L2),
    q("Quel aspect prend la langue au cours de la scarlatine ?", "Blanche, puis rouge avec des papilles saillantes",
      ["Noire et velue", "Bleue et lisse", "Jaune et sèche"],
      "La phase rouge apparaît après environ cinq jours.", source=L2),
    q("Que se passe-t-il souvent pour la peau des mains et des pieds après une scarlatine ?",
      "Elle pèle", ["Elle devient bleue", "Elle se couvre de poils", "Elle durcit comme de la corne"],
      "Ce pelage s'appelle la desquamation.", source=L2),
    # Cinquième et sixième maladies
    q("Quelle virologue découvrit le parvovirus B19 en 1975 ?", "Yvonne Cossart",
      ["Rosalind Franklin", "Françoise Barré-Sinoussi", "June Almeida"],
      "Elle l'a trouvé en recherchant le virus de l'hépatite B.", source=L5),
    q("D'où vient le nom du parvovirus B19 ?", "D'un numéro d'échantillon de sérum",
      ["Du nom d'un bus anglais", "D'une rue de Londres", "D'une vitamine"],
      "Son lien avec la cinquième maladie a été établi en 1983.", source=L5),
    q("Qui inventa en 1899 le nom « erythema infectiosum » ?", "Georg Sticker",
      ["Clement Dukes", "Léon Cheinisse", "John Zahorsky"],
      "Ce nom latin désigne le mégalérythème épidémique.", source=L5),
    q("Quelle forme prend l'éruption de la cinquième maladie sur le tronc et les membres ?",
      "Un aspect marbré, en dentelle", ["De grosses cloques", "Des croûtes noires", "Des écailles argentées"],
      "Elle dure de 5 à 10 jours.", source=MSDT),
    q("Quel pédiatre de Saint-Louis décrivit la roséole infantile en 1910 ?", "John Zahorsky",
      ["Clement Dukes", "Henry Koplik", "Bela Schick"],
      "Il décrivit quatorze cas.", source=L6),
    q("En quelle année et dans quel pays a-t-on isolé l'herpèsvirus HHV-6 chez des bébés atteints de roséole ?",
      "En 1988, au Japon", ["En 1888, en France", "En 1950, aux États-Unis", "En 2010, en Inde"],
      "L'HHV-7 a été reconnu comme cause plus rare dans les années 1990.", source=L6),
    q("Avant quel âge surviennent plus de 90 % des cas de roséole infantile ?", "3 ans",
      ["10 ans", "15 ans", "20 ans"],
      "La plupart des cas surviennent entre 6 et 24 mois.", source=L6),
    q("Combien de jours dure la forte fièvre de la roséole avant l'éruption ?", "3 à 5 jours",
      ["Quelques minutes", "3 semaines", "3 mois"],
      "L'éruption disparaît ensuite en moins de 48 heures.", source=L6),
    # Histoire et vocabulaire
    q("Qui numérota en 1900 les maladies éruptives de l'enfance ?", "Clement Dukes",
      ["Léon Cheinisse", "John Zahorsky", "Thomas Sydenham"],
      "Il classa de la première à la quatrième maladie.", source=EX),
    q("Que signifie le mot grec à l'origine d'« exanthème » ?", "Une éruption, ce qui « sort »",
      ["Une fièvre", "Une douleur", "Une démangeaison"],
      "Un exanthème est une éruption étendue sur la peau.", source=EX),
    q("Comment appelle-t-on une éruption qui touche les muqueuses, comme l'intérieur de la bouche ?",
      "Un énanthème", ["Un exanthème", "Un eczéma", "Un hématome"],
      "Les taches de Koplik de la rougeole en sont un exemple.", source=EX),
    q("Quelle maladie le vaccin RORV ajoute-t-il au vaccin ROR ?", "La varicelle",
      ["La scarlatine", "La coqueluche", "La grippe"],
      "Le V de RORV désigne la varicelle.", source=ROR),
    q("Que dit le Manuel MSD du lien supposé entre le vaccin ROR et l'autisme ?",
      "Des preuves solides montrent que le vaccin n'en est pas la cause",
      ["Le lien est prouvé", "Le lien n'a jamais été étudié", "Le lien existe chez les adultes"],
      "Les effets secondaires graves du vaccin sont rares.", source=ROR),
]}
