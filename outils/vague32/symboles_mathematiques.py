"""Fiche « Histoire des symboles mathématiques » (Signelame) : l'origine de +, −, ×, √ et des signes de
comparaison, les auteurs et les dates des symboles (∞, Σ, !, ∅…), Viète et l'algèbre des lettres,
Descartes et les exposants.
Déjà posés ailleurs et évités : les raisons de Recorde pour le signe =, ses « lignes gemowe », l'adoption
du signe = grâce à Newton et Leibniz, l'invention du signe = en 1557, les cossistes, les voyelles de Viète,
le défi de Van Roomen et les lettres de Philippe II, Rudolff et le signe √ (et son r de « radix »),
Oughtred et le signe × en 1631, Rahn et le signe ÷, les notations de Leibniz pour le calcul
infinitésimal, f(x) d'Euler, le π de William Jones, l'auteur du « Triparty » ; la parution de
l'« Isagoge » (1591, Tours), la logistique spécieuse, la naissance et le métier de Viète, posés dans la
fiche des mathématiciens de la Renaissance (vague 32).
Points délicats : les sources divergent sur la barre oblique (Twining en 1718 ou De Morgan en 1845),
sur ∈ (1889 ou 1894), sur la notation f′ (Euler ou Lagrange) et sur les lettres de Viète (voyelles pour
les inconnues ou pour les connues) : ces faits sont écartés. Les dates suivent la table de Wikipédia en
anglais, dont l'attribution du + à Oresme reste incertaine (un copiste l'a peut-être ajouté)."""
from ajouts_vivant import q, rel

TB = "https://en.wikipedia.org/wiki/Table_of_mathematical_symbols_by_introduction_date"
OP = "https://mathshistory.st-andrews.ac.uk/Miller/mathsym/operation/"
CO = "https://mathshistory.st-andrews.ac.uk/Miller/mathsym/constants/"
SA = "https://static.scienceabc.com/pure-sciences/start-using-math-symbols"
USU = "https://5010.mathed.usu.edu/Fall2021/SAndreasen/SemesterProject/history.html"
TS = "https://www.techno-science.net/fr/definitions/algebre-nouvelle"
ED = ("https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/18425/"
      "18425-petite-histoire-des-chiffres-et-notations-scientifiques-2.pdf")
VI = "https://mathshistory.st-andrews.ac.uk/Biographies/Viete/"
SCI = "https://www.scientificamerican.com/article/mathematical-symbols-wild-history-explained/"
FC = "https://www.fastcompany.com/3032233/the-surprisingly-short-history-of-the-plus-sign"

SOURCES_GENERALES = [
    ("Table of mathematical symbols by introduction date (Wikipédia en anglais)", TB),
    ("Earliest Uses of Symbols of Operation (MacTutor, université de St Andrews)", OP),
    ("Earliest Uses of Symbols for Constants (MacTutor)", CO),
    ("When and why did we start using math symbols? (Science ABC)", SA),
    ("History of mathematical symbols (Utah State University)", USU),
    ("Algèbre nouvelle (Techno-Science)", TS),
    ("Petite histoire des chiffres et notations scientifiques (Éduscol)", ED),
    ("François Viète (biographie MacTutor)", VI),
    ("The Wild and Contentious History of Mathematical Symbols (Scientific American)", SCI),
    ("The surprisingly short history of the plus sign (Fast Company)", FC),
]

