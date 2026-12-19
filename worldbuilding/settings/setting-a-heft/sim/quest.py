# Closure Register, taxonomies, terms, relations, edges, loops, dynamics.
def Q(i, kind, text, verdict, by, dec=1, r=1, modal=None):
    d = {"id":i,"kind":kind,"text":text,"verdict":verdict,"by":by,"_dec":dec,"_r":r}
    if modal: d["modal"]=modal
    return d
QUESTIONS = [
 # modal questions raised by the content, with the round in which the verdict was written
 Q("Q1","modal","Can Heft exist in a Locus that no Work has touched?","prohibited",["S1"],1),
 Q("Q2","modal","Can Work mint Heft in a Change that does not Retain beyond the Stint?","prohibited",["S1"],1),
 Q("Q3","modal","Can a beast, wind, water, engine or corpse mint Heft?","prohibited",["S1","S10"],2),
 Q("Q4","modal","Can a Stint's Temper change after minting?","prohibited",["S2"],1),
 Q("Q5","modal","Can a Drawing yield an Effect outside the Bent of the Stints Drawn?","prohibited",["S3"],1),
 Q("Q6","modal","Can one Work serve more than one End?","admitted",["S3"],1),
 Q("Q7","modal","Can a Drawer affect a target out of sight, or Draw from a Locus not in contact?","prohibited",["S13"],1),
 Q("Q8","modal","Can a Drawer Draw from another Agent's living Body?","prohibited",["S7","S13"],1),
 Q("Q9","modal","Can an animal be Attuned or Draw?","prohibited",["S10","S13"],1),
 Q("Q10","modal","Can Threat produce Consent?","prohibited",["S10"],1),
 Q("Q11","modal","Can Sour Heft be Spent, and at what cost?","admitted",["S2","S13","S6"],2),
 Q("Q12","modal","Can a Corroded Locus recover?","admitted",["S6"],2),
 Q("Q13","modal","What share of a Regime's Stints are Sound?","distributed",["S11"],2),
 Q("Q14","modal","Which Regime does a Sovereign set under a given Threat, Reserve and Horizon?","admitted",["S16"],2),
 Q("Q15","modal","Can a population come to bear Sour-Tolerance?","distributed",["S8"],2),
 Q("Q16","modal","Can a Lineage's Tenure change?","prohibited",["S7"],1),
 Q("Q17","modal","Can a Hallow acquire Self-Keeping?","admitted",["S12"],2),
 Q("Q18","modal","Can a Patron mint Heft or act outside the Keeping Bent?","prohibited",["S1","S3","S12"],2),
 Q("Q19","modal","Can a Patron be lost?","admitted",["S4","S12"],2),
 Q("Q20","modal","Can a Wyrm come to hold Heft, and how much?","admitted",["S5","S7"],1),
 Q("Q21","modal","Can Conquest transfer a Place's Standing Heft?","prohibited",["S1","S15"],1),
 Q("Q22","modal","Does Exchange Value track the Stints standing in a good?","distributed",["S14"],1),
 Q("Q23","modal","Can Dominion outlast Tending?","prohibited",["S15"],1),
 Q("Q24","modal","Can a Compulsion Regime persist, and for how long?","distributed",["S11","S16"],3),
 Q("Q27","modal","Can a Corroded Place lose all of its Yield?","prohibited",["S6","S9"],4,r=4),
 Q("Q28","modal","Can a Market Place hold Wage?","admitted",["S16","S11"],4,r=4),
 Q("Q26","modal","Whence does a Polity's Threat come?","distributed",["S17"],2),
 Q("Q25","modal","Can a Polity hold more persons than its own Tended land feeds?","admitted",["S9","S14"],4),
 # actual questions: Open ones are the Sparsity Register
 Q("A1","actual","Does a Dragon lie under the northern range?","open",[],1,modal="Q20"),
 Q("A2","actual","Which Hallows are Patrons at present?","open",[],2,modal="Q17"),
 Q("A3","actual","Does a Compulsion Realm exist at present?","open",[],3,modal="Q24"),
 Q("A4","actual","Is there a ninth Dwarf Hold?","open",[],4,modal="Q25"),
 Q("A5","actual","Is any population presently Sour-Tolerant?","open",[],2,modal="Q15"),
 Q("A6","actual","Who now holds the 6-million-Stint Gold Store?","open",[],1,modal="Q22"),
 Q("A7","actual","Does Calder levy Tenure in the year of this record?","determined",["L30"],2,r=2),
]
TAXONOMIES = [
 {"id":"T1","parent":None,"axes":[["Sound","Sour"],["Object","Tended-Place","Body","Wild-Place"]],
  "cells":{"Sound|Object":"admitted","Sound|Tended-Place":"admitted","Sound|Body":"admitted","Sound|Wild-Place":"prohibited",
           "Sour|Object":"admitted","Sour|Tended-Place":"admitted","Sour|Body":"admitted","Sour|Wild-Place":"prohibited"},
  "exhaustive":True,"exclusive":True,"_r":1,"_dec":1},
 {"id":"T2","parent":None,"axes":[["Making","Growing","Cutting","Carrying","Mending","Keeping"]],
  "cells":{b:"admitted" for b in ["Making","Growing","Cutting","Carrying","Mending","Keeping"]},
  "exhaustive":True,"exclusive":True,"_r":1,"_dec":1},
]
def T(term, d, uses, r=1): return {"term":term,"defined_in":d,"uses":uses,"_r":r}
TERMS = [
 T("Work","S1",["Agent","Vigor","Change","End"]), T("Heft","S1",["Work"]), T("Stint","S1",["Heft","Work"]),
 T("Locus","S1",["Object","Place","Body"]), T("Consent","S10",["Work","Agent"]), T("Temper","S2",["Stint","Consent"]),
 T("Sound","S2",["Temper"]), T("Sour","S2",["Temper"]), T("Bent","S3",["Stint","End"]),
 T("Dispersal","S4",["Heft","Locus"]), T("Seepage","S5",["Heft","Locus","Body"]),
 T("Corrosion","S6",["Sour","Locus","Dispersal"],2), T("Tenure","S7",["Body","Dispersal","Lineage"]),
 T("Sour-Tolerant","S8",["Sour","Corrosion","Lineage"],2), T("Yield","S9",["Place","Work"]),
 T("Regime","S11",["Work","Consent"],2), T("Keeping","S12",["Work","Bent"],2), T("Hallow","S12",["Locus","Keeping"],2),
 T("Patron","S12",["Hallow","Heft"],2), T("Drawing","S13",["Heft","Locus","Bent","Agent"]), T("Binding","S13",["Drawing","Locus"]),
 T("Value","S14",["Stint"]), T("Dominion","S15",["Place","Work"]), T("Sovereign","S16",["Regime","Dominion"],2), T("Menace","S17",["Regime","Dominion"],2),
]
PRIMITIVES = ["Agent","Vigor","Change","End","Object","Place","Body","Lineage"]
CODEX_ORDER = ["S1","S10","S2","S3","S4","S5","S6","S7","S8","S9","S11","S12","S13","S14","S15","S17","S16"]

