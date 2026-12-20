"""Assemble the 2022 proposal system: _parts/part{1..5}.json (+ final.json), cross-Part LINKS,
Spanish text (es_*.json) and review flags (flags.json) -> ../propuesta-ethica.json."""
import json
from pathlib import Path

HERE = Path(__file__).parent
els = []
for n in ["part1", "part2", "part3", "part4", "part5", "final"]:
    p = HERE / f"{n}.json"
    if p.is_file():
        els += json.loads(p.read_text(encoding="utf-8"))

# Cross-Part links (a later Part resting on an earlier one). id -> (parents to add,
# English sentence, Spanish sentence); each sentence cites exactly the added ids.
LINKS = {
    "III.P3": [
        [
            "II.P7"
        ],
        "Equality of the vote is a case of substantive equality (II.P7).",
        "La igualdad del voto es un caso de la igualdad sustantiva (II.P7)."
    ],
    "III.P5": [
        [
            "II.P1"
        ],
        "Reserved seats give political form to the collective rights of the indigenous peoples (II.P1).",
        "Los escaños reservados dan forma política a los derechos colectivos de los pueblos indígenas (II.P1)."
    ],
    "III.P14": [
        [
            "II.P4"
        ],
        "Among them are the laws that fund the progressive realization of rights (II.P4).",
        "Entre ellas están las leyes que financian la realización progresiva de los derechos (II.P4)."
    ],
    "III.P19": [
        [
            "II.P39"
        ],
        "It funds the public systems through which the social rights are delivered (II.P39).",
        "Financia los sistemas públicos a través de los cuales se prestan los derechos sociales (II.P39)."
    ],
    "III.P33": [
        [
            "II.D1"
        ],
        "What is suspended or limited are the fundamental rights (II.D1).",
        "Lo que se suspende o limita son los derechos fundamentales (II.D1)."
    ],
    "III.P36": [
        [
            "II.P35"
        ],
        "The action of tutela remains available against each measure (II.P35).",
        "Contra cada medida sigue disponible la acción de tutela (II.P35)."
    ],
    "III.P37": [
        [
            "II.P37"
        ],
        "The Defensoría del Pueblo also monitors them (II.P37).",
        "La Defensoría del Pueblo también las vigila (II.P37)."
    ],
    "IV.P2": [
        [
            "II.P14"
        ],
        "It completes the freedom of expression and information (II.P14).",
        "Completa la libertad de expresión e información (II.P14)."
    ],
    "IV.P7": [
        [
            "III.D4",
            "III.D8"
        ],
        "The Legislative Power (III.D4) and the President (III.D8) are thereby excluded from judging.",
        "Quedan así excluidos de juzgar el Poder Legislativo (III.D4) y el Presidente (III.D8)."
    ],
    "IV.P8": [
        [
            "II.P2"
        ],
        "Among the rights to be safeguarded are those of nature (II.P2).",
        "Entre los derechos que debe resguardar están los de la naturaleza (II.P2)."
    ],
    "IV.P9": [
        [
            "II.P9"
        ],
        "It follows from the self-determination of the indigenous peoples (II.P9).",
        "Se sigue de la libre determinación de los pueblos indígenas (II.P9)."
    ],
    "IV.P19": [
        [
            "III.P3"
        ],
        "It safeguards the suffrage (III.P3).",
        "Resguarda el sufragio (III.P3)."
    ],
    "IV.P21": [
        [
            "III.P27"
        ],
        "The decrees it reviews are those the President issues (III.P27).",
        "Los decretos que revisa son los que dicta el Presidente (III.P27)."
    ],
    "IV.P23": [
        [
            "III.P19"
        ],
        "It keeps the budget (III.P19) from being financed by issuing money.",
        "Resguarda que el presupuesto (III.P19) no se financie con emisión."
    ],
    "IV.P24": [
        [
            "II.P17"
        ],
        "Its exclusive direction is bounded by the reasonable and just process (II.P17).",
        "Su dirección exclusiva está acotada por el proceso razonable y justo (II.P17)."
    ],
    "IV.P26": [
        [
            "II.P17"
        ],
        "Without a defence there is no reasonable and just process (II.P17).",
        "Sin defensa no hay proceso razonable y justo (II.P17)."
    ],
    "IV.P29": [
        [
            "II.P38"
        ],
        "It enforces that every right is also a limit on the legislator (II.P38).",
        "Hace valer que todo derecho es también un límite para el legislador (II.P38)."
    ],
    "IV.P33": [
        [
            "III.P17"
        ],
        "Among them are the disputes between the two chambers over laws of regional agreement (III.P17).",
        "Entre ellos están las controversias entre ambas cámaras sobre las leyes de acuerdo regional (III.P17)."
    ],
    "IV.P35": [
        [
            "III.P20"
        ],
        "The Government, in turn, is overseen by the Congress of Deputies (III.P20).",
        "El Gobierno, a su vez, es fiscalizado por el Congreso de Diputadas y Diputados (III.P20)."
    ],
    "V.P1": [
        [
            "II.P2"
        ],
        "Nature is also a holder of rights in the chapter on fundamental rights (II.P2).",
        "La naturaleza es también titular de derechos en el capítulo de derechos fundamentales (II.P2)."
    ],
    "V.P4": [
        [
            "II.D7"
        ],
        "These are the inappropriable things of the property clause (II.D7).",
        "Son las cosas inapropiables de la cláusula de propiedad (II.D7)."
    ],
    "V.P6": [
        [
            "II.P29"
        ],
        "It is the condition of the human right to water (II.P29).",
        "Es la condición del derecho humano al agua (II.P29)."
    ],
    "V.P10": [
        [
            "II.P37"
        ],
        "It parallels the Defensoría del Pueblo (II.P37).",
        "Es paralela a la Defensoría del Pueblo (II.P37)."
    ],
    "V.P14": [
        [
            "II.P10"
        ],
        "For the indigenous peoples this includes prior consultation (II.P10).",
        "Para los pueblos indígenas esto incluye la consulta previa (II.P10)."
    ],
    "V.P16": [
        [
            "III.D6"
        ],
        "Regional interests reach national law through the laws of regional agreement (III.D6).",
        "Los intereses regionales llegan a la ley nacional por las leyes de acuerdo regional (III.D6)."
    ],
    "V.P21": [
        [
            "II.P7"
        ],
        "It is substantive equality applied to the territory (II.P7).",
        "Es la igualdad sustantiva aplicada al territorio (II.P7)."
    ],
    "V.P23": [
        [
            "III.D8"
        ],
        "It is a power of the President of the Republic (III.D8).",
        "Es una atribución del Presidente de la República (III.D8)."
    ],
    "V.P26": [
        [
            "III.P38"
        ],
        "It is the military side of the rule that no emergency creates power outside the Constitution (III.P38).",
        "Es el lado militar de la regla de que ninguna emergencia crea poder fuera de la Constitución (III.P38)."
    ],
    "V.P28": [
        [
            "III.P15"
        ],
        "Reform starts as legislation starts (III.P15).",
        "La reforma comienza como comienza la ley (III.P15)."
    ],
    "V.P30": [
        [
            "III.P7"
        ],
        "It is the constitutional counterpart of the popular initiative of law (III.P7).",
        "Es la contraparte constitucional de la iniciativa popular de ley (III.P7)."
    ]
}


