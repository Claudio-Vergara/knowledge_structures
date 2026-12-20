"""Part I of the LGSE pilot: Of Foundations, Concessions and Permits.

Covers the preamble, Título I (Arts. 1–10), Título I bis (Arts. 10-1 to 10-6), Título II (Arts. 11–72) and the
definitions of Art. 225. Writes lgse_I.json, es_I.json, verdicts_I.json and flags_I.json.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
D, A, P, C = "definition", "axiom", "proposition", "corollary"

els, es, verdicts, flags = [], {}, {}, {}


def E(id, kind, ref, st, src, parent=None, proof=None, sch=None, proof_es=None, sch_es=None, st_es=None):
    num = int(''.join(c for c in id.split('.')[-1] if c.isdigit()))
    e = {"id": id, "part": "I", "kind": kind, "number": num, "ref": ref, "statement": st,
         "proof": proof, "parent": parent, "source": src, "narrative": []}
    if sch:
        e["scholium"] = sch
    els.append(e)
    t = {"statement": st_es, "proof": proof_es}
    if sch_es:
        t["scholium"] = sch_es
    es[id] = t


def V(id, verdict, against, note, note_es):
    verdicts[id] = {"verdict": verdict, "note": note, "note_es": note_es, "against": against}


# ---------------------------------------------------------------- definitions
E("I.D1", D, "Art. 225° letra a)",
  "By an electrical system, I mean the set of generating plants, storage systems, transport lines, substations and distribution networks, interconnected with one another, that allows electric energy to be generated, stored, transported and distributed.",
  "interconectadas entre sí, que permite generar, almacenar, transportar y distribuir energía eléctrica.",
  st_es="Por sistema eléctrico entiendo el conjunto de instalaciones de centrales eléctricas generadoras, sistemas de almacenamiento, líneas de transporte, subestaciones eléctricas y redes de distribución, interconectadas entre sí, que permite generar, almacenar, transportar y distribuir energía eléctrica.")
E("I.D2", D, "Art. 10-1",
  "By the national electrical system, I mean the single interconnected electrical system meant to cover most of the demand of the country's regulated and free customers, which makes a common electricity market possible.",
  "sistema eléctrico interconectado único, destinado a cubrir la mayor parte de la demanda de clientes regulados y libres del país",
  sch="Art. 225 does not define 'cliente regulado' or 'cliente libre'; the statute uses the pair here and takes the line between them from the price-regulation rules (Arts. 147 and 149, cited in Art. 16).",
  st_es="Por sistema eléctrico nacional entiendo el sistema eléctrico interconectado único, destinado a cubrir la mayor parte de la demanda de clientes regulados y libres del país, que permite conformar un mercado eléctrico común.",
  sch_es="El art. 225 no define 'cliente regulado' ni 'cliente libre'; la ley usa el par aquí y toma la frontera entre ambos de las reglas de fijación de precios (arts. 147 y 149, citados en el art. 16).")
E("I.D3", D, "Arts. 10-2 a 10-4",
  "Systems not connected to the national system are of three kinds: a medium system (more than 1,500 kW of installed generation), an isolated system for small consumers (1,500 kW or less, mainly household and commercial supply of remote localities), and a system for productive processes (mainly supplying the production of goods).",
  "sistema eléctrico con capacidad instalada de generación superior a 1500 kilowatts, que se encuentra desconectado del sistema eléctrico nacional",
  st_es="Los sistemas no conectados al sistema nacional son de tres clases: sistema mediano (capacidad instalada de generación superior a 1.500 kW), sistema aislado para pequeños consumidores (1.500 kW o menos, destinado esencialmente a consumos domiciliarios o comerciales de localidades apartadas) y sistema para procesos productivos (destinado esencialmente a la producción de bienes).")
E("I.D4", D, "Art. 7°",
  "By the electric public service, I mean the supply that a distribution concessionaire gives to final users in its concession zones, or to users outside them who connect to its facilities by their own lines or those of third parties.",
  "Es servicio público eléctrico, el suministro que efectúe una empresa concesionaria de distribución a usuarios finales ubicados en sus zonas de concesión",
  sch="Art. 8 excludes from public service the supply from generating plants, distribution by non-concessionaire cooperatives, and distribution done without a concession. Art. 7 adds transport by the transmission systems (I.P4).",
  st_es="Por servicio público eléctrico entiendo el suministro que efectúa una empresa concesionaria de distribución a usuarios finales ubicados en sus zonas de concesión, o a usuarios fuera de ellas que se conecten a sus instalaciones mediante líneas propias o de terceros.",
  sch_es="El art. 8 excluye del servicio público los suministros efectuados desde instalaciones de generación, la distribución de cooperativas no concesionarias y la distribución que se realice sin concesión. El art. 7 agrega el transporte por los sistemas de transmisión (I.P4).")
E("I.D5", D, "Arts. 2° y 4°",
  "By an electric concession, I mean the title, provisional or definitive, to establish hydraulic generating plants, substations or transport lines, or to establish, operate and exploit public distribution facilities. The provisional concession serves only to study the project of the definitive one, and is not a prerequisite for it.",
  "concesión provisional tiene por objeto permitir el estudio de los proyectos de las obras de aprovechamiento de la concesión definitiva.",
  st_es="Por concesión eléctrica entiendo el título, provisional o definitivo, para establecer centrales hidráulicas productoras, subestaciones o líneas de transporte, o para establecer, operar y explotar instalaciones de servicio público de distribución. La concesión provisional sólo permite estudiar el proyecto de la definitiva y no es requisito previo para obtenerla.")
E("I.D6", D, "Art. 225° letra j)",
  "By a public-service distribution line, I mean a distribution line that a distribution company establishes using a public-service concession.",
  "línea de distribución establecida por una empresa distribuidora haciendo uso de una concesión de servicio público",
  st_es="Por línea de distribución de servicio público entiendo la línea de distribución establecida por una empresa distribuidora haciendo uso de una concesión de servicio público.")
E("I.D7", D, "Art. 225° letra k)",
  "By a final user or consumer, I mean a user who takes the supply of electric energy in order to consume it.",
  "usuario que utiliza el suministro de energía eléctrica para consumirlo",
  st_es="Por usuario o consumidor final entiendo el usuario que utiliza el suministro de energía eléctrica para consumirlo.")
E("I.D8", D, "Art. 225° letra q)",
  "By a user or customer, I mean the natural or legal person who proves ownership of a property or installation that receives electric service.",
  "es la persona natural o jurídica que acredite dominio sobre un inmueble o instalaciones que reciben servicio eléctrico",
  sch="The customer is defined by ownership of the served property, not by who consumes; the consequence is I.P35.",
  st_es="Por usuario o cliente entiendo la persona natural o jurídica que acredite dominio sobre un inmueble o instalaciones que reciben servicio eléctrico.",
  sch_es="El cliente se define por el dominio del inmueble servido, no por quien consume; la consecuencia es I.P35.")
E("I.D9", D, "Art. 8° bis",
  "By the Coordinator, I mean the Coordinador Independiente del Sistema Eléctrico Nacional, the body to whose coordination the generating plants interconnected to the system are subject.",
  "Coordinador Independiente del Sistema Eléctrico Nacional, en adelante el Coordinador",
  sch="The Coordinator's organization and functions are in Título II bis (another Part); Art. 225 does not define it.",
  st_es="Por Coordinador entiendo el Coordinador Independiente del Sistema Eléctrico Nacional, a cuya coordinación quedan sujetas las centrales generadoras interconectadas al sistema.",
  sch_es="La organización y funciones del Coordinador están en el Título II bis (otra Parte); el art. 225 no lo define.")
E("I.D10", D, "Art. 9°",
  "By the authorities of the statute, I mean the Superintendencia de Electricidad y Combustibles (the Superintendency), to which the application of the law belongs, together with the powers of the Comisión Nacional de Energía (the Commission), the municipalities and the Ministry of Energy.",
  "Comisión Nacional de Energía, en adelante la Comisión; a las Municipalidades y al Ministerio de Energía.",
  st_es="Por autoridades de la ley entiendo la Superintendencia de Electricidad y Combustibles (la Superintendencia), a la que corresponde su aplicación, sin perjuicio de las atribuciones de la Comisión Nacional de Energía (la Comisión), de las Municipalidades y del Ministerio de Energía.")
E("I.D11", D, "Art. 225° letra f)",
  "By the marginal cost of supply, I mean the cost incurred to supply one additional unit of product at a given level of production; equivalently, the cost avoided by ceasing to produce the last unit.",
  "Alternativamente, dado un nivel de producción, es el costo que se evita al dejar de producir la última unidad.",
  st_es="Por costo marginal de suministro entiendo el costo en que se incurre para suministrar una unidad adicional de producto para un nivel dado de producción; alternativamente, el costo que se evita al dejar de producir la última unidad.")
E("I.D12", D, "Art. 225° letra i)",
  "By an economically adapted installation, I mean the installation that produces a given quantity at the least cost.",
  "es la instalación que permite producir una cantidad determinada al menor costo",
  sch="This is the yardstick of the tariff Parts: regulated prices remunerate the adapted installation, not the one actually built.",
  st_es="Por instalación económicamente adaptada entiendo la instalación que permite producir una cantidad determinada al menor costo.",
  sch_es="Es la vara de las Partes tarifarias: los precios regulados remuneran la instalación adaptada, no la efectivamente construida.")
E("I.D13", D, "Art. 225° letras c) y d)",
  "By peak power, I mean the maximum power on the annual load curve, the load curve being the graph of the power produced in the system as a function of time.",
  "Potencia de punta: potencia máxima en la curva de carga anual.",
  st_es="Por potencia de punta entiendo la potencia máxima en la curva de carga anual, siendo la curva de carga el gráfico de la potencia producida en el sistema en función del tiempo.")
E("I.D14", D, "Art. 225° letra y)",
  "By firm energy, I mean the expected annual production of electric energy that a generating unit can inject safely into the system, given the certainty of its primary source and its scheduled and forced unavailability; the Commission's technical standard sets its calculation by technology.",
  "Capacidad de producción anual esperada de energía eléctrica que puede ser inyectada al sistema por una unidad de generación de manera segura",
  sch="Art. 225 defines firm energy but not firm power ('potencia de suficiencia'), which the statute regulates elsewhere.",
  st_es="Por energía firme entiendo la capacidad de producción anual esperada de energía eléctrica que una unidad de generación puede inyectar al sistema de manera segura, considerando la certidumbre de su fuente primaria y sus indisponibilidades programadas y forzadas; la Norma Técnica de la Comisión fija su cálculo por tecnología.",
  sch_es="El art. 225 define la energía firme pero no la potencia firme ('potencia de suficiencia'), que la ley regula en otro lugar.")
E("I.D15", D, "Art. 225° letras r), s) y u)",
  "By reliability, I mean the quality of an electrical system determined jointly by its sufficiency (its facilities are adequate to supply its demand), its security and its quality of service (quality of product, of supply and of commercial service).",
  "determinada conjuntamente por la suficiencia, la seguridad y la calidad de servicio",
  st_es="Por confiabilidad entiendo la cualidad de un sistema eléctrico determinada conjuntamente por su suficiencia (sus instalaciones son adecuadas para abastecer su demanda), su seguridad y su calidad de servicio (calidad del producto, del suministro y del servicio comercial).")
E("I.D16", D, "Art. 225° letra t)",
  "By security of service, I mean the capacity of an electrical system, or part of it, to withstand contingencies and minimize the loss of load, through back-up and complementary services.",
  "capacidad de respuesta de un sistema eléctrico, o parte de él, para soportar contingencias y minimizar la pérdida de consumos",
  st_es="Por seguridad de servicio entiendo la capacidad de respuesta de un sistema eléctrico, o parte de él, para soportar contingencias y minimizar la pérdida de consumos, a través de respaldos y de servicios complementarios.")
E("I.D17", D, "Art. 225° letra z)",
  "By complementary services, I mean the services that allow the operation of the system to be coordinated, at least frequency control, voltage control and the service-restoration plan, in normal operation and under contingency.",
  "Son servicios complementarios al menos, el control de frecuencia, el control de tensión y el plan de recuperación de servicio",
  st_es="Por servicios complementarios entiendo las prestaciones que permiten efectuar la coordinación de la operación del sistema, al menos el control de frecuencia, el control de tensión y el plan de recuperación de servicio, en condiciones normales y ante contingencias.")
E("I.D18", D, "Art. 225° letras aa) y ab)",
  "By non-conventional renewable energy, I mean the electricity generated from biomass, hydro under 20,000 kW, geothermal, solar, wind or marine sources, or other renewable means the Commission determines on grounds.",
  "aquella energía eléctrica generada por medios de generación renovables no convencionales",
  sch="Item 7 of letter aa) lets the Commission add other means 'fundadamente', under a procedure set by regulation: an open category whose limits the law sets (renewable, diversifying, low impact).",
  st_es="Por energía renovable no convencional entiendo la energía eléctrica generada por medios de biomasa, hidráulicos de menos de 20.000 kW, geotérmicos, solares, eólicos o de los mares, u otros medios renovables que la Comisión determine fundadamente.",
  sch_es="El numeral 7 de la letra aa) permite a la Comisión agregar otros medios 'fundadamente', conforme al procedimiento que fije el reglamento: una categoría abierta cuyos límites fija la ley (renovable, que diversifique, de bajo impacto).")
E("I.D19", D, "Art. 225° letra ae)",
  "By an energy storage system, I mean equipment able to withdraw energy from the system, transform it into another form, store it and inject it back, contributing to the system's security, sufficiency or economic efficiency.",
  "tecnológico capaz de retirar energía desde el sistema eléctrico, transformarla en otro tipo de energía",
  st_es="Por sistema de almacenamiento de energía entiendo el equipamiento tecnológico capaz de retirar energía del sistema eléctrico, transformarla en otro tipo de energía, almacenarla e inyectarla nuevamente, contribuyendo a la seguridad, suficiencia o eficiencia económica del sistema.")
E("I.D20", D, "Art. 225° letra b)",
  "By a self-producer, I mean whoever operates generating plants mainly to supply its own or third parties' productive consumption at the same connection point, and may have surplus energy to inject into the system.",
  "en el mismo punto de conexión a la red, y que puedan tener excedentes de energía para ser inyectados al sistema eléctrico",
  st_es="Por autoproductor entiendo a quien explota a cualquier título centrales generadoras para abastecer consumos de procesos productivos propios o de terceros en el mismo punto de conexión a la red, y que puede tener excedentes para inyectar al sistema eléctrico.")
E("I.D21", D, "Art. 225° letra ag)",
  "By a generation-consumption system, I mean productive infrastructure (for hydrogen, desalination and the like) with its own renewable generation, connected to the system at a single point, which may withdraw energy through a supplier or inject its surplus.",
  "con capacidad de generación propia, mediante medios de generación renovables, que se conecta al sistema eléctrico a través de un único punto de conexión",
  st_es="Por sistema generación-consumo entiendo la infraestructura productiva (producción de hidrógeno, desalinización y otras) con capacidad de generación propia renovable, conectada al sistema eléctrico por un único punto de conexión, que puede retirar energía a través de un suministrador o inyectarle sus excedentes.")
E("I.D22", D, "Art. 225° letras m) y n)",
  "By typical distribution areas, I mean areas where the cost of providing distribution and the density of customers per kilometre of network are similar; distribution sectors are the territories in which maximum distribution prices to final users are the same.",
  "áreas en que los costos de prestar el servicio de distribución y la densidad de clientes por kilómetro de red son similares entre sí",
  st_es="Por áreas típicas de distribución entiendo las áreas en que los costos de prestar el servicio de distribución y la densidad de clientes por kilómetro de red son similares entre sí; sectores de distribución son los territorios en que los precios máximos de distribución a usuarios finales son los mismos.")
E("I.D23", D, "Arts. 2° N° 4 y 49° a 51°",
  "By an electric servitude, I mean the burden that a definitive concession creates on another's land (the servient estate) in favour of the concessionaire, to occupy, enclose or cross it with the works of the concession: hydro works, aerial or underground lines, and substations.",
  "Para tender líneas aéreas o subterráneas a través de propiedades ajenas",
  st_es="Por servidumbre eléctrica entiendo el gravamen que la concesión definitiva crea sobre un predio ajeno (el predio sirviente) en favor del concesionario, para ocuparlo, cerrarlo o atravesarlo con las obras de la concesión: obras hidroeléctricas, líneas aéreas o subterráneas y subestaciones.")
E("I.D24", D, "Art. 2° N° 3",
  "By a permit, I mean the authorization for transport and distribution lines not subject to concession to use or cross streets, other electric lines and other national goods of public use.",
  "puedan usar y/o cruzar calles, otras líneas eléctricas y otros bienes nacionales de uso público",
  st_es="Por permiso entiendo la autorización para que las líneas de transporte y distribución no sujetas a concesión puedan usar o cruzar calles, otras líneas eléctricas y otros bienes nacionales de uso público.")

# ---------------------------------------------------------------- axioms
E("I.A1", A, "Vistos; DFL 4/20.018",
  "The LGSE is a decree with force of law by which the President fixes the consolidated, coordinated and systematized text of DFL 1 (Minería, 1982) and its later amendments, under Arts. 32 No. 3 and 64 of the Constitution.",
  "Lo dispuesto en los artículos 32º Nº 3 y 64º de la Constitución Política de la República.",
  ["CPR:III.D7", "CPR:III.P25"],
  "A DFL is a norm with the rank of law issued by the President under Art. 64 (CPR:III.D7), which besides delegation (CPR:III.P25) lets the President, in its para. 5, fix the consolidated, coordinated and systematized text of the laws, provided their true sense and scope are not altered. The statute's own preamble invokes that authority. Q.E.D.",
  "The text is a refundido: its substance comes from DFL 1 of 1982 and the laws listed in the considerandos, and every later change (Laws 20.936, 21.194, 21.804, 21.833 and others) was made by law, which the margin notes record.",
  "Un DFL es una norma con rango de ley que dicta el Presidente conforme al art. 64 (CPR:III.D7), que además de la delegación (CPR:III.P25) le permite, en su inc. 5°, fijar el texto refundido, coordinado y sistematizado de las leyes, sin alterar su verdadero sentido y alcance. El propio preámbulo de la ley invoca esa autoridad. Q.E.D.",
  "El texto es un refundido: su sustancia proviene del DFL 1 de 1982 y de las leyes enumeradas en los considerandos, y todo cambio posterior (leyes 20.936, 21.194, 21.804, 21.833 y otras) se hizo por ley, como registran las notas al margen.",
  st_es="La LGSE es un decreto con fuerza de ley por el cual el Presidente fija el texto refundido, coordinado y sistematizado del DFL 1 (Minería, 1982) y sus modificaciones, en virtud de los artículos 32 N° 3 y 64 de la Constitución.")
E("I.A2", A, "Arts. 1° y 2°",
  "The production, transport and distribution of electricity, the regime of concessions and tariffs, and the functions of the State in these matters are governed by this law, which covers concessions, permits, servitudes, prices, safety conditions and the relations of electric companies with the State, municipalities and private persons.",
  "relacionadas con estas materias se regirán por la presente ley.",
  st_es="La producción, el transporte, la distribución, el régimen de concesiones y tarifas de la energía eléctrica y las funciones del Estado relacionadas con estas materias se rigen por esta ley, que comprende las concesiones, permisos, servidumbres, precios, condiciones de seguridad y las relaciones de las empresas eléctricas con el Estado, las Municipalidades y los particulares.")
E("I.A3", A, "Arts. 3° y 4°",
  "A concession is optional: generating plants other than hydraulic ones, private distribution lines and street lighting are not subject to it, and even the works that admit a concession may be built without one if the interested party so wishes.",
  "instalarse sin solicitar concesión, cuando el interesado así lo desee.",
  ["CPR:II.P22"],
  "Everyone may carry on any lawful economic activity, respecting the laws that regulate it (CPR:II.P22); so the State cannot make building a plant or a line depend on its grant, and the concession becomes a title one may seek for the powers it adds, not a licence to enter the activity. Q.E.D.",
  "What a concession adds is the power to impose servitudes (I.A4) and, for distribution, the use of public goods in its zone (I.P1).",
  "Toda persona puede desarrollar cualquier actividad económica lícita, respetando las normas legales que la regulen (CPR:II.P22); por eso el Estado no puede condicionar a su otorgamiento la construcción de una central o de una línea, y la concesión pasa a ser un título que se pide por las facultades que agrega, no una licencia para ingresar a la actividad. Q.E.D.",
  "Lo que la concesión agrega es la facultad de imponer servidumbres (I.A4) y, en distribución, el uso de bienes nacionales de uso público en su zona (I.P1).",
  st_es="La concesión es voluntaria: no están sometidas a ella las centrales distintas de las hidráulicas, las líneas de distribución que no son de servicio público ni el alumbrado público, y aun las obras que admiten concesión pueden instalarse sin solicitarla, cuando el interesado así lo desee.")
E("I.A4", A, "Art. 14°",
  "Electric concessions grant the right to impose on third parties' land the servitudes the law lists, whose constitution and exercise are governed by Chapter V of Título II.",
  "eléctricas otorgan el derecho a imponer",
  ["CPR:II.D2", "CPR:II.P25"],
  "Only the law may impose on property the limitations and obligations that derive from its social function (CPR:II.P25), and that function includes what public utility requires (CPR:II.D2). Electricity networks must cross land their builders do not own, so the law attaches to the concession a power to burden that land. Q.E.D.",
  "Whether a servitude that occupies land permanently with towers and enclosures is a limitation (social function) or a partial deprivation of an essential attribute (expropriation) is the classical question. The statute treats it as a servitude but pays for it on expropriation terms (I.P31–I.P34).",
  "Sólo la ley puede imponer a la propiedad las limitaciones y obligaciones que derivan de su función social (CPR:II.P25), y esa función comprende lo que exige la utilidad pública (CPR:II.D2). Las redes eléctricas deben atravesar terrenos que no pertenecen a quien las construye, de modo que la ley une a la concesión la facultad de gravarlos. Q.E.D.",
  "Si una servidumbre que ocupa el terreno en forma permanente con torres y cierros es una limitación (función social) o una privación parcial de un atributo esencial (expropiación) es la cuestión clásica. La ley la trata como servidumbre, pero la paga en términos expropiatorios (I.P31–I.P34).",
  st_es="Las concesiones eléctricas otorgan el derecho a imponer sobre predios de terceros las servidumbres que la ley enumera, cuya constitución y ejercicio se rigen por el Capítulo V del Título II.")
E("I.A5", A, "Art. 15°",
  "Concessions are granted without prejudice to the rights of third parties legally established with a permit or concession, and in what they do not provide they are subject to the laws, regulations and ordinances in force or issued in the future.",
  "estarán sometidas a las leyes, reglamentos y ordenanzas vigentes o que se dicten en el futuro sobre la materia.",
  ["CPR:II.D4", "CPR:II.P25"],
  "A concession, once granted, is an incorporeal good, and property extends to every kind of incorporeal good (CPR:II.D4); its content may be shaped only by law (CPR:II.P25). The statute therefore declares in advance that what the title leaves open will be filled by the rules in force from time to time. Q.E.D.",
  st_es="Las concesiones se otorgan sin perjuicio del derecho de terceros legalmente establecido con permiso o concesión, y en lo que ellas no prevean quedan sometidas a las leyes, reglamentos y ordenanzas vigentes o que se dicten en el futuro sobre la materia.",
  proof_es="Una vez otorgada, la concesión es un bien incorporal, y la propiedad se extiende a toda clase de bienes incorporales (CPR:II.D4); su contenido sólo puede configurarse por ley (CPR:II.P25). Por eso la ley declara de antemano que lo que el título deja abierto será llenado por las normas vigentes en cada momento. Q.E.D.")
E("I.A6", A, "Art. 11°",
  "Definitive concessions are granted by supreme decree of the Ministry of Energy 'by order of the President', and provisional ones by resolution of the Superintendency; the grant does not exempt the concessionaire from any legal or regulatory norm, in particular environmental ones.",
  "El otorgamiento de las concesiones no eximirá al concesionario del cumplimiento",
  ["CPR:III.P6", "CPR:II.P9"],
  "The President's decrees must be signed by the respective Minister (CPR:III.P6), which the formula 'por orden del Presidente' satisfies. And since the State must protect the right to an environment free of contamination (CPR:II.P9), a grant of the right to build cannot dispense with the environmental rules. Q.E.D.",
  st_es="Las concesiones definitivas se otorgan por decreto supremo del Ministerio de Energía 'por orden del Presidente de la República', y las provisionales por resolución de la Superintendencia; el otorgamiento no exime al concesionario de las normas legales y reglamentarias, en especial las medioambientales.",
  proof_es="Los decretos del Presidente deben llevar la firma del Ministro respectivo (CPR:III.P6), lo que cumple la fórmula 'por orden del Presidente'. Y como el Estado debe tutelar el derecho a vivir en un medio ambiente libre de contaminación (CPR:II.P9), la concesión del derecho a construir no puede dispensar de las normas ambientales. Q.E.D.")
E("I.A7", A, "Arts. 9° y 10°",
  "The regulations issued to apply this law indicate the technical standards the Superintendency must issue with the prior approval of the Commission, and these may be revised periodically as the art progresses.",
  "Estos pliegos podrán ser modificados periódicamente en concordancia con los progresos que ocurran en estas materias.",
  ["CPR:III.P4"],
  "The President may issue the regulations needed to execute the laws (CPR:III.P4); technical standards that change with technology are the kind of detail that execution, not legislation, must supply. Q.E.D.",
  st_es="Los reglamentos que se dicten para la aplicación de esta ley indican los pliegos de normas técnicas que la Superintendencia debe dictar previa aprobación de la Comisión, los que pueden modificarse periódicamente en concordancia con los progresos de la técnica.",
  proof_es="El Presidente puede dictar los reglamentos necesarios para la ejecución de las leyes (CPR:III.P4); las normas técnicas que cambian con la tecnología son el tipo de detalle que debe suplir la ejecución, no la legislación. Q.E.D.")

# ---------------------------------------------------------------- propositions: structure of the industry
E("I.P1", P, "Art. 16°",
  "A public distribution concession grants the right to use national goods of public use for aerial and underground lines in the concession zone; and distribution to users in that zone may be made only under such a concession, except supply to price-unregulated users, supply that uses no public goods, supply under permits granted before the concession, and supply under contracts the parties agree directly.",
  "La distribución de electricidad a usuarios ubicados en una zona de concesión sólo podrá ser efectuada mediante concesión de servicio público de distribución",
  ["I.D4", "I.A3", "CPR:II.P22", "CPR:II.P24"],
  "The public service is the concessionaire's supply in its zone (I.D4). Streets and other national goods of public use belong to the whole Nation and are not open to appropriation (CPR:II.P24), so their use for networks can come only from a title the State grants. Economic activity is otherwise free (CPR:II.P22), and the concession only adds powers (I.A3); hence the reservation reaches only the supply that rides on public goods to regulated users, and every other kind of supply stays open. Q.E.D.",
  st_es="La concesión de servicio público de distribución otorga el derecho a usar bienes nacionales de uso público para tender líneas aéreas y subterráneas en la zona de concesión; y la distribución a usuarios ubicados en esa zona sólo puede efectuarse mediante dicha concesión, salvo los suministros a usuarios no sometidos a regulación de precios, los que no usan bienes nacionales de uso público, los efectuados mediante permisos anteriores a la concesión y los que se pacten directamente por contrato.",
  proof_es="El servicio público es el suministro del concesionario en su zona (I.D4). Las calles y demás bienes nacionales de uso público pertenecen a la Nación toda y no son susceptibles de apropiación (CPR:II.P24), de modo que su uso para redes sólo puede provenir de un título que otorgue el Estado. La actividad económica es, por lo demás, libre (CPR:II.P22), y la concesión sólo agrega facultades (I.A3); por eso la reserva alcanza sólo al suministro que usa bienes públicos para servir a usuarios regulados, y toda otra forma de suministro queda abierta. Q.E.D.")
E("I.P2", P, "Art. 17°",
  "Other distribution concessions may be requested and granted over part or all of an already-conceded territory, the Minister imposing on the new concessionary the same obligations and rights as on the first in the shared territory.",
  "imponiendo al nuevo concesionario las mismas obligaciones y derechos que otorgó al primero en el territorio que será compartido.",
  ["I.P1", "CPR:II.P23"],
  "The concession reserves the zone to concession-based supply (I.P1), not to one concessionaire. Since the State may not discriminate arbitrarily in economic matters (CPR:II.P23), a second entrant in the same territory must receive the same rights and bear the same burdens. Q.E.D.",
  st_es="Pueden solicitarse y otorgarse otras concesiones de distribución por una parte o la totalidad del territorio de concesiones ya otorgadas, imponiendo el Ministro al nuevo concesionario las mismas obligaciones y derechos que otorgó al primero en el territorio compartido.",
  proof_es="La concesión reserva la zona al suministro mediante concesión (I.P1), no a un concesionario. Como el Estado no puede discriminar arbitrariamente en materia económica (CPR:II.P23), un segundo concesionario en el mismo territorio debe recibir los mismos derechos y soportar las mismas cargas. Q.E.D.")
E("I.P3", P, "Art. 18°",
  "Electricity cooperatives that operate as distribution concessionaires may supply non-members in their zone without volume limits, but in exploiting the concession they enjoy none of the tax or other franchises they hold as cooperatives.",
  "En la explotación de tales concesiones, las cooperativas de que trata este artículo no gozarán de franquicias tributarias o de otras de cualquier índole",
  ["I.P1", "CPR:II.P23", "CPR:II.P21"],
  "A cooperative that serves the public under a concession competes in the same reserved activity as other concessionaires (I.P1). The State may not grant arbitrary benefits to a sector (CPR:II.P23), and public burdens must be equally distributed (CPR:II.P21); so the cooperative's tax privileges cannot follow it into the concession. Q.E.D.",
  st_es="Las cooperativas de abastecimiento de energía eléctrica que operen como concesionarias de distribución pueden distribuir sin limitaciones de volumen a quienes no sean socios en su zona, pero en la explotación de la concesión no gozan de las franquicias tributarias ni de otra índole que tengan como cooperativas.",
  proof_es="La cooperativa que sirve al público mediante concesión concurre en la misma actividad reservada que los demás concesionarios (I.P1). El Estado no puede otorgar beneficios arbitrarios a un sector (CPR:II.P23), y las cargas públicas se reparten con igualdad (CPR:II.P21); por eso los privilegios tributarios de la cooperativa no pueden seguirla a la concesión. Q.E.D.")
E("I.P4", P, "Art. 7°",
  "Transport of electricity over the national, zonal and generation-pole transmission systems is also an electric public service; the companies that own or operate the national system must be corporations subject to public-disclosure duties, and may not engage, directly or through related persons, in generation or distribution.",
  "Asimismo, es servicio público eléctrico el transporte de electricidad por sistemas de transmisión",
  ["I.D1", "CPR:II.P22"],
  "Transmission is the link in the electrical system (I.D1) that every generator and every distributor needs; whoever controls it could favour its own generation or distribution. Economic activity is free only 'respecting the laws that regulate it' (CPR:II.P22), and separating the segments is such a law: it regulates who may combine which activities, without closing any of them. Q.E.D.",
  "Law 20.936 (2016) wrote the current text. 'Transmission' as such is not defined in Art. 225; it is defined by its systems in Título III (another Part).",
  "La transmisión es el eslabón del sistema eléctrico (I.D1) que todo generador y todo distribuidor necesita; quien la controle podría favorecer su propia generación o distribución. La actividad económica es libre sólo 'respetando las normas legales que la regulen' (CPR:II.P22), y la separación de segmentos es una de esas normas: regula quién puede combinar qué actividades, sin cerrar ninguna. Q.E.D.",
  "La ley 20.936 (2016) fijó el texto vigente. La 'transmisión' como tal no está definida en el art. 225; se define por sus sistemas en el Título III (otra Parte).",
  st_es="Es también servicio público eléctrico el transporte de electricidad por los sistemas de transmisión nacional, zonal y para polos de desarrollo de generación; las empresas propietarias u operadoras del sistema nacional deben constituirse como sociedades anónimas sujetas a obligaciones de información y publicidad, y no pueden dedicarse, por sí ni por personas relacionadas, a la generación ni a la distribución.")
E("I.P5", P, "Art. 7°",
  "No company operating in another segment of the electrical system, and no price-unregulated user, may hold directly or indirectly more than 8% of the total investment value of the national transmission system; and generators, distributors and unregulated users together may not hold more than 40%. The statute itself calls these 'limitations on property'.",
  "La participación individual de empresas que operan en cualquier otro segmento del sistema eléctrico, o de los usuarios no sometidos a fijación de precios",
  ["I.P4", "CPR:II.P22", "CPR:II.P24"],
  "The separation of segments (I.P4) would be hollow if a generator could own the transmission company instead of being it. Economic activity is free within the laws that regulate it (CPR:II.P22), and the freedom to acquire every kind of good (CPR:II.P24) is the freedom these caps restrict. Q.E.D.",
  "The text says 'Estas limitaciones a la propiedad': it limits the acquisition of shares, not their use, which is the case Art. 19 No. 23 para. 2 reserves to a qualified-quorum law.",
  "La separación de segmentos (I.P4) sería vacía si un generador pudiera ser dueño de la transmisora en vez de serlo él mismo. La actividad económica es libre dentro de las normas que la regulan (CPR:II.P22), y la libertad para adquirir toda clase de bienes (CPR:II.P24) es la libertad que estos topes restringen. Q.E.D.",
  "El texto dice 'Estas limitaciones a la propiedad': limita la adquisición de acciones, no su uso, que es el caso que el art. 19 N° 23 inciso 2° reserva a una ley de quórum calificado.",
  st_es="Ninguna empresa que opere en otro segmento del sistema eléctrico, ni usuario no sometido a fijación de precios, puede participar directa o indirectamente en más del 8% del valor de inversión total del sistema de transmisión nacional; y en conjunto generadoras, distribuidoras y usuarios no regulados no pueden exceder del 40%. La propia ley las llama 'limitaciones a la propiedad'.")
E("I.P6", P, "Art. 7°",
  "Owners of facilities built before they were declared part of the national system may keep them beyond the caps, though these count toward the 40% limit; but within one year of the declaring decree they must form transmission companies, and they may not share in the ownership of any expansion of that system.",
  "Los propietarios de las instalaciones construidas con anterioridad a que sean definidas como pertenecientes al sistema nacional",
  ["I.P5", "CPR:II.P25"],
  "The caps (I.P5) would otherwise force the sale of facilities lawfully built; and no one may be deprived of their property except by expropriation (CPR:II.P25). So the law lets existing owners keep what they have, but imposes the separated corporate form on them and shuts them out of the future growth of the system. Q.E.D.",
  st_es="Los propietarios de instalaciones construidas antes de ser definidas como parte del sistema nacional pueden mantener su propiedad por sobre los topes, aunque ellas se computan en el límite del 40%; pero deben constituir sociedades de giro de transmisión dentro de un año desde el decreto que las declara nacionales, y no pueden participar en la propiedad de ninguna ampliación de ese sistema.",
  proof_es="De otro modo los topes (I.P5) obligarían a vender instalaciones construidas lícitamente; y nadie puede ser privado de su propiedad sino por expropiación (CPR:II.P25). Por eso la ley permite a los dueños existentes conservar lo que tienen, pero les impone la forma societaria separada y los excluye del crecimiento futuro del sistema. Q.E.D.")
E("I.P7", P, "Arts. 8° bis y 8° ter",
  "Whoever operates generating plants subject to the Coordinator, or complementary-service or storage facilities connected to the national system, must form a company domiciled in Chile; distribution concessionaires must be corporations subject to disclosure and related-party rules, with distribution as their exclusive line of business, while those of medium and isolated systems and cooperatives keep separate accounts.",
  "Asimismo, deberán tener giro exclusivo de distribución de energía eléctrica.",
  ["I.D9", "I.D4", "CPR:II.P22", "CPR:II.P29"],
  "Plants coordinated by the Coordinator (I.D9) and the public service (I.D4) are activities whose costs and conduct the State must be able to see; the law regulating an economic activity (CPR:II.P22) may therefore prescribe the form of the vehicle that carries it on, provided the requirement does not prevent its free exercise (CPR:II.P29). Q.E.D.",
  st_es="Quien explote centrales sujetas a la coordinación del Coordinador, o instalaciones de servicios complementarios o de almacenamiento interconectadas al sistema nacional, debe constituir una sociedad con domicilio en Chile; las concesionarias de distribución deben ser sociedades anónimas sujetas a obligaciones de información y a las normas sobre partes relacionadas, con giro exclusivo de distribución, mientras las de sistemas medianos y aislados y las cooperativas llevan contabilidad separada.",
  proof_es="Las centrales coordinadas por el Coordinador (I.D9) y el servicio público (I.D4) son actividades cuyos costos y conducta el Estado debe poder ver; la ley que regula una actividad económica (CPR:II.P22) puede por tanto prescribir la forma del vehículo que la desarrolla, siempre que el requisito no impida su libre ejercicio (CPR:II.P29). Q.E.D.")
E("I.P8", P, "Arts. 10-5 y 10-6",
  "The Commission categorizes the systems not connected to the national system as medium, isolated or productive, every five years and through a transparent, public and participatory process ending in a founded exempt resolution; the procedure and criteria are set by regulation, and a recategorized system meets its new regime progressively under a plan the Commission sets.",
  "interconectados al sistema eléctrico nacional serán categorizados por la Comisión como sistema mediano, sistema aislado para pequeños consumidores o sistema para procesos productivos",
  ["I.D2", "I.D3", "I.D10", "CPR:III.P4"],
  "The categories (I.D3) are defined by the law against the national system (I.D2) with numerical thresholds, so assigning a system to one of them is applying the law, which belongs to the authorities the statute names (I.D10) under the President's power to execute the laws (CPR:III.P4). Q.E.D.",
  "Added by Law 21.804 (2026).",
  "Las categorías (I.D3) están definidas por la ley respecto del sistema nacional (I.D2) con umbrales numéricos, de modo que asignar un sistema a una de ellas es aplicar la ley, lo que corresponde a las autoridades que la ley señala (I.D10) en ejercicio de la potestad de ejecución de las leyes (CPR:III.P4). Q.E.D.",
  "Agregado por la ley 21.804 (2026).",
  st_es="La Comisión categoriza los sistemas no interconectados al sistema nacional como medianos, aislados o para procesos productivos, cada cinco años y mediante un proceso transparente, público y participativo que concluye en una resolución exenta fundada; el procedimiento y los criterios los fija el reglamento, y el sistema que cambia de categoría cumple su nuevo régimen en forma progresiva según el plan que fije la Comisión.")

# ---------------------------------------------------------------- the grant
E("I.P9", P, "Art. 13°",
  "Electric concessions may be granted only to Chilean citizens and to companies constituted under the laws of the country, and never to sociedades en comandita por acciones.",
  "del país. Sin embargo, no podrán otorgarse concesiones eléctricas a sociedades en comandita por acciones.",
  ["I.A3", "CPR:I.D7", "CPR:II.P22"],
  "Since the concession only adds powers to a free activity (I.A3), the law may set who can hold those powers. It chooses citizens, in the constitutional sense (CPR:I.D7), and Chilean companies, while the activity itself remains open to everyone (CPR:II.P22). Q.E.D.",
  "A foreign national can still obtain a concession through a company constituted in Chile, so the rule bites mainly on natural persons who are foreigners or Chileans without citizenship (minors).",
  "Como la concesión sólo agrega facultades a una actividad libre (I.A3), la ley puede fijar quién puede ser titular de esas facultades. Elige a los ciudadanos, en el sentido constitucional (CPR:I.D7), y a las sociedades chilenas, mientras la actividad misma sigue abierta a toda persona (CPR:II.P22). Q.E.D.",
  "Un extranjero puede obtener igualmente una concesión mediante una sociedad constituida en Chile, de modo que la regla afecta sobre todo a personas naturales extranjeras o a chilenos sin ciudadanía (menores de edad).",
  st_es="Las concesiones eléctricas sólo pueden otorgarse a ciudadanos chilenos y a sociedades constituidas conforme a las leyes del país, y nunca a sociedades en comandita por acciones.")
E("I.P10", P, "Art. 26°",
  "If two or more applicants, whether or not provisional concessionaires, seek a definitive concession in the same area, the Minister of Energy holds a public tender for the concession rights and determines to which of them the concession is granted.",
  "El Ministro de Energía determinará a cuál o cuáles de ellos deberá otorgarse concesión definitiva.",
  ["I.D5", "I.A6", "CPR:II.P23", "CPR:I.P7"],
  "A definitive concession (I.D5) is granted by ministerial decree (I.A6). Where applicants compete, the State must choose without arbitrary discrimination (CPR:II.P23), and the Minister may exercise only the power the law expressly confers (CPR:I.P7); the law answers with a public tender, but leaves the choice itself to the Minister. Q.E.D.",
  st_es="Si dos o más peticionarios, sean o no concesionarios provisionales, solicitan concesión definitiva en una misma área, el Ministro de Energía realiza una licitación pública por los derechos de concesión y determina a cuál o cuáles de ellos debe otorgarse.",
  proof_es="La concesión definitiva (I.D5) se otorga por decreto ministerial (I.A6). Cuando los peticionarios compiten, el Estado debe elegir sin discriminación arbitraria (CPR:II.P23), y el Ministro sólo puede ejercer la potestad que la ley le confiere expresamente (CPR:I.P7); la ley responde con una licitación pública, pero deja la elección misma al Ministro. Q.E.D.")
E("I.P11", P, "Arts. 19° a 21° y 24°",
  "A provisional concession is requested from the Superintendency, which checks admissibility within fifteen days, publishes the application on its website, in national and regional newspapers, by radio and in the affected municipalities, hears the observations of owners and interested parties, and decides on founded grounds; it lasts at most two years, extendable once by two more, and does not prevent other provisional concessions in the same place.",
  "La Superintendencia resolverá fundadamente acerca de las solicitudes de concesiones provisionales",
  ["I.D5", "I.D10", "CPR:I.P8"],
  "The provisional concession serves only for studies (I.D5) and is granted by the Superintendency (I.D10). The acts of State organs and their grounds are public (CPR:I.P8), so the application is published to everyone it may affect, and the decision is founded. Q.E.D.",
  "Art. 20 provides that if the Superintendency or the municipalities fail to publish, the procedure is unaffected and only their responsibility is engaged.",
  "La concesión provisional sólo sirve para estudios (I.D5) y la otorga la Superintendencia (I.D10). Son públicos los actos de los órganos del Estado y sus fundamentos (CPR:I.P8), de modo que la solicitud se publica a todos los que pueda afectar y la decisión es fundada. Q.E.D.",
  "El art. 20 dispone que si la Superintendencia o los municipios no efectúan las publicaciones, el procedimiento no se ve afectado y sólo se compromete su responsabilidad.",
  st_es="La concesión provisional se solicita a la Superintendencia, que revisa su admisibilidad en quince días, publica la solicitud en su sitio electrónico, en diarios nacionales y regionales, por radio y en los municipios afectados, oye las observaciones de dueños e interesados y resuelve fundadamente; dura a lo más dos años, prorrogables por otros dos, y no impide otorgar otras provisionales en igual ubicación.")
E("I.P12", P, "Art. 22°",
  "A provisional concession entitles its holder to obtain from the local judge a permit to carry out, on fiscal, municipal or private land, the measurements and studies the definitive project needs; the same judge fixes, at the request of owners, the indemnities for the damage caused, and may require cautions to secure them.",
  "las mediciones y estudios que sean necesarios para la preparación del proyecto definitivo de las obras",
  ["I.P11", "CPR:II.P25", "CPR:IV.A1"],
  "The provisional concession exists to study the project (I.P11), which requires entering land the applicant does not own. Entry is a burden on property, admissible only by law and with compensation of the damage (CPR:II.P25); and deciding disputes over it belongs to the courts (CPR:IV.A1), so it is the judge, not the Superintendency, who grants the permit and fixes the indemnity. Q.E.D.",
  st_es="La concesión provisional da derecho a obtener del Juez de Letras respectivo el permiso para practicar, en terrenos fiscales, municipales o particulares, las mediciones y estudios necesarios para el proyecto definitivo; el mismo juez fija, a petición de los dueños, las indemnizaciones por los perjuicios causados, y puede exigir cauciones para asegurarlas.",
  proof_es="La concesión provisional existe para estudiar el proyecto (I.P11), lo que exige entrar en terrenos ajenos. La entrada es un gravamen sobre la propiedad, admisible sólo por ley y con reparación del daño (CPR:II.P25); y resolver las contiendas sobre ella corresponde a los tribunales (CPR:IV.A1), de modo que es el juez, y no la Superintendencia, quien concede el permiso y fija la indemnización. Q.E.D.")
E("I.P13", P, "Arts. 25° a 27° bis",
  "A definitive concession is requested from the Superintendency with the plans of the works, the public goods to be used, the properties to be crossed and the special plans of the servitudes; once it is admitted, the applicant must notify those plans to every affected owner, judicially or by notary, and publish an extract in national and regional newspapers and by radio.",
  "los planos especiales a que se refiere la letra h) del artículo 25º serán puestos por el solicitante, a su costa, en",
  ["I.D5", "I.D23", "CPR:I.P8", "CPR:II.D3"],
  "The definitive concession (I.D5) carries servitudes over identified land (I.D23), so those who will bear them must know of it before the decision. Publicity of State procedures (CPR:I.P8) and the guarantee of a rational and just procedure (CPR:II.D3) require personal notice to each owner, and public notice to everyone else. Q.E.D.",
  st_es="La concesión definitiva se solicita a la Superintendencia con los planos de las obras, los bienes nacionales de uso público que se ocuparán, las propiedades que se atravesarán y los planos especiales de servidumbres; declarada admisible, el solicitante debe notificar esos planos a cada dueño afectado, judicial o notarialmente, y publicar un extracto en diarios nacionales y regionales y por radio.",
  proof_es="La concesión definitiva (I.D5) lleva consigo servidumbres sobre predios determinados (I.D23), de modo que quienes las soportarán deben conocerla antes de la decisión. La publicidad de los procedimientos del Estado (CPR:I.P8) y la garantía de un procedimiento racional y justo (CPR:II.D3) exigen notificación personal a cada dueño y publicidad para los demás. Q.E.D.")
E("I.P14", P, "Art. 27° ter",
  "Affected owners and interested parties may file observations or oppositions within thirty days; observations may rest only on a wrong identification of the property or its owner, a safety strip reaching undeclared properties, or a missing requirement, and oppositions only on the exemptions of Arts. 53 and 54; anything else is dismissed outright.",
  "Las oposiciones deberán fundarse en alguna de las circunstancias establecidas en los artículos 53º y 54º",
  ["I.P13", "CPR:II.D3", "CPR:II.P4"],
  "Notice (I.P13) gives owners the chance to be heard, which due process requires (CPR:II.D3, CPR:II.P4). But the law confines what they may argue to errors of identification and to the legal exemptions, so that the route of the line itself, and the need for the burden, are not open to challenge in the procedure. Q.E.D.",
  st_es="Los dueños afectados y los interesados pueden formular observaciones u oposiciones dentro de treinta días; las observaciones sólo pueden basarse en la errónea identificación del predio o de su dueño, en que la franja de seguridad abarque predios no declarados o en el incumplimiento de algún requisito, y las oposiciones sólo en las exenciones de los arts. 53 y 54; las demás se desechan de plano.",
  proof_es="La notificación (I.P13) da a los dueños la oportunidad de ser oídos, que el debido proceso exige (CPR:II.D3, CPR:II.P4). Pero la ley limita lo que pueden alegar a errores de identificación y a las exenciones legales, de modo que el trazado mismo de la línea, y la necesidad del gravamen, no pueden discutirse en el procedimiento. Q.E.D.")
E("I.P15", P, "Art. 29°",
  "The Minister of Energy, on the Superintendency's report and with the authorization of the Border Directorate where required, decides on founded grounds on the definitive concession within fifteen days; the decree of grant approves the servitude plans and is published in the Diario Oficial and on the Ministry's website. Transmission projects may be split into sections.",
  "resolverá fundadamente acerca de la solicitud de concesión definitiva",
  ["I.A6", "I.P13", "CPR:I.D4"],
  "Definitive concessions are granted by supreme decree (I.A6) after the procedure that informs the owners (I.P13). An organ acts validly only within its competence and in the form the law prescribes (CPR:I.D4), so the Minister decides on the report the law requires, with reasons, and within the term. Q.E.D.",
  st_es="El Ministro de Energía, previo informe de la Superintendencia y con autorización de la Dirección Nacional de Fronteras y Límites cuando corresponda, resuelve fundadamente la solicitud de concesión definitiva en quince días; el decreto de otorgamiento aprueba los planos de servidumbres y se publica en el Diario Oficial y en el sitio electrónico del Ministerio. Los proyectos de transmisión pueden dividirse en tramos.",
  proof_es="Las concesiones definitivas se otorgan por decreto supremo (I.A6) después del procedimiento que informa a los dueños (I.P13). Un órgano actúa válidamente sólo dentro de su competencia y en la forma que prescribe la ley (CPR:I.D4), de modo que el Ministro resuelve con el informe que la ley exige, fundadamente y dentro de plazo. Q.E.D.")
E("I.P16", P, "Art. 31° bis",
  "Disputes between electric concession holders, or between them and holders of mining, geothermal or water rights and similar titles, arising from their exercise, go to an arbitrator of the kind in Art. 223 of the Código Orgánico de Tribunales; and in any case the existence of third parties' rights, permits or concessions on the land is no obstacle to granting and exercising electric concessions or servitudes.",
  "no constituirá un obstáculo para el otorgamiento y ejercicio de concesiones o servidumbres eléctricas",
  ["I.A4", "CPR:II.P26.C1", "CPR:II.P27", "CPR:IV.A1"],
  "Electric servitudes must be able to cross land already burdened with other titles (I.A4). But a mining concession is protected by the guarantee of property (CPR:II.P26.C1), and so are water rights (CPR:II.P27); the law resolves the conflict by subordinating the other titles to the electric one and sending the dispute to an arbitrator, a tribunal established by law (CPR:IV.A1). Q.E.D.",
  st_es="Las dificultades entre titulares de concesiones eléctricas, o entre éstos y titulares de concesiones mineras, geotérmicas, derechos de aguas y títulos semejantes, con ocasión de su ejercicio, se someten a un árbitro de los del art. 223 del Código Orgánico de Tribunales; y en todo caso la existencia de otros derechos, permisos o concesiones de terceros en el predio no obsta al otorgamiento y ejercicio de concesiones o servidumbres eléctricas.",
  proof_es="Las servidumbres eléctricas deben poder atravesar predios ya gravados con otros títulos (I.A4). Pero la concesión minera está protegida por la garantía de propiedad (CPR:II.P26.C1), y también los derechos de aguas (CPR:II.P27); la ley resuelve el conflicto subordinando los otros títulos al eléctrico y enviando la contienda a un árbitro, tribunal establecido por la ley (CPR:IV.A1). Q.E.D.")
E("I.P17", P, "Arts. 34° bis y 60°",
  "When a judge in a summary possessory action orders works under an electric concession to stop, the order's effects are suspended if the concessionaire deposits a caution, fixed by the judge, to answer for demolition or damages; owners of non-conventional renewable works may do the same against actions based on mining or geothermal concessions, except on indigenous or agricultural-community land without the owners' consent. The servitude rights of Arts. 50 to 52 are exercised in full notwithstanding pending actions.",
  "una concesión eléctrica, se suspenderán los efectos de dicha orden de paralización o suspensión de obras si el concesionario consigna",
  ["I.A4", "CPR:II.P3", "CPR:IV.P2"],
  "The concession carries the power to build over others' land (I.A4), which a stop-work order could freeze for years. The law does not take the case from the court (CPR:IV.P2), which still fixes the caution and decides; but it gives concessionaires, and not other builders, a way to continue while the case runs, a difference that must have a reasonable ground to avoid being arbitrary (CPR:II.P3). Q.E.D.",
  st_es="Cuando en un juicio posesorio sumario el juez decreta la paralización de obras que se ejecutan en virtud de una concesión eléctrica, se suspenden los efectos de la orden si el concesionario consigna una caución, fijada por el juez, para responder de la demolición o de los perjuicios; los titulares de obras de generación renovable no convencional pueden hacer lo mismo frente a acciones fundadas en concesiones mineras o geotérmicas, salvo en tierras indígenas o de comunidades agrícolas sin acuerdo de sus dueños. Los derechos de servidumbre de los arts. 50 a 52 se ejercen plenamente, sin perjuicio de las acciones judiciales pendientes.",
  proof_es="La concesión lleva consigo la facultad de construir en terreno ajeno (I.A4), que una orden de paralización podría congelar por años. La ley no sustrae la causa al tribunal (CPR:IV.P2), que sigue fijando la caución y resolviendo; pero da a los concesionarios, y no a otros constructores, una vía para continuar mientras el juicio sigue, diferencia que debe tener un fundamento razonable para no ser arbitraria (CPR:II.P3). Q.E.D.")
E("I.P18", P, "Arts. 12° y 35° a 38°",
  "Permits for lines not subject to concession to use national goods of public use are granted by the municipality, on a published application and after consulting the Superintendency, by founded decision, for at most thirty years renewable; the municipality may suspend or revoke a permit by founded decree when it finds that the law or its regulations are not being complied with.",
  "La Municipalidad resolverá fundadamente sobre la solicitud presentada",
  ["I.D24", "CPR:II.P24", "CPR:V.D6", "CPR:I.P8"],
  "A permit (I.D24) authorizes a private line to occupy goods that belong to the whole Nation (CPR:II.P24), so it is precarious and temporary, never ownership. Streets are the commune's concern, and the municipality is the organ that meets local needs (CPR:V.D6); its decisions, being acts of a State organ, are founded and public (CPR:I.P8). Q.E.D.",
  st_es="Los permisos para que líneas no sujetas a concesión usen bienes nacionales de uso público los otorga la Municipalidad, sobre solicitud publicada y previa consulta a la Superintendencia, por resolución fundada, por un plazo máximo de treinta años renovable; la Municipalidad puede suspender o dejar sin efecto el permiso por decreto fundado cuando compruebe que no se cumple la ley o sus reglamentos.",
  proof_es="El permiso (I.D24) autoriza a una línea privada a ocupar bienes que pertenecen a la Nación toda (CPR:II.P24), de modo que es precario y temporal, nunca dominio. Las calles son asunto de la comuna, y la municipalidad es el órgano que satisface las necesidades locales (CPR:V.D6); sus decisiones, como actos de un órgano del Estado, son fundadas y públicas (CPR:I.P8). Q.E.D.")

# ---------------------------------------------------------------- caducity and transfer
E("I.P19", P, "Arts. 39° y 40°",
  "A definitive concession lapses before entering into operation if the works are not begun, or two-thirds of them not executed, within the set terms, absent force majeure or another grave cause the Superintendency finds; the lapse is declared by founded supreme decree, and the former concessionaire may remove its installations within the term the Superintendency fixes.",
  "La caducidad será declarada por el Presidente de la República mediante decreto supremo fundado.",
  ["I.D5", "I.A6", "CPR:I.P7"],
  "The definitive concession (I.D5) is granted by decree on the strength of a project with deadlines (I.A6); a title that is never used would only block others. The President may take it back only on the grounds the law lists (CPR:I.P7), by a founded decree. Q.E.D.",
  st_es="La concesión definitiva caduca antes de entrar en explotación si no se inician los trabajos, o no se ejecutan dos tercios de las obras, dentro de los plazos fijados, salvo fuerza mayor u otra causal grave calificada por la Superintendencia; la caducidad se declara por decreto supremo fundado, y el ex concesionario puede retirar sus instalaciones dentro del plazo que fije la Superintendencia.",
  proof_es="La concesión definitiva (I.D5) se otorga por decreto sobre la base de un proyecto con plazos (I.A6); un título que nunca se usa sólo bloquearía a otros. El Presidente puede dejarla sin efecto sólo por las causales que la ley enumera (CPR:I.P7), mediante decreto fundado. Q.E.D.")
E("I.P20", P, "Arts. 41° a 45°",
  "The President may by founded supreme decree declare the lapse of a distribution concession in operation if the quality of service falls short of the legal, regulatory or concession standards and is not remedied when required, or if it was transferred without authorization; the Superintendency then intervenes and a provisional administrator is named, the assets are auctioned within a year, and the balance, after expenses, goes to the former owner, creditors and claimants being unable to oppose the auction.",
  "Si la calidad del servicio suministrado no corresponde a las exigencias preestablecidas en esta ley o en sus reglamentos",
  ["I.P19", "I.D4", "CPR:II.P25", "CPR:II.D3", "CPR:III.P9"],
  "Like the lapse before operation (I.P19), this lapse withdraws a title whose purpose is not being met, here the public service (I.D4), which cannot be interrupted, hence the intervention. But the concessionaire's network is its property, and no one may be deprived of property except by expropriation with prior indemnity (CPR:II.P25); the law answers with a forced sale that returns the net price, decided by decree without a prior hearing being spelled out (CPR:II.D3), leaving the concessionaire the general claim before the courts against the Administration (CPR:III.P9). Q.E.D.",
  st_es="El Presidente puede declarar por decreto supremo fundado la caducidad de una concesión de distribución en explotación si la calidad del servicio no corresponde a las exigencias legales, reglamentarias o del decreto de concesión y no se remedia en el plazo requerido, o si se transfirió sin autorización; la Superintendencia interviene entonces y se designa un administrador provisional, los bienes se licitan dentro de un año y el saldo, deducidos los gastos, se entrega al ex propietario, sin que acreedores ni litigantes puedan oponerse a la licitación.",
  proof_es="Como la caducidad anterior a la explotación (I.P19), esta caducidad retira un título cuyo fin no se cumple, aquí el servicio público (I.D4), que no puede interrumpirse, de ahí la intervención. Pero la red del concesionario es de su propiedad, y nadie puede ser privado de su propiedad sino por expropiación con indemnización previa (CPR:II.P25); la ley responde con una venta forzada que restituye el precio neto, decidida por decreto sin que se explicite una audiencia previa (CPR:II.D3), dejando al concesionario el reclamo general ante los tribunales contra la Administración (CPR:III.P9). Q.E.D.")
E("I.P20.C1", C, "Art. 46°",
  "Hence a concession that lapses for want of completed works may, if the President deems it convenient for the general interest, be sold by public tender under the same rules, the buyer being bound to finish the works.",
  "podrá disponer que la concesión sea enajenada en licitación pública",
  ["I.P20"],
  "The auction procedure of I.P20 is extended to a concession that lapsed before its works were finished. Q.E.D.",
  "Art. 46 refers to 'the cause of No. 3 of Art. 39', but Art. 39 as amended (margin note D.O. 07.07.2023) has only Nos. 1 and 2. The cross-reference is dangling; the most plausible reading is the lapse for unfinished works, now No. 2.",
  "El procedimiento de licitación de I.P20 se extiende a la concesión que caducó antes de terminar sus obras. Q.E.D.",
  "El art. 46 se remite a 'la causal del N° 3 del artículo 39°', pero el art. 39 vigente (nota al margen D.O. 07.07.2023) sólo tiene los números 1 y 2. La remisión quedó en el aire; la lectura más plausible es la caducidad por obras no terminadas, hoy el N° 2.",
  st_es="Por tanto, la concesión caducada por no haberse terminado sus obras puede, si el Presidente lo estima conveniente para el interés general, enajenarse en licitación pública conforme a las mismas reglas, obligándose el adquirente a terminar las obras.")
E("I.P21", P, "Art. 47°",
  "A distribution concession, or part of it, may not be transferred by any act that transfers its ownership or right of exploitation without the prior authorization of the Ministry of Energy, after hearing the Superintendency and the Commission; the Commission reports whether the transfer causes efficiency losses, which, if authorized anyway, may not be passed on to regulated tariffs; the acquirer must meet every condition to be a concessionaire within six months.",
  "la pérdida de eficiencia producto de la transferencia no deberá ser reflejada en las tarifas",
  ["I.D4", "CPR:II.P22", "CPR:II.P25"],
  "The concession carries the public service (I.D4), whose cost regulated customers pay. Only the law may regulate how property is disposed of (CPR:II.P25), and economic activity is free within the laws that regulate it (CPR:II.P22); so the law may make the transfer depend on an authorization and keep its costs off the tariffs, without forbidding it. Q.E.D.",
  "The text twice says 'El el Ministerio de Energía', and in its fourth paragraph gives the power to authorize despite efficiency losses to the 'Ministerio de Economía, Fomento y Reconstrucción', though the first paragraph (as amended by Law 20.402) gives the authorization to the Ministry of Energy. An update was missed.",
  "La concesión lleva consigo el servicio público (I.D4), cuyo costo pagan los clientes regulados. Sólo la ley puede establecer el modo de disponer de la propiedad (CPR:II.P25), y la actividad económica es libre dentro de las normas que la regulan (CPR:II.P22); por eso la ley puede sujetar la transferencia a autorización y mantener sus costos fuera de las tarifas, sin prohibirla. Q.E.D.",
  "El texto dice dos veces 'El el Ministerio de Energía', y en su inciso cuarto entrega la facultad de autorizar pese a las pérdidas de eficiencia al 'Ministerio de Economía, Fomento y Reconstrucción', aunque el inciso primero (modificado por la ley 20.402) entrega la autorización al Ministerio de Energía. Quedó una actualización pendiente.",
  st_es="No puede transferirse una concesión de distribución, o parte de ella, por ningún acto que transfiera el dominio o el derecho de explotación, sin autorización previa del Ministerio de Energía, oídas la Superintendencia y la Comisión; la Comisión informa si la transferencia genera pérdidas de eficiencia, las que, si se autoriza igualmente, no pueden reflejarse en las tarifas reguladas; el adquirente debe cumplir dentro de seis meses todas las condiciones para ser concesionario.")

# ---------------------------------------------------------------- servitudes
E("I.P22", P, "Arts. 48° a 51°",
  "The servitudes are established according to the special plans approved in the concession decree: hydro concessions give the right to occupy the land for the works, to occupy and enclose up to half a hectare by the intake, and the land for reservoirs, canals, plants and access; line, substation and distribution concessions give the right to lay aerial or underground lines across others' property and to occupy and enclose the land the transport and the substations need.",
  "Para ocupar y cerrar los terrenos necesarios para embalses",
  ["I.A4", "I.D23", "I.P15"],
  "The concession grants the right to impose servitudes (I.A4), and an electric servitude is the burden of the works on the servient estate (I.D23); its extent is fixed by the plans approved in the decree of grant (I.P15), so the concessionaire may claim no more land than those plans show. Q.E.D.",
  st_es="Las servidumbres se establecen conforme a los planos especiales aprobados en el decreto de concesión: las concesiones hidráulicas dan derecho a ocupar los terrenos para las obras, a ocupar y cerrar hasta media hectárea junto a la bocatoma y los terrenos para embalses, canales, centrales y caminos de acceso; las de líneas, subestaciones y distribución dan derecho a tender líneas aéreas o subterráneas a través de propiedades ajenas y a ocupar y cerrar los terrenos que requieren el transporte y las subestaciones.",
  proof_es="La concesión otorga el derecho a imponer servidumbres (I.A4), y la servidumbre eléctrica es el gravamen de las obras sobre el predio sirviente (I.D23); su extensión la fijan los planos aprobados en el decreto de otorgamiento (I.P15), de modo que el concesionario no puede reclamar más terreno que el que muestran esos planos. Q.E.D.")
E("I.P23", P, "Arts. 52° y 53°",
  "Owners of electric lines that use servitudes or national goods of public use must allow their poles, towers and other installations to be used to establish other lines; and the owner of land already crossed by lines may demand that a new servitude use the existing ones, the Superintendency deciding, after hearing the parties, whether the new concessionaire must accept.",
  "La Superintendencia, oídos los interesados, resolverá si el nuevo concesionario debe aceptar esta obligación",
  ["I.P22", "CPR:II.D2", "CPR:II.P25"],
  "A line that holds a servitude (I.P22) or occupies public goods already enjoys a burden imposed on others for the public utility, which the social function of property comprises (CPR:II.D2); the law extends that function to the line itself, obliging it to share its supports, so that the land is burdened once. But the poles are the line owner's property, whose limitations only the law may set (CPR:II.P25), and Art. 52 itself names no compensation. Q.E.D.",
  st_es="Los propietarios de líneas eléctricas que usan servidumbres o bienes nacionales de uso público deben permitir el uso de sus postes, torres y demás instalaciones para establecer otras líneas; y el dueño de un predio ya atravesado por líneas puede exigir que una nueva servidumbre aproveche las existentes, resolviendo la Superintendencia, oídos los interesados, si el nuevo concesionario debe aceptarlo.",
  proof_es="Una línea que goza de servidumbre (I.P22) u ocupa bienes públicos ya disfruta de un gravamen impuesto a otros por utilidad pública, que la función social de la propiedad comprende (CPR:II.D2); la ley extiende esa función a la propia línea, obligándola a compartir sus apoyos, para que el predio se grave una sola vez. Pero los postes son propiedad del dueño de la línea, cuyas limitaciones sólo la ley puede fijar (CPR:II.P25), y el propio art. 52 no menciona compensación. Q.E.D.")
E("I.P24", P, "Art. 54°",
  "Buildings are not subject to the servitudes of hydro works or of transport and distribution lines; yards, orchards, parks, gardens and patios that depend on buildings are subject only to being crossed by low-voltage aerial distribution lines, routed so as not to spoil them; and an owner who wishes to build under a line may require it to be moved, at the owner's own cost.",
  "Los corrales, huertos, parques, jardines o patios que dependan de edificios, quedan sujetos sólo a la servidumbre",
  ["I.P22", "CPR:II.P6", "CPR:II.P29"],
  "The servitudes (I.P22) burden land, not dwellings: the home is inviolable (CPR:II.P6), and a limitation that took the building itself would reach the essence of ownership (CPR:II.P29). So buildings are exempt, and their surroundings bear only the lightest burden. Q.E.D.",
  st_es="Los edificios no quedan sujetos a las servidumbres de obras hidroeléctricas ni de líneas de transporte y distribución; los corrales, huertos, parques, jardines o patios que dependan de edificios quedan sujetos sólo a ser cruzados por líneas aéreas de distribución de baja tensión, trazadas sin perjudicar su estética; y el dueño que desee construir bajo una línea puede exigir que se varíe su trazado, a su costa.",
  proof_es="Las servidumbres (I.P22) gravan terrenos, no moradas: el hogar es inviolable (CPR:II.P6), y una limitación que alcanzara el edificio mismo tocaría la esencia del dominio (CPR:II.P29). Por eso los edificios quedan exentos y sus dependencias soportan sólo el gravamen más leve. Q.E.D.")
E("I.P25", P, "Art. 54°",
  "But for hydraulic plants of 25,000 kW or more, buildings and the yards, orchards, parks, gardens or patios that depend on them are subject to the aqueduct and hydro-works servitudes; and land left unusable is added to the servitude.",
  "cuando se trate de centrales hidráulicas productoras de energía de 25.000 o más kilowatts de potencia",
  ["I.P24", "CPR:II.P25", "CPR:II.P29"],
  "The exemption of buildings (I.P24) yields for large hydro plants, whose reservoirs and canals cannot be re-routed around houses. A servitude over a building occupied by a reservoir is no longer a limitation but takes the whole use of the good, which is a deprivation that only expropriation may produce (CPR:II.P25), and at that point the essence of the right is at stake (CPR:II.P29). The inviolability of the home (Art. 19 No. 5) is a weaker ground: it protects against entry and searches, not against burdens on the use of land. Q.E.D.",
  st_es="Pero tratándose de centrales hidráulicas de 25.000 kW o más, los edificios y los corrales, huertos, parques, jardines o patios que de ellos dependan quedan sujetos a la servidumbre de acueducto y de obras hidroeléctricas; y los terrenos que queden inutilizados se agregan a la servidumbre.",
  proof_es="La exención de los edificios (I.P24) cede ante las grandes centrales hidráulicas, cuyos embalses y canales no pueden desviarse en torno a las casas. Una servidumbre sobre un edificio ocupado por un embalse ya no es una limitación sino que priva del uso entero del bien, lo que es una privación que sólo la expropiación puede producir (CPR:II.P25), y en ese punto está en juego la esencia del derecho (CPR:II.P29). La inviolabilidad del hogar (art. 19 N° 5) es un fundamento más débil: protege contra allanamientos, no contra gravámenes sobre el uso del suelo. Q.E.D.")
E("I.P26", P, "Arts. 55° y 56°",
  "Lines may cross rivers, canals, railways, bridges, roads and other lines under regulations that ensure the safety of persons and property; and the owner of the servient estate must let identified inspectors, workers and materials enter for repairs, under the concessionaire's responsibility, the judge regulating, at the owner's request, the time and manner of entry, with appeal in both effects.",
  "El Juez, a solicitud del propietario del suelo, regulará, atendidas las circunstancias, el tiempo y forma en que se ejercitará este derecho.",
  ["I.P22", "CPR:II.P6", "CPR:IV.A1"],
  "A servitude (I.P22) is useless if the line cannot be repaired, so entry follows from it. Private life and the inviolability of the home are protected (CPR:II.P6), so entry is limited to the land and its terms, if contested, are set by a court, to which jurisdiction belongs (CPR:IV.A1). Q.E.D.",
  st_es="Las líneas pueden atravesar ríos, canales, vías férreas, puentes, caminos y otras líneas conforme a reglamentos que garanticen la seguridad de las personas y propiedades; y el dueño del predio sirviente debe permitir la entrada de inspectores, trabajadores y materiales para reparaciones, bajo responsabilidad del concesionario, regulando el juez, a petición del propietario, el tiempo y forma de la entrada, con apelación en ambos efectos.",
  proof_es="La servidumbre (I.P22) es inútil si la línea no puede repararse, de modo que la entrada se sigue de ella. La vida privada y la inviolabilidad del hogar están protegidas (CPR:II.P6), de modo que la entrada se limita al terreno y sus condiciones, si se discuten, las fija un tribunal, al que corresponde la jurisdicción (CPR:IV.A1). Q.E.D.")
E("I.P27", P, "Art. 57°",
  "The owner of the servient estate may not plant, build or make works that disturb the free exercise of the servitudes; if they do, or their trees grow so as to disturb it, the holder of the servitude may remedy the infringement at the owner's cost.",
  "el titular de la servidumbre podrá subsanar la infracción a costa del dueño del suelo",
  ["I.P22", "CPR:IV.A1", "CPR:II.D3"],
  "The servitude (I.P22) entails a duty not to obstruct it. But the law lets the holder enforce that duty by itself, cutting or removing at the owner's cost, without a prior judgment, whereas deciding disputes and having the decision executed belongs to the courts (CPR:IV.A1) after a rational and just procedure (CPR:II.D3). Q.E.D.",
  st_es="El dueño del predio sirviente no puede hacer plantaciones, construcciones ni obras que perturben el libre ejercicio de las servidumbres; si lo hace, o sus arboledas crecen de modo que lo perturben, el titular de la servidumbre puede subsanar la infracción a costa del dueño del suelo.",
  proof_es="La servidumbre (I.P22) supone el deber de no estorbarla. Pero la ley permite al titular hacer cumplir ese deber por sí mismo, cortando o retirando a costa del dueño, sin sentencia previa, en circunstancias que resolver las contiendas y hacer ejecutar lo resuelto corresponde a los tribunales (CPR:IV.A1) tras un procedimiento racional y justo (CPR:II.D3). Q.E.D.")
E("I.P28", P, "Arts. 58° y 59°",
  "Where no adequate road connects the works with the nearest public road, the concessionaire has a right of way over the land needed for access; and the Minister may impose a servitude of temporary occupation of municipal or private land for provisional roads, workshops and stores, against payment of rent and of every damage caused, both fixed by the judge in summary proceedings if the parties do not agree.",
  "Las servidumbres de ocupación temporal se establecerán mediante el pago de la renta de arrendamiento",
  ["I.A4", "CPR:II.P25", "CPR:IV.A1"],
  "Building the works requires reaching them and staging them, which the power to impose servitudes (I.A4) covers. Temporary occupation burdens property and must be compensated for the actual damage (CPR:II.P25); if the amount is disputed, a court fixes it (CPR:IV.A1). Q.E.D.",
  st_es="Si no existen caminos adecuados entre las obras y el camino público más próximo, el concesionario tiene derecho a servidumbre de tránsito por los predios necesarios; y el Ministro puede imponer servidumbre de ocupación temporal de terrenos municipales o particulares para caminos provisorios, talleres y almacenes, mediante el pago de la renta de arrendamiento y de todos los perjuicios, fijados por el juez en juicio sumario si no hay acuerdo.",
  proof_es="Construir las obras exige llegar a ellas y disponer de faenas, lo que cubre la facultad de imponer servidumbres (I.A4). La ocupación temporal grava la propiedad y debe indemnizarse por el daño efectivo (CPR:II.P25); si el monto se discute, lo fija un tribunal (CPR:IV.A1). Q.E.D.")
E("I.P29", P, "Art. 61°",
  "A temporary pole servitude may be authorized in qualified cases by the Superintendency, which also fixes in each case the amount to be paid.",
  "autorizada para fijar en cada caso el monto de pago correspondiente.",
  ["I.P23", "CPR:II.P25", "CPR:IV.A1", "CPR:III.P9"],
  "Like the sharing of supports (I.P23), this burden falls on another's installations, and it must be compensated (CPR:II.P25). But here the amount is fixed by an administrative authority, not by agreement or a court (CPR:IV.A1); the owner's remedy is the general claim before the courts against the Administration (CPR:III.P9), and Art. 71 sends every later question arising from the servitudes of this Título to the courts in summary proceedings. Q.E.D.",
  st_es="La servidumbre temporal de postación puede autorizarse en casos calificados por la Superintendencia, que fija también en cada caso el monto de pago correspondiente.",
  proof_es="Como el uso compartido de apoyos (I.P23), este gravamen recae sobre instalaciones ajenas y debe compensarse (CPR:II.P25). Pero aquí el monto lo fija una autoridad administrativa, no un acuerdo ni un tribunal (CPR:IV.A1); el recurso del dueño es el reclamo general ante los tribunales contra la Administración (CPR:III.P9), y el art. 71 lleva al juicio sumario toda cuestión posterior a que den lugar las servidumbres de este Título. Q.E.D.")
E("I.P30", P, "Art. 62°",
  "The steps to make the servitudes effective must begin within six months of the publication of the concession decree that approved the plans, on pain of losing the right to impose them; for registration, the decree with advanced electronic signature, or a certified copy, suffices.",
  "so pena de caducidad del derecho otorgado para imponer la servidumbre.",
  ["I.A4", "I.P15"],
  "The right to impose servitudes (I.A4) is fixed by the decree that approves their plans (I.P15); it must be used promptly, or the owners would remain under the threat of a burden indefinitely. Q.E.D.",
  st_es="Las gestiones para hacer efectivas las servidumbres deben iniciarse dentro de seis meses desde la publicación del decreto de concesión que aprobó los planos, so pena de caducidad del derecho a imponerlas; para su inscripción basta el decreto con firma electrónica avanzada o su copia autorizada.",
  proof_es="El derecho a imponer servidumbres (I.A4) queda fijado por el decreto que aprueba sus planos (I.P15); debe ejercerse con prontitud, o los dueños quedarían indefinidamente bajo la amenaza de un gravamen. Q.E.D.")

# ---------------------------------------------------------------- compensation
E("I.P31", P, "Arts. 63° a 65°",
  "If the concessionaire and the owner do not agree on the value of the land, the Superintendent appoints valuation commissions of three professionals drawn by public lot from a register, with at most one member from the State administration and none with an interest in the valuation, who hear the parties and value the indemnities; the valuation ignores any increase in value the projected works would bring, and the commissioners' fees are borne by the concessionaire.",
  "En estos avalúos no se tomará en consideración el mayor valor que puedan adquirir los terrenos por las obras proyectadas.",
  ["I.A4", "CPR:II.P25", "CPR:II.D3"],
  "A servitude imposed under the concession (I.A4) must be compensated for the patrimonial damage actually caused (CPR:II.P25), which is measured by the land as it is, not as the works would make it. The valuers are drawn by lot, independent of the parties, and hear both (CPR:II.D3). Q.E.D.",
  "Art. 64 fines commissioners one UTM for each absence and ten UTM for a late report: an administrative sanction the Superintendency imposes on private professionals.",
  "Una servidumbre impuesta en virtud de la concesión (I.A4) debe indemnizarse por el daño patrimonial efectivamente causado (CPR:II.P25), que se mide por el terreno tal como es, no como lo dejarían las obras. Los tasadores se designan por sorteo, son independientes de las partes y oyen a ambas (CPR:II.D3). Q.E.D.",
  "El art. 64 multa a los tasadores con una UTM por cada inasistencia y diez UTM por informe atrasado: una sanción administrativa que la Superintendencia impone a profesionales privados.",
  st_es="Si el concesionario y el dueño no acuerdan el valor de los terrenos, el Superintendente designa comisiones tasadoras de tres profesionales sorteados públicamente de un Registro, con no más de un miembro de la administración del Estado y ninguno con interés en la tasación, que oyendo a las partes avalúan las indemnizaciones; el avalúo no considera el mayor valor que puedan adquirir los terrenos por las obras proyectadas, y los honorarios son de cargo del concesionario.")
E("I.P32", P, "Arts. 66° y 67°",
  "The value fixed by the commission, plus twenty percent, is paid to the owner or deposited with the court; on proof of payment or deposit, and notwithstanding any pending claim, the judge puts the concessionaire in material possession of the land without further formality, and may order the public force, with power to force entry, to enforce the concession decree.",
  "la exhibición del comprobante de pago o de la consignación del valor fijado por la comisión tasadora servirá al concesionario",
  ["I.P31", "CPR:II.P25", "CPR:IV.P3"],
  "Possession follows payment of the amount valued (I.P31), as the Constitution requires the indemnity to be paid before the taking of possession (CPR:II.P25); and the courts may command the public force to carry out what they order (CPR:IV.P3). Q.E.D.",
  "Notice of the order may be left on the land if no adult is found there on two different days, which makes possession possible against an owner who never learns of it.",
  "La posesión sigue al pago del monto tasado (I.P31), tal como la Constitución exige que la indemnización se pague antes de la toma de posesión (CPR:II.P25); y los tribunales pueden impartir órdenes a la fuerza pública para hacer cumplir lo que resuelven (CPR:IV.P3). Q.E.D.",
  "La notificación de la orden puede dejarse en el predio si en dos días distintos no se encuentra a una persona adulta, lo que hace posible la toma de posesión contra un dueño que nunca llega a saberlo.",
  st_es="El valor fijado por la comisión tasadora, más el veinte por ciento, se entrega al propietario o se consigna en el tribunal; exhibido el comprobante de pago o consignación, y sin perjuicio de cualquier reclamación pendiente, el juez pone al concesionario, sin más trámite, en posesión material de los terrenos, y puede decretar el auxilio de la fuerza pública, con facultad de descerrajamiento, para hacer cumplir el decreto de concesión.")
E("I.P33", P, "Arts. 68°, 71° y 72°",
  "The concessionaire or the owners may challenge the valuation before the courts within thirty days of its notice; every later dispute over the servitudes is tried in summary proceedings before the judge of the commune where the servient estate lies, the appeal against the final judgment being granted only with devolutive effect.",
  "Los concesionarios o los dueños de las propiedades afectadas podrán reclamar del avalúo practicado",
  ["I.P31", "CPR:IV.A1", "CPR:III.P9", "CPR:II.D3"],
  "The commission's valuation (I.P31) is administrative, and whoever is injured by the Administration may claim before the courts (CPR:III.P9), to which jurisdiction belongs (CPR:IV.A1). The claim follows a procedure set by law, summary but with appeal (CPR:II.D3). Q.E.D.",
  st_es="El concesionario o los dueños pueden reclamar del avalúo ante los tribunales dentro de treinta días desde su notificación; toda dificultad posterior sobre las servidumbres se tramita en juicio sumario ante el juez de la comuna donde se encuentra el predio sirviente, y la apelación de la sentencia definitiva se concede sólo en el efecto devolutivo.",
  proof_es="El avalúo de la comisión (I.P31) es administrativo, y quien es lesionado por la Administración puede reclamar ante los tribunales (CPR:III.P9), a los que corresponde la jurisdicción (CPR:IV.A1). El reclamo sigue un procedimiento fijado por la ley, sumario pero con apelación (CPR:II.D3). Q.E.D.")
E("I.P34", P, "Arts. 69° y 70°",
  "The owner of the servient estate is paid the value of all land occupied by the works, towers, trenches, buildings and roads, with a twenty percent surcharge; the damage caused by construction, by the servitudes and by aerial lines; and an indemnity for the concessionaire's transit for custody and repair, which may not exceed the value of a strip two metres wide along the line; land left unusable must be included in the servitude.",
  "Esta indemnización no podrá ser superior al valor de una faja de terreno de dos metros de ancho",
  ["I.P31", "CPR:II.P25"],
  "The valuation (I.P31) applies a measure the law fixes: occupied land, damage and transit. The Constitution guarantees an indemnity for the patrimonial damage actually caused (CPR:II.P25); the twenty percent surcharge exceeds it, but the cap on the transit indemnity may fall short of it. Q.E.D.",
  st_es="Al dueño del predio sirviente se le paga el valor de todo terreno ocupado por las obras, torres, zanjas, edificios y caminos, con veinte por ciento de aumento; los perjuicios causados por la construcción, por las servidumbres y por las líneas aéreas; y una indemnización por el tránsito del concesionario para custodia y reparación, que no puede exceder el valor de una faja de dos metros de ancho en la parte ocupada por las líneas; los terrenos que queden inutilizados deben incluirse en la servidumbre.",
  proof_es="El avalúo (I.P31) aplica una medida que fija la ley: terreno ocupado, perjuicios y tránsito. La Constitución garantiza una indemnización por el daño patrimonial efectivamente causado (CPR:II.P25); el veinte por ciento de aumento lo excede, pero el tope a la indemnización por tránsito puede quedar por debajo de él. Q.E.D.")

# ---------------------------------------------------------------- consequences of the definitions
E("I.P35", P, "Art. 225° letra q)",
  "All obligations arising from the electric service are attached to the served property or installation, whoever consumed; but if the concessionaire fails to suspend service for non-payment, consumption billed from the next bill on no longer attaches to the property without the owner's written consent.",
  "En este inmueble o instalación quedarán radicadas todas las obligaciones derivadas del servicio para con la empresa suministradora.",
  ["I.D8", "CPR:II.P25", "CPR:II.P3"],
  "The customer is the owner of the served property (I.D8), so the debt follows the property and the owner answers for a tenant's consumption. Only the law may impose obligations on property (CPR:II.P25), and it does; but making a person pay another's debt is a difference of treatment that needs a reasonable ground (CPR:II.P3), which the law finds in the network being tied to the property, and limits by making the concessionaire suspend promptly. Q.E.D.",
  "The exception refers to the suspension cause of Art. 141 (another Part).",
  "El cliente es el dueño del inmueble servido (I.D8), de modo que la deuda sigue al inmueble y el dueño responde por el consumo de un arrendatario. Sólo la ley puede imponer obligaciones a la propiedad (CPR:II.P25), y lo hace; pero hacer pagar a una persona la deuda de otra es una diferencia de trato que requiere un fundamento razonable (CPR:II.P3), que la ley encuentra en que la red está ligada al inmueble, y que limita obligando al concesionario a suspender con prontitud. Q.E.D.",
  "La excepción se remite a la causal de suspensión del art. 141 (otra Parte).",
  st_es="Todas las obligaciones derivadas del servicio quedan radicadas en el inmueble o instalación servido, sea quien sea el que consumió; pero si el concesionario no suspende el servicio por no pago, los consumos facturados desde la siguiente boleta o factura no quedan radicados en el inmueble sin autorización escrita del propietario.")
E("I.P36", P, "Art. 225° letras ae) y ag)",
  "Withdrawals made for storage are not subject to the charges for final customers; and a generation-consumption system pays final-customer charges only on the energy and power it withdraws from the system, never on what it supplies itself, being treated otherwise as a generator and an unregulated customer.",
  "A estos sistemas les serán aplicables todas las disposiciones correspondientes a las centrales generadoras y clientes finales no sometidos a regulación de precios",
  ["I.D19", "I.D21", "CPR:II.P23"],
  "A storage system (I.D19) withdraws energy only to return it, and a generation-consumption system (I.D21) withdraws only its deficit; neither consumes from the system what it does not take from it. Charging them as final customers would impose on them a burden without relation to the use they make of the network, which the State may not do arbitrarily (CPR:II.P23). Q.E.D.",
  st_es="Los retiros efectuados en el proceso de almacenamiento no están sujetos a los cargos asociados a clientes finales; y el sistema generación-consumo paga los cargos de cliente final sólo por la energía y potencia retirada del sistema, nunca por la autoabastecida, aplicándosele en lo demás las disposiciones de las centrales generadoras y de los clientes no sometidos a regulación de precios.",
  proof_es="El sistema de almacenamiento (I.D19) retira energía sólo para devolverla, y el sistema generación-consumo (I.D21) retira sólo su déficit; ninguno consume del sistema lo que no toma de él. Cobrarles como clientes finales les impondría un gravamen sin relación con el uso que hacen de la red, lo que el Estado no puede hacer arbitrariamente (CPR:II.P23). Q.E.D.")

E("I.P37", P, "Título II",
  "The electric concession is the statute's instrument for reconciling a free activity with the use of others' land and of public goods: whoever wants the powers to impose servitudes and occupy streets takes a concession, by a public and founded procedure; in exchange, the concessionaire pays for the land on expropriation-like terms under judicial control, serves the public, and loses the title if the service fails.",
  "La constitución y ejercicio de las servidumbres, se regirán por las normas contenidas en el Capítulo V",
  ["I.A3", "I.A4", "I.P1", "I.P15", "I.P20", "I.P32", "I.P33"],
  "The activity is free and the concession optional (I.A3), but it alone carries the right to burden others' land (I.A4) and to use public goods for distribution (I.P1). It is granted by founded decree after a public procedure (I.P15); possession of the land comes only after payment (I.P32), with recourse to the courts on the amount (I.P33); and the public service it carries is enforced by the lapse of the title (I.P20). Q.E.D.",
  st_es="La concesión eléctrica es el instrumento con que la ley concilia una actividad libre con el uso de terrenos ajenos y de bienes públicos: quien quiere las facultades de imponer servidumbres y ocupar calles pide una concesión, mediante un procedimiento público y fundado; a cambio, el concesionario paga los terrenos en términos casi expropiatorios bajo control judicial, sirve al público y pierde el título si el servicio falla.",
  proof_es="La actividad es libre y la concesión voluntaria (I.A3), pero sólo ella lleva consigo el derecho a gravar terrenos ajenos (I.A4) y a usar bienes públicos para distribuir (I.P1). Se otorga por decreto fundado tras un procedimiento público (I.P15); la posesión de los terrenos llega sólo tras el pago (I.P32), con recurso a los tribunales sobre el monto (I.P33); y el servicio público que lleva consigo se hace cumplir con la caducidad del título (I.P20). Q.E.D.")

# ---------------------------------------------------------------- verdicts
V("I.A1", "formal", ["CPR:III.P25", "CPR:III.D7"],
  "The DFL does not rest on a delegation. Art. 64 para. 5 itself authorizes the President to fix the consolidated, coordinated and systematized text of the laws, 'sin perjuicio de lo dispuesto en los incisos anteriores', so no delegating law is needed and the para. 2 bar on delegating constitutional guarantees does not apply; '4/20.018' is a filing number, not a delegating law. The only limit is that the refundido not alter the laws' 'verdadero sentido y alcance', checked by the Comptroller's toma de razón (para. 6). Moreover, almost every provision in force was written by later laws that amend the DFL directly (Laws 19.940, 20.402, 20.936, 21.804 and others), whose source is Congress. The residual question, whether the 2006 refundido altered any substance, has no textual indication. Art. 64 paras. 5–6 are not in the base.",
  "El DFL no descansa en una delegación. El propio art. 64 inc. 5° autoriza al Presidente para fijar el texto refundido, coordinado y sistematizado de las leyes, 'sin perjuicio de lo dispuesto en los incisos anteriores', de modo que no se requiere ley delegatoria y no rige la prohibición del inc. 2° de delegar en materia de garantías constitucionales; '4/20.018' es un número de registro, no una ley delegatoria. El único límite es que el refundido no altere el 'verdadero sentido y alcance' de las leyes, controlado por la toma de razón de la Contraloría (inc. 6°). Además, casi todas las disposiciones vigentes fueron escritas por leyes posteriores que modifican directamente el DFL (leyes 19.940, 20.402, 20.936, 21.804 y otras), cuya fuente es el Congreso. La pregunta residual, si el refundido de 2006 alteró alguna sustancia, no tiene indicio textual. El art. 64 incs. 5° y 6° no está en la base.")
V("I.A3", "compatible", ["CPR:II.P22"],
  "Making the concession optional leaves the activity itself free, as Art. 19 No. 21 requires.",
  "Hacer voluntaria la concesión deja libre la actividad misma, como exige el art. 19 N° 21.")
V("I.A4", "tension", ["CPR:II.P25", "CPR:II.P29", "CPR:II.D2"],
  "Reading 1: the electric servitude is a limitation deriving from the social function of property (public utility), which the law may impose. Reading 2: permanent occupation and enclosure of land by towers, substations or reservoirs deprives the owner of an essential attribute (use and enjoyment) of that part, which only an expropriation law, with prior cash indemnity, may do. The statute's own compensation scheme (I.P31–I.P34) leans toward the second reading in substance, while keeping the servitude form.",
  "Lectura 1: la servidumbre eléctrica es una limitación que deriva de la función social de la propiedad (utilidad pública), que la ley puede imponer. Lectura 2: la ocupación y cierre permanente del terreno con torres, subestaciones o embalses priva al dueño de un atributo esencial (uso y goce) de esa porción, lo que sólo puede hacer una ley expropiatoria con indemnización previa en dinero. El propio régimen de indemnización de la ley (I.P31–I.P34) se inclina en sustancia por la segunda lectura, manteniendo la forma de servidumbre.")
V("I.A5", "tension", ["CPR:II.D4", "CPR:II.P25", "CPR:II.P29"],
  "Reading 1: what the title does not settle is open to future regulation, and the concession holder has no right to the permanence of a legal regime. Reading 2: a granted concession is incorporeal property, and a future law that empties its content (not merely fills gaps) would deprive the holder of an essential attribute without expropriation. The clause is compatible insofar as 'en lo que ellas no prevean' limits it to gaps.",
  "Lectura 1: lo que el título no resuelve queda abierto a la regulación futura, y el concesionario no tiene derecho a la permanencia de un régimen legal. Lectura 2: la concesión otorgada es propiedad incorporal, y una ley futura que vacíe su contenido (no sólo llene vacíos) privaría al titular de un atributo esencial sin expropiación. La cláusula es compatible en cuanto 'en lo que ellas no prevean' la limita a los vacíos.")
V("I.A6", "compatible", ["CPR:III.P6", "CPR:II.P9"],
  "Grant by supreme decree signed by the Minister satisfies Art. 35, and the environmental proviso serves Art. 19 No. 8.",
  "El otorgamiento por decreto supremo firmado por el Ministro cumple el art. 35, y la salvedad ambiental sirve al art. 19 N° 8.")
V("I.A7", "compatible", ["CPR:III.P4"],
  "Technical standards issued under regulations that execute the law fall within the President's power to execute the laws (Art. 32 No. 6), exercised through the Superintendency.",
  "Las normas técnicas dictadas en virtud de reglamentos de ejecución caben en la potestad de ejecución de las leyes (art. 32 N° 6), ejercida por medio de la Superintendencia.")
V("I.P1", "compatible", ["CPR:II.P24", "CPR:II.P22"],
  "The reserved zone reaches only supply that uses national goods of public use, which belong to the Nation; the exceptions keep every other supply free.",
  "La zona reservada alcanza sólo el suministro que usa bienes nacionales de uso público, que pertenecen a la Nación; las excepciones mantienen libre todo otro suministro.")
V("I.P2", "compatible", ["CPR:II.P23"],
  "Overlapping concessions on equal terms avoid a legal monopoly and apply non-discrimination.",
  "Las concesiones superpuestas en igualdad de condiciones evitan un monopolio legal y aplican la no discriminación.")
V("I.P3", "compatible", ["CPR:II.P23", "CPR:II.P21"],
  "Withdrawing the cooperatives' franchises in the reserved activity removes a benefit to a sector instead of creating one.",
  "Retirar las franquicias de las cooperativas en la actividad reservada suprime un beneficio a un sector en lugar de crearlo.")
V("I.P4", "compatible", ["CPR:II.P22"],
  "Vertical separation regulates how the activity is carried on without forbidding any segment; Art. 19 No. 21 allows legal regulation of economic activity.",
  "La separación vertical regula cómo se desarrolla la actividad sin prohibir ningún segmento; el art. 19 N° 21 admite la regulación legal de la actividad económica.")
V("I.P5", "formal", ["CPR:II.P24", "CPR:III.P24"],
  "The caps limit the acquisition of a kind of good (shares in transmission), and the statute calls them 'limitaciones a la propiedad'. Art. 19 No. 23 para. 2 requires a qualified-quorum law to set limitations or requirements for acquiring ownership of some goods (that paragraph is not in the base). The caps did not originate in Law 20.936: the paragraph sits under the Law 19.940 (2004) margin note and was re-worded in 2016, so the historia of both Law 19.940 and Law 20.936 would have to show that it was approved by the absolute majority of members in office; if it was approved as ordinary law, the caps have a quorum defect. On substance they are a proportionality question (tension at most).",
  "Los topes limitan la adquisición de una clase de bienes (participación en la transmisión), y la ley los llama 'limitaciones a la propiedad'. El art. 19 N° 23 inc. 2° exige ley de quórum calificado para establecer limitaciones o requisitos para adquirir el dominio de algunos bienes (ese inciso no está en la base). Los topes no nacieron en la ley 20.936: el inciso está bajo la nota al margen de la ley 19.940 (2004) y fue reformulado en 2016, de modo que la historia de ambas leyes, 19.940 y 20.936, tendría que mostrar que se aprobó con la mayoría absoluta de los miembros en ejercicio; si se aprobó como ley simple, los topes tienen un vicio de quórum. En el fondo son una cuestión de proporcionalidad (tensión a lo más).")
V("I.P6", "tension", ["CPR:II.P25", "CPR:II.P29"],
  "Reading 1: owners keep their facilities, and the duty to restructure into a transmission company and the exclusion from expansions regulate the future use of property. Reading 2: a facility lawfully built becomes subject, by a later declaration, to a forced corporate reorganization within a year and a permanent bar on investing in expansions, a burden on vested property that approaches deprivation of attributes (the power to dispose of and develop the asset) without indemnity.",
  "Lectura 1: los dueños conservan sus instalaciones, y el deber de reorganizarse en sociedad de giro de transmisión y la exclusión de las ampliaciones regulan el uso futuro de la propiedad. Lectura 2: una instalación construida lícitamente queda sujeta, por una declaración posterior, a una reorganización societaria forzosa en un año y a una prohibición permanente de invertir en ampliaciones, un gravamen sobre propiedad adquirida que se acerca a la privación de atributos (disponer y desarrollar el activo) sin indemnización.")
V("I.P7", "compatible", ["CPR:II.P22", "CPR:II.P29"],
  "Company form, domicile and exclusive-line requirements regulate the vehicle of the activity without preventing its exercise.",
  "Los requisitos de forma societaria, domicilio y giro exclusivo regulan el vehículo de la actividad sin impedir su ejercicio.")
V("I.P8", "compatible", ["CPR:III.P4"],
  "The law fixes the categories and their thresholds; the Commission's resolution applies them, under a regulation of execution. Whether the 'reglamento' may set the criteria that decide which regime a system falls under is the only point a stricter reading of the reserva legal (Art. 63) could press.",
  "La ley fija las categorías y sus umbrales; la resolución de la Comisión las aplica, conforme a un reglamento de ejecución. Si el reglamento puede fijar los criterios que deciden a qué régimen queda sujeto un sistema es el único punto que una lectura más estricta de la reserva legal (art. 63) podría discutir.")
V("I.P9", "tension", ["CPR:II.P22", "CPR:II.P3", "CPR:II.P23"],
  "Reading 1: the concession is not the activity but a grant of public powers (servitudes, use of public goods), and the law may reserve those powers to citizens and Chilean companies; foreigners can act through a Chilean company. Reading 2: Art. 19 No. 21 assures economic freedom to 'toda persona', and requiring citizenship (not even nationality) of natural persons is a difference of treatment by nationality and age in economic matters whose reasonable ground the text does not state.",
  "Lectura 1: la concesión no es la actividad sino el otorgamiento de potestades públicas (servidumbres, uso de bienes públicos), y la ley puede reservar esas potestades a ciudadanos y sociedades chilenas; el extranjero puede actuar por medio de una sociedad chilena. Lectura 2: el art. 19 N° 21 asegura la libertad económica a 'toda persona', y exigir ciudadanía (ni siquiera nacionalidad) a las personas naturales es una diferencia de trato por nacionalidad y edad en materia económica cuyo fundamento razonable el texto no expresa.")
V("I.P10", "tension", ["CPR:II.P23", "CPR:I.P7"],
  "Reading 1: the public tender supplies an objective criterion and the Minister's decision must be founded, so the choice is reviewable. Reading 2: the article sets no award criterion ('determinará a cuál o cuáles'), leaving the Minister free to grant to someone other than the best bidder, which opens room for arbitrary discrimination in a grant of economic rights.",
  "Lectura 1: la licitación pública aporta un criterio objetivo y la decisión del Ministro debe ser fundada, de modo que la elección es revisable. Lectura 2: el artículo no fija criterio de adjudicación ('determinará a cuál o cuáles'), dejando al Ministro libre para otorgar a alguien distinto del mejor oferente, lo que abre espacio a una discriminación arbitraria en el otorgamiento de derechos económicos.")
V("I.P11", "compatible", ["CPR:I.P8"],
  "The procedure is public and the decision founded, as Art. 8 requires.",
  "El procedimiento es público y la decisión fundada, como exige el art. 8.")
V("I.P12", "compatible", ["CPR:II.P25", "CPR:IV.A1"],
  "Entry for studies is authorized and compensated by a judge, under a procedure set by law.",
  "La entrada para estudios la autoriza e indemniza un juez, conforme a un procedimiento legal.")
V("I.P13", "compatible", ["CPR:I.P8", "CPR:II.D3"],
  "Personal notice of the servitude plans to each owner and public notice to others satisfy publicity and the right to be heard.",
  "La notificación personal de los planos de servidumbre a cada dueño y la publicidad para los demás cumplen la publicidad y el derecho a ser oído.")
V("I.P14", "tension", ["CPR:II.D3", "CPR:II.P4"],
  "Reading 1: the owner's patrimonial interest is fully protected later, before a court, on the amount (I.P33), so confining the administrative stage to identification errors and legal exemptions is rational. Reading 2: the owner can never contest before anyone the route or the necessity of the burden on their land, only its price; a procedure that excludes the main question affecting the owner is hardly 'racional y justo'.",
  "Lectura 1: el interés patrimonial del dueño queda plenamente protegido después, ante un tribunal, en cuanto al monto (I.P33), de modo que limitar la etapa administrativa a errores de identificación y exenciones legales es racional. Lectura 2: el dueño nunca puede discutir ante nadie el trazado ni la necesidad del gravamen sobre su predio, sólo su precio; un procedimiento que excluye la cuestión principal que afecta al dueño difícilmente es 'racional y justo'.")
V("I.P15", "compatible", ["CPR:I.D4"],
  "The Minister acts within competence, on the required report, by founded and published decree.",
  "El Ministro actúa dentro de su competencia, con el informe exigido, por decreto fundado y publicado.")
V("I.P16", "tension", ["CPR:II.P26.C1", "CPR:II.P27"],
  "Reading 1: arbitrators under the Código Orgánico de Tribunales are tribunals established by law, and the 'no obstacle' clause only lets several titles coexist on the same land, each holder keeping its right to compensation. Reading 2: a mining concession and water rights are constitutionally protected property, and a statute that declares them no obstacle to electric works subordinates them by law, without expropriation. The compulsory arbitration raises no Art. 76 question: an arbitrator of Art. 223 of the Código Orgánico de Tribunales is a tribunal established by law.",
  "Lectura 1: los árbitros del Código Orgánico de Tribunales son tribunales establecidos por ley, y la cláusula de 'no obstáculo' sólo permite que varios títulos coexistan en el mismo predio, conservando cada titular su derecho a indemnización. Lectura 2: la concesión minera y los derechos de aguas son propiedad protegida constitucionalmente, y una ley que los declara sin aptitud para obstar a las obras eléctricas los subordina por ley, sin expropiación. El arbitraje forzoso no plantea una cuestión del art. 76: el árbitro del art. 223 del Código Orgánico de Tribunales es un tribunal establecido por la ley.")
V("I.P17", "tension", ["CPR:II.P3", "CPR:IV.P2", "CPR:IV.A1"],
  "Reading 1: the court keeps the case, fixes the caution and may still order demolition and damages; the law only changes the interim measure for works of public utility, a reasonable ground for the difference. Reading 2: a law that neutralizes, for one class of litigants, the interim protection a court has granted, and declares servitude rights exercisable 'plenamente' despite pending actions, weakens judicial protection of property by legislative privilege.",
  "Lectura 1: el tribunal conserva la causa, fija la caución y puede aún ordenar la demolición y la indemnización; la ley sólo cambia la medida provisional para obras de utilidad pública, fundamento razonable de la diferencia. Lectura 2: una ley que neutraliza, para una clase de litigantes, la protección provisional que un tribunal concedió, y declara ejercibles 'plenamente' los derechos de servidumbre pese a las acciones pendientes, debilita por privilegio legal la protección judicial de la propiedad.")
V("I.P18", "compatible", ["CPR:II.P24", "CPR:V.D6", "CPR:I.P8"],
  "A precarious, temporary and founded municipal permit over public goods respects their national character and local competence.",
  "Un permiso municipal precario, temporal y fundado sobre bienes públicos respeta su carácter nacional y la competencia local.")
V("I.P19", "compatible", ["CPR:I.P7"],
  "Lapse on grounds the law lists, by founded decree, with a force-majeure excuse, is lawful administration of the grant.",
  "La caducidad por causales que la ley enumera, por decreto fundado y con excusa de fuerza mayor, es administración legal del título.")
V("I.P20", "tension", ["CPR:II.P25", "CPR:II.D3"],
  "Reading 1: the concession is granted subject to its conditions, its lapse for breach is a sanction the law foresees, and the owner receives the net auction price, so there is no uncompensated deprivation. Reading 2: the network is the concessionaire's property, the forced sale price may be far below its value, the decree is issued without a hearing the law spells out, and creditors are barred from opposing; that is a deprivation by administrative act outside the expropriation guarantees.",
  "Lectura 1: la concesión se otorga sujeta a sus condiciones, su caducidad por incumplimiento es una sanción que la ley prevé y el dueño recibe el precio neto de la licitación, de modo que no hay privación sin compensación. Lectura 2: la red es propiedad del concesionario, el precio de la venta forzada puede quedar muy por debajo de su valor, el decreto se dicta sin una audiencia que la ley explicite y los acreedores no pueden oponerse; eso es una privación por acto administrativo fuera de las garantías de la expropiación.")
V("I.P21", "compatible", ["CPR:II.P25", "CPR:II.P22"],
  "The law itself regulates the disposal of the concession and keeps transfer costs off regulated tariffs, without forbidding transfers.",
  "La propia ley regula la disposición de la concesión y mantiene los costos de la transferencia fuera de las tarifas reguladas, sin prohibir las transferencias.")
V("I.P23", "tension", ["CPR:II.P25", "CPR:II.D2"],
  "Reading 1: a line that itself rides on servitudes or public goods can be required, by its social function, to share its supports so land is burdened once. Reading 2: the poles are the line owner's property and Art. 52 states no compensation; a compulsory use of another's property without payment is a limitation that may reach an essential attribute.",
  "Lectura 1: una línea que a su vez usa servidumbres o bienes públicos puede ser obligada, por su función social, a compartir sus apoyos para que el predio se grave una sola vez. Lectura 2: los postes son propiedad del dueño de la línea y el art. 52 no fija compensación; un uso forzoso de propiedad ajena sin pago es una limitación que puede alcanzar un atributo esencial.")
V("I.P24", "compatible", ["CPR:II.P6", "CPR:II.P29"],
  "Exempting buildings and burdening their surroundings only lightly protects the home and the essence of ownership.",
  "Eximir los edificios y gravar sus dependencias sólo levemente protege el hogar y la esencia del dominio.")
V("I.P25", "tension", ["CPR:II.P25", "CPR:II.P29", "CPR:II.P6"],
  "Reading 1: large hydro plants are of high public utility and the owner is compensated for land and damage (I.P34). Reading 2: subjecting buildings, homes included, to a hydro servitude takes the whole use of the good; that is a deprivation which should be done by expropriation, not by a servitude. The property limb carries the verdict; the inviolability of the home (Art. 19 No. 5) is a stretch, since it protects against entry and searches, not land-use burdens.",
  "Lectura 1: las grandes centrales hidráulicas son de alta utilidad pública y el dueño es indemnizado por terreno y perjuicios (I.P34). Lectura 2: sujetar los edificios, incluidas las viviendas, a una servidumbre hidroeléctrica priva del uso entero del bien; es una privación que debiera hacerse por expropiación, no por servidumbre. La vertiente de propiedad sostiene el veredicto; la inviolabilidad del hogar (art. 19 N° 5) es forzada, pues protege contra allanamientos, no contra gravámenes de uso.")
V("I.P26", "compatible", ["CPR:II.P6", "CPR:IV.A1"],
  "Entry is limited to repairs on the land, under the concessionaire's responsibility, with a judge regulating it on request.",
  "La entrada se limita a reparaciones en el terreno, bajo responsabilidad del concesionario, y la regula un juez a petición del dueño.")
V("I.P27", "tension", ["CPR:IV.A1", "CPR:II.D3"],
  "Reading 1: removing what obstructs an existing, registered servitude is the exercise of the right itself, and the owner can sue for any excess (I.P33). Reading 2: it is self-help: the private holder decides that an infringement exists and executes the remedy on another's land at their cost, without any court or procedure, which the exclusive jurisdiction of the courts excludes.",
  "Lectura 1: retirar lo que obstruye una servidumbre existente e inscrita es ejercer el propio derecho, y el dueño puede demandar por cualquier exceso (I.P33). Lectura 2: es autotutela: el titular privado decide que hay infracción y ejecuta el remedio en terreno ajeno a costa del dueño, sin tribunal ni procedimiento, lo que la jurisdicción exclusiva de los tribunales excluye.")
V("I.P28", "compatible", ["CPR:II.P25", "CPR:IV.A1"],
  "Temporary occupation is paid with rent and full damages, fixed by a judge if disputed.",
  "La ocupación temporal se paga con renta y todos los perjuicios, fijados por un juez si hay discusión.")
V("I.P29", "tension", ["CPR:II.P25", "CPR:IV.A1", "CPR:III.P9"],
  "Reading 1: the Superintendency's amount is an administrative act subject to the general claim before the courts (Art. 38). Reading 2: unlike every other servitude, here an administrative authority both imposes the burden on another's installations and fixes its price, which could fall short of the indemnity guarantee. But Art. 71 sends 'todas las dificultades o cuestiones posteriores de cualquier naturaleza' arising from the servitudes of this Título, Art. 61's among them, to the courts in summary proceedings, so the Superintendency's amount is judicially reviewable and the second reading is weak.",
  "Lectura 1: el monto que fija la Superintendencia es un acto administrativo sujeto al reclamo general ante los tribunales (art. 38). Lectura 2: a diferencia de toda otra servidumbre, aquí una autoridad administrativa impone el gravamen sobre instalaciones ajenas y fija su precio, lo que podría no alcanzar la garantía de indemnización. Pero el art. 71 lleva 'todas las dificultades o cuestiones posteriores de cualquier naturaleza' a que den lugar las servidumbres de este Título, entre ellas la del art. 61, al juicio sumario, de modo que el monto de la Superintendencia es revisable judicialmente y la segunda lectura es débil.")
V("I.P31", "compatible", ["CPR:II.P25", "CPR:II.D3"],
  "Valuation by independent commissions, excluding the increase the works bring, measures the actual damage, and the courts have the final word (I.P33).",
  "La tasación por comisiones independientes, excluyendo el mayor valor que dan las obras, mide el daño efectivo, y los tribunales tienen la última palabra (I.P33).")
V("I.P32", "compatible", ["CPR:II.P25", "CPR:IV.P3"],
  "Possession follows payment or deposit of the valued amount, mirroring the constitutional rule of payment before the taking; enforcement is ordered by a judge.",
  "La posesión sigue al pago o consignación del monto tasado, reflejando la regla constitucional del pago antes de la toma de posesión; la ejecución la ordena un juez.")
V("I.P33", "compatible", ["CPR:IV.A1", "CPR:III.P9", "CPR:II.D3"],
  "Every dispute over valuation and servitudes goes to the ordinary courts, with appeal.",
  "Toda contienda sobre tasación y servidumbres va a los tribunales ordinarios, con apelación.")
V("I.P34", "tension", ["CPR:II.P25"],
  "Reading 1: the twenty percent surcharge on land more than offsets the cap on the transit indemnity, so overall the owner receives at least the actual damage. Reading 2: the Constitution guarantees indemnity for the damage actually caused, item by item, and a statutory ceiling (a two-metre strip) may leave the real damage of transit uncompensated.",
  "Lectura 1: el veinte por ciento de aumento sobre el terreno compensa con creces el tope a la indemnización por tránsito, de modo que en conjunto el dueño recibe al menos el daño efectivo. Lectura 2: la Constitución garantiza la indemnización del daño efectivamente causado, rubro por rubro, y un techo legal (una faja de dos metros) puede dejar sin compensar el daño real del tránsito.")
V("I.P35", "tension", ["CPR:II.P25", "CPR:II.P3"],
  "Reading 1: the service is tied to the property's connection, the obligation is a propter rem burden the law may impose, and the owner is protected by the duty to suspend promptly. Reading 2: the owner answers for debts of a tenant they did not contract, a burden on property without the owner's act and a difference of treatment whose ground is the supplier's convenience.",
  "Lectura 1: el servicio está ligado al empalme del inmueble, la obligación es una carga propter rem que la ley puede imponer, y el dueño queda protegido por el deber de suspender con prontitud. Lectura 2: el dueño responde por deudas de un arrendatario que no contrajo, un gravamen sobre la propiedad sin acto del dueño y una diferencia de trato cuyo fundamento es la conveniencia del suministrador.")
V("I.P36", "compatible", ["CPR:II.P23"],
  "Charging storage and self-supplied energy only on net withdrawals relates the burden to the use of the network, avoiding arbitrary discrimination.",
  "Cobrar al almacenamiento y a la energía autoabastecida sólo por los retiros netos relaciona la carga con el uso de la red, evitando una discriminación arbitraria.")

# ---------------------------------------------------------------- weak reconstructions
flags["I.P20.C1"] = {
    "kind": "weak",
    "note": "Art. 46 refers to 'the cause of No. 3 of Art. 39', which no longer exists (Art. 39 has Nos. 1 and 2). The corollary assumes it means the lapse for unfinished works.",
    "note_es": "El art. 46 se remite a 'la causal del N° 3 del artículo 39°', que ya no existe (el art. 39 tiene los números 1 y 2). El corolario supone que se refiere a la caducidad por obras no terminadas.",
    "with": []}
flags["I.P37"] = {
    "kind": "weak",
    "note": "A synthesis of Título II: no single article states it; the quote is Art. 14, the hinge that ties the concession to the servitudes.",
    "note_es": "Una síntesis del Título II: ningún artículo la enuncia; la cita es el art. 14, la bisagra que une la concesión a las servidumbres.",
    "with": []}

# ---------------------------------------------------------------- write
missing = [e["id"] for e in els if any(p.startswith("CPR:") for p in (e["parent"] or [])) and e["id"] not in verdicts]
assert not missing, f"elements with CPR parents but no verdict: {missing}"
for name, obj in (("lgse_I.json", els), ("es_I.json", es), ("verdicts_I.json", verdicts), ("flags_I.json", flags)):
    (HERE / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(f"{len(els)} elements, {len(verdicts)} verdicts, {len(flags)} flags")
