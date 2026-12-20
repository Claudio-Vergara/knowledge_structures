"""Part V of the LGSE pilot: Of the Expert Panel, Penalties and Transition.

Títulos VI (Panel de Expertos), VII (Disposiciones Penales), VIII (Disposiciones varias, except Art. 225, which
Part I owns) and IX (Disposiciones transitorias). Writes lgse_V.json, es_V.json, verdicts_V.json, flags_V.json.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
D, A, P, C = "definition", "axiom", "proposition", "corollary"
els, es, verdicts, flags = [], {}, {}, {}


def E(id, kind, ref, st, src, parent=None, proof=None, sch=None, es_=None):
    num = int(''.join(c for c in id.split('.')[-1] if c.isdigit()))
    e = {"id": id, "part": "V", "kind": kind, "number": num, "ref": ref, "statement": st,
         "proof": proof, "parent": parent, "source": src, "narrative": []}
    if sch:
        e["scholium"] = sch
    els.append(e)
    st_es, pr_es, sch_es = es_
    d = {"statement": st_es, "proof": pr_es}
    if sch_es:
        d["scholium"] = sch_es
    es[id] = d


def V(id, verdict, against, note, note_es):
    verdicts[id] = {"verdict": verdict, "note": note, "note_es": note_es, "against": against}


# ---------------------------------------------------------------- Título VI: the Expert Panel
E("V.D1", D, "Art. 208°",
  "By the Expert Panel, I mean the body established by this law to whose dictamen are submitted the discrepancies the law names.",
  "Serán sometidas al dictamen del Panel de Expertos las discrepancias que se produzcan en",
  es_=("Por Panel de Expertos entiendo el órgano creado por esta ley a cuyo dictamen se someten las discrepancias que la ley señala.",
       None, None))
E("V.D2", D, "Art. 208°",
  "By a discrepancy, I mean a disagreement over a matter the energy laws expressly submit to the Panel, or between the Coordinator and the companies it coordinates over its internal procedures, instructions and other acts of coordination.",
  "discrepancias que se susciten entre el Coordinador y las empresas sujetas a su coordinación",
  es_=("Por discrepancia entiendo el desacuerdo sobre una materia que las leyes del sector energético someten expresamente al Panel, o entre el Coordinador y las empresas sujetas a su coordinación respecto de sus procedimientos internos, instrucciones y demás actos de coordinación.",
       None, None))
E("V.D3", D, "Art. 211°",
  "By the dictamen, I mean the Panel's reasoned decision on a discrepancy; all the material it received becomes public once the dictamen is notified.",
  "El dictamen será fundado y todos los antecedentes recibidos serán públicos desde la notificación del dictamen.",
  es_=("Por dictamen entiendo la decisión fundada del Panel sobre una discrepancia; todos los antecedentes recibidos son públicos desde su notificación.",
       None, None))
E("V.D4", D, "Art. 210°",
  "By the secretario abogado, I mean the lawyer, appointed by public contest like the members, who receives and certifies filings and examines their formal admissibility, limited to the time limits and to whether the matter is one the energy laws assign to the Panel.",
  "el cual se referirá exclusivamente al cumplimiento de los plazos fijados para cada discrepancia",
  es_=("Por secretario abogado entiendo el abogado, designado por concurso público como los integrantes, que recibe y certifica las presentaciones y efectúa su examen de admisibilidad formal, referido exclusivamente a los plazos y a si la materia es de aquellas que las leyes del sector entregan al Panel.",
       None, None))
E("V.A1", A, "Art. 208°",
  "Discrepancies over the matters this law and other energy laws expressly name, and those between the Coordinator and the coordinated companies over its acts, shall be submitted to the Panel's dictamen.",
  "relación con las materias que se señalen expresamente en la presente ley y en otras leyes en materia energética.",
  es_=("Serán sometidas al dictamen del Panel las discrepancias sobre las materias que esta ley y otras leyes en materia energética señalen expresamente, y las que se susciten entre el Coordinador y las empresas coordinadas respecto de sus actos.",
       None, None))
E("V.A2", A, "Art. 208°",
  "Electric companies may also, by common agreement, submit to the Panel their discrepancies with one another over the technical or economic application of the sector's regulation.",
  "Podrán, asimismo, someterse al dictamen del Panel de Expertos las discrepancias que las empresas eléctricas",
  es_=("Las empresas eléctricas podrán además someter de común acuerdo al Panel las discrepancias que tengan entre sí con motivo de la aplicación técnica o económica de la normativa del sector.",
       None, None),
  sch="This is the arbitral (voluntary) branch of the Panel's competence; the compulsory branch is V.A1.")
E("V.A3", A, "Art. 209°",
  "The Panel has seven members, five engineers or economists and two lawyers, of wide experience in the energy sector, selected by the Tribunal de Defensa de la Libre Competencia through a public contest on objective, transparent and non-discriminatory terms, named by resolution of the Ministry of Energy, for six-year terms renewed by halves every three years; it sits with five and decides by simple majority.",
  "público de antecedentes fundado en condiciones objetivas, transparentes y no discriminatorias",
  es_=("El Panel se integra por siete profesionales, cinco ingenieros o licenciados en ciencias económicas y dos abogados, de amplia trayectoria en el sector energético, designados por el Tribunal de Defensa de la Libre Competencia mediante concurso público fundado en condiciones objetivas, transparentes y no discriminatorias, nombrados por resolución del Ministerio de Energía, por seis años y con renovación parcial cada tres; sesiona con cinco y acuerda por simple mayoría.",
       None, None),
  sch="Art. 24° transitorio staggered the first appointments (three members for three years, one of them a lawyer, the rest for six) so that the partial renewal could begin.",
  )
es["V.A3"]["scholium"] = "El artículo 24° transitorio escalonó los primeros nombramientos (tres integrantes por tres años, uno de ellos abogado, y los demás por seis) para iniciar la renovación parcial."
E("V.A4", A, "Art. 209°",
  "Membership of the Panel is incompatible with being a public official and with any position in, or ownership of, electricity or gas companies or their groups, up to a year after the term ends; members must abstain on the grounds of Art. 12 of Law 19.880, and the parties may ask for their disqualification.",
  "Es incompatible la función de integrante del panel con la condición de funcionario público",
  es_=("La función de integrante del Panel es incompatible con la condición de funcionario público y con todo cargo en empresas eléctricas o de gas, o la propiedad de acciones o derechos en ellas o en sus matrices, filiales o coligadas, hasta un año después del término del período; los integrantes deben inhabilitarse por las causales del artículo 12 de la ley 19.880, y las partes pueden pedir su inhabilitación.",
       None, None))

E("V.P1", P, "Art. 209°",
  "The Panel is a permanent body whose members are chosen before and independently of any discrepancy, for fixed terms, under incompatibilities and grounds of disqualification: it is not a commission set up for the case.",
  "La renovación de los integrantes se efectuará parcialmente cada tres años.",
  ["V.D1", "V.A3", "V.A4", "CPR:II.P4"],
  "The Panel is created by law (V.D1); its members are selected by public contest for fixed, staggered terms (V.A3), so its composition precedes the disputes it will hear; incompatibilities and disqualification (V.A4) keep it apart from the interests in dispute. The Constitution forbids judgment by special commissions and requires the tribunal the law designates (CPR:II.P4); whatever the Panel's nature, it is not a special commission. Q.E.D.",
  es_=("El Panel es un órgano permanente cuyos integrantes se eligen antes de cualquier discrepancia e independientemente de ella, por períodos fijos, con incompatibilidades y causales de inhabilitación: no es una comisión creada para el caso.",
       "El Panel es creado por la ley (V.D1); sus integrantes se eligen por concurso público por períodos fijos y escalonados (V.A3), de modo que su composición antecede a las discrepancias que conocerá; las incompatibilidades e inhabilidades (V.A4) lo separan de los intereses en disputa. La Constitución prohíbe el juzgamiento por comisiones especiales y exige el tribunal que señale la ley (CPR:II.P4); cualquiera sea la naturaleza del Panel, no es una comisión especial. Q.E.D.",
       None))
V("V.P1", "compatible", ["CPR:II.P4"],
  "A permanent body fixed by law before the dispute satisfies the ban on special commissions in Art. 19 No. 3.",
  "Un órgano permanente fijado por la ley antes de la controversia satisface la prohibición de comisiones especiales del art. 19 N° 3.")

E("V.P2", P, "Art. 211°",
  "The procedure is contradictory and public: the discrepancy is filed in writing on the record as it stood when it arose; within three days the Panel notifies the parties, the Commission and the Superintendency and publishes it on its website; a public hearing with parties and interested persons is held no sooner than ten days after notice; and a reasoned dictamen issues within thirty days of the hearing.",
  "especial, debiendo establecer en ella un programa de trabajo que considerará una audiencia pública con las partes y los interesados",
  ["V.D2", "V.D3", "V.D4", "CPR:II.D3", "CPR:I.P8"],
  "A discrepancy (V.D2), once past the secretary's formal admissibility check (V.D4), is notified, heard in public and decided by a reasoned dictamen whose record becomes public (V.D3). Due process requires the legislator to secure a rational and just procedure (CPR:II.D3): notice, hearing and reasons are its core. The acts of State organs and their grounds are public (CPR:I.P8), and the Panel's file and hearing are. Q.E.D.",
  sch="The rule that the record cannot be added to, corrected or amended after the discrepancy arose narrows the parties' defence to the administrative file below; it is the price of a thirty-day decision.",
  es_=("El procedimiento es contradictorio y público: la discrepancia se presenta por escrito sobre los antecedentes existentes al surgir; dentro de tercero día el Panel la notifica a las partes, a la Comisión y a la Superintendencia y la publica en su sitio web; se celebra una audiencia pública con las partes y los interesados no antes de diez días desde la notificación; y el dictamen fundado se evacúa dentro de treinta días desde la audiencia.",
       "La discrepancia (V.D2), superado el examen de admisibilidad formal del secretario abogado (V.D4), se notifica, se oye en audiencia pública y se resuelve por un dictamen fundado cuyos antecedentes se hacen públicos (V.D3). El debido proceso exige al legislador asegurar un procedimiento racional y justo (CPR:II.D3): notificación, audiencia y fundamentación son su núcleo. Los actos de los órganos del Estado y sus fundamentos son públicos (CPR:I.P8), y lo son el expediente y la audiencia del Panel. Q.E.D.",
       "La regla de que los antecedentes no pueden adicionarse, rectificarse ni enmendarse después de surgida la discrepancia estrecha la defensa de las partes al expediente previo; es el precio de un dictamen en treinta días."))
V("V.P2", "compatible", ["CPR:II.D3", "CPR:I.P8"],
  "Notice, public hearing and a reasoned, published decision meet the rational and just procedure of Art. 19 No. 3 and the publicity of Art. 8.",
  "La notificación, la audiencia pública y una decisión fundada y pública cumplen el procedimiento racional y justo del art. 19 N° 3 y la publicidad del art. 8.")

E("V.P3", P, "Art. 211°",
  "The dictamen rules only on the points in discrepancy and must choose one or the other of the alternatives in dispute, without adopting intermediate values.",
  "debiendo optar por una u otra alternativa en discusión, sin que pueda adoptar valores intermedios",
  ["V.D3", "V.P2"],
  "The dictamen is a reasoned decision on a discrepancy (V.D3), reached on the closed record of a procedure that fixes each side's position before the hearing (V.P2). Since the positions are fixed, the decision is a choice between them. Q.E.D.",
  sch="This is final-offer ('baseball') arbitration: it pushes each party toward a reasonable position, since an extreme one is likely to lose outright.",
  es_=("El dictamen se pronuncia exclusivamente sobre los aspectos en discrepancia y debe optar por una u otra de las alternativas en discusión, sin adoptar valores intermedios.",
       "El dictamen es una decisión fundada sobre una discrepancia (V.D3), adoptada sobre los antecedentes cerrados de un procedimiento que fija la posición de cada parte antes de la audiencia (V.P2). Fijadas las posiciones, la decisión es una elección entre ellas. Q.E.D.",
       "Es un arbitraje de oferta final («béisbol»): empuja a cada parte a una posición razonable, pues una extrema probablemente pierda por completo."))

E("V.P4", P, "Art. 211°",
  "The dictamen binds everyone who took part as a party in the legal procedure from which the discrepancy arose; it does not, however, alter the general application and scope of the instruments it rules on.",
  "vinculante para todos los que participen, en calidad de partes, en el procedimiento legal",
  ["V.A1", "V.P3", "CPR:IV.D1", "CPR:IV.A1"],
  "The Panel's competence is compulsory over the matters the law names (V.A1), and it decides by choosing one party's position (V.P3); a binding choice between parties is what makes a dispute end. Jurisdiction is the power to hear causes, decide them and have the judgment carried out (CPR:IV.D1), and it belongs exclusively to the courts established by law (CPR:IV.A1). Either the Panel's binding dictamen is jurisdiction, and then the Panel must count as a court established by law, or it is not, and the binding force is that of an administrative act. Q.E.D.",
  sch="Art. 76 speaks of 'causas civiles y criminales'. One reading says regulatory discrepancies between companies and the Coordinator or the Commission are not civil causes, so the Panel is a technical administrative organ. Another says a body that decides a dispute between parties with binding effect exercises jurisdiction in the broad sense of Art. 19 No. 3 ('órgano que ejerza jurisdicción'), so it is a special court. Commentators and the courts have divided on the question (general knowledge, not verified against a source).",
  es_=("El dictamen es vinculante para todos los que participen como partes en el procedimiento legal en que se originó la discrepancia; con todo, no altera la aplicación y el alcance general de los instrumentos sobre los que se pronuncia.",
       "La competencia del Panel es obligatoria en las materias que la ley señala (V.A1), y decide optando por la posición de una de las partes (V.P3); una elección vinculante entre partes es lo que pone fin a la controversia. La jurisdicción es la facultad de conocer de las causas, resolverlas y hacer ejecutar lo juzgado (CPR:IV.D1), y pertenece exclusivamente a los tribunales establecidos por la ley (CPR:IV.A1). O el dictamen vinculante es jurisdicción, y entonces el Panel debe contarse entre los tribunales establecidos por la ley, o no lo es, y su fuerza obligatoria es la de un acto administrativo. Q.E.D.",
       "El art. 76 habla de «causas civiles y criminales». Una lectura sostiene que las discrepancias regulatorias entre empresas y el Coordinador o la Comisión no son causas civiles, de modo que el Panel es un órgano técnico administrativo. Otra sostiene que un órgano que resuelve con efecto vinculante una controversia entre partes ejerce jurisdicción en el sentido amplio del art. 19 N° 3 («órgano que ejerza jurisdicción»), de modo que es un tribunal especial. La doctrina y los tribunales se han dividido (conocimiento general, no verificado contra una fuente)."))
V("V.P4", "tension", ["CPR:IV.A1", "CPR:IV.D1"],
  "If the binding dictamen is jurisdiction, the Panel is compatible only as a 'court established by law' under Art. 76, with all that entails (superintendence, LOC quorum for courts' attributions); if it is not jurisdiction, it is an administrative act that binds without judicial review. The statute does not choose.",
  "Si el dictamen vinculante es jurisdicción, el Panel solo es compatible como «tribunal establecido por la ley» del art. 76, con lo que ello implica (superintendencia, quórum orgánico para las atribuciones de los tribunales); si no lo es, es un acto administrativo que obliga sin revisión judicial. La ley no elige.")

E("V.P4.C1", C, "Art. 211°",
  "Hence no recourse of any kind lies against the dictamen, jurisdictional or administrative, ordinary or extraordinary.",
  "no procederá ninguna clase de recursos, jurisdiccionales o administrativos, de naturaleza ordinaria o extraordinaria.",
  ["V.P4", "CPR:II.P30"],
  "A dictamen that binds the parties (V.P4) and admits no review is final the moment it is notified. But the action of protection lets anyone deprived, disturbed or threatened in a guarantee by an arbitrary or illegal act go to the Court of Appeals (CPR:II.P30), and a statute cannot take away a remedy the Constitution grants. So the exclusion reaches statutory recursos, and must be read as leaving the constitutional action standing. Q.E.D.",
  sch="The words 'ninguna clase de recursos … extraordinaria' are written broadly enough to reach the recurso de queja and, read literally, the recurso de protección. Protección is a constitutional 'acción', and practice has admitted it against dictámenes in some cases (general knowledge, not verified against a source).",
  es_=("Por tanto, contra el dictamen no procede ninguna clase de recursos, jurisdiccionales o administrativos, de naturaleza ordinaria o extraordinaria.",
       "Un dictamen que obliga a las partes (V.P4) y no admite revisión queda firme desde su notificación. Pero la acción de protección permite a quien sufre privación, perturbación o amenaza en una garantía por un acto arbitrario o ilegal ocurrir a la Corte de Apelaciones (CPR:II.P30), y una ley no puede suprimir un remedio que da la Constitución. La exclusión alcanza, entonces, a los recursos legales, y debe leerse dejando en pie la acción constitucional. Q.E.D.",
       "Las palabras «ninguna clase de recursos … extraordinaria» son lo bastante amplias para alcanzar el recurso de queja y, leídas literalmente, el recurso de protección. La protección es una «acción» constitucional, y la práctica la ha admitido contra dictámenes en algunos casos (conocimiento general, no verificado contra una fuente)."))
V("V.P4.C1", "tension", ["CPR:II.P30"],
  "Read narrowly (statutory recursos only), the exclusion leaves the Art. 20 action of protection standing and is compatible; read literally ('ninguna clase … extraordinaria'), it would bar a constitutional remedy no statute can remove.",
  "Leída en sentido estricto (solo recursos legales), la exclusión deja en pie la acción de protección del art. 20 y es compatible; leída literalmente («ninguna clase … extraordinaria»), impediría un remedio constitucional que ninguna ley puede suprimir.")

E("V.P5", P, "Art. 212°",
  "The members, the secretary and the staff of the Panel are not personnel of the State Administration, but the rules on administrative responsibility and probity of DFL 1/19.653 and the crimes of public employees in Title V of the Penal Code apply to them, the action belonging to the Subsecretaría de Energía or to the Ministerio Público.",
  "no tendrán carácter de personal de la Administración del Estado",
  ["V.A4", "CPR:I.D5"],
  "The incompatibilities already separate the members from the regulated interests (V.A4). Probity binds every holder of a public function (CPR:I.D5), and the Panel exercises one whether or not it is part of the Administration; so the statute extends probity and the public-employee offences to those who are not public employees. Q.E.D.",
  es_=("Los integrantes, el secretario abogado y el personal auxiliar del Panel no tienen el carácter de personal de la Administración del Estado, pero les son aplicables las normas sobre responsabilidad administrativa y probidad del DFL 1/19.653 y los delitos de los empleados públicos del Título V del Código Penal, correspondiendo la acción a la Subsecretaría de Energía o al Ministerio Público.",
       "Las incompatibilidades ya separan a los integrantes de los intereses regulados (V.A4). La probidad obliga a todo el que ejerce una función pública (CPR:I.D5), y el Panel ejerce una, forme o no parte de la Administración; por eso la ley extiende la probidad y los delitos funcionarios a quienes no son funcionarios. Q.E.D.",
       None))
V("V.P5", "compatible", ["CPR:I.D5"],
  "Extending probity and public-employee offences to the Panel applies the Art. 8 principle to whoever holds a public function.",
  "Extender la probidad y los delitos funcionarios al Panel aplica el principio del art. 8 a quien ejerce una función pública.")

E("V.P6", P, "Arts. 209°, 211°–212°",
  "The Panel stands outside both the judiciary and the Administration: it is selected by the Tribunal de Defensa de la Libre Competencia, named by ministerial resolution, its staff are not public employees, and the statute gives no channel, hierarchical or disciplinary, to the Supreme Court.",
  "El nombramiento de los integrantes así designados se efectuará mediante resolución del Ministerio de Energía.",
  ["V.A3", "V.P4", "V.P5", "CPR:IV.P6"],
  "Members are selected by the competition tribunal and named by the Ministry (V.A3); they are not Administration personnel (V.P5); and the dictamen binds the parties with no recourse (V.P4). The Supreme Court has directive, correctional and economic superintendence over all the courts of the nation, with three listed exceptions (CPR:IV.P6). If the Panel is a court, it falls under that superintendence, which the statute cannot exclude; if it is not, the superintendence does not reach it and nothing in the judiciary does. Q.E.D.",
  es_=("El Panel está fuera tanto del Poder Judicial como de la Administración: lo designa el Tribunal de Defensa de la Libre Competencia, lo nombra una resolución ministerial, su personal no es funcionario público y la ley no da cauce alguno, jerárquico ni disciplinario, hacia la Corte Suprema.",
       "Los integrantes son designados por el tribunal de la libre competencia y nombrados por el Ministerio (V.A3); no son personal de la Administración (V.P5); y el dictamen obliga a las partes sin recurso alguno (V.P4). La Corte Suprema tiene la superintendencia directiva, correccional y económica de todos los tribunales de la nación, con tres excepciones enumeradas (CPR:IV.P6). Si el Panel es un tribunal, queda bajo esa superintendencia, que la ley no puede excluir; si no lo es, la superintendencia no lo alcanza, y nada del Poder Judicial lo hace. Q.E.D.",
       None))
V("V.P6", "tension", ["CPR:IV.P6", "CPR:IV.A1"],
  "Art. 82's exceptions are closed (TC, TRICEL, regional electoral courts); if the Panel is a court, it is under Supreme Court superintendence despite Art. 211; if it is not, it decides binding disputes outside every court, which strains Art. 76.",
  "Las excepciones del art. 82 son cerradas (TC, TRICEL, tribunales electorales regionales); si el Panel es tribunal, queda bajo la superintendencia de la Corte Suprema pese al art. 211; si no lo es, resuelve controversias vinculantes fuera de todo tribunal, lo que tensiona el art. 76.")

E("V.P7", P, "Art. 211°",
  "Within ten days of notice, the Minister of Energy may, by reasoned resolution subject to toma de razón, declare a dictamen inapplicable when it concerns matters outside those of Art. 208.",
  "dictamen, declararlo inaplicable, en caso que se refiera a materias ajenas a las señaladas en el artículo 208°.",
  ["V.A1", "V.P4", "CPR:III.D2", "CPR:IV.P1", "CPR:I.P7", "CPR:IV.D5"],
  "The Panel's competence is limited to the matters of Art. 208 (V.A1), and its dictamen binds without recourse (V.P4). An act beyond conferred competence is null (CPR:I.P7), and the Comptroller's toma de razón (CPR:IV.D5) checks the Minister's resolution. But the Minister is the President's collaborator (CPR:III.D2), and the President may not review judicial decisions or revive closed cases (CPR:IV.P1). If the dictamen is jurisdictional, an executive veto over it reviews a judicial decision; if it is administrative, the veto is a control of competence. Q.E.D.",
  sch="IV.P1 is itself flagged as in tension within the Constitution (Art. 76 vs. the Senate's functions under Art. 53). The Minister's power is limited to competence ('materias ajenas'), not merits.",
  es_=("Dentro de diez días desde la notificación, el Ministro de Energía puede, por resolución fundada sujeta a toma de razón, declarar inaplicable un dictamen que se refiera a materias ajenas a las del artículo 208°.",
       "La competencia del Panel se limita a las materias del artículo 208° (V.A1), y su dictamen obliga sin recurso (V.P4). El acto que excede la competencia conferida es nulo (CPR:I.P7), y la toma de razón de la Contraloría (CPR:IV.D5) controla la resolución del Ministro. Pero el Ministro es colaborador del Presidente (CPR:III.D2), y el Presidente no puede revisar resoluciones judiciales ni hacer revivir procesos fenecidos (CPR:IV.P1). Si el dictamen es jurisdiccional, un veto del Ejecutivo sobre él revisa una resolución judicial; si es administrativo, el veto es un control de competencia. Q.E.D.",
       "IV.P1 está a su vez marcado como en tensión dentro de la Constitución (art. 76 frente a las funciones del Senado del art. 53). La potestad del Ministro se limita a la competencia («materias ajenas»), no al fondo."))
V("V.P7", "tension", ["CPR:IV.P1", "CPR:IV.A1"],
  "As a control of the Panel's competence by an act subject to toma de razón, compatible with Art. 7; if the Panel exercises jurisdiction, a ministerial declaration of inapplicability is the Executive reviewing a judicial decision, which Art. 76 forbids.",
  "Como control de la competencia del Panel por un acto sujeto a toma de razón, es compatible con el art. 7; si el Panel ejerce jurisdicción, la declaración ministerial de inaplicabilidad es el Ejecutivo revisando una resolución judicial, lo que el art. 76 prohíbe.")

E("V.P8", P, "Arts. 210°–212°",
  "Parts of the Panel's procedure are left to regulation: the thirty-day time limit yields to a different one set by 'normativa legal o reglamentaria', the secretary has 'the others the regulation states', and a supreme decree of the Ministry of Energy develops the procedures needed to execute the Title.",
  "salvo que la normativa legal o reglamentaria establezca un plazo diferente.",
  ["V.P2", "CPR:II.D3", "CPR:III.P4", "CPR:III.D4"],
  "The procedure's guarantees are those of V.P2. The Constitution assigns to the legislator the guarantees of a rational and just procedure (CPR:II.D3), and procedure is within the domain of law (CPR:III.D4); the President's power to issue regulations that execute laws (CPR:III.P4) covers detail but not the guarantees themselves. The thirty-day term is a deadline for the organ rather than a guarantee of the parties, and the law already confines the secretary's admissibility review 'exclusivamente' to time limits and matters; so a regulation that changes the term reaches a guarantee only if the Panel is jurisdictional, when the procedure before it belongs to the legislator. Q.E.D.",
  es_=("Parte del procedimiento del Panel queda entregada al reglamento: el plazo de treinta días cede ante otro que fije la «normativa legal o reglamentaria», el secretario tiene «las demás que señale el reglamento», y un decreto supremo del Ministerio de Energía desarrolla los procedimientos necesarios para ejecutar el Título.",
       "Las garantías del procedimiento son las de V.P2. La Constitución entrega al legislador las garantías de un procedimiento racional y justo (CPR:II.D3), y el procedimiento es materia de ley (CPR:III.D4); la potestad del Presidente de dictar reglamentos de ejecución (CPR:III.P4) cubre el detalle, no las garantías mismas. El plazo de treinta días es un plazo para el órgano más que una garantía de las partes, y la ley ya limita el examen de admisibilidad del secretario «exclusivamente» a los plazos y las materias; de modo que un reglamento que cambie el plazo alcanza una garantía sólo si el Panel es jurisdiccional, caso en que el procedimiento ante él corresponde al legislador. Q.E.D.",
       None))
V("V.P8", "formal", ["CPR:II.D3", "CPR:III.D4"],
  "The procedural guarantees of Art. 19 No. 3 belong to the legislator; letting a regulation set a different time limit is valid only if it stays within execution (Art. 32 No. 6) and does not reach a guarantee. The point is weak: the 30-day term is a deadline for the organ rather than a guarantee of the parties, and the secretary's admissibility review is already confined by law ('exclusivamente') to time limits and matters; the formal question holds only on the jurisdictional reading of the Panel.",
  "Las garantías procesales del art. 19 N° 3 corresponden al legislador; permitir que un reglamento fije un plazo distinto solo es válido si se mantiene en la ejecución (art. 32 N° 6) y no alcanza una garantía. El punto es débil: el plazo de 30 días es un plazo para el órgano más que una garantía de las partes, y la ley ya limita el examen de admisibilidad del secretario («exclusivamente») a plazos y materias; la cuestión formal sólo se sostiene en la lectura jurisdiccional del Panel.")

E("V.P9", P, "Art. 212°",
  "The Panel is financed by an annual budget approved in advance by the Subsecretaría de Energía, paid through the public-service charge of Art. 212°-13 levied on all final users; the members' fees are fixed by law at 320 UTM a month and the secretary's at 120 UTM, and the collection procedure is set by regulation.",
  "El financiamiento del Panel se establecerá a través de un presupuesto anual, el que deberá ser aprobado por la Subsecretaria de Energía",
  ["V.D1", "CPR:II.P21"],
  "The Panel (V.D1) is paid for not from general revenue but by a charge on every final user's bill earmarked to its budget. Public burdens must be shared equally and taxes may not be earmarked (CPR:II.P21). If the charge is a price for a service, the rule does not apply; if it is a compulsory levy to fund a public function, it is a tax with a fixed destination. Q.E.D.",
  sch="That the budget needs the prior approval of the Subsecretaría, an organ of the Executive whose decisions the Panel reviews, is a channel of dependence the statute does not otherwise allow.",
  es_=("El Panel se financia con un presupuesto anual aprobado previamente por la Subsecretaría de Energía y pagado mediante el cargo por servicio público del artículo 212°-13, que soportan todos los usuarios finales; los honorarios de los integrantes son fijados por la ley en 320 UTM mensuales y los del secretario en 120 UTM, y el procedimiento de recaudación lo fija el reglamento.",
       "El Panel (V.D1) no se paga con rentas generales sino con un cargo en la cuenta de cada usuario final afecto a su presupuesto. Las cargas públicas deben repartirse con igualdad y los tributos no pueden afectarse a un destino determinado (CPR:II.P21). Si el cargo es el precio de un servicio, la regla no se aplica; si es una exacción obligatoria para financiar una función pública, es un tributo con destino fijo. Q.E.D.",
       "Que el presupuesto requiera la aprobación previa de la Subsecretaría, órgano del Ejecutivo cuyos actos el Panel revisa, es un cauce de dependencia que la ley no permite en lo demás."))
V("V.P9", "tension", ["CPR:II.P21"],
  "Read as a tariff for the sector's coordination services, the charge is compatible; read as a compulsory levy on all users to fund a public body, it is a tax earmarked to a destination, which Art. 19 No. 20 forbids save the Constitution's exceptions.",
  "Leído como tarifa por los servicios de coordinación del sector, el cargo es compatible; leído como exacción obligatoria a todos los usuarios para financiar un órgano público, es un tributo afecto a un destino, que el art. 19 N° 20 prohíbe salvo las excepciones constitucionales.")

E("V.P10", P, "Art. 211°",
  "The Panel is the statute's way of ending regulatory disputes without the ordinary courts: a permanent, expert and independent body, established by law, whose reasoned and public dictamen binds the parties without appeal, while the general instruments it rules on keep their general scope.",
  "Lo anterior, en caso alguno alterará la aplicación y el alcance general de los instrumentos o actuaciones",
  ["V.P1", "V.P2", "V.P4", "V.P6"],
  "The Panel is permanent and independent (V.P1), it decides after a public, contradictory procedure (V.P2), its dictamen binds the parties (V.P4), and it answers neither to the judiciary nor to the Administration (V.P6). Q.E.D.",
  es_=("El Panel es la manera en que la ley pone término a las controversias regulatorias sin los tribunales ordinarios: un órgano permanente, experto e independiente, creado por ley, cuyo dictamen fundado y público obliga a las partes sin recurso, mientras los instrumentos generales sobre los que se pronuncia conservan su alcance general.",
       "El Panel es permanente e independiente (V.P1), decide tras un procedimiento público y contradictorio (V.P2), su dictamen obliga a las partes (V.P4), y no responde ni al Poder Judicial ni a la Administración (V.P6). Q.E.D.",
       None))

# ---------------------------------------------------------------- Título VII: penal provisions
E("V.A5", A, "Art. 213°",
  "Whoever maliciously performs an act that interrupts the electric service, not covered by Arts. 443 or 447 bis of the Penal Code, is punished with reclusión menor in its minimum degree.",
  "artículos 443 o 447 bis del Código Penal, será castigado con reclusión menor en su grado mínimo.",
  es_=("El que maliciosamente realice un acto que interrumpa el servicio eléctrico, no contemplado en los artículos 443 o 447 bis del Código Penal, será castigado con reclusión menor en su grado mínimo.",
       None, None),
  sch="The Law 21.833 margin note (Art. 1 N° 8 c)) beside the Título VII heading belongs to the amendments to Art. 212°-14, the FET article just before it, which also carries N° 8 a) and b); it does not annotate the heading. The text of Art. 213 itself is annotated to Law 20.273 (2008).")
es["V.A5"]["scholium"] = "La nota al margen de la ley 21.833 (art. 1 N° 8 c)) junto al epígrafe del Título VII corresponde a las modificaciones del art. 212°-14, el artículo del FET que lo precede, que lleva también las letras a) y b) del N° 8; no anota el epígrafe. El texto del art. 213 está anotado a la ley 20.273 (2008)."
V("V.A5", "compatible", ["CPR:II.P5"],
  "The conduct (a malicious act interrupting the service) and the penalty are laid down by a prior law, as Art. 19 No. 3 requires.",
  "La conducta (un acto malicioso que interrumpe el servicio) y la pena están fijadas por una ley previa, como exige el art. 19 N° 3.")

E("V.P11", P, "Art. 213°",
  "The penalty rises with the result: reclusión menor in its medium degree for material damage or minor injuries, in its maximum degree for the grave injuries of Art. 397 No. 2 of the Penal Code, and reclusión mayor in its minimum degree for the injuries of Art. 397 No. 1 or a death.",
  "Si se ocasionan algunas de las lesiones indicadas en el número 1° del artículo 397 del Código Penal o la muerte de una persona",
  ["V.A5", "CPR:II.P5"],
  "The base offence is the malicious interruption (V.A5); the statute attaches higher penalties to the results the interruption causes. No law may presume criminal liability as a matter of law (CPR:II.P5). If the aggravation requires at least negligence as to the result, it is a qualified offence; if it attaches to any result causally linked to the act, liability for the death is presumed from the malice toward the service. Q.E.D.",
  es_=("La pena aumenta con el resultado: reclusión menor en su grado medio si hay daños materiales o lesiones leves o menos graves, en su grado máximo por las lesiones graves del número 2° del artículo 397 del Código Penal, y reclusión mayor en su grado mínimo por las lesiones del número 1° de ese artículo o la muerte de una persona.",
       "El delito base es la interrupción maliciosa (V.A5); la ley agrega penas mayores según los resultados que la interrupción cause. Ninguna ley puede presumir de derecho la responsabilidad penal (CPR:II.P5). Si la agravación exige al menos culpa respecto del resultado, es un delito calificado; si se aplica a cualquier resultado causalmente vinculado al acto, la responsabilidad por la muerte se presume a partir de la malicia contra el servicio. Q.E.D.",
       None))
V("V.P11", "tension", ["CPR:II.P5"],
  "Offences qualified by the result are compatible if the result must be at least negligent; read as strict liability for any result, they presume culpability, which Art. 19 No. 3 forbids. Proportionality of the jump to reclusión mayor is also open.",
  "Los delitos calificados por el resultado son compatibles si el resultado debe ser al menos culposo; leídos como responsabilidad objetiva por cualquier resultado, presumen la culpabilidad, lo que el art. 19 N° 3 prohíbe. También queda abierta la proporcionalidad del salto a reclusión mayor.")

E("V.P12", P, "Art. 213°",
  "The offence does not apply to suspensions of supply by agents of distribution companies that exceed the maximum the law and regulations allow, which are sanctioned administratively; nor where the act constitutes another offence with a higher penalty.",
  "de suministro efectuadas por agentes de las empresas distribuidoras de electricidad y que excedan el máximo permitido por la ley y los reglamentos",
  ["V.A5", "CPR:II.P3"],
  "The offence punishes a malicious interruption (V.A5). An excessive suspension by a distributor's agent is also an interruption, but the statute takes it out of the criminal law and leaves it to administrative fines. Neither the law nor any authority may establish arbitrary differences (CPR:II.P3). The difference is reasonable if it rests on the agent acting under a lawful power to suspend that was merely exceeded; it is not if the agent acts with the same malice. Q.E.D.",
  es_=("El delito no se aplica a las suspensiones de suministro efectuadas por agentes de las empresas distribuidoras que excedan el máximo permitido por la ley y los reglamentos, las que se sancionan administrativamente; tampoco si el hecho constituye otro delito con pena mayor.",
       "El delito castiga una interrupción maliciosa (V.A5). Una suspensión excesiva por un agente de la distribuidora también es una interrupción, pero la ley la saca del derecho penal y la deja a las multas administrativas. Ni la ley ni autoridad alguna pueden establecer diferencias arbitrarias (CPR:II.P3). La diferencia es razonable si descansa en que el agente actúa bajo una facultad legal de suspender que solo excedió; no lo es si el agente obra con la misma malicia. Q.E.D.",
       None))
V("V.P12", "tension", ["CPR:II.P3"],
  "Reasonable if the exclusion covers agents who exceed a lawful power to suspend in good faith; arbitrary if it shields a distributor's agent who maliciously interrupts supply while a private person doing the same faces prison.",
  "Razonable si la exclusión cubre a agentes que exceden de buena fe una facultad legal de suspender; arbitraria si protege al agente de la distribuidora que interrumpe maliciosamente el suministro mientras un particular que hace lo mismo arriesga presidio.")

E("V.P13", P, "Art. 214°",
  "Whoever caused the accident must repair the damage to the concessionaire and to third parties; but restoring supply and the materials for it are always borne by the concessionaire, which may recover only from the author; during the interruption no fixed charges or meter rent accrue against users, and sums collected for them must be refunded.",
  "serán siempre y a todo evento de cargo del concesionario, que podrá repetir sólo contra el autor del hecho.",
  ["CPR:II.D2", "CPR:II.P25"],
  "Only the law may impose on property the obligations that derive from its social function (CPR:II.P25), which include what public utility requires (CPR:II.D2). A concessionaire of a public service must restore it whoever caused the fault; the law imposes that burden and keeps the concessionaire's claim against the author, so it regulates property without taking it. Q.E.D.",
  es_=("El autor de los hechos que produjeron el accidente debe reparar los daños del concesionario y de terceros; pero la reposición del suministro y los materiales para ella son siempre de cargo del concesionario, que solo puede repetir contra el autor; durante la interrupción no se devengan contra los usuarios los cargos fijos ni el arriendo o mantención del medidor, y lo cobrado por ellos debe restituirse.",
       "Solo la ley puede imponer a la propiedad las obligaciones que derivan de su función social (CPR:II.P25), que comprenden lo que exige la utilidad pública (CPR:II.D2). El concesionario de un servicio público debe reponerlo, quienquiera haya causado la falla; la ley le impone esa carga y conserva su acción contra el autor, de modo que regula la propiedad sin privar de ella. Q.E.D.",
       None))
V("V.P13", "compatible", ["CPR:II.P25", "CPR:II.D2"],
  "A burden imposed by law on a public-service concessionaire, with recourse against the author, is a limitation from the social function, not a deprivation.",
  "Una carga impuesta por ley al concesionario de un servicio público, con acción contra el autor, es una limitación derivada de la función social, no una privación.")

E("V.P14", P, "Art. 215°",
  "Whoever takes electric energy, directly or indirectly, through clandestine or fraudulent connections incurs the penalties of Art. 446 of the Penal Code, and repetition is dealt with under Art. 451.",
  "en las penas señaladas en el artículo 446° del Código Penal. En los casos de reiteración",
  ["CPR:II.D4", "CPR:II.P5"],
  "Energy is a good, incorporeal or not, over which ownership is protected (CPR:II.D4). The statute describes the conduct (taking it through clandestine or fraudulent connections) and borrows the penalty of theft from a prior law; that is what criminal legality and typicity require (CPR:II.P5). Q.E.D.",
  es_=("El que sustrajere energía eléctrica, directa o indirectamente, mediante conexiones clandestinas o fraudulentas incurre en las penas del artículo 446° del Código Penal, y en caso de reiteración se procede conforme al artículo 451°.",
       "La energía es un bien, corporal o no, sobre el cual se protege el dominio (CPR:II.D4). La ley describe la conducta (sustraerla mediante conexiones clandestinas o fraudulentas) y toma la pena del hurto de una ley anterior; es lo que exigen la legalidad y la tipicidad penal (CPR:II.P5). Q.E.D.",
       None))
V("V.P14", "compatible", ["CPR:II.P5", "CPR:II.D4"],
  "The conduct is expressly described and the penalty is set by reference to a prior law, which satisfies Art. 19 No. 3.",
  "La conducta está expresamente descrita y la pena se fija por remisión a una ley previa, lo que satisface el art. 19 N° 3.")

E("V.P15", P, "Art. 216°",
  "Every breach of this law that has no penalty expressly assigned is punished with a fine imposed by the Superintendency under Art. 16 A of Law 18.410.",
  "de las disposiciones de esta ley que",
  ["CPR:II.P5", "CPR:IV.A1"],
  "A residual clause punishes any breach of any provision of the law. Criminal legality requires that the conduct be expressly described (CPR:II.P5); whether and how far that guarantee binds administrative sanctions is the question. And the fine is imposed by the Superintendency, not by a court established by law (CPR:IV.A1); it is valid as an administrative sanction subject to judicial review, not as jurisdiction. Q.E.D.",
  sch="Every line of Art. 216 carries a margin note in lgse.txt, so the source quote is necessarily short. The view that the guarantees of Art. 19 No. 3 apply to administrative sanctions 'with nuances' is the usual position of the Constitutional Court (general knowledge, not verified against a source).",
  es_=("Toda infracción de las disposiciones de esta ley que no tenga expresamente señalada una sanción se castiga con multa aplicada por la Superintendencia conforme al artículo 16 A de la ley 18.410.",
       "Una cláusula residual sanciona cualquier infracción de cualquier disposición de la ley. La legalidad penal exige que la conducta esté expresamente descrita (CPR:II.P5); la pregunta es si esa garantía alcanza, y cuánto, a las sanciones administrativas. Y la multa la impone la Superintendencia, no un tribunal establecido por la ley (CPR:IV.A1); vale como sanción administrativa sujeta a revisión judicial, no como jurisdicción. Q.E.D.",
       "Todas las líneas del art. 216 llevan una nota marginal en lgse.txt, por lo que la cita es forzosamente breve. La tesis de que las garantías del art. 19 N° 3 se aplican a las sanciones administrativas «con matices» es la posición habitual del Tribunal Constitucional (conocimiento general, no verificado contra una fuente)."))
V("V.P15", "tension", ["CPR:II.P5"],
  "If administrative sanctions need only a legal basis, a residual fine for any breach of the law is compatible; if the typicity of Art. 19 No. 3 applies to them, a clause that sanctions 'toda infracción' without describing the conduct falls short. Art. 76 is not at stake: an administrative fine subject to judicial review is not an exercise of jurisdiction.",
  "Si a las sanciones administrativas les basta una base legal, una multa residual por cualquier infracción de la ley es compatible; si les alcanza la tipicidad del art. 19 N° 3, una cláusula que sanciona «toda infracción» sin describir la conducta queda corta. El art. 76 no está en juego: una multa administrativa sujeta a revisión judicial no es ejercicio de jurisdicción.")

E("V.P16", P, "Art. 223°",
  "Owners of every kind of electrical installation must comply with the technical norms and regulations issued under this law, and the Superintendency may sanction non-compliance with fines and/or disconnection of the installations, as the regulations establish.",
  "el no cumplimiento de estas normas o reglamentos podrá ser sancionada por la Superintendencia con multas y/o desconexión de las instalaciones",
  ["V.P15", "CPR:II.P5", "CPR:III.D4"],
  "The residual clause already gives the Superintendency power to fine (V.P15). Here the sanctioned conduct is defined by technical norms and regulations, and the sanction itself, including disconnection, is applied 'as the regulations establish'. The sanctioned conduct must be expressly described by law (CPR:II.P5), and the essential bases of a legal regime belong to the domain of law (CPR:III.D4). Q.E.D.",
  es_=("Los propietarios de toda clase de instalaciones eléctricas deben cumplir las normas técnicas y reglamentos dictados en virtud de esta ley, y la Superintendencia puede sancionar el incumplimiento con multas y/o desconexión de las instalaciones, conforme a lo que establezcan los reglamentos.",
       "La cláusula residual ya da a la Superintendencia la potestad de multar (V.P15). Aquí la conducta sancionada la definen normas técnicas y reglamentos, y la sanción misma, incluida la desconexión, se aplica «conforme a lo que establezcan los reglamentos». La conducta sancionada debe estar expresamente descrita en la ley (CPR:II.P5), y las bases esenciales de un ordenamiento jurídico son materia de ley (CPR:III.D4). Q.E.D.",
       None))
V("V.P16", "formal", ["CPR:II.P5", "CPR:III.D4"],
  "A sanction whose conduct and application are defined by regulations and technical norms ('ley en blanco') is valid only if the law fixes the core of the conduct; whether a generic duty to comply suffices is a reserva legal question.",
  "Una sanción cuya conducta y aplicación definen reglamentos y normas técnicas («ley en blanco») solo es válida si la ley fija el núcleo de la conducta; si basta un deber genérico de cumplir es una cuestión de reserva legal.")

# ---------------------------------------------------------------- Título VIII: miscellaneous
E("V.A6", A, "Art. 224°",
  "All legal provisions on the matters of this law are repealed, and so are all regulatory provisions contrary to or incompatible with it.",
  "las disposiciones reglamentarias que le sean contrarias o incompatibles.",
  sch="The clause comes from DFL 1 of 1982 (Mining). In a texto refundido (DFL 4/20.018 of 2006) it repeats rather than enacts the repeal.",
  es_=("Se derogan todas las disposiciones legales que tratan sobre las materias de esta ley, y todas las disposiciones reglamentarias que le sean contrarias o incompatibles.",
       None,
       "La cláusula proviene del DFL 1 de 1982 (Minería). En un texto refundido (DFL 4/20.018 de 2006) reproduce la derogación, no la dispone de nuevo."))

E("V.P17", P, "Art. 217°",
  "The power of companies in which the State holds more than half the shares to charge a 50% surcharge over current interest is repealed; any electric company may charge current interest on overdue bills.",
  "Cualquier empresa eléctrica podrá aplicar el interés corriente en los casos de mora en el pago de facturas",
  ["CPR:II.P22.C1", "CPR:II.P23"],
  "State business activity is subject to the ordinary law applicable to private parties (CPR:II.P22.C1), and the State may not grant arbitrary benefits in economic matters (CPR:II.P23). A surcharge open only to State-majority companies was such a privilege; the statute repeals it and gives every company the same rule on late payment. Q.E.D.",
  es_=("Se deroga la facultad de las empresas en que el Estado posee más del cincuenta por ciento de las acciones para aplicar una sobretasa del cincuenta por ciento sobre el interés corriente; cualquier empresa eléctrica puede aplicar el interés corriente en caso de mora.",
       "La actividad empresarial del Estado se somete a la legislación común aplicable a los particulares (CPR:II.P22.C1), y el Estado no puede otorgar beneficios arbitrarios en materia económica (CPR:II.P23). Una sobretasa abierta solo a las empresas de mayoría estatal era un privilegio así; la ley la deroga y da a todas las empresas la misma regla sobre la mora. Q.E.D.",
       None))
V("V.P17", "compatible", ["CPR:II.P22.C1", "CPR:II.P23"],
  "Removing a privilege of State-majority companies applies the equal treatment of State and private enterprise in Art. 19 Nos. 21–22 (note that the catalog flags II.P22.C1 as weak).",
  "Eliminar un privilegio de las empresas de mayoría estatal aplica la igualdad de trato entre empresa estatal y privada del art. 19 N° 21–22 (el catálogo marca II.P22.C1 como débil).")

E("V.P18", P, "Art. 218°",
  "In case of external war or public calamity the Government may take over the use of electric services, paying the concessionaire compensation based on its average profits over the last three years, or fixed by experts if it has less history; the affected parties keep their right to go to the ordinary courts, which will set the indemnity due.",
  "tomando por base el término medio de las utilidades que hubiere tenido la empresa en los últimos tres años precedentes",
  ["CPR:III.D6", "CPR:III.P10", "CPR:III.P14", "CPR:II.P25"],
  "External war and public calamity are the situations of the states of assembly and catastrophe (CPR:III.D6), and rights may be affected only under a declared state of exception (CPR:III.P10); under one, requisitions are allowed and give a right to compensation, with recourse to the courts (CPR:III.P14). Outside one, taking the use of a concession deprives the owner of an essential attribute of property, which only an expropriation law with prior cash payment allows (CPR:II.P25). The article names the facts, not the declaration. Q.E.D.",
  sch="The provision is from DFL 1 of 1982 and predates the present Arts. 39–45 (as reformed in 1989 and 2005).",
  es_=("En caso de guerra externa o calamidad pública, el Gobierno puede tomar a su cargo el uso de los servicios eléctricos, abonando al concesionario una compensación basada en el término medio de sus utilidades de los últimos tres años, o fijada por peritos si no tiene esa historia; los afectados conservan su derecho de recurrir a la justicia ordinaria, que regulará la indemnización que proceda.",
       "La guerra externa y la calamidad pública son las situaciones de los estados de asamblea y de catástrofe (CPR:III.D6), y los derechos solo pueden afectarse bajo un estado de excepción declarado (CPR:III.P10); bajo él se permiten requisiciones, que dan lugar a indemnización, con recurso a los tribunales (CPR:III.P14). Fuera de él, tomar el uso de una concesión priva al dueño de un atributo esencial del dominio, lo que solo permite una ley expropiatoria con pago previo en dinero (CPR:II.P25). El artículo nombra los hechos, no la declaración. Q.E.D.",
       "La norma proviene del DFL 1 de 1982 y es anterior a los actuales arts. 39–45 (reformados en 1989 y 2005)."))
V("V.P18", "tension", ["CPR:III.P10", "CPR:II.P25", "CPR:III.P14"],
  "Read as a requisition under a declared state of assembly or catastrophe, compatible (Art. 45 compensation and judicial review are kept); read as a standing power triggered by the facts alone, it lets the Government take the use of property without a state of exception or an expropriation law.",
  "Leída como requisición bajo un estado de asamblea o de catástrofe declarado, es compatible (se conservan la indemnización y el recurso judicial del art. 45); leída como potestad permanente que gatillan los hechos, permite al Gobierno tomar el uso de la propiedad sin estado de excepción ni ley expropiatoria.")

E("V.P19", P, "Arts. 221°–222°",
  "Concessionaires may open pavements on public roads under municipal rules to work their concessions; overhead lines over national goods of public use must be laid so as to avoid cutting or pruning trees, and where there is no alternative the owner of the line must give ten days' notice to the road authority or the municipality and to the affected owners, agreeing the indemnities due as the regulations provide.",
  "o poden los árboles ubicados a lo largo del trazado de la línea.",
  ["CPR:II.P9", "CPR:II.P25"],
  "The State must protect the preservation of nature (CPR:II.P9), so the law prefers a route that spares the trees. Where cutting is unavoidable, the affected owners are notified and indemnified (CPR:II.P25). Q.E.D.",
  sch="Art. 219 (railway installations subject to this law and the Superintendency) is technical and not modelled separately.",
  es_=("Los concesionarios pueden abrir pavimentos de las vías públicas conforme a la reglamentación municipal para ejecutar los trabajos de sus concesiones; el trazado de líneas aéreas por bienes nacionales de uso público debe evitar en lo posible la corta o poda de árboles y, si no hay alternativa, el propietario de la línea debe avisar con diez días de anticipación a Vialidad o a la Municipalidad y a los propietarios afectados, pactándose las indemnizaciones que correspondan según los reglamentos.",
       "El Estado debe tutelar la preservación de la naturaleza (CPR:II.P9), por lo que la ley prefiere un trazado que respete los árboles. Si la corta es inevitable, se avisa e indemniza a los propietarios afectados (CPR:II.P25). Q.E.D.",
       "El art. 219 (instalaciones de ferrocarriles eléctricos sujetas a esta ley y a la Superintendencia) es técnico y no se modela por separado."))
V("V.P19", "compatible", ["CPR:II.P9", "CPR:II.P25"],
  "A preference for routes that spare trees, with notice and indemnity where they must be cut, serves Art. 19 No. 8 and respects No. 24.",
  "La preferencia por trazados que respeten los árboles, con aviso e indemnización cuando deban cortarse, sirve al art. 19 N° 8 y respeta el N° 24.")

E("V.P20", P, "Art. 223°",
  "New installations must be notified to the Superintendency before being energized, and only holders of an electrical installer's licence, or of a degree in the professions the regulations determine, may build electrical installations and sign their plans.",
  "posean licencia de instalador eléctrico, o bien los que posean título en las profesiones que determinen los reglamentos.",
  ["CPR:II.P17", "CPR:III.D4"],
  "Freedom of work allows distinctions based on capacity or suitability (CPR:II.P17), and a licence for electrical work is one. But which professions qualify is left to the regulations, while the requirements of a profession are a matter for law (CPR:III.D4). Q.E.D.",
  sch="Art. 19 No. 16, fourth paragraph ('La ley determinará las profesiones que requieren grado o título universitario'), is the rule at stake but is not modelled in the catalog.",
  es_=("Las nuevas instalaciones deben comunicarse a la Superintendencia antes de energizarse, y solo pueden ejecutar instalaciones eléctricas y firmar sus planos quienes posean licencia de instalador eléctrico o título en las profesiones que determinen los reglamentos.",
       "La libertad de trabajo admite distinciones fundadas en la capacidad o idoneidad (CPR:II.P17), y una licencia para trabajos eléctricos lo es. Pero qué profesiones habilitan queda entregado a los reglamentos, mientras que los requisitos de una profesión son materia de ley (CPR:III.D4). Q.E.D.",
       "El art. 19 N° 16, inciso cuarto («La ley determinará las profesiones que requieren grado o título universitario»), es la norma en juego, pero no está modelado en el catálogo."))
V("V.P20", "formal", ["CPR:II.P17", "CPR:III.D4"],
  "A licence requirement for electrical work rests on suitability (Art. 19 No. 16); but leaving to regulation which professional degrees qualify touches the reserve of law for professions requiring a degree (Art. 19 No. 16, para. 4, not in the catalog).",
  "Exigir licencia para trabajos eléctricos se funda en la idoneidad (art. 19 N° 16); pero dejar al reglamento qué títulos profesionales habilitan toca la reserva legal sobre profesiones que requieren título (art. 19 N° 16, inc. 4, no catalogado).")

# ---------------------------------------------------------------- Título IX: transitory provisions
E("V.A7", A, "Art. 12° transitorio",
  "Concession applications pending on 13 September 1982 continue to be processed under DFL 4 of 1959 until granted, but the rights and obligations the concession gives rise to are governed by the new law.",
  "julio de 1959, pero los derechos y obligaciones que ella origine se regirán por la presente ley.",
  sch="Art. 29° transitorio (from Law 20.018, 2005) refers to 'letra b) del artículo 225° del decreto con fuerza de ley N° 1, de 1982', citing expressly DFL 1/1982's own numbering, not the refundido's. It is spent: it governed the election of the directors of the CDEC directions, and the CDECs have been replaced by the Coordinador.",
  es_=("Las solicitudes de concesión pendientes al 13 de septiembre de 1982 siguen rigiéndose hasta su otorgamiento por el DFL 4 de 1959, pero los derechos y obligaciones que la concesión origine se rigen por la nueva ley.",
       None,
       "El artículo 29° transitorio (de la ley 20.018, 2005) remite a la «letra b) del artículo 225° del decreto con fuerza de ley N° 1, de 1982», citando expresamente la numeración propia del DFL 1/1982, no la del refundido. Está agotado: regía la elección de los directores de las direcciones de los CDEC, y los CDEC fueron reemplazados por el Coordinador."))

E("V.P21", P, "Art. 12° transitorio",
  "Hence an applicant whose concession was pending in 1982 acquires no right to the old law's terms: the procedure is the old one, the content of the right the new one.",
  "por las disposiciones del decreto con fuerza de ley N° 4 del 24 de julio de 1959",
  ["V.A7", "CPR:II.D4", "CPR:II.P25"],
  "The old law governs the procedure and the new one the rights the grant creates (V.A7). Property extends to incorporeal goods, including rights (CPR:II.D4), and only an expropriation law may take them (CPR:II.P25). But a pending application is not yet a right; the concession comes into being when granted, already under the new law, so nothing acquired is taken. Q.E.D.",
  es_=("Por tanto, quien tenía una concesión en trámite en 1982 no adquiere derecho a los términos de la ley antigua: el procedimiento es el antiguo, el contenido del derecho el nuevo.",
       "La ley antigua rige el procedimiento y la nueva los derechos que el otorgamiento crea (V.A7). La propiedad se extiende a los bienes incorporales, incluidos los derechos (CPR:II.D4), y solo una ley expropiatoria puede privar de ellos (CPR:II.P25). Pero una solicitud en trámite no es aún un derecho; la concesión nace al otorgarse, ya bajo la nueva ley, de modo que nada adquirido se quita. Q.E.D.",
       None))
V("V.P21", "compatible", ["CPR:II.P25", "CPR:II.D4"],
  "A mere application is not an acquired right; applying the new law to the content of a concession granted after it takes effect deprives no one of property.",
  "Una mera solicitud no es un derecho adquirido; aplicar la nueva ley al contenido de una concesión otorgada después de su vigencia no priva a nadie de su propiedad.")

E("V.P22", P, "Arts. 1°, 25° transitorios",
  "Contracts concluded under the earlier regime are respected: for twenty years, plants installed before 1990 in Regions I and II sell to the local distributors at the prices agreed in contracts that resulted from a public tender; and supply contracts between generators and distributors signed before 19 May 2005 keep counting, alongside the new tendered contracts, in the average price passed to regulated customers.",
  "suscritos antes del día 19 de mayo de 2005, el precio promedio por traspasar a los clientes regulados",
  ["CPR:II.D4", "CPR:II.P25"],
  "Rights under a contract are incorporeal goods over which there is property (CPR:II.D4), and no one may be deprived of them except by an expropriation law (CPR:II.P25). The new pricing regimes therefore take existing contracts as they are and fold their prices into the regulated price instead of overriding them. Q.E.D.",
  es_=("Se respetan los contratos celebrados bajo el régimen anterior: por veinte años, las centrales instaladas antes de 1990 en las Regiones I y II venden a las distribuidoras de esas regiones a los precios pactados en contratos que resultaron de una licitación pública; y los contratos de suministro entre generadoras y distribuidoras suscritos antes del 19 de mayo de 2005 siguen considerándose, junto con los nuevos contratos licitados, en el precio promedio que se traspasa a los clientes regulados.",
       "Los derechos emanados de un contrato son bienes incorporales sobre los que hay propiedad (CPR:II.D4), y nadie puede ser privado de ellos sino por ley expropiatoria (CPR:II.P25). Por eso los nuevos regímenes de precios toman los contratos existentes como están e incorporan sus precios al precio regulado, en vez de dejarlos sin efecto. Q.E.D.",
       None))
V("V.P22", "compatible", ["CPR:II.P25", "CPR:II.D4"],
  "Preserving prices agreed in existing contracts respects the property in incorporeal rights of Art. 19 No. 24.",
  "Conservar los precios pactados en contratos vigentes respeta la propiedad sobre derechos incorporales del art. 19 N° 24.")

E("V.P23", P, "Arts. 2°–4°, 6° transitorios",
  "The 1982 transition recognized what existed: a distributor's minimum concession zone included every installation in operation, under construction or with a concession granted or pending, even installations it held without a concession; it had a year to regularize them; and companies in systems under 1,500 kW could choose between a public-service concession and municipal permits for up to thirty years, free of price regulation, defaulting to the concession.",
  "Respecto de las instalaciones en operación a dicha fecha, ellas definirán zona de concesión aun cuando la empresa distribuidora no tenga concesión por dichas instalaciones.",
  ["CPR:II.P25"],
  "Only the law may set how property is acquired and the limits on it (CPR:II.P25). The transitory articles use that power to turn existing installations into concession rights rather than take them away, and give small systems a choice of regime. Q.E.D.",
  sch="Art. 6° transitorio had the Superintendency fix the initial VNR (new replacement value) of distribution installations within a year.",
  es_=("La transición de 1982 reconoció lo existente: la zona de concesión mínima de una distribuidora comprendía toda instalación en operación, en construcción o con concesión otorgada o en trámite, aun las que tenía sin concesión; tuvo un año para regularizarlas; y las empresas de sistemas inferiores a 1.500 kilowatts pudieron optar entre concesión de servicio público y permisos municipales por hasta treinta años, sin regulación de precios, entendiéndose optada la concesión en silencio.",
       "Solo la ley puede establecer el modo de adquirir la propiedad y sus limitaciones (CPR:II.P25). Los artículos transitorios usan esa potestad para convertir instalaciones existentes en derechos de concesión en lugar de quitarlas, y dan a los sistemas pequeños la elección de régimen. Q.E.D.",
       "El artículo 6° transitorio encargó a la Superintendencia fijar en un año el VNR inicial de las instalaciones de distribución."))
V("V.P23", "compatible", ["CPR:II.P25"],
  "Converting existing installations into concession rights is a lawful mode of acquisition (Art. 19 No. 24) that takes nothing away.",
  "Convertir instalaciones existentes en derechos de concesión es un modo legal de adquirir (art. 19 N° 24) que no priva de nada.")

E("V.P24", P, "Arts. 5°, 7°–8° transitorios",
  "Until the first tariffs under the new law were fixed (the first formulas in October 1984), the maximum tariffs were those in force on 13 September 1982, with the adjustments set by the Ministry of Economy, and provisional formulas were fixed by the Ministry on the Commission's report.",
  "las tarifas máximas que pueden aplicar dichas empresas serán las vigentes al día 13 de septiembre de 1982",
  ["V.P23", "CPR:III.P4"],
  "The distributors' regime was settled (V.P23), but tariffs under it did not yet exist; the statute keeps the old ones in force, adjusted by decree, until the new procedure delivers. Executing the law in the interval is the regulatory power's task (CPR:III.P4). Q.E.D.",
  es_=("Mientras no se fijaran las primeras tarifas conforme a la nueva ley (las primeras fórmulas en octubre de 1984), las tarifas máximas fueron las vigentes al 13 de septiembre de 1982, con los reajustes del Ministerio de Economía, y el Ministerio fijó fórmulas provisorias con informe de la Comisión.",
       "El régimen de las distribuidoras quedó resuelto (V.P23), pero aún no existían tarifas bajo él; la ley mantiene las antiguas, reajustadas por decreto, hasta que el nuevo procedimiento las entregue. Ejecutar la ley en el intervalo es tarea de la potestad reglamentaria (CPR:III.P4). Q.E.D.",
       None))
V("V.P24", "compatible", ["CPR:III.P4"],
  "Interim tariffs adjusted by decree, pending the statutory procedure, execute the law within the President's regulatory power.",
  "Tarifas provisorias reajustadas por decreto, mientras opera el procedimiento legal, ejecutan la ley dentro de la potestad reglamentaria.")

E("V.P25", P, "Art. 9° transitorio",
  "The regulations and technical norms in force when DFL 1 of 1982 was promulgated keep their force, insofar as they are not contrary to it, until the new regulations are issued.",
  "conservarán su vigencia, en tanto no sean contrarios a esta última",
  ["CPR:I.P6", "CPR:III.P4"],
  "The organs of the State act under the Constitution and the norms issued according to it (CPR:I.P6), and regulations execute the laws (CPR:III.P4). A regulation survives a change of law only if it still executes the new one, which is what the condition 'not contrary' secures. Q.E.D.",
  es_=("Los reglamentos y normas técnicas vigentes a la promulgación del DFL 1 de 1982 conservan su vigencia, en tanto no sean contrarios a él, mientras no se dicte la nueva reglamentación.",
       "Los órganos del Estado actúan conforme a la Constitución y a las normas dictadas conforme a ella (CPR:I.P6), y los reglamentos ejecutan las leyes (CPR:III.P4). Un reglamento sobrevive a un cambio de ley solo si sigue ejecutando la nueva, que es lo que asegura la condición «no contrarios». Q.E.D.",
       None))
V("V.P25", "compatible", ["CPR:I.P6", "CPR:III.P4"],
  "Keeping earlier regulations only where consistent with the new law preserves the hierarchy of norms.",
  "Conservar reglamentos anteriores solo si son conformes con la nueva ley preserva la jerarquía normativa.")

E("V.P26", P, "Arts. 10°–11° transitorios",
  "Supplies that passed from fixed to free prices kept, for one year, prices no higher than those fixed for customers up to 2,000 kW; and until the operation of the systems was coordinated, transfers between generators followed Resolutions 15 and 16 of 1980 of the Ministry of Economy.",
  "un período de un año precios no superiores a los que se fijen para suministros a usuarios de potencia",
  ["CPR:II.P22"],
  "Economic activity is free, respecting the laws that regulate it (CPR:II.P22). A one-year cap while customers move from regulated to free prices, and an interim rule for transfers, are regulation by law of a market being opened, limited in time. Q.E.D.",
  es_=("Los suministros que pasaron de precio fijado a precio libre mantuvieron por un año precios no superiores a los fijados para usuarios de hasta 2.000 kilowatts; y mientras no se coordinó la operación de los sistemas, las transferencias entre generadoras se rigieron por las resoluciones 15 y 16 de 1980 del Ministerio de Economía.",
       "La actividad económica es libre, respetando las normas legales que la regulan (CPR:II.P22). Un tope de un año mientras los clientes pasan de precios regulados a libres, y una regla provisoria para las transferencias, son regulación legal de un mercado que se abre, limitada en el tiempo. Q.E.D.",
       None))
V("V.P26", "compatible", ["CPR:II.P22"],
  "A temporary, statutory price cap during the opening of a market regulates economic activity as Art. 19 No. 21 allows.",
  "Un tope de precios temporal y legal durante la apertura de un mercado regula la actividad económica como permite el art. 19 N° 21.")

E("V.P27", P, "Art. 13° transitorio",
  "For the definition in letter o) of Art. 225, and until the Superintendency issues a new norm, high-voltage distribution means any voltage above 400 V and up to 23,000 V.",
  "tensión de distribución a cualquiera que sea superior a 400 volts e inferior o igual a 23.000 volts.",
  ["CPR:III.D4", "CPR:III.P4"],
  "The threshold decides which installations fall under which regime of the law, so it is part of the law's bases (CPR:III.D4). The regulatory power belongs to the President (CPR:III.P4); here a statutory threshold can be displaced by a norm of the Superintendency. Q.E.D.",
  es_=("Para efectos de la letra o) del artículo 225°, y mientras la Superintendencia no emita una nueva norma, se entiende por alta tensión de distribución cualquier voltaje superior a 400 volts e inferior o igual a 23.000 volts.",
       "El umbral decide qué instalaciones quedan en qué régimen de la ley, de modo que es parte de sus bases (CPR:III.D4). La potestad reglamentaria corresponde al Presidente (CPR:III.P4); aquí un umbral legal puede ser desplazado por una norma de la Superintendencia. Q.E.D.",
       None))
V("V.P27", "formal", ["CPR:III.D4", "CPR:III.P4"],
  "A statutory definition that a Superintendency norm may replace is a deslegalization: valid only if the threshold is a technical detail of execution, not a basis of the regime.",
  "Una definición legal que una norma de la Superintendencia puede reemplazar es una deslegalización: válida solo si el umbral es un detalle técnico de ejecución y no una base del régimen.")

E("V.P28", P, "Arts. 14°–15°, 17°–21° transitorios",
  "The 2004 transition (Law 19.940) listed the lines and substations that formed the trunk system and its common influence area for the first tariff fixing, regardless of their ownership; set deadlines for the first trunk, subtransmission and medium-system fixings, keeping the old rules meanwhile; and, while the regulation was missing, required the time limits to be set beforehand in an exempt resolution of the Commission.",
  "estar expresa y previamente contenidos en una resolución exenta de la Comisión",
  ["CPR:III.P4"],
  "Executing a law through general rules is the President's regulatory power (CPR:III.P4). Where the regulation was missing, the statute let an exempt resolution of the Commission, an organ below the President and without toma de razón, supply the time limits of a tariff process. Q.E.D.",
  sch="The trunk lists of Art. 14° transitorio (49 sections in the SIC and SING) are technical and not modelled. Art. 21° transitorio delayed by two years the free-price option of Art. 147 d).",
  es_=("La transición de 2004 (ley 19.940) enumeró las líneas y subestaciones que formaban el sistema troncal y su área de influencia común para la primera fijación, independientemente de su propiedad; fijó plazos para las primeras fijaciones troncal, de subtransmisión y de sistemas medianos, manteniendo entretanto las reglas antiguas; y, mientras faltara el reglamento, exigió que los plazos se contuvieran previamente en una resolución exenta de la Comisión.",
       "Ejecutar una ley mediante normas generales es la potestad reglamentaria del Presidente (CPR:III.P4). Faltando el reglamento, la ley permitió que una resolución exenta de la Comisión, órgano subordinado al Presidente y sin toma de razón, supliera los plazos de un proceso tarifario. Q.E.D.",
       "Las listas troncales del artículo 14° transitorio (49 tramos en el SIC y el SING) son técnicas y no se modelan. El artículo 21° transitorio difirió en dos años la opción de precio libre del art. 147 d)."))
V("V.P28", "formal", ["CPR:III.P4"],
  "An exempt resolution of the Commission standing in for a regulation is valid only as a statutory delegation of technical detail; it raises the question whether the President's regulatory power (Art. 32 No. 6) may be exercised by a subordinate agency.",
  "Una resolución exenta de la Comisión que suple un reglamento solo es válida como delegación legal de detalle técnico; plantea si la potestad reglamentaria del Presidente (art. 32 N° 6) puede ejercerla un organismo subordinado.")

E("V.P29", P, "Art. 16° transitorio",
  "The new trunk toll regime applied from 13 March 2004, with provisional payments under the old rules; the first trunk study then fixed investment values also for the period already elapsed, valuing the servitudes of existing installations at the figure in the CDEC reports in force on 6 May 2002, and the CDECs reliquidated past payments on that basis.",
  "en la valorización de las instalaciones empleada por la Dirección de Peajes del respectivo CDEC en sus informes vigentes al 6 de mayo de 2002.",
  ["CPR:II.P25", "CPR:II.P29"],
  "Property may be limited only by law and not deprived without expropriation (CPR:II.P25), and a law that regulates a right may not affect its essence (CPR:II.P29). Here the statute recomputes, after the fact, what transmission owners earned since March 2004, and freezes the servitude value of their existing lines at a 2002 figure. The payments were declared provisional and subject to reliquidation from the start, which supports reading this as a regulated price rather than a taking; but the remuneration for the period before the study was fixed by a rule set after it. Q.E.D.",
  sch="Art. 16° transitorio also phased in the single charge of Art. 102 a) (consumption up to 45 MW for four years, then 30 MW).",
  es_=("El nuevo régimen de peajes troncales rigió desde el 13 de marzo de 2004, con pagos provisorios conforme a las normas antiguas; el primer estudio troncal fijó luego valores de inversión también para el período transcurrido, valorizando las servidumbres de las instalaciones existentes según la cifra de los informes del CDEC vigentes al 6 de mayo de 2002, y los CDEC reliquidaron sobre esa base los pagos pasados.",
       "La propiedad solo puede limitarse por ley y no puede privarse de ella sin expropiación (CPR:II.P25), y una ley que regula un derecho no puede afectarlo en su esencia (CPR:II.P29). Aquí la ley recalcula, después de los hechos, lo que los transmisores percibieron desde marzo de 2004, y congela el valor de las servidumbres de sus líneas existentes en una cifra de 2002. Los pagos se declararon provisorios y sujetos a reliquidación desde el inicio, lo que apoya leerlo como un precio regulado y no como una privación; pero la remuneración del período anterior al estudio quedó fijada por una regla posterior. Q.E.D.",
       "El artículo 16° transitorio también graduó el cargo único del art. 102 a) (consumos hasta 45 MW por cuatro años, luego 30 MW)."))
V("V.P29", "tension", ["CPR:II.P25", "CPR:II.P29"],
  "The reliquidation raises no retroactivity question: Law 19.940 applied the new regime from its own publication (13.03.2004) and declared the interim payments provisional from the start, the same ex-ante reliquidation that is compatible at III.P27 and IV.P21.C1. What remains is the freezing of servitude values at the figure in the CDEC reports in force on 6 May 2002: read as a valuation rule within a regulated price, compatible; read as fixing below their worth the value of servitudes the owners paid for, it reduces their remuneration, a proportionality question under Art. 19 Nos. 24 and 26.",
  "La reliquidación no plantea una cuestión de retroactividad: la ley 19.940 aplicó el nuevo régimen desde su propia publicación (13.03.2004) y declaró provisorios los pagos interinos desde el inicio, la misma reliquidación fijada de antemano que es compatible en III.P27 y IV.P21.C1. Lo que queda es el congelamiento del valor de las servidumbres en la cifra de los informes del CDEC vigentes al 6 de mayo de 2002: leído como una regla de valorización dentro de un precio regulado, compatible; leído como la fijación bajo su valor de servidumbres que los dueños pagaron, reduce su remuneración, una cuestión de proporcionalidad bajo el art. 19 N° 24 y 26.")

E("V.P30", P, "Art. 22° transitorio",
  "A ministerial decree issued 'por orden del Presidente' determined the trunk expansions needing immediate construction: new lines went to public tender, while expansions of existing installations were compulsory for their owners, who had to tender the works; they were paid at a referential investment value until the Minister fixed the definitive one, with reliquidation.",
  "serán de construcción obligatoria para las empresas propietarias de dichas instalaciones",
  ["CPR:II.D2", "CPR:II.P22", "CPR:II.P25"],
  "The social function of property includes what the general interest and public utility require (CPR:II.D2), and the law may impose obligations on that ground (CPR:II.P25); security of supply is such a ground. But economic activity is free within the laws that regulate it (CPR:II.P22), and an obligation to invest, at a value the Minister fixes afterwards, is more than a limit on use. Q.E.D.",
  es_=("Un decreto ministerial dictado «por orden del Presidente» determinó las ampliaciones troncales que requerían construcción inmediata: las líneas nuevas se licitaron, y las ampliaciones de instalaciones existentes fueron de construcción obligatoria para sus propietarios, que debieron licitar las obras; se remuneraron con un V.I. referencial hasta que el Ministro fijó el definitivo, con reliquidación.",
       "La función social de la propiedad comprende lo que exigen los intereses generales y la utilidad pública (CPR:II.D2), y la ley puede imponer obligaciones por esa causa (CPR:II.P25); la seguridad del suministro lo es. Pero la actividad económica es libre dentro de las leyes que la regulan (CPR:II.P22), y una obligación de invertir, a un valor que el Ministro fija después, es más que un límite al uso. Q.E.D.",
       None))
V("V.P30", "tension", ["CPR:II.P22", "CPR:II.P25"],
  "Compulsory expansion of one's own installations, remunerated by tolls, can be read as an obligation from the social function (compatible); or, since the definitive value is set afterwards by the Minister, as a compelled investment that limits economic freedom and property beyond what regulation allows. A proportionality question.",
  "La ampliación obligatoria de las propias instalaciones, remunerada por peajes, puede leerse como una obligación derivada de la función social (compatible); o, como el valor definitivo lo fija después el Ministro, como una inversión forzada que limita la libertad económica y la propiedad más allá de lo que permite la regulación. Es una cuestión de proporcionalidad.")

E("V.P31", P, "Art. 23° transitorio",
  "Until 2010, unregulated customers whose withdrawals matched contracts signed with generators before 6 May 2002 paid tolls under the rules in force when they signed; the tolls so exempted were financed by all the system's generators, pro rata to their injections.",
  "serán financiados por los generadores del sistema, a prorrata de sus inyecciones",
  ["CPR:II.P25", "CPR:II.P23", "CPR:II.P21"],
  "Respecting the terms of contracts already signed protects the customers' rights under them (CPR:II.P25). But the cost is shifted to every generator, including those that were not party to the contracts, and special burdens on a sector are allowed only by law and without arbitrary discrimination (CPR:II.P23), as public burdens must be shared equally (CPR:II.P21). Q.E.D.",
  es_=("Hasta 2010, los clientes no regulados cuyos retiros correspondieran a contratos suscritos con generadoras antes del 6 de mayo de 2002 pagaron peajes según las normas vigentes al suscribirlos; los peajes así exceptuados se financiaron por todos los generadores del sistema, a prorrata de sus inyecciones.",
       "Respetar los términos de contratos ya suscritos protege los derechos de los clientes que emanan de ellos (CPR:II.P25). Pero el costo se traslada a todos los generadores, incluidos los que no fueron parte de esos contratos, y los gravámenes especiales a un sector solo se permiten por ley y sin discriminación arbitraria (CPR:II.P23), así como las cargas públicas deben repartirse con igualdad (CPR:II.P21). Q.E.D.",
       None))
V("V.P31", "tension", ["CPR:II.P23", "CPR:II.P21"],
  "Grandfathering protects contracts (compatible with No. 24); but making generators who were not parties pay the exempted tolls is a special burden by law that is valid only if not arbitrary, which turns on whether generators as a class are the reasonable bearers.",
  "La protección de contratos anteriores es compatible con el N° 24; pero hacer pagar los peajes exceptuados a generadores que no fueron parte es un gravamen especial legal, válido solo si no es arbitrario, lo que depende de si los generadores como clase son los soportantes razonables.")

E("V.P32", P, "Arts. 26°–28° transitorios",
  "The 2005 transition (Law 20.018) left the terms of the first year's supply tenders to an exempt resolution of the Commission; from 2005 to 2008 it paid generators the node price corrected by the difference with marginal cost, absorbed by all regulated consumers within ±20% and set by exempt resolution, a period the Ministry could extend once by up to a year; and it had node prices readjusted by decree to the market price band.",
  "podrá prorrogar por una única vez y hasta por un año, el plazo señalado en el inciso primero.",
  ["CPR:III.D4", "CPR:III.P4", "CPR:II.P21"],
  "A charge on all regulated consumers is a burden that must be set and shared by law (CPR:II.P21); its basic terms belong to the domain of law (CPR:III.D4), and the regulatory power executes the law but does not extend it (CPR:III.P4). Here the procedures were left to exempt resolutions of the Commission, and the statutory period could be extended by the Ministry. Q.E.D.",
  es_=("La transición de 2005 (ley 20.018) entregó las condiciones de las licitaciones de suministro del primer año a una resolución exenta de la Comisión; entre 2005 y 2008 pagó a las generadoras el precio de nudo corregido por la diferencia con el costo marginal, absorbida por todos los consumidores regulados dentro de ±20% y fijada por resolución exenta, plazo que el Ministerio pudo prorrogar una vez hasta por un año; y ordenó reajustar por decreto los precios de nudo a la banda de precios de mercado.",
       "Un cargo a todos los consumidores regulados es una carga que debe fijarse y repartirse por ley (CPR:II.P21); sus términos básicos son materia de ley (CPR:III.D4), y la potestad reglamentaria ejecuta la ley pero no la prorroga (CPR:III.P4). Aquí los procedimientos quedaron entregados a resoluciones exentas de la Comisión, y el plazo legal pudo prorrogarlo el Ministerio. Q.E.D.",
       None))
V("V.P32", "formal", ["CPR:III.D4", "CPR:III.P4", "CPR:II.P21"],
  "A statutory period that the Ministry may extend, and charges on regulated consumers whose procedure an exempt resolution sets, are valid only if the law fixed the essentials (cap, bearers, duration), which it did except for the extension; the extension power is a reserva legal question.",
  "Un plazo legal que el Ministerio puede prorrogar, y cargos a consumidores regulados cuyo procedimiento fija una resolución exenta, solo son válidos si la ley fijó lo esencial (tope, soportantes, duración), lo que hizo salvo la prórroga; la facultad de prórroga es una cuestión de reserva legal.")

E("V.P33", P, "Art. 30° transitorio",
  "The fifth paragraph of Art. 193, added in 2023 by Law 21.647, applies to the tariff process for distribution for the four years November 2024 to November 2028.",
  "Lo dispuesto en el inciso quinto del artículo 193 se aplicará al proceso de fijación de fórmulas tarifarias",
  ["V.A7", "CPR:II.P25"],
  "As with concessions (V.A7), the statute applies new content to a process under way: a rule enacted in December 2023 governs a tariff fixing for a period beginning in 2024. A concessionaire has no property in a tariff not yet fixed (CPR:II.P25), but the process had begun under the earlier rule. Q.E.D.",
  sch="The sentence in question (IV.D4, Part IV) provides that the 'derechos que haya concedido el Estado a título gratuito', excluded from the VNR, do not include the rural-electrification installations built by distributors and financed through the Fondo Nacional de Desarrollo Regional (FNDR). Distribution tariff studies start well before the period they price, so the 2024–2028 process was probably under way when Law 21.647 was published (general knowledge, not verified against a source).",
  es_=("Lo dispuesto en el inciso quinto del artículo 193, agregado en 2023 por la ley 21.647, se aplica al proceso de fijación de fórmulas tarifarias de distribución del cuadrienio noviembre 2024 – noviembre 2028.",
       "Como con las concesiones (V.A7), la ley aplica un contenido nuevo a un proceso en curso: una norma dictada en diciembre de 2023 rige una fijación tarifaria para un período que comienza en 2024. Un concesionario no tiene propiedad sobre una tarifa aún no fijada (CPR:II.P25), pero el proceso había comenzado bajo la regla anterior. Q.E.D.",
       "La frase en cuestión (IV.D4, Parte IV) dispone que los 'derechos que haya concedido el Estado a título gratuito', excluidos del VNR, no consideran las instalaciones de electrificación rural construidas por las distribuidoras y financiadas a través del Fondo Nacional de Desarrollo Regional (FNDR). Los estudios tarifarios de distribución comienzan bastante antes del período que tarifican, de modo que el proceso 2024–2028 probablemente estaba en curso al publicarse la ley 21.647 (conocimiento general, no verificado contra una fuente)."))
V("V.P33", "tension", ["CPR:II.P25"],
  "If there is no acquired right to a tariff rule until the decree is issued, applying the new paragraph to the pending process is mere 'retrospective' effect and compatible; if the rules in force when the process opened are part of the concessionaire's patrimony, it is retroactive and touches Art. 19 No. 24.",
  "Si no hay derecho adquirido a una regla tarifaria hasta que se dicta el decreto, aplicar el nuevo inciso al proceso pendiente es mero efecto «retrospectivo» y compatible; si las reglas vigentes al abrirse el proceso forman parte del patrimonio del concesionario, es retroactivo y toca el art. 19 N° 24.")

E("V.P34", P, "Título IX",
  "Across its transitions (1982, 2004, 2005, 2023) the statute applies the new regime at once to what is pending, procedures and tariffs alike, while keeping contracts already concluded and installations already in service; payments made in the interval stay provisional until reliquidated.",
  "sin perjuicio de las reliquidaciones a que hubiere lugar, conforme lo dispuesto en el inciso final de este artículo.",
  ["V.P21", "V.P22", "V.P29", "V.P33"],
  "Pending concession applications receive the new content (V.P21) and so do pending tariff processes (V.P33); concluded contracts keep their prices (V.P22); interim payments are recomputed under the new rules (V.P29). Q.E.D.",
  es_=("A lo largo de sus transiciones (1982, 2004, 2005, 2023) la ley aplica de inmediato el nuevo régimen a lo pendiente, sean procedimientos o tarifas, mientras conserva los contratos ya celebrados y las instalaciones ya en servicio; los pagos del intervalo son provisorios hasta su reliquidación.",
       "Las solicitudes de concesión pendientes reciben el nuevo contenido (V.P21), y también los procesos tarifarios pendientes (V.P33); los contratos celebrados conservan sus precios (V.P22); los pagos provisorios se recalculan conforme a las nuevas reglas (V.P29). Q.E.D.",
       None))
flags["V.P34"] = {"kind": "weak",
                  "note": "A reconstruction: the statute states no general intertemporal principle, and V.P29 (reliquidation of past remuneration) fits 'pending' only because the payments were declared provisional.",
                  "note_es": "Es una reconstrucción: la ley no enuncia un principio intertemporal general, y V.P29 (reliquidación de remuneraciones pasadas) encaja en «lo pendiente» solo porque los pagos se declararon provisorios.",
                  "with": []}
flags["V.P10"] = {"kind": "weak",
                  "note": "A synthesis: 'independent' and 'without the ordinary courts' summarize V.P1 and V.P6; the statute does not characterize the Panel in these terms.",
                  "note_es": "Es una síntesis: «independiente» y «sin los tribunales ordinarios» resumen V.P1 y V.P6; la ley no caracteriza así al Panel.",
                  "with": []}

for name, obj in [("lgse_V.json", els), ("es_V.json", es), ("verdicts_V.json", verdicts), ("flags_V.json", flags)]:
    (HERE / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(f"wrote {len(els)} elements, {len(verdicts)} verdicts, {len(flags)} flags")