FICHE = {"id": "symboles-mathematiques", "relations": [
    # 0 — auteurs des symboles
    rel("Quel savant a introduit ce symbole : {x} ?", "{x} : {y}.",
        [("le signe ± (plus ou moins)", "William Oughtred", "Il l'emploie en 1628, avec le signe ∷ des proportions.",
          TB),
         ("les signes < et >", "Thomas Harriot", "Ils apparaissent en 1631, dans un livre publié après sa mort.", TB),
         ("le symbole ∞ de l'infini", "John Wallis", "Il l'utilise dès 1655.", TB),
         ("les signes ≤ et ≥", "John Wallis", "Il les emploie en 1670 ; Pierre Bouguer a donné en 1734 la forme à "
          "double barre.", TB),
         ("le deux-points : de la division", "Leibniz", "Il l'emploie en 1684 dans la revue « Acta eruditorum ».", OP),
         ("le point · de la multiplication", "Leibniz", "Il le préférait au signe ×, trop proche de la lettre x.",
          OP),
         ("la lettre e, base des logarithmes naturels", "Leonhard Euler",
          "Il l'emploie dans un manuscrit de 1727 ou 1728, imprimé seulement en 1862.", CO),
         ("le Σ de la somme", "Leonhard Euler", "Il l'introduit en 1755.", TB),
         ("la lettre i de l'unité imaginaire", "Leonhard Euler",
          "Son mémoire de 1777 n'a été publié qu'en 1794, après sa mort.", CO),
         ("le ∂ des dérivées partielles", "Condorcet", "Le marquis de Condorcet l'emploie en 1770.", TB),
         ("le ≡ des congruences", "Carl Friedrich Gauss", "Il l'introduit en 1801.", TB),
         ("le Π du produit", "Carl Friedrich Gauss", "Il l'emploie en 1812.", TB),
         ("le point d'exclamation de la factorielle", "Christian Kramp", "Le symbole date de 1808.", TB),
         ("les barres verticales de la valeur absolue", "Karl Weierstrass", "Elles datent de 1841.", TB),
         ("le nabla ∇", "William Rowan Hamilton", "Le symbole date de 1846.", TB),
         ("les signes ∩ et ∪ de l'intersection et de la réunion", "Giuseppe Peano",
          "Ils apparaissent en 1888.", TB),
         ("le signe ∈ d'appartenance", "Giuseppe Peano", "Wikipédia date son apparition de 1894.", TB),
         ("le quantificateur ∃ (« il existe »)", "Giuseppe Peano", "Il l'emploie en 1897.", TB),
         ("la lettre hébraïque ℵ des cardinaux infinis", "Georg Cantor", "Il l'utilise en 1893.", TB),
         ("les accolades { } des ensembles", "Georg Cantor", "Elles datent de 1895.", TB),
         ("le quantificateur ∀ (« pour tout »)", "Gerhard Gentzen", "Il l'introduit en 1935.", TB),
         ("le symbole ∅ de l'ensemble vide", "André Weil, pour le groupe Bourbaki",
          "Le symbole apparaît en 1939.", TB),
         ("le carré ∎ de fin de démonstration", "Paul Halmos", "Il date de 1950.", TB),
         ("les crochets ⌊x⌋ et ⌈x⌉ des parties entières", "Kenneth E. Iverson",
          "Ils datent de 1962.", TB),
         ("les parenthèses", "Michael Stifel", "Il les emploie en 1544.", TB),
         ("le point décimal", "Christophe Clavius", "Il l'utilise en 1593.", TB),
         ("le signe ∝ de la proportionnalité", "William Emerson", "Il date de 1768.", TB),
         ("la lettre ℤ des entiers relatifs", "Edmund Landau", "Elle apparaît en 1930.", TB)]),
    # 1 — dates d'apparition
    rel("En quelle année situe-t-on la première apparition de ce symbole : {x} ?", "{x} : {y}.",
        [("les signes + et − imprimés, chez Widmann", "1489", "Ils marquaient alors des surplus et des manques.", OP),
         ("les parenthèses", "1544", "On les doit à l'Allemand Michael Stifel.", TB),
         ("les crochets [ ]", "1556", "Ils figurent chez l'Italien Niccolò Tartaglia.", TB),
         ("le point décimal", "1593", "On le trouve chez le jésuite Christophe Clavius.", TB),
         ("le signe ±", "1628", "William Oughtred l'emploie la même année que le signe ∷.", TB),
         ("les signes < et >", "1631", "Ils viennent de l'Anglais Thomas Harriot.", TB),
         ("le symbole ∞", "1655", "On le doit à John Wallis.", TB),
         ("les signes ≤ et ≥", "1670", "John Wallis les emploie quinze ans après le signe de l'infini.", TB),
         ("le Σ de la somme", "1755", "Leonhard Euler l'introduit.", TB),
         ("le ∂ des dérivées partielles", "1770", "Il est dû au marquis de Condorcet.", TB),
         ("la lettre i", "1777", "Euler la propose dans un mémoire publié après sa mort.", CO),
         ("le ≡ des congruences", "1801", "Il est dû à Carl Friedrich Gauss.", TB),
         ("le ! de la factorielle", "1808", "Il est dû à Christian Kramp.", TB),
         ("le nabla ∇", "1846", "William Rowan Hamilton l'introduit.", TB),
         ("la lettre ℵ", "1893", "Georg Cantor s'en sert pour les infinis.", TB),
         ("le quantificateur ∀", "1935", "Gerhard Gentzen l'introduit.", TB),
         ("le symbole ∅", "1939", "André Weil le propose pour le groupe Bourbaki.", TB),
         ("le carré ∎ de fin de démonstration", "1950", "Il est dû à Paul Halmos.", TB)],
        inverse="Quel symbole est apparu pour la première fois en {y} ?"),
], "questions": [
    # Plus et moins
    q("De quel mot latin le signe + serait-il à l'origine une abréviation ?", "Et", ["Plus", "Addo", "Summa"],
      "Il apparaît à la fin du XVe siècle et met un siècle à s'imposer.", source=FC),
    q("Quel savant français du XIVe siècle aurait noté « et » par un signe proche du + ?", "Nicole Oresme",
      ["Jean Buridan", "Nicolas Chuquet", "Gerbert d'Aurillac"],
      "C'était dans son « Algorismus proportionum », mais un copiste a peut-être ajouté le signe.", source=OP),
    q("Que désignaient + et − dans le livre de Johannes Widmann de 1489 ?", "Des surplus et des manques",
      ["L'addition et la soustraction", "Les nombres positifs et négatifs", "Le gain et la perte d'un jeu"],
      "Ce livre d'arithmétique commerciale les a popularisés.", source=OP),
    q("Dans quelle ville paraît en 1489 le livre de Widmann où + et − sont imprimés pour la première fois ?",
      "Leipzig", ["Nuremberg", "Venise", "Anvers"], "Giel Vander Hoecke les emploie à Anvers en 1514.", source=OP),
    q("Quelles lettres des mathématiciens italiens comme Pacioli employaient-ils pour « plus » et « moins » ?",
      "p et m", ["a et s", "+ et ÷", "e et d"],
      "Les deux camps se sont disputés pendant des décennies avant que + et − l'emportent.", source=SA),
    q("Quel livre de 1557 a fait connaître les signes + et − aux lecteurs anglais ?", "« The Whetstone of Witte »",
      ["« The Grounde of Artes »", "« Clavis mathematicae »", "« Arithmetica integra »"],
      "Son auteur, Robert Recorde, y introduit aussi le signe égal.", source=OP),
    # Multiplication, division, racine
    q("Dans quel ouvrage le signe × apparaît-il dès 1618 ?", "Une annexe à une traduction de Napier",
      ["La « Géométrie » de Descartes", "Un traité de Fibonacci", "Les « Éléments » d'Euclide"],
      "On pense que William Oughtred a lui-même rédigé cette annexe anonyme.", source=OP),
    q("Pourquoi Leibniz n'aimait-il pas le signe × ?", "On le confond avec la lettre x",
      ["Il était difficile à imprimer", "Il rappelait la croix chrétienne", "Il servait déjà pour la division"],
      "Il l'écrit à Jean Bernoulli le 29 juillet 1698 et préfère le point.", source=OP),
    q("Quel symbole de multiplication Johann Rahn emploie-t-il dans sa « Teutsche Algebra » de 1659 ?",
      "L'astérisque *", ["Le point ·", "La lettre x", "Le signe #"],
      "Thomas Gibson notait, lui, la multiplication par des points en 1655.", source=OP),
    q("Avant de noter la division, à quoi le signe ÷ avait-il servi chez plusieurs auteurs ?", "De signe moins",
      ["De signe égal", "De signe racine", "De symbole de l'infini"],
      "Le même dessin a donc changé de sens selon les époques.", source=OP),
    q("Quels signes de division la norme ISO 80000-2 retient-elle ?", "La barre oblique et le deux-points",
      ["Le signe ÷ seulement", "Le signe ÷ et la barre oblique", "Le point et le deux-points"],
      "Le deux-points y est réservé aux rapports.", source=SA),
    q("Comment Léonard de Pise notait-il la racine en 1220 ?", "Par un R majuscule barré",
      ["Par un V", "Par la lettre grecque rhô", "Par un trait horizontal"],
      "On trouve cette notation dans sa « Practica geometriae ».", source=OP),
    q("Qui a ajouté au signe √ la barre horizontale, en 1637 ?", "René Descartes",
      ["Pierre de Fermat", "Blaise Pascal", "Marin Mersenne"],
      "On obtient ainsi l'écriture actuelle de la racine carrée.", source=ED),
    q("Comment Rafael Bombelli écrivait-il la racine carrée ?", "« R.q. »", ["« Rad. »", "« √q »", "« Q.r. »"],
      "Il emploie aussi des crochets dans son « Algebra » de 1572.", source=ED),
    # Exposants et lettres
    q("Quel Français notait dès 1484 des exposants, y compris nuls ou négatifs ?", "Nicolas Chuquet",
      ["François Viète", "Pierre Hérigone", "Nicole Oresme"],
      "Il écrivait déjà ces exposants en position surélevée.", source=OP),
    q("Qui a publié à la fin du XIXe siècle le manuscrit du « Triparty » de Chuquet ?", "Aristide Marre",
      ["Michel Chasles", "Paul Tannery", "Henri Poincaré"], "Le texte était resté inédit pendant quatre siècles.",
      source=ED),
    q("Dans quel ouvrage Descartes écrit-il les exposants à la manière moderne, en 1637 ?", "« La Géométrie »",
      ["« Les Principes de la philosophie »", "« Les Méditations »", "« Le Monde »"],
      "Il se limite alors aux exposants entiers positifs.", source=OP),
    q("Qui écrit le premier, en 1676, des exposants négatifs et fractionnaires en notation moderne ?",
      "Isaac Newton", ["René Descartes", "John Wallis", "Leonhard Euler"],
      "C'est dans une lettre adressée à Henry Oldenburg.", source=OP),
    q("Quelle convention Descartes a-t-il fixée pour les lettres en algèbre ?",
      "Les premières pour les connues, les dernières pour les inconnues",
      ["Les voyelles pour les connues, les consonnes pour les inconnues", "Les majuscules pour les inconnues",
       "Les lettres grecques pour les inconnues"],
      "L'usage dure encore : a, b, c pour les paramètres, x, y, z pour les inconnues.", source=ED),
    q("Quel symbole Descartes employait-il pour l'égalité, à la place du signe de Recorde ?",
      "Un signe proche de celui du Taureau", ["Deux points superposés", "Un trait vertical", "La lettre E"],
      "Leibniz, lui, utilisait une sorte de coin.", source=SCI),
    q("Quel mot latin Viète employait-il pour noter la multiplication ?", "« in »", ["« per »", "« cum »",
                                                                                   "« et »"],
      "Il écrivait par exemple « A in B ».", source=TS),
    q("Quelle première Viète a-t-il obtenue pour le nombre π en 1593 ?", "Une écriture en produit infini",
      ["Le calcul de cent décimales", "La preuve de son irrationalité", "La lettre π elle-même"],
      "C'est, semble-t-il, la plus ancienne représentation de ce genre.", source=VI),
    # Constantes et autres
    q("Pourquoi Harriot n'a-t-il jamais vu imprimés ses signes < et > ?", "Son livre est paru après sa mort",
      ["Ils ont été interdits", "Son éditeur les a remplacés", "Il les gardait secrets"],
      "L'ouvrage, « Artis analyticae praxis », a paru en 1631.", source=OP),
    q("Que dit-on de l'idée que la lettre e aurait été choisie pour honorer Euler ?", "Rien ne la confirme",
      ["Euler l'a lui-même affirmé", "C'est un choix de Leibniz", "C'est l'initiale d'« exponentielle »"],
      "Euler l'emploie dès 1727 ou 1728, sans s'en expliquer.", source=CO),
    q("Quelle lettre Leibniz employait-il pour la base des logarithmes naturels, en 1690 ?", "b",
      ["e", "n", "l"], "Il l'utilisait dans des lettres à Christiaan Huygens.", source=CO),
    q("Qui a fait du i de l'unité imaginaire une notation courante en l'imprimant en 1801 ?",
      "Carl Friedrich Gauss", ["Leonhard Euler", "Augustin Cauchy", "Jean le Rond d'Alembert"],
      "Il l'emploie dans ses « Disquisitiones arithmeticae ».", source=CO),
    q("Qui a proposé la lettre φ pour désigner le nombre d'or ?", "Mark Barr",
      ["Phidias", "Luca Pacioli", "Johannes Kepler"],
      "Theodore Cook le rapporte dans « The Curves of Life », en 1914.", source=CO),
    q("Quel savant est souvent considéré comme le père de la logique symbolique ?", "George Boole",
      ["Giuseppe Peano", "Gottlob Frege", "Augustus De Morgan"],
      "Il notait xy l'intersection de deux classes et 1 l'univers.", source=USU),
]}
