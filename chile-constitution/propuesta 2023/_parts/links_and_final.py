"""One-off: writes LINKS into assemble.py and the culminating proposition V.P31 (final.json, es_final.json)."""
import json
from pathlib import Path

HERE = Path(__file__).parent
LINKS = {
    "III.P5": (["II.P38"], "It is also one of the duties of all persons (II.P38).", "Es, además, uno de los deberes de todas las personas (II.P38)."),
    "III.P7": (["II.P12"], "It marks the outer limit of the freedom of association (II.P12).", "Marca el límite exterior de la libertad de asociación (II.P12)."),
    "III.P25": (["II.P33"], "Through it the President also sets the pace at which the social rights are realized (II.P33).", "Por ella, el Presidente fija también el ritmo al que se realizan los derechos sociales (II.P33)."),
    "III.P34": (["II.D1"], "What the states of exception suspend or restrict are the fundamental rights and freedoms (II.D1).", "Lo que los estados de excepción suspenden o restringen son los derechos y libertades fundamentales (II.D1)."),
    "III.P37": (["II.P32"], "Even then, no right may be affected in its essence (II.P32).", "Aun entonces, ningún derecho puede ser afectado en su esencia (II.P32)."),
    "III.P38": (["II.P31"], "Yet only the law may limit fundamental rights (II.P31).", "Con todo, sólo la ley puede limitar los derechos fundamentales (II.P31)."),
    "III.P40": (["II.P6"], "It is a case of the general right of access to justice (II.P6).", "Es un caso del derecho general de acceso a la justicia (II.P6)."),
    "IV.P1": (["III.D3", "III.D5"], "Congress (III.D3) and the President (III.D5) are thereby excluded from judging.", "Quedan así excluidos de juzgar el Congreso (III.D3) y el Presidente (III.D5)."),
    "IV.P8": (["III.P19"], "The Senate's role mirrors its role as jury in the accusation (III.P19).", "El papel del Senado replica su papel de jurado en la acusación constitucional (III.P19)."),
    "IV.P10": (["III.P22"], "The laws so reviewed are those whose special quorums mark them as completing the Constitution (III.P22).", "Las leyes así revisadas son las que, por sus quórums especiales, completan la Constitución (III.P22)."),
    "IV.P11": (["II.P32"], "It is the concrete means by which the essence of the rights is protected against the legislature (II.P32).", "Es el medio concreto por el que se protege la esencia de los derechos frente al legislador (II.P32)."),
    "IV.P13": (["III.P7"], "It is the organ that applies the sanction the Constitution sets on such groups (III.P7).", "Es el órgano que aplica la sanción que la Constitución fija a esos grupos (III.P7)."),
    "IV.P16": (["II.P6"], "Its exclusive direction is bounded by due process (II.P6).", "Su dirección exclusiva está acotada por el debido proceso (II.P6)."),
    "IV.P17": (["II.P4"], "The guarantee of personal liberty (II.P4) requires that a judge authorize any measure that restricts it.", "La garantía de la libertad personal (II.P4) exige que un juez autorice toda medida que la restrinja."),
    "IV.P20": (["III.P15"], "Among its tasks is to decide the loss of seat for leaving the party (III.P15).", "Entre sus tareas está resolver la cesación en el cargo por renuncia al partido (III.P15)."),
    "IV.P23": (["III.P33", "III.P17"], "The decrees reviewed are those the Ministers must sign (III.P33), and the Chamber that receives the insistence is the one that oversees the Government (III.P17).", "Los decretos revisados son los que deben firmar los Ministros (III.P33), y la Cámara que recibe la insistencia es la que fiscaliza al Gobierno (III.P17)."),
    "IV.P24": (["III.P23"], "Decrees with force of law (III.P23) are the clearest case, since there the President legislates on delegated authority.", "Los decretos con fuerza de ley (III.P23) son el caso más claro, porque en ellos el Presidente legisla por delegación."),
    "IV.P26": (["III.P26"], "It keeps the budget (III.P26) from being financed by issuing money.", "Resguarda que el presupuesto (III.P26) no se financie con emisión."),
    "V.P2": (["III.P38"], "Critical infrastructure is protected by the President's decree (III.P38).", "La infraestructura crítica se protege por decreto del Presidente (III.P38)."),
    "V.P4": (["III.P32"], "The commanders are appointed and removed by the President, as the Ministers are (III.P32).", "Los comandantes son nombrados y removidos por el Presidente, como lo son los Ministros (III.P32)."),
    "V.P19": (["II.P14"], "It is the duty that corresponds to the right to a healthy environment (II.P14).", "Es el deber correlativo al derecho a vivir en un medio ambiente sano (II.P14)."),
    "V.P23": (["III.P9.C1", "III.P24"], "Unlike ordinary laws (III.P24), a reform cannot begin by citizen initiative (III.P9.C1).", "A diferencia de las leyes ordinarias (III.P24), una reforma no puede iniciarse por iniciativa ciudadana (III.P9.C1)."),
    "V.P24": (["III.P22"], "The quorum sits at the top of the ladder of quorums for laws (III.P22).", "El quórum se sitúa en lo alto de la escala de quórums de las leyes (III.P22)."),
    "V.P25": (["III.P27"], "This is the presidential veto (III.P27), adapted to constitutional reform.", "Es el veto presidencial (III.P27), adaptado a la reforma constitucional."),
    "V.P27": (["IV.P20"], "The vote is qualified by the electoral court (IV.P20).", "La votación es calificada por la justicia electoral (IV.P20)."),
}
a = HERE / "assemble.py"
s = a.read_text(encoding="utf-8")
assert "LINKS = {}" in s
s = s.replace("LINKS = {}", "LINKS = " + json.dumps(LINKS, ensure_ascii=False, indent=4))
a.write_text(s, encoding="utf-8")

