"""Découpe la liste des combattants de Catalogue.swift en lots de fonctions.

Une seule grande liste littérale de plusieurs milliers de lignes rend la compilation optimisée
(Archive pour TestFlight) très lente. Ce script range les entrées en lots `lotN()` de taille
modérée et laisse la liste `recents` ouverte en fin de fichier, là où `_integrer.py` ajoute
les nouvelles vagues. À relancer après chaque intégration : python3 outils/decouper_catalogue.py
"""
import os, re

CHEMIN = os.path.join(os.path.dirname(__file__), "..", "CultureFight.swiftpm", "Moteur", "Catalogue.swift")
TAILLE = 60  # entrées par lot

src = open(CHEMIN, encoding="utf-8").read()
debut_bruts = src.index("    private static let bruts: [ModeleCombattant] =")
fin = src.rindex("    ]\n}")
tete = src[:debut_bruts]
corps = src[debut_bruts:fin]

# Récupère toutes les lignes d'entrées, qu'elles soient déjà dans des lots ou dans une liste unique.
lignes = []
for l in corps.split("\n"):
    if l.startswith("         "):
        lignes.append(l)
    elif l.startswith("        ") and l.strip() not in ("[", "]") and not l.strip().startswith(("let lots", "return lots")):
        lignes.append(l)
# Regroupe en entrées : une entrée commence par une ligne à 8 espaces suivie d'un caractère non blanc.
entrees, courante = [], []
for l in lignes:
    if re.match(r"^        \S", l):
        if courante:
            entrees.append(courante)
        courante = [l]
    else:
        courante.append(l)
if courante:
    entrees.append(courante)

# Les commentaires restent attachés à l'entrée qui suit.
blocs, attente = [], []
for e in entrees:
    if e[0].strip().startswith("//"):
        attente.extend(e)
    else:
        blocs.append(attente + e)
        attente = []
if attente:
    blocs.append(attente)

lots = [blocs[i:i + TAILLE] for i in range(0, len(blocs), TAILLE)]
noms = [f"lot{i + 1}" for i in range(len(lots))]
liste = ", ".join(n + "()" for n in noms)
sortie = [f"    private static let bruts: [ModeleCombattant] = {{\n        let lots: [[ModeleCombattant]] = [{liste}, recents]\n        return lots.flatMap {{ $0 }}\n    }}()\n"]
for n, lot in zip(noms, lots):
    sortie.append(f"    private static func {n}() -> [ModeleCombattant] {{\n        [\n")
    sortie.append("\n".join(l for b in lot for l in b) + "\n")
    sortie.append("        ]\n    }\n")
sortie.append("    private static let recents: [ModeleCombattant] = [\n")
open(CHEMIN, "w", encoding="utf-8").write(tete + "".join(sortie) + src[fin:])
print(f"{sum(len(l) for l in lots)} entrées réparties en {len(lots)} lots de {TAILLE} au plus.")
