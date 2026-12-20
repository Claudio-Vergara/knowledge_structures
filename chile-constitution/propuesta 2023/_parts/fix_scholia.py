"""One-off: corrections from the independent review (errors in our notes, not flags)."""
import json
from pathlib import Path

HERE = Path(__file__).parent


def sub(path, old, new):
    p = HERE / path
    s = p.read_text(encoding="utf-8")
    assert s.count(old) == 1, (path, old[:60], s.count(old))
    p.write_text(s.replace(old, new), encoding="utf-8")


def es_sub(id, old, new):
    for p in HERE.glob("es_*.json"):
        d = json.loads(p.read_text(encoding="utf-8"))
        if id in d:
            sc = d[id]["scholium"]
            assert sc.count(old) == 1, (id, old[:60])
            d[id]["scholium"] = sc.replace(old, new)
            p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
            return
    raise KeyError(id)


# 1. V.P5 and 2. V.P2: the critical-infrastructure clause is Art. 113, not 112.
sub("make_part5.py", "yet Art. 112 N° 2 places", "yet Art. 113 N° 2 places")
es_sub("V.P5", "el art. 112 N° 2 pone", "el art. 113 N° 2 pone")
sub("make_part5.py", "Art. 100 r) and Art. 112 let", "Art. 100 r) and Art. 113 let")
es_sub("V.P2", "el art. 112 permiten", "el art. 113 permiten")

# 3. II.P36: the parents' choice of school keeps protection through freedom of teaching.
sub("make_part2.py",
    "the ownership of pension savings (N° 28 b)), the choice of health system (N° 22 b)) and the parents' choice of school (N° 23 b)) without the ordinary action, because they sit inside the excluded numbers.",
    "the ownership of pension savings (N° 28 b)) and the choice of health system (N° 22 b)) without the ordinary action, because they sit inside the excluded numbers. (The parents' choice of school is also guaranteed by freedom of teaching, N° 24 b), which is not excluded.)")
es_sub("II.P36",
       "la propiedad sobre los ahorros previsionales (N° 28 b)), la elección del sistema de salud (N° 22 b)) y la elección de establecimiento por los padres (N° 23 b)), porque están dentro de los numerales excluidos.",
       "la propiedad sobre los ahorros previsionales (N° 28 b)) y la elección del sistema de salud (N° 22 b)), porque están dentro de los numerales excluidos. (La elección de establecimiento por los padres queda además garantizada por la libertad de enseñanza, N° 24 b), que no está excluida.)")

# 4. IV.P10: a request may be filed after publication (Art. 172 a)).
sub("make_part4.py",
    "A provision of a bill that never became law cannot be repealed, and Art. 173 N° 2 says instead that such provisions 'cannot become law'.",
    "Since a request may be filed even after publication (Art. 172 a)), 'repealed' fits a law already published; for a bill not yet published it clashes with Art. 173 N° 2, which says such provisions 'cannot become law'.")
es_sub("IV.P10",
       'Un precepto de un proyecto que nunca llegó a ser ley no puede derogarse, y el art. 173 N° 2 dice en cambio que tales preceptos "no podrán convertirse en ley".',
       'Como el requerimiento puede presentarse aun después de publicada la ley (art. 172 a)), "derogado" calza con una ley ya publicada; para un proyecto aún no publicado choca con el art. 173 N° 2, que dice que tales preceptos "no podrán convertirse en ley".')

# 5. II.P38: the duty to vote is qualified "de conformidad con la Constitución y la ley".
sub("make_part2.py",
    "There is an inconsistency: the duty to vote falls on 'los habitantes de la República', while only citizens, and foreigners with five years' residence, may vote (Arts. 19 and 21).",
    "The duty to vote falls on 'los habitantes de la República', but only 'de conformidad con la Constitución y la ley', which confines it to those entitled to vote: citizens, and foreigners with definitive residence of more than five years (Arts. 19 and 21).")
es_sub("II.P38",
       "Hay una inconsistencia: el deber de votar recae sobre «los habitantes de la República», mientras que solo pueden votar los ciudadanos y los extranjeros avecindados por más de cinco años (artículos 19 y 21).",
       "El deber de votar recae sobre «los habitantes de la República», pero solo «de conformidad con la Constitución y la ley», lo que lo limita a quienes pueden votar: los ciudadanos y los extranjeros con residencia definitiva de más de cinco años (artículos 19 y 21).")

# 6. V.P31 quotes Art. 6 N° 1.
sub("final.json", '"ref": "Art. 3"', '"ref": "Art. 6 N° 1"')

# The IV.P10 cross-link sentence overstated: preventive review is not limited to special-quorum laws.
sub("assemble.py", "The laws so reviewed are those whose special quorums", "Among the laws so reviewed are those whose special quorums")
sub("assemble.py", "Las leyes así revisadas son las que, por sus quórums especiales,", "Entre las leyes así revisadas están las que, por sus quórums especiales,")
print("ok")
