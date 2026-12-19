# Substrate, Lore, Narrative, relations, loops, questions. _r = round introduced.
def B(i, dom, text, r=1, **kw):
    d = {"id":i,"tier":"LORE","domain":dom,"role":"substrate","text":text,"_r":r}; d.update(kw); return d
def L(i, dom, text, r=1, **kw):
    d = {"id":i,"tier":"LORE","domain":dom,"text":text,"_r":r}; d.update(kw); return d
def N(i, dom, text, r=4, **kw):
    d = {"id":i,"tier":"NAR","domain":dom,"text":text,"status":"illustration","_r":r}; d.update(kw); return d

# Round 0: the generic Western High Fantasy content as received (Contentialist, no Systems)
X = [
 L("X1","D-eco","Magic is strongest in wild and ancient places.",0),
 L("X2","D-bio","Elves are ageless and magical by nature.",0),
 L("X3","D-bio","Dwarves delve in mountains and forge enchanted arms.",0),
 L("X4","D-bio","Dragons breathe fire and hoard gold.",0),
 L("X5","D-tec","Wizards cast spells by study and by gift.",0),
 L("X6","D-cul","The gods answer the prayers of their clerics.",0),
 L("X7","D-pol","A Dark Lord rises from time to time and is overthrown.",0),
 L("X8","D-pol","Kings, lords and vassals hold the land; the peasantry owes labor to its lords.",0),
]
for x in X: x["_gone"] = 1   # struck or re-derived when Round 1 opens

SUBSTRATE = [
 B("B1","D-pol","The Base is generic Western High Fantasy: a continent of landed, hereditary Polities (lords, vassals, a peasantry), three Lineages (Humans, Dwarves, Elves), wild Wyrms, temples and clergy, smiths and wizards, and nothing mechanized beyond the water mill and the draft animal."),
 B("B2","D-bio","Initial State: three Lineages, all Agents. Human: lifespan 65 years, generation 25, mass 70 kg. Dwarf: lifespan 250, generation 80, mass 90 kg. Elf: lifespan 700, generation 200, mass 70 kg."),
 B("B3","D-bio","Initial State: Wyrms are solitary wild reptiles of 6,000 kg and a 1,500-year life, with a Tenure of 400 years; their Scale and Bone are Dense. Wyrms are animals and not Agents."),
 B("B4","D-eco","Initial State: the Continent holds 600,000 Tended hectares (480,000 in the Human Reaches, 20,000 in the Dwarf Terraces, 100,000 in the Elf Woods) and 2,400,000 Wild hectares."),
 B("B5","D-cul","Initial State: each Lineage keeps Rite-cycles at Hallows: 400 Human Hallows (most of timber, some of stone), 12 Dwarf Hallows (stone), 30 Elf Hallows (living wood and stone). Every Elf and Dwarf Rite-cycle is older than ninety years; about a tenth of Human Rite-cycles are.",2),
 B("B6","D-tec","Initial State: masonry, smithing, tillage, the water mill and the draft animal are known; Attunement is taught in schools, and one adult in two hundred is Attuned."),
 B("B7","D-ecn","Initial State: gold, silver and copper are minted; iron and gold are mined; markets stand in every Human town."),
 B("B8","D-met","Boundary: none. No exogenous input of Heft, of Agents or of Work enters the run; every Stint descends from some Work within it."),
 B("B9","D-pol","Initial State: twelve Human Realms, the largest being Calder (400,000 persons on 120,000 Tended hectares); eight Dwarf Holds, the largest holding 12,000 persons on 1,800 Tended hectares and 200 years of stone-working; three Elf Woods under Wardens, each of some 2,000 Elves. Calder levies Tenure."),
 B("E1","D-phy","Election: three unclaimed Gold Stores lie on the Continent, of 1.2 million, 400,000 and 6 million Stints, left by fallen Realms.",1),
 B("E2","D-bio","Election: a Wyrm that finds a Dense Store remains upon it.",1),
 B("E3","D-cul","Election: Keepers of every Lineage teach that a Patron's Effects are given freely out of the Patron's own substance.",2),
 B("E5","D-pol","Election: the borders of every Human Realm are walled, save those of the two Northern Marches.",4),
 B("E4","D-pol","Election: Calder is at Raid with its eastern neighbor, and holds Short Reserve in a bad year and Sufficient in a good.",2),
]

