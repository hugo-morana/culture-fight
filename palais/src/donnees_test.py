"""Données de test du palais (pour l'aperçu hors de l'app) : lues dans Catalogue.swift.
Dans l'app, les données viennent du catalogue lui-même (PalaisView), dans le même format."""
import re, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
src = (ROOT / "CultureFight.swiftpm/Moteur/Catalogue.swift").read_text(encoding="utf-8")
specs = {}
for m in re.finditer(r'static let (\w+) = Specialite\(id: "([^"]+)", nom: "([^"]+)",\s*famille: "([^"]+)", domaine: "([^"]+)"\)', src):
    specs[m.group(1)] = (m.group(3), m.group(4), m.group(5))
out, vus = [], set()
# Chaque appel : du début « id: » jusqu'à la fin des champs utiles.
for m in re.finditer(r'(aFiche|aGenerateur|ModeleCombattant)\(\s*id: "([^"]+)", nom: "([^"]+)", style: "([^"]+)"(.*?)(?:apparence:)', src, re.S):
    kind, cid, nom, style, reste = m.groups()
    if cid in vus: continue
    rar = re.search(r'rarete: \.(\w+)', reste)
    s = re.search(r'specialite: "([^"]+)", famille: "([^"]+)", domaine: "([^"]+)"', reste)
    if s: spe, fam, dom = s.groups()
    else:
        c = re.search(r'specialite: (\w+)', reste)
        if not c or c.group(1) not in specs: continue
        spe, fam, dom = specs[c.group(1)]
    vus.add(cid)
    out.append({"id": cid, "nom": nom, "style": style, "spe": spe, "fam": fam, "dom": dom,
                "rar": {"rare": "Rare", "epique": "Épique", "legendaire": "Légendaire"}.get(rar.group(1) if rar else "", "Commun")})
pathlib.Path(__file__).with_name("donnees_test.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
print(len(out), "combattants")
