"""One-off: derive assemble.py and BRIEF.md for the 2022 proposal from the 2023 ones."""
from pathlib import Path

dst = Path(__file__).parent
src = dst.parent.parent / "propuesta 2023" / "_parts"

a = (src / "assemble.py").read_text(encoding="utf-8")
i = a.index("LINKS = {")
j = a.index("\n}\n", i) + 3
a = a[:i] + "LINKS = {}\n" + a[j:]
rep = {
    "Assemble the 2023 proposal system": "Assemble the 2022 proposal system",
    "Propositio Constitutionis MMXXIII": "Propositio Constitutionis MMXXII",
    "The 2023 proposal for a new Constitution of Chile": "The 2022 proposal for a new Constitution of Chile",
    "Propuesta de Constitución Política de la República de Chile, Consejo Constitucional, 7 de noviembre de 2023 (rechazada en el plebiscito del 17 de diciembre de 2023)":
        "Propuesta de Constitución Política de la República de Chile, Convención Constitucional, 4 de julio de 2022 (rechazada en el plebiscito del 4 de septiembre de 2022)",
    "La propuesta de nueva Constitución de 2023": "La propuesta de nueva Constitución de 2022",
    "Same method as the current Constitution's system in ../constitucion-ethica.json.":
        "Same method as the current Constitution's system (../constitucion-ethica.json) and the 2023 proposal (../propuesta 2023/propuesta-ethica.json).",
    "El mismo método aplicado a la Constitución vigente (../constitucion-ethica.json).":
        "El mismo método aplicado a la Constitución vigente (../constitucion-ethica.json) y a la propuesta de 2023.",
    '"Of the Foundations of the Constitutional Order"': '"Of the General Principles"',
    '"De los fundamentos del orden constitucional"': '"De los principios y disposiciones generales"',
    '"Of Rights, Freedoms and Duties"': '"Of Fundamental Rights and Guarantees"',
    '"De los derechos, libertades y deberes"': '"De los derechos fundamentales y garantías"',
    '"Of Representation, Congress and Government"': '"Of Participation, Legislature and Executive"',
    '"De la representación, el Congreso y el Gobierno"': '"De la participación, el poder legislativo y el ejecutivo"',
    '"Of the Courts and the Autonomous Organs"': '"Of Good Government, Justice and the Autonomous Organs"',
    '"De los tribunales y los órganos autónomos"': '"Del buen gobierno, la justicia y los órganos autónomos"',
    '"Of Force, Territory, Environment and Change"': '"Of Nature, Territory, Force and Change"',
    '"De la fuerza, el territorio, el ambiente y el cambio"': '"De la naturaleza, el territorio, la fuerza y el cambio"',
}
for k, v in rep.items():
    assert a.count(k) == 1, k
    a = a.replace(k, v)
(dst / "assemble.py").write_text(a, encoding="utf-8")

b = (src / "BRIEF.md").read_text(encoding="utf-8")
b = b.replace("**2023 proposal for a new Chilean Constitution** (Consejo Constitucional; rejected in the\n17 December 2023 plebiscite)",
              "**2022 proposal for a new Chilean Constitution** (Convención Constitucional; rejected in the\n4 September 2022 plebiscite)")
assert "2022 proposal" in b
b = b.replace("propuesta 2023", "propuesta 2022")
b += ("\n## Comparisons\n\nTwo finished systems can be compared against yours, the current Constitution "
      "(`C:\\code\\knowledge_structures\\chile-constitution\\constitucion-ethica.json`) and the 2023 proposal "
      "(`C:\\code\\knowledge_structures\\chile-constitution\\propuesta 2023\\propuesta-ethica.json`). "
      "Scholia may compare against either where the 2022 text clearly differs.\n\n"
      "The 2022 PDF repeats a running chapter header on every page (e.g. "
      "\"CAPÍTULO II – DERECHOS FUNDAMENTALES Y GARANTÍAS\") and page numbers. Keep quotes clear of them.\n")
(dst / "BRIEF.md").write_text(b, encoding="utf-8")
print("ok")
