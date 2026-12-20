"""One-off: writes LINKS into assemble.py and the culminating proposition V.P35 (final.json, es_final.json)."""
import json
from pathlib import Path

HERE = Path(__file__).parent
LINKS = {
    "III.P3": (["II.P7"], "Equality of the vote is a case of substantive equality (II.P7).", "La igualdad del voto es un caso de la igualdad sustantiva (II.P7)."),
    "III.P5": (["II.P1"], "Reserved seats give political form to the collective rights of the indigenous peoples (II.P1).", "Los escaños reservados dan forma política a los derechos colectivos de los pueblos indígenas (II.P1)."),
    "III.P14": (["II.P4"], "Among them are the laws that fund the progressive realization of rights (II.P4).", "Entre ellas están las leyes que financian la realización progresiva de los derechos (II.P4)."),
    "III.P19": (["II.P39"], "It funds the public systems through which the social rights are delivered (II.P39).", "Financia los sistemas públicos a través de los cuales se prestan los derechos sociales (II.P39)."),
    "III.P33": (["II.D1"], "What is suspended or limited are the fundamental rights (II.D1).", "Lo que se suspende o limita son los derechos fundamentales (II.D1)."),
    "III.P36": (["II.P35"], "The action of tutela remains available against each measure (II.P35).", "Contra cada medida sigue disponible la acción de tutela (II.P35)."),
    "III.P37": (["II.P37"], "The Defensoría del Pueblo also monitors them (II.P37).", "La Defensoría del Pueblo también las vigila (II.P37)."),
    "IV.P2": (["II.P14"], "It completes the freedom of expression and information (II.P14).", "Completa la libertad de expresión e información (II.P14)."),
    "IV.P7": (["III.D4", "III.D8"], "The Legislative Power (III.D4) and the President (III.D8) are thereby excluded from judging.", "Quedan así excluidos de juzgar el Poder Legislativo (III.D4) y el Presidente (III.D8)."),
    "IV.P8": (["II.P2"], "Among the rights to be safeguarded are those of nature (II.P2).", "Entre los derechos que debe resguardar están los de la naturaleza (II.P2)."),
    "IV.P9": (["II.P9"], "It follows from the self-determination of the indigenous peoples (II.P9).", "Se sigue de la libre determinación de los pueblos indígenas (II.P9)."),
    "IV.P19": (["III.P3"], "It safeguards the suffrage (III.P3).", "Resguarda el sufragio (III.P3)."),
    "IV.P21": (["III.P27"], "The decrees it reviews are those the President issues (III.P27).", "Los decretos que revisa son los que dicta el Presidente (III.P27)."),
    "IV.P23": (["III.P19"], "It keeps the budget (III.P19) from being financed by issuing money.", "Resguarda que el presupuesto (III.P19) no se financie con emisión."),
    "IV.P24": (["II.P17"], "Its exclusive direction is bounded by the reasonable and just process (II.P17).", "Su dirección exclusiva está acotada por el proceso razonable y justo (II.P17)."),
    "IV.P26": (["II.P17"], "Without a defence there is no reasonable and just process (II.P17).", "Sin defensa no hay proceso razonable y justo (II.P17)."),
    "IV.P29": (["II.P38"], "It enforces that every right is also a limit on the legislator (II.P38).", "Hace valer que todo derecho es también un límite para el legislador (II.P38)."),
    "IV.P33": (["III.P17"], "Among them are the disputes between the two chambers over laws of regional agreement (III.P17).", "Entre ellos están las controversias entre ambas cámaras sobre las leyes de acuerdo regional (III.P17)."),
    "IV.P35": (["III.P20"], "The Government, in turn, is overseen by the Congress of Deputies (III.P20).", "El Gobierno, a su vez, es fiscalizado por el Congreso de Diputadas y Diputados (III.P20)."),
    "V.P1": (["II.P2"], "Nature is also a holder of rights in the chapter on fundamental rights (II.P2).", "La naturaleza es también titular de derechos en el capítulo de derechos fundamentales (II.P2)."),
    "V.P4": (["II.D7"], "These are the inappropriable things of the property clause (II.D7).", "Son las cosas inapropiables de la cláusula de propiedad (II.D7)."),
    "V.P6": (["II.P29"], "It is the condition of the human right to water (II.P29).", "Es la condición del derecho humano al agua (II.P29)."),
    "V.P10": (["II.P37"], "It parallels the Defensoría del Pueblo (II.P37).", "Es paralela a la Defensoría del Pueblo (II.P37)."),
    "V.P14": (["II.P10"], "For the indigenous peoples this includes prior consultation (II.P10).", "Para los pueblos indígenas esto incluye la consulta previa (II.P10)."),
    "V.P16": (["III.D6"], "Regional interests reach national law through the laws of regional agreement (III.D6).", "Los intereses regionales llegan a la ley nacional por las leyes de acuerdo regional (III.D6)."),
    "V.P21": (["II.P7"], "It is substantive equality applied to the territory (II.P7).", "Es la igualdad sustantiva aplicada al territorio (II.P7)."),
    "V.P23": (["III.D8"], "It is a power of the President of the Republic (III.D8).", "Es una atribución del Presidente de la República (III.D8)."),
    "V.P26": (["III.P38"], "It is the military side of the rule that no emergency creates power outside the Constitution (III.P38).", "Es el lado militar de la regla de que ninguna emergencia crea poder fuera de la Constitución (III.P38)."),
    "V.P28": (["III.P15"], "Reform starts as legislation starts (III.P15).", "La reforma comienza como comienza la ley (III.P15)."),
    "V.P30": (["III.P7"], "It is the constitutional counterpart of the popular initiative of law (III.P7).", "Es la contraparte constitucional de la iniciativa popular de ley (III.P7)."),
}
a = HERE / "assemble.py"
s = a.read_text(encoding="utf-8")
assert "LINKS = {}" in s
s = s.replace("LINKS = {}", "LINKS = " + json.dumps(LINKS, ensure_ascii=False, indent=4))
a.write_text(s, encoding="utf-8")