LORE = [
 L("L36","D-met","The Standing Heft of an Age is the Stints minted by its Work less those Spent and Dispersed: an Age that works less holds less Magic, and no Age holds Magic its Work did not make.",from_=["S1","S4"],sub=["B8"]),
 # D-eco
 L("L1","D-eco","The Wilds hold no Heft: every Wild Place, creature and Object untouched by Work is Heft-barren, and no magic of the Wilds exists.",from_=["S1","S4"],sub=["B4"],dom_x="X1"),
 L("L2","D-eco","Calder's 120,000 Tended hectares feed at most 480,000 persons, and Calder stands at 400,000, or 83% of its Yield.",from_=["S9"],sub=["B9"]),
 L("L3","D-eco","The Wilds feed no settled population: every settled community lies on Tended land or on trade with it.",from_=["S9"],sub=["B4"]),
 L("L4","D-eco","A Place is Corroded once one third of its Standing Heft is Sour: under Wage and Tenure the Sour share of what is minted stays at 10% and 25%, under Corvée, Conscription and Bondage it is 62%, 88% and 96%, and a Corroded Place loses 3% of its Yield each year to a floor of a tenth.",2,from_=["S6","S11","S9","S2"],sub=["B4"]),
 # D-phy
 L("L5","D-phy","Walls, Roads, Bridges, Granaries and Halls are Stores of Making, Carrying and Keeping Heft; a stone Seat keeps 84% of its Raising Heft after a century.",from_=["S1","S3","S4"],sub=["B6"]),
 L("L6","D-phy","Dwarf Holds, whose Work is stone and iron, hold the greatest Standing Heft per person of any Polity: the largest Hold, at 12,000 persons and 200 years, stands near 3 x 10^8 Stints.",from_=["S1","S4"],sub=["B9","B2"]),
 L("L7","D-phy","A Hallow holds Keeping Heft at the Rate of its Locus: a stone Hallow retains it with a 400-year half-life, a timber Hallow with 5.",2,from_=["S1","S3","S4","S12"],sub=["B5"]),
 L("L8","D-phy","A Gold Store outlasts the Realm that made it: gold halves in 4,000 years, a Realm lasts from 75 to 600.",from_=["S4"],sub=["B7"]),
 L("L9","D-phy","Three Gold Stores of 1.2 million, 400,000 and 6 million Stints lie unclaimed on the Continent.",from_=["S4","S14"],sub=["E1"],mode="elected"),
 # D-bio
 L("L10","D-bio","A Body at equilibrium with a Tended Place holds about 10 Stints if Human, 52 if Dwarf, 202 if Elf; a Wyrm on a Dense Store holds up to 346,000.",from_=["S5","S7"],sub=["B2","B3"],dom_x="X2"),
 L("L11","D-bio","A Wyrm lingers upon a Dense Store it finds.",from_=["S5"],sub=["B3","E2"],mode="elected"),
 L("L12","D-bio","A Wyrm that has lain five centuries upon a Dense Store of at least 400,000 Stints holds 55,000 Stints or more in Body, Scale and Bone and is a Dragon; after a thousand years it holds between 63,000 and 285,000, according to the Store.",3,gen="G1",dom_x="X4"),
 L("L13","D-bio","A slain Dragon's Heft is Drawable at once: the Heft in Flesh Disperses as Cloth, and that in Scale and Bone Retains as Stone.",from_=["S4","S5","S7","S13"],sub=["B3"],r=3),
 L("L14","D-bio","A Corroded Place keeps its resident Lineage population for generations: Corrosion runs at 3% a year, a Lineage generation spans 25 to 200 years.",2,from_=["S6","S7","S9"],sub=["B2"]),
 L("L15","D-bio","A Blighted Lineage is a population of Lineage whose Sour-Tolerance has fixed: it Draws and bears Sour Heft without Corrosion. Fixation takes 8 to 40 generations of continuous residence (S8). A Corroded Place held at Bondage stays Corroded from about year 26 to its release at a median year 290, some 265 years, which is about ten Human generations (25 years each), three Dwarf generations (80) and one Elven generation (200): a Human population can fix within one episode only at the low end of the range, and a Dwarf or Elven population cannot fix within one episode at all.",3,gen="G2"),
 # D-mnd, D-tec
 L("L16","D-mnd","A paid Agent Consents and a bonded Agent does not: Wage and Tenure mint mostly Sound Stints, Corvée, Conscription and Bondage mostly Sour.",2,from_=["S10","S11","S2"],sub=["B1"]),
 L("L17","D-tec","Beasts and engines mint nothing: the Heft in a mill-ground meal is the miller's Vigor alone, in a plowed field the plowman's.",from_=["S1","S10"],sub=["B6"],r=2),
 L("L18","D-tec","An Attuned Drawer, drawing 50 Stints a day, accomplishes the Work of 25 Worker-days a day in the Bent of the Store; one adult in two hundred is Attuned.",from_=["S13"],sub=["B6"],dom_x="X5"),
 L("L19","D-tec","Realms keep Drawers at Stores of the Bent they need: Making Drawers at Walls, Growing Drawers at granaries and fields, Cutting Drawers at battlefields.",from_=["S3","S13","S14"],sub=["B6"]),
 L("L20","D-tec","Sour-Tolerant Drawers alone Draw Sour Stores without Rebound: Corroded Places and Battlefields hold Sour Stores that only they can Draw.",2,from_=["S8","S13"],sub=["B1"]),
 # D-cul
 L("L21","D-cul","Keeping Work (Rite, Vigil, Record, Warding) mints Keeping Stints that accrue in the Hallow where the Rite is kept.",2,from_=["S1","S3","S12"],sub=["B5"]),
 L("L22","D-cul","A Patron is a Hallow that has acquired Self-Keeping: a Rite-cycle of ninety unbroken years and a Standing of one million Keeping Stints, which a stone Hallow of a hundred Keepers meets in ninety years, one of ten Keepers in some seven centuries, and a timber Hallow only with 555 Keepers.",3,gen="G3",dom_x="X6"),
 L("L23","D-cul","A Patron's Effects are Keeping only: Wards, Sanctuaries, Preservation of the Rite and its Keepers. Temple healing is the Mending Work of Hospitallers, not the Patron's.",2,from_=["S3","S12","S13"],sub=["B5"]),
 L("L24","D-cul","A Patron is lost when its Rite-cycle lapses: its Hallow's Standing falls below one hundred thousand Stints in about 33 years in a timber Hallow and about 2,700 in a stone one, at the Patron's halved Rate.",2,from_=["S4","S12"],sub=["B5"]),
 L("L25","D-cul","Keepers hold that a Patron gives out of its own substance.",2,from_=["L26"],sub=[],stance="lens:Keepers"),
 L("L26","D-cul","The Keepers hold, and teach, that a Patron's Effects are given freely: they do not see the Standing, and the Effects arrive without any Drawing.",2,from_=["S12"],sub=["B5","E3"],mode="elected"),
 # D-ecn
 L("L27","D-ecn","Gold is the money of every Realm: the Substance of lowest Dispersal is the one coined; silver and iron follow.",from_=["S14","S4"],sub=["B7"]),
 L("L28","D-ecn","Wages track Skill: a Master, at Skill 3, commands three Laborers' wages.",from_=["S14","S1"],sub=["B7"]),
 # D-pol
 L("L29","D-pol","Dominion lapses ninety years after Tending ceases: Untended Places revert to the Wilds.",from_=["S15","S4"],sub=["B1"]),
 L("L30","D-pol","Fealty, the Tenure Regime, is the stable Regime of Landed Polities: its Sour share of minted Stints stands at about one in four, below the one in three at which a Place Corrodes, and it holds only behind Walls.",2,from_=["S6","S11","S16"],sub=["B1"],dom_x="X8"),
 L("L31","D-pol","Polities at Invasion conscript, and conscripted Work is mostly Sour: the Battlefield and the Conscripting Realm Corrode.",2,from_=["S16","S11","S6","S2","S17"],sub=["B9","E4"]),
 L("L32","D-pol","A Sovereign of long Horizon (an Elf Warden) does not Compel under Raid; one of short Horizon (a Human lord) does.",2,from_=["S16"],sub=["B2","E4"]),
 L("L33","D-pol","A Compulsion Realm is a Polity that has held Conscription or Bondage past one generation.",3,gen="G5",dom_x="X7"),
 L("L34","D-pol","A Place held at Bondage Corrodes in 24 to 29 years, its Regime ends in a generation and a half, its Realm's population falls to about a fourteenth, and the Waste it leaves is released from Corrosion a median 260 years later (200 to 520) and regains nine tenths of its Yield some 280 years after that.",3,from_=["S6","S8","S11","S15","S16"],sub=["B1","B9"]),
 L("L37","D-pol","A border Wall, or Cutting Drawers on it, lowers a neighbor's Menace by a grade each: a ring of twelve walled Realms at Tenure held no Compulsion Realm in 120,000 ring-years (1.44 million Realm-years), while the same ring unwalled held about twelve per 2,000 years.",2,from_=["S17","S3","S13"],sub=["B9","E5"]),
 L("L38","D-ecn","A Dwarf Hold exchanges iron and stone-work for Reach grain: the largest Hold, of 12,000 persons on land that feeds 7,200, lives on a trade of some 4,800 persons' food a year.",4,gen="G4"),
 L("L39","D-ecn","Towns that hold a market pay Wage: a market Place at Tenure's Threat and Sufficient Reserve mints 90% Sound Stints, and it Corrodes last.",4,from_=["S16","S14","S11","S2"],sub=["B7"]),
 L("L40","D-cul","A Patron whose Keepers are Compelled is Corroded: its Dispersal is tripled and not halved, so a Patron cannot be kept by bondage, and a god of a Compulsion Realm dies in the span of its Hallow's decay.",4,from_=["S6","S12","S11"],sub=["B5"]),
 L("L41","D-cul","A Patron Draws Keeping Heft from its own Hallow to preserve the Objects within the Hallow's bounds: grain, records, the dead and the Hallow's stone keep against Dispersal at a Rate of 1% of Standing a year.",4,from_=["S12","S13","S3","S4"],sub=["B5"]),
 L("L42","D-eco","A Waste feeds 0.4 persons a hectare: it is resettled first by Sour-Tolerant populations, and by the Tended Lineages only after its release.",4,from_=["S6","S8","S9"],sub=["B4"]),
 L("L35","D-pol","Conquest never transfers a Place's Standing Heft: a conqueror takes Dominion and Objects, and holds the Heft only by Tending the Place.",from_=["S1","S15"],sub=["B1"]),
]
for l in LORE:
    if "r" in l: l["_r"] = l.pop("r")

NARRATIVE = [
 N("N1","D-pol","In the sixth year of a run of bad harvests, the reeve of a Calder manor tells his lord that a second day of dues in each week would put the manor's Sour Stints past one in three, and the lord's steward, who has counted, agrees and the lord does not press it.",from_=["S6","L30"],sub=["B9"]),
 N("N2","D-tec","A Drawer at a Hold's north wall draws fifty Stints before noon from a stone that was raised four hundred years before her, and closes the breach in the lower course that six masons would have closed in four days.",from_=["S13","L5","L18"],sub=["B6"]),
 N("N3","D-cul","A Warden of a timber Hallow, whom the Keepers call the Patron's hand, counts the Hallow's Stints each solstice on a tally-stick, and tells no one the count.",from_=["S12","L22","L26"],sub=["B5"]),
]
