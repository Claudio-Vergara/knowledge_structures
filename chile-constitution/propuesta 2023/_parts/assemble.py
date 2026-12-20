"""Assemble the 2023 proposal system: _parts/part{1..5}.json (+ final.json), cross-Part LINKS,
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
    "III.P5": [
        [
            "II.P38"
        ],
        "It is also one of the duties of all persons (II.P38).",
        "Es, además, uno de los deberes de todas las personas (II.P38)."
    ],
    "III.P7": [
        [
            "II.P12"
        ],
        "It marks the outer limit of the freedom of association (II.P12).",
        "Marca el límite exterior de la libertad de asociación (II.P12)."
    ],
    "III.P25": [
        [
            "II.P33"
        ],
        "Through it the President also sets the pace at which the social rights are realized (II.P33).",
        "Por ella, el Presidente fija también el ritmo al que se realizan los derechos sociales (II.P33)."
    ],
    "III.P34": [
        [
            "II.D1"
        ],
        "What the states of exception suspend or restrict are the fundamental rights and freedoms (II.D1).",
        "Lo que los estados de excepción suspenden o restringen son los derechos y libertades fundamentales (II.D1)."
    ],
    "III.P37": [
        [
            "II.P32"
        ],
        "Even then, no right may be affected in its essence (II.P32).",
        "Aun entonces, ningún derecho puede ser afectado en su esencia (II.P32)."
    ],
    "III.P38": [
        [
            "II.P31"
        ],
        "Yet only the law may limit fundamental rights (II.P31).",
        "Con todo, sólo la ley puede limitar los derechos fundamentales (II.P31)."
    ],
    "III.P40": [
        [
            "II.P6"
        ],
        "It is a case of the general right of access to justice (II.P6).",
        "Es un caso del derecho general de acceso a la justicia (II.P6)."
    ],
    "IV.P1": [
        [
            "III.D3",
            "III.D5"
        ],
        "Congress (III.D3) and the President (III.D5) are thereby excluded from judging.",
        "Quedan así excluidos de juzgar el Congreso (III.D3) y el Presidente (III.D5)."
    ],
    "IV.P8": [
        [
            "III.P19"
        ],
        "The Senate's role mirrors its role as jury in the accusation (III.P19).",
        "El papel del Senado replica su papel de jurado en la acusación constitucional (III.P19)."
    ],
    "IV.P10": [
        [
            "III.P22"
        ],
        "Among the laws so reviewed are those whose special quorums mark them as completing the Constitution (III.P22).",
        "Entre las leyes así revisadas están las que, por sus quórums especiales, completan la Constitución (III.P22)."
    ],
    "IV.P11": [
        [
            "II.P32"
        ],
        "It is the concrete means by which the essence of the rights is protected against the legislature (II.P32).",
        "Es el medio concreto por el que se protege la esencia de los derechos frente al legislador (II.P32)."
    ],
    "IV.P13": [
        [
            "III.P7"
        ],
        "It is the organ that applies the sanction the Constitution sets on such groups (III.P7).",
        "Es el órgano que aplica la sanción que la Constitución fija a esos grupos (III.P7)."
    ],
    "IV.P16": [
        [
            "II.P6"
        ],
        "Its exclusive direction is bounded by due process (II.P6).",
        "Su dirección exclusiva está acotada por el debido proceso (II.P6)."
    ],
    "IV.P17": [
        [
            "II.P4"
        ],
        "The guarantee of personal liberty (II.P4) requires that a judge authorize any measure that restricts it.",
        "La garantía de la libertad personal (II.P4) exige que un juez autorice toda medida que la restrinja."
    ],
    "IV.P20": [
        [
            "III.P15"
        ],
        "Among its tasks is to decide the loss of seat for leaving the party (III.P15).",
        "Entre sus tareas está resolver la cesación en el cargo por renuncia al partido (III.P15)."
    ],
    "IV.P23": [
        [
            "III.P33",
            "III.P17"
        ],
        "The decrees reviewed are those the Ministers must sign (III.P33), and the Chamber that receives the insistence is the one that oversees the Government (III.P17).",
        "Los decretos revisados son los que deben firmar los Ministros (III.P33), y la Cámara que recibe la insistencia es la que fiscaliza al Gobierno (III.P17)."
    ],
    "IV.P24": [
        [
            "III.P23"
        ],
        "Decrees with force of law (III.P23) are the clearest case, since there the President legislates on delegated authority.",
        "Los decretos con fuerza de ley (III.P23) son el caso más claro, porque en ellos el Presidente legisla por delegación."
    ],
    "IV.P26": [
        [
            "III.P26"
        ],
        "It keeps the budget (III.P26) from being financed by issuing money.",
        "Resguarda que el presupuesto (III.P26) no se financie con emisión."
    ],
    "V.P2": [
        [
            "III.P38"
        ],
        "Critical infrastructure is protected by the President's decree (III.P38).",
        "La infraestructura crítica se protege por decreto del Presidente (III.P38)."
    ],
    "V.P4": [
        [
            "III.P32"
        ],
        "The commanders are appointed and removed by the President, as the Ministers are (III.P32).",
        "Los comandantes son nombrados y removidos por el Presidente, como lo son los Ministros (III.P32)."
    ],
    "V.P19": [
        [
            "II.P14"
        ],
        "It is the duty that corresponds to the right to a healthy environment (II.P14).",
        "Es el deber correlativo al derecho a vivir en un medio ambiente sano (II.P14)."
    ],
    "V.P23": [
        [
            "III.P9.C1",
            "III.P24"
        ],
        "Unlike ordinary laws (III.P24), a reform cannot begin by citizen initiative (III.P9.C1).",
        "A diferencia de las leyes ordinarias (III.P24), una reforma no puede iniciarse por iniciativa ciudadana (III.P9.C1)."
    ],
    "V.P24": [
        [
            "III.P22"
        ],
        "The quorum sits at the top of the ladder of quorums for laws (III.P22).",
        "El quórum se sitúa en lo alto de la escala de quórums de las leyes (III.P22)."
    ],
    "V.P25": [
        [
            "III.P27"
        ],
        "This is the presidential veto (III.P27), adapted to constitutional reform.",
        "Es el veto presidencial (III.P27), adaptado a la reforma constitucional."
    ],
    "V.P27": [
        [
            "IV.P20"
        ],
        "The vote is qualified by the electoral court (IV.P20).",
        "La votación es calificada por la justicia electoral (IV.P20)."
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
        "title": "Propositio Constitutionis MMXXIII · Ordine Geometrico Demonstrata",
        "subtitle": "The 2023 proposal for a new Constitution of Chile, set out in the geometric order",
        "source": "Propuesta de Constitución Política de la República de Chile, Consejo Constitucional, 7 de noviembre de 2023 (rechazada en el plebiscito del 17 de diciembre de 2023)",
        "source_text": "propuesta.txt",
        "source_label": "In the proposal",
        "languages": ["en", "es"],
        "default_language": "es",
        "method": "Same method as the current Constitution's system in ../constitucion-ethica.json. Every statement is grounded in a short verbatim quote from the proposal (`source`, with its article in `ref`). The text decrees rather than argues, so the `parent` links are a reconstruction: the demonstrations make explicit which foundations, rights and organs each provision presupposes or serves. Red marks elements that are weakly supported (dashed ring) or part of a contradiction or tension in the text (solid ring).",
        "parts": {
            "I": {"label": "Part I", "subtitle": "Of the Foundations of the Constitutional Order"},
            "II": {"label": "Part II", "subtitle": "Of Rights, Freedoms and Duties"},
            "III": {"label": "Part III", "subtitle": "Of Representation, Congress and Government"},
            "IV": {"label": "Part IV", "subtitle": "Of the Courts and the Autonomous Organs"},
            "V": {"label": "Part V", "subtitle": "Of Force, Territory, Environment and Change"},
        },
        "i18n": {"es": {
            "subtitle": "La propuesta de nueva Constitución de 2023, expuesta en orden geométrico",
            "source_label": "En la propuesta",
            "method": "El mismo método aplicado a la Constitución vigente (../constitucion-ethica.json). Cada enunciado se funda en una breve cita textual de la propuesta (con su artículo). El texto dispone, no argumenta: por eso los vínculos de dependencia son una reconstrucción. Las demostraciones hacen explícito qué fundamentos, qué derechos y qué órganos presupone o sirve cada disposición. En rojo se marcan los elementos débilmente fundados (anillo punteado) y los que forman parte de una contradicción o tensión en el texto (anillo continuo).",
            "parts": {
                "I": {"label": "Parte I", "subtitle": "De los fundamentos del orden constitucional"},
                "II": {"label": "Parte II", "subtitle": "De los derechos, libertades y deberes"},
                "III": {"label": "Parte III", "subtitle": "De la representación, el Congreso y el Gobierno"},
                "IV": {"label": "Parte IV", "subtitle": "De los tribunales y los órganos autónomos"},
                "V": {"label": "Parte V", "subtitle": "De la fuerza, el territorio, el ambiente y el cambio"},
            },
        }},
    },
    "elements": els,
}
out = HERE.parent / "propuesta-ethica.json"
out.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(els)} elements -> {out}")