fin = [{"id": "V.P35", "part": "V", "kind": "proposition", "number": 35, "ref": "Art. 16 N° 1",
        "statement": "The institutional order of the proposal guarantees itself: rights bind the legislator and can be enforced in court, the Government answers to the Congress of Deputies, constitutional disputes end in a Court whose rulings admit no appeal, force obeys the civil power, and the Constitution can be changed only by its own procedures.",
        "proof": "The State is founded on constitutional supremacy (I.P21). Every right is a limit, a duty and a claim (II.P38). Sovereignty flows through channels that check one another, the Government among them overseen by the Congress (III.P39). The Constitutional Court's rulings expel provisions and admit no appeal (IV.P32). Force remains a civil instrument (V.P27). And the proposal governs its own change (V.P34). Each power is checked by another, and the last check is the Constitution itself. Q.E.D.",
        "parent": ["I.P21", "II.P38", "III.P39", "IV.P32", "V.P27", "V.P34"],
        "source": "El Estado se funda en el principio de supremacía constitucional", "narrative": [],
        "scholium": "The counterpart of V.P29 in the current Constitution's system and of V.P31 in the 2023 proposal's, built from the same six kinds of premise so that the three systems can be compared. The 2022 text has no clause on guaranteeing 'el orden institucional'; its supremacy clause (Art. 16) plays that role."}]
(HERE / "final.json").write_text(json.dumps(fin, ensure_ascii=False, indent=1), encoding="utf-8")
es = {"V.P35": {
    "statement": "El orden institucional de la propuesta se garantiza a sí mismo: los derechos obligan al legislador y pueden exigirse ante los tribunales, el Gobierno responde ante el Congreso de Diputadas y Diputados, las controversias constitucionales terminan en una Corte cuyas sentencias no admiten recurso, la fuerza obedece al poder civil, y la Constitución sólo puede cambiarse por sus propios procedimientos.",
    "proof": "El Estado se funda en la supremacía constitucional (I.P21). Todo derecho es a la vez límite, deber y exigencia (II.P38). La soberanía fluye por cauces que se controlan entre sí, entre ellos el Gobierno fiscalizado por el Congreso (III.P39). Las sentencias de la Corte Constitucional expulsan preceptos y no admiten recurso (IV.P32). La fuerza sigue siendo un instrumento civil (V.P27). Y la propuesta gobierna su propio cambio (V.P34). Cada poder es controlado por otro, y el último control es la Constitución misma. Q.E.D.",
    "scholium": "Contraparte de V.P29 en el sistema de la Constitución vigente y de V.P31 en el de la propuesta de 2023, construida con los mismos seis tipos de premisa para que los tres sistemas puedan compararse. El texto de 2022 no tiene una cláusula sobre garantizar «el orden institucional»; su cláusula de supremacía (art. 16) cumple ese papel."}}
(HERE / "es_final.json").write_text(json.dumps(es, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok")