fin = [{"id": "V.P31", "part": "V", "kind": "proposition", "number": 31, "ref": "Art. 3",
        "statement": "The institutional order of the proposal guarantees itself: rights are protected in their essence, the Government answers to Congress, constitutional disputes end in a Court whose rulings admit no appeal, the armed bodies obey the civil power, and the Constitution can be changed only by its own procedure.",
        "proof": "Every organ must guarantee the institutional order (I.P12). No right may be affected in its essence (II.P32). The Government answers to Congress by oversight and accusation (III.P43). The Constitutional Court's rulings are final (IV.P14). The armed bodies are subordinate to the civil power (V.P4). And the proposal governs its own change (V.P30). Each power is checked by another, and the last check is the Constitution itself. Q.E.D.",
        "parent": ["I.P12", "II.P32", "III.P43", "IV.P14", "V.P4", "V.P30"],
        "source": "garantizar el orden institucional de la República", "narrative": [],
        "scholium": "The counterpart of V.P29 in the current Constitution's system, built from the same six kinds of premise, so that the two systems can be compared."}]
(HERE / "final.json").write_text(json.dumps(fin, ensure_ascii=False, indent=1), encoding="utf-8")
es = {"V.P31": {
    "statement": "El orden institucional de la propuesta se garantiza a sí mismo: los derechos se protegen en su esencia, el Gobierno responde ante el Congreso, las controversias constitucionales terminan en un Tribunal cuyas sentencias no admiten recurso, los cuerpos armados obedecen al poder civil, y la Constitución sólo puede cambiarse por su propio procedimiento.",
    "proof": "Todo órgano debe garantizar el orden institucional (I.P12). Ningún derecho puede ser afectado en su esencia (II.P32). El Gobierno responde ante el Congreso por la fiscalización y la acusación (III.P43). Las sentencias del Tribunal Constitucional son definitivas (IV.P14). Los cuerpos armados están subordinados al poder civil (V.P4). Y la propuesta gobierna su propio cambio (V.P30). Cada poder es controlado por otro, y el último control es la Constitución misma. Q.E.D.",
    "scholium": "Contraparte de V.P29 en el sistema de la Constitución vigente, construida con los mismos seis tipos de premisa, para que ambos sistemas puedan compararse."}}
(HERE / "es_final.json").write_text(json.dumps(es, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok")