# Persistent Relations (Phase II). j = justification when no Edge issues.
def R(i, parts, r=3, em=None, j=None):
    d={"id":i,"participants":parts,"standing":"persistent","_r":r}
    if em: d["emergence"]=em
    if j: d["justification"]=j
    return d
RELATIONS = [
 R("R1",["L11","L9","L10","L14"],3,em="G1"),
 R("R2",["L4","L14","L10"],3,em="G2"),
 R("R3",["L21","L7"],3,em="G3"),
 R("R4",["L31","L20"],3,em="G5"),
 R("R5",["L5","L6","L7","L8"],3,j="Stores in contact (Walls, Hold-stone, Hallows, Gold) pass Heft only at the negligible Seepage between non-Body Loci and disperse at their own Rates; the relation regulates the Reserve and issues no unit."),
 R("R6",["L1","L2","L3","L4"],3,j="Tended and Wild land press on one another at their margins by Dominion's lapse (L29) and Yield; the relation sets the Reserve's ground and issues no unit."),
 R("R7",["L13","L12","L10","L18","L19"],3,j="Drawers slay Dragons at the Dragon's Heft: the cull is a balancing relation, and the Heft it releases enters Stores already counted."),
 R("R8",["L16","L30"],3,j="Consent, the Fealty dues and the Wage regulate one another (loop F3); the relation holds the Reserve level and issues no unit."),
 R("R9",["L27","L28","L8","L9"],3,j="Gold as money and as Store: Stores of Gold are the money Substance, and the relation fixes the unit of Value without issuing a new one."),
 R("R10",["L16","L21","L22","L23","L24","L26"],3,j="The Keepers' teaching of free Grace and the Patron's Keeping Effects reinforce one another's observed regularity; no new unit issues."),
 R("R11",["L16","L17","L18","L19","L20"],3,j="Drawers, mills and beasts act on the same Changes: Drawing is Work-equivalent, so the relation issues no unit."),
 R("R12",["L29","L30","L31","L32","L34","L37"],3,j="Dominion, Fealty, Conscription and Horizon regulate a Realm's Regime by the Discretion Table; the relation is its decision loop and issues no unit."),
 R("R13",["L33","L34","L20"],3,j="Compulsion Realms and the Sour-Tolerant Drawers who serve them interact until the Realm falls; the relation is the loop F1 at unit grain and issues no unit beyond L33, already minted."),

 R("R15",["L5","L18","L19"],3,j="A Drawer Draws Making Heft from a Wall and puts it back into the Wall's repair: the Stint leaves and returns as Work-equivalent, and no new unit issues."),
 R("R16",["L10","L16"],3,j="The Agents whose Consent S10 tests are the Lineages whose Bodies S7 measures; the relation fixes who Consents and issues no unit."),
 R("R17",["L27","L28","L30"],3,j="Wages, coin and dues are priced in Stints of the same Substance; the relation is the Tenure's accounting and issues no unit."),
 R("R18",["L22","L29"],3,j="A Patron's Hallow is a Seat Tended continuously by its Keepers: it holds Dominion against the ninety-year lapse, and the relation issues no unit."),
 R("R19",["L2","L28"],3,j="Calder's Yield feeds the wage-earning Laborers; the relation sets the Wage Norm and issues no unit."),
 R("R20",["L18","L28"],3,j="A Drawer-day of 25 Worker-days of Effect is paid as the Skill it requires; the relation prices Drawing and issues no unit."),
 R("R21",["L36","L16"],3,j="The Consent of the Workers who minted an Age's Heft fixes the Temper of what stands: the relation is Mind configuring Metaphysics at Domain grain, and issues no unit."),
 R("R23",["L36","L5","L6"],3,j="The Age's Standing Heft sits in its Stores and Holds: the relation is the Law of Heft at Domain grain, and issues no unit."),
 R("R22",["L1","L5","L6"],3,j="Tended Seats and the Wilds are the two sides of Dispersal at Place grain: what is Tended holds, what is not decays to Bare; the relation issues no unit."),
 R("R24",["L6","L2"],4,em="G4"),
 R("R14",["L35","L29","L2"],3,j="Conquest, Dominion and Calder's Yield: conquest takes Dominion only, and the relation caps what a Realm gains by war; it issues no unit."),
]
EDGES = [
 {"id":"G1","senders":["L11","L9"],"receiver":"L12","covered_by":"S5","relation":"R1","_r":3},
 {"id":"G2","senders":["L4","L14"],"receiver":"L15","covered_by":"S8","relation":"R2","_r":3},
 {"id":"G3","senders":["L21","L7"],"receiver":"L22","covered_by":"S12","relation":"R3","_r":3},
 {"id":"G4","senders":["L6","L2"],"receiver":"L38","covered_by":"S14","relation":"R24","_r":4},
 {"id":"G5","senders":["L31","L20"],"receiver":"L33","covered_by":"S17","relation":"R4","_r":3},
]
LOOPS = [
 {"id":"F1","domains":["D-pol","D-mnd","D-met","D-phy","D-bio","D-tec"],"polarity":"reinforcing","limiter":"S6","delay":"one generation",
  "text":"Compulsion mints Sour Heft; Sour Heft Corrodes Places and breeds Sour-Tolerant Drawers who Draw it unrebounded; Sour-Tolerant Drawers win Dominion over fresh Places; fresh Places are Compelled.","_r":3},
 {"id":"F2","domains":["D-pol","D-mnd","D-met","D-phy","D-eco","D-ecn"],"polarity":"balancing","delay":"about 25 years from onset of Compulsion to Corrosion, about 260 more from the end of Compulsion to release",
  "text":"Corrosion lowers Yield; lower Yield lowers the Reserve; lower Reserve changes the Regime by the Table; once the Compelled share falls, the Place is released and recovers.","_r":3},
 {"id":"F3","domains":["D-pol","D-eco","D-ecn"],"polarity":"balancing","delay":"one season",
  "text":"Tenure's dues keep the Place Sound; a Sound Place yields; Yield fills the Reserve; a Sufficient Reserve keeps the Tenure.","_r":3},
 {"id":"F4","domains":["D-cul","D-phy"],"polarity":"reinforcing","limiter":"S4","delay":"ninety years",
  "text":"Keeping Work deposits Keeping Stints in the Hallow; the Standing Hallow becomes a Patron; the Patron halves its Dispersal and Keeps the Rite; the Rite goes on.","_r":3},
]
DYNAMICS = [
 {"conceit":"L30","type":"stability","supported_by":"F3","_r":3},
 {"conceit":"L33","type":"growth","supported_by":"F1","_r":3},
 {"conceit":"L22","type":"growth","supported_by":"F4","_r":3},
]
