"""Assemble _parts/part{1..5}.json (+ optional final.json) into constitucion-ethica.json."""
import json
from pathlib import Path

HERE = Path(__file__).parent
els = []
for n in ["part1", "part2", "part3", "part4", "part5", "final"]:
    p = HERE / f"{n}.json"
    if p.is_file():
        els += json.loads(p.read_text(encoding="utf-8"))

# Cross-Part links. The Parts were drafted in parallel, each citing only Part I and itself;
# these entries add a later Part's dependence on an earlier one. Each sentence cites exactly
# the added ids and is inserted before the demonstration's "Q.E.D.".
LINKS = {
    "III.P10": (["II.D1"], "What may be affected is the catalogue of guarantees (II.D1), and nothing else."),
    "III.P14": (["II.P30"], "The remedy that remains open is chiefly the action of protection (II.P30)."),
    "III.P22": (["II.P16"], "This is the parliamentary counterpart of the sanction on anti-democratic parties and movements (II.P16)."),
    "III.P27": (["II.P21"], "Since taxes may be imposed only by law and must be equally distributed (II.P21), their initiative is reserved to the organ answerable for the whole budget."),
    "IV.P1": (["III.D1", "III.D3"], "The two political powers, the President (III.D1) and Congress (III.D3), are thereby excluded from judging."),
    "IV.P2": (["II.P4"], "Otherwise the equal protection of the law in the exercise of rights (II.P4) would be empty."),
    "IV.P8": (["II.P8"], "The guarantee of personal liberty (II.P8) requires that a judge, not the prosecutor, authorize every such measure."),
    "IV.P11": (["III.P24"], "The laws so reviewed are those whose special quorums (III.P24) mark them as completing the Constitution."),
    "IV.P12": (["II.P29"], "It is the concrete means by which the essential content of the guarantees (II.P29) is protected against the legislature."),
    "IV.P14": (["II.P16"], "It is the organ that applies the sanction the Constitution sets on such groups (II.P16)."),
    "IV.P19": (["III.P6", "III.P19"], "The decrees reviewed are those the Ministers must sign (III.P6), and the Chamber that receives the insistence is the one that may accuse them (III.P19)."),
    "IV.P20": (["III.P25"], "Decrees with force of law (III.P25) are the clearest case, since there the President legislates on delegated authority."),
    "V.P1": (["II.P32"], "It is the institutional form of every Chilean's duty to defend the homeland (II.P32)."),
    "V.P2": (["III.P3"], "They are the instrument of the President's authority over public order at home (III.P3)."),
    "V.P3": (["III.P5"], "Their commanders are appointed and removed by the President, as the Ministers are (III.P5)."),
    "V.P14": (["IV.P17"], "Their elections are qualified by the electoral courts (IV.P17)."),
    "V.P16": (["III.P26"], "Reform starts as ordinary legislation starts (III.P26)."),
    "V.P17": (["III.D5"], "The quorum sits at the top of the ladder of quorums for laws (III.D5)."),
    "V.P18": (["III.P31"], "This is the presidential veto (III.P31), adapted to constitutional reform."),
    "V.P26": (["IV.D2"], "Among them were the autonomous organs (IV.D2) the present text already creates."),
}


def link(e):
    if e["id"] not in LINKS:
        return e
    ps, sentence = LINKS[e["id"]]
    e["parent"] = (e["parent"] or []) + [p for p in ps if p not in (e["parent"] or [])]
    pr = e["proof"]
    e["proof"] = pr.replace(" Q.E.D.", f" {sentence} Q.E.D.") if " Q.E.D." in pr else f"{pr} {sentence}"
    return e


els = [link(e) for e in els]

# Spanish text (es_*.json: id -> {statement, proof, scholium}) and review flags (flags.json).
ES = {}
for p in sorted(HERE.glob("es_*.json")):
    ES.update(json.loads(p.read_text(encoding="utf-8")))
FLAGS = json.loads((HERE / "flags.json").read_text(encoding="utf-8")) if (HERE / "flags.json").is_file() else {}
for e in els:
    if e["id"] in ES:
        e["i18n"] = {"es": {k: v for k, v in ES[e["id"]].items() if k in ("statement", "proof", "scholium")}}
    if e["id"] in FLAGS:
        e["flag"] = FLAGS[e["id"]]
missing = [e["id"] for e in els if e["id"] not in ES]
if ES and missing:
    print(f"warning: {len(missing)} elements have no Spanish text: {missing[:8]}…")

data = {
    "metadata": {
        "title": "Constitutio Chilensis · Ordine Geometrico Demonstrata",
        "subtitle": "The Political Constitution of the Republic of Chile, set out in the geometric order",
        "source": "Constitución Política de la República de Chile, texto refundido (DS 100, 2005), actualizado al 7 de octubre de 2025",
        "source_text": "constitucion.txt",
        "source_label": "In the Constitution",
        "languages": ["en", "es"],
        "default_language": "es",
        "i18n": {"es": {
            "subtitle": "La Constitución Política de la República de Chile, expuesta en orden geométrico",
            "source_label": "En la Constitución",
            "method": "Siguiendo el modelo de spinoza-ethics-visualization/ethics.json y de ../energy-2040. Cada enunciado se funda en una breve cita textual de la Constitución (con su artículo). La Constitución dispone, no argumenta: por eso los vínculos de dependencia son una reconstrucción. Las demostraciones hacen explícito qué bases de la institucionalidad, qué derechos y qué órganos presupone o sirve cada disposición. En rojo se marcan los elementos débilmente fundados (anillo punteado) y los que forman parte de una contradicción o tensión en el texto (anillo continuo).",
            "parts": {
                "I": {"label": "Parte I", "subtitle": "De las bases de la institucionalidad"},
                "II": {"label": "Parte II", "subtitle": "De los derechos y deberes"},
                "III": {"label": "Parte III", "subtitle": "Del Gobierno y el Congreso"},
                "IV": {"label": "Parte IV", "subtitle": "De los tribunales y los órganos autónomos"},
                "V": {"label": "Parte V", "subtitle": "De la fuerza, el territorio y la reforma"},
            },
        }},
        "method": "Modelled on spinoza-ethics-visualization/ethics.json and ../energy-2040. Every statement is grounded in a short verbatim quote from the constitutional text (`source`, with its article in `ref`). The Constitution decrees rather than argues, so the `parent` links are a reconstruction: the demonstrations make explicit which principles of the Bases de la Institucionalidad, which rights, and which organs each provision presupposes or serves. Red marks elements that are weakly supported (dashed ring) or part of a contradiction or tension in the text (solid ring).",
        "parts": {
            "I": {"label": "Part I", "subtitle": "Of the Foundations of the Institutional Order"},
            "II": {"label": "Part II", "subtitle": "Of Rights and Duties"},
            "III": {"label": "Part III", "subtitle": "Of Government and Congress"},
            "IV": {"label": "Part IV", "subtitle": "Of the Courts and the Autonomous Organs"},
            "V": {"label": "Part V", "subtitle": "Of Force, Territory and Reform"},
        },
    },
    "elements": els,
}
out = HERE.parent / "constitucion-ethica.json"
out.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(els)} elements -> {out}")