def link(e, es):
    if e["id"] not in LINKS:
        return
    ps, s_en, s_es = LINKS[e["id"]]
    e["parent"] = (e["parent"] or []) + [p for p in ps if p not in (e["parent"] or [])]
    for obj, s in ((e, s_en), (es.get(e["id"]), s_es)):
        if obj is None:
            continue
        pr = obj["proof"]
        obj["proof"] = pr.replace(" Q.E.D.", f" {s} Q.E.D.") if " Q.E.D." in pr else f"{pr} {s}"


ES = {}
for p in sorted(HERE.glob("es_*.json")):
    ES.update(json.loads(p.read_text(encoding="utf-8")))
FLAGS = json.loads((HERE / "flags.json").read_text(encoding="utf-8")) if (HERE / "flags.json").is_file() else {}
for e in els:
    link(e, ES)
    if e["id"] in ES:
        e["i18n"] = {"es": {k: v for k, v in ES[e["id"]].items() if k in ("statement", "proof", "scholium")}}
    if e["id"] in FLAGS:
        e["flag"] = FLAGS[e["id"]]
missing = [e["id"] for e in els if e["id"] not in ES]
if missing:
    print(f"warning: {len(missing)} elements have no Spanish text: {missing[:8]}")

data = {
    "metadata": {
        "title": "Propositio Constitutionis MMXXII · Ordine Geometrico Demonstrata",
        "subtitle": "The 2022 proposal for a new Constitution of Chile, set out in the geometric order",
        "source": "Propuesta de Constitución Política de la República de Chile, Convención Constitucional, 4 de julio de 2022 (rechazada en el plebiscito del 4 de septiembre de 2022)",
        "source_text": "propuesta.txt",
        "source_label": "In the proposal",
        "languages": ["en", "es"],
        "default_language": "es",
        "method": "Same method as the current Constitution's system (../constitucion-ethica.json) and the 2023 proposal (../propuesta 2023/propuesta-ethica.json). Every statement is grounded in a short verbatim quote from the proposal (`source`, with its article in `ref`). The text decrees rather than argues, so the `parent` links are a reconstruction: the demonstrations make explicit which foundations, rights and organs each provision presupposes or serves. Red marks elements that are weakly supported (dashed ring) or part of a contradiction or tension in the text (solid ring).",
        "parts": {
            "I": {"label": "Part I", "subtitle": "Of the General Principles"},
            "II": {"label": "Part II", "subtitle": "Of Fundamental Rights and Guarantees"},
            "III": {"label": "Part III", "subtitle": "Of Participation, Legislature and Executive"},
            "IV": {"label": "Part IV", "subtitle": "Of Good Government, Justice and the Autonomous Organs"},
            "V": {"label": "Part V", "subtitle": "Of Nature, Territory, Force and Change"},
        },
        "i18n": {"es": {
            "subtitle": "La propuesta de nueva Constitución de 2022, expuesta en orden geométrico",
            "source_label": "En la propuesta",
            "method": "El mismo método aplicado a la Constitución vigente (../constitucion-ethica.json) y a la propuesta de 2023. Cada enunciado se funda en una breve cita textual de la propuesta (con su artículo). El texto dispone, no argumenta: por eso los vínculos de dependencia son una reconstrucción. Las demostraciones hacen explícito qué fundamentos, qué derechos y qué órganos presupone o sirve cada disposición. En rojo se marcan los elementos débilmente fundados (anillo punteado) y los que forman parte de una contradicción o tensión en el texto (anillo continuo).",
            "parts": {
                "I": {"label": "Parte I", "subtitle": "De los principios y disposiciones generales"},
                "II": {"label": "Parte II", "subtitle": "De los derechos fundamentales y garantías"},
                "III": {"label": "Parte III", "subtitle": "De la participación, el poder legislativo y el ejecutivo"},
                "IV": {"label": "Parte IV", "subtitle": "Del buen gobierno, la justicia y los órganos autónomos"},
                "V": {"label": "Parte V", "subtitle": "De la naturaleza, el territorio, la fuerza y el cambio"},
            },
        }},
    },
    "elements": els,
}
out = HERE.parent / "propuesta-ethica.json"
out.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(els)} elements -> {out}")
