"""Régénère le palais des combattants à partir du gabarit.

Usage : python3 palais/src/build.py
- CultureFight.swiftpm/Resources/palais.html : page embarquée dans l'app (données injectées par PalaisView)
- Three.js r128 est déjà dans CultureFight.swiftpm/Resources/three.min.js (npm pack three@0.128.0)
- palais/apercu.html : aperçu avec les données de test (python3 palais/src/donnees_test.py)
"""
import json, pathlib, shutil
ICI = pathlib.Path(__file__).resolve().parent
ROOT = ICI.parents[1]
RES = ROOT / "CultureFight.swiftpm/Resources"
tpl = (ICI / "template.html").read_text(encoding="utf-8")
tete = ('<!doctype html><html lang="fr"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover,user-scalable=no">'
        '<meta name="theme-color" content="#0b1028">'
        '<style>:root{color-scheme:dark}body{margin:0}</style></head><body>')
fin = "</body></html>"
(RES / "palais.html").write_text(tete + tpl.replace("__DATA__", "[]") + fin, encoding="utf-8")
test = (ICI / "donnees_test.json").read_text(encoding="utf-8")
(ROOT / "palais/apercu.html").write_text(tete + tpl.replace("__DATA__", test) + fin, encoding="utf-8")
print("palais.html et apercu.html régénérés")
