from common import *

def build_r1():
    g = new_graph()
    g["recorded"] = "2026-12-19"

    # ---- Domains (Configuration of the whole possibility space at once) ----
    dom(g, "D-cosmos", "The Ordered Cosmos: Place and Strain", "Metaphysics")
    dom(g, "D-heavens", "The Spheres and their Intelligences", "Physics")
    dom(g, "D-elements", "The Four Elements: Complexion and Region", "Physics")
    dom(g, "D-kindreds", "Kindreds and Descent", "Biology")
    dom(g, "D-wilds", "The Wilds: beasts, Discord and Relief", "Ecology")
    dom(g, "D-temper", "Temper: the Humours of a person", "Mind")
    dom(g, "D-art", "The Art: Workings, Entreaties and their costs", "Technology")
    dom(g, "D-estates", "Rite and the Estates", "Culture")
    dom(g, "D-fief", "Dignity: holding, granting, tenure", "Economy")
    dom(g, "D-crown", "Seats and Realms", "Polity")

    # ---- Channels (capacity per direction; only persistent Channels configure) ----
    chan(g, "D-cosmos", "D-elements", "high")     # Place configures Region
    chan(g, "D-heavens", "D-elements", "medium")  # Influence on Complexion
    chan(g, "D-heavens", "D-art", "high")         # Influence strengthens Workings; Intelligences answer
    chan(g, "D-art", "D-heavens", "low", persistent=False)  # Entreaty: Contact only; the Heavens are not configured from below (S4)
    chan(g, "D-elements", "D-kindreds", "high")   # Complexion fixes Kinds
    chan(g, "D-elements", "D-wilds", "high")      # Elements, Discord of beasts
    chan(g, "D-kindreds", "D-temper", "high")     # Complexion -> Humours
    chan(g, "D-temper", "D-art", "high")          # Humours pay for Workings
    chan(g, "D-art", "D-temper", "high")          # Workings draw Humours
    chan(g, "D-kindreds", "D-fief", "medium")     # heirs press on Dignity
    chan(g, "D-fief", "D-crown", "high")          # Dignity fixes Station of holders
    chan(g, "D-estates", "D-fief", "high")        # Rite moves Dignity
    chan(g, "D-estates", "D-crown", "medium")     # Seating Rite
    chan(g, "D-crown", "D-estates", "medium")     # Seat-holders perform Rites
    chan(g, "D-crown", "D-wilds", "high")         # Concord: declared non-standard gradient
    chan(g, "D-wilds", "D-estates", "medium")     # dearth and raiding press on communities
    chan(g, "D-wilds", "D-kindreds", "medium")    # predation
    chan(g, "D-kindreds", "D-wilds", "medium")    # settlement, hunting
    chan(g, "D-fief", "D-art", "medium")          # Station of the thing worked upon

    # ---- Round 1 Systems (Axiomatic Extension, Design) ----
    sysc(g, "S1", "D-cosmos", "strict", "law",
         "Every standing thing has a Place, fixed by its Kind. A thing held out of its Place bears Strain, in proportion to the distance between where it is held and its Place and to the time it is so held; a thing not held moves toward its Place. Strain is counted in grains.",
         terms=["Place", "Strain", "Kind", "Grain"])
    sysc(g, "S3", "D-elements", "strict", "law",
         "Every composite body is a mixture of the four Elements, Earth, Water, Air and Fire, in fixed proportion called its Complexion. The Elements have Regions, Earth the first, Water the second, Air the third and Fire the fourth, and the Region of a body's Place is the mean of the Regions of its Elements weighted by their proportion. A body bears Discord, which is Strain, when the lesser of its Fire and Water plus the lesser of its Air and Earth is a third or more, unless its four Elements stand within a tenth of equal (Temperate), which bears none; and two bodies whose most abundant Elements are opposed (Fire to Water, Air to Earth) bear Discord of one another within a league, in proportion to their nearness.",
         terms=["Complexion", "Element", "Region", "Discord", "Temperate"])
    sysc(g, "S4", "D-heavens", "strict", "law",
         "Seven Wanderers, the Moon, Mercury, Venus, the Sun, Mars, Jupiter and Saturn, circuit the Heavens on fixed periods, incorruptibly and without exogenous cause: the Moon in twenty-eight days, Mercury, Venus and the Sun in a year, Mars in two years, Jupiter in twelve and Saturn in thirty. Each sheds on the world below an Influence of fixed Quality: Saturn's answers Earth, Jupiter's Air, Mars's Fire, the Moon's Water, the Sun's Temperance, and Venus's and Mercury's Water and Air. A Wanderer is ascendant on the one day in seven that it rules, in the order Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon, and Jupiter and Saturn are both ascendant on every day of the year in which they meet, which is every twentieth year. On a day a Wanderer is ascendant every body accrues one grain of Strain, a body whose most abundant Element answers its Quality accrues two more, and workings of that Quality cost the worker a third less.",
         terms=["Wanderer", "Influence", "Quality", "Ascendant"])
    sysc(g, "S9", "D-art", "default", "law",
         "A working performed upon a Likeness of a thing acts upon the thing, in proportion to the Correspondence between Likeness and thing, and the worker pays for the working from the worker's own Humours.",
         terms=["Likeness", "Correspondence", "Working", "Humour"])
    sysc(g, "S12", "D-fief", "strict", "invariant",
         "Dignity is a conserved quantity, measured in Marks, which fixes the Station of its holder. Within one Realm the sum of Dignity is constant, and Dignity passes between holders only by Grant, which lowers the grantor by what it raises the grantee.",
         terms=["Dignity", "Mark", "Station", "Grant"])
    sysc(g, "S13", "D-crown", "strict", "invariant",
         "A Seat has at most one holder. A Seat without a holder bears Vacancy, a Strain on its Realm that ends only when a holder takes the Seat. The Seat calls the holder who is Fit, who takes it with the Dignity that attends it and bears no Strain by it; a holder who is not Fit bears Strain for as long as the Seat is held.",
         terms=["Seat", "Realm", "Vacancy", "Call", "Fit"])
    sysc(g, "S15", "D-crown", "default", "gradient",
         "The Strain of a Seat's holder, and the Vacancy of a vacant Seat, is echoed in the Land within the Seat's Reach, a square league for each Mark of Dignity that attends the Seat, as distemper of weather, soil and beast, diminishing with distance from the Seat; a Seat held by the Fit echoes nothing.",
         terms=["Reach", "Echo", "Land"], )

    # ---- Substrate (Stipulated) ----
    lore(g, "B1", "D-estates", "The Base is generic Western High Fantasy: a pseudo-medieval Reach of feudal Realms, with Men, Elves and Dwarves, orcs, wyrms, wizards, clerics, a Dark Lord, ruins and wandering companies. The Delta is that the medieval cosmos (four Elements, seven Wanderers, four Humours, the Chain of Place) is physically true.", role="substrate")
    lore(g, "B2", "D-kindreds", "Initial State. Three Kindreds hold the Reach. Men, of Temperate Complexion (Earth, Water, Air and Fire each a quarter), hold the central lowlands. Dwarves, of Complexion Earth sixty-five hundredths, Water fifteen, Air and Fire ten each, hold the eastern mountains. Elves, of Complexion Air forty-five hundredths, Fire forty, Earth ten and Water five, hold the western woods. No Elven wood lies within a league of a Dwarven Hold.", role="substrate")
    lore(g, "B3", "D-crown", "Initial State. The Realm of Aldmere was Founded in Year -612 upon sixteen hundred square leagues, with Dignity of forty-eight hundred Marks. Its Seats at the Founding: the Lion Seat, five hundred Marks; six Ducal Seats, a hundred and fifty Marks each; twenty-four Counts' Seats, forty each; a hundred and twenty Barons' Seats, ten each; six hundred Knights' Seats, two each.", role="substrate")
    lore(g, "B4", "D-heavens", "Initial State. The Opening is Year 0. Jupiter and Saturn last met in Year -3.", role="substrate")
    lore(g, "B5", "D-crown", "Initial State. The Vael Line holds the Lion Seat of Aldmere, and has held it since the Founding.", role="substrate")
    lore(g, "B6", "D-crown", "Initial State. Tormar, a Realm north of Aldmere, was Founded in Year -540. Its Seat was taken thirty years before the Opening by Maldred, who is not of the Line that held it.", role="substrate")

    # ---- Round 1 Lore: Determined and Elected, licensed by Round 1 Systems ----
    lore(g, "L1", "D-elements", "Dwarves are at their Place beneath the surface of the land, at Region 1.65, and bear Strain in proportion to their height above it.")
    lore(g, "L2", "D-elements", "Elves are at their Place in high woods and upland, at Region 3.15, and bear Strain in proportion to their depth below it: a delve is a Strain to them, the open sky none.")
    lore(g, "L3", "D-elements", "Men are at their Place upon the surface of the land, at Region 2.5, and bear Discord of neither Elves nor Dwarves.")
    lore(g, "L4", "D-elements", "Elves and Dwarves bear Discord of one another within a league, and the Elven woods and Dwarven Holds of the Reach lie more than a league apart.")
    lore(g, "L5", "D-heavens", "Jupiter and Saturn meet every twenty years: in Years 17, 37, 57 and every twentieth year after.")
    lore(g, "L6", "D-heavens", "In the year of a Great Conjunction Dwarves, whose Earth answers Saturn, and Elves, whose Air answers Jupiter, accrue four grains a day beyond their wont over the whole year, and the old and sick of those Kindreds are carried off.")
    lore(g, "L7", "D-art", "Wizards are persons who work Likenesses. A working of a Quality succeeds best while the Wanderer of that Quality is ascendant.")
    lore(g, "L8", "D-art", "After a working a wizard bears a deficiency of Humour in proportion to the effect worked.")
    lore(g, "L9", "D-fief", "No Realm raises a lord without lowering another by the same Dignity: the ennobling of a house is the diminishing of the Seat that ennobled it.")
    lore(g, "L10", "D-crown", "An interregnum is a time of dearth: while a Seat is vacant, the Land within its Reach fails in harvest and breeds strays and murrain, worst nearest the Seat.")
    lore(g, "L11", "D-crown", "A holder of a Seat who is not Fit bears Strain, and the Land within the Seat's Reach bears its echo: an unlawful king is known by the failing of his lands.")
    lore(g, "L12", "D-crown", "A Realm whose Seats are all held by the Fit bears no echo: its dearths are those of the Wanderers alone.")
    lore(g, "L13", "D-crown", "The Reach of a Seat is a square league for each Mark that attends it: five hundred square leagues for the Lion Seat, a hundred and fifty for a Ducal Seat, ten for a Baron's.")
    lore(g, "L14", "D-crown", "The Vael Line has held the Lion Seat of Aldmere without lapse of the Realm for six hundred years.")
    lore(g, "L16", "D-heavens", "In the year of a Great Conjunction Men, who are Temperate and answer neither Quality, accrue two grains a day beyond their wont over the whole year.")
    lore(g, "L17", "D-estates", "The heralds of Aldmere teach that kings rule by the favour of Heaven.")
    lore(g, "L18", "D-estates", "Kings rule by the favour of Heaven, and a king's fortune is Heaven's judgment of him.", stance="lens:heralds of Aldmere")
    # Base furniture that the Base brings with it, as yet with no System behind it
    lore(g, "L20", "D-wilds", "Wyrms lie upon hoards of gold, and a wyrm robbed of its hoard sickens.")
    lore(g, "L21", "D-wilds", "A host of orcs serves the lord of Tormar and raids the marches of Aldmere.")
    lore(g, "L22", "D-estates", "Clerics of the Seven Choirs entreat the Wanderers and are sometimes answered with wonders.")
    lore(g, "L23", "D-estates", "Landless heirs gather in free companies and seek Raising by deeds upon the marches.")
    nar(g, "N1", "D-crown", "In Year -31, at the death of Aldric III, the Call fell on Bran his younger son; Corin the elder took the Lion Seat by force, and for fourteen years the Land within twelve leagues of the Lion Seat bore dearth.", status="illustration")

    # ---- Licenses ----
    lic(g, ["S1", "S3"], "L1", ["B2"])
    lic(g, ["S1", "S3"], "L2", ["B2"])
    lic(g, ["S1", "S3"], "L3", ["B2"])
    lic(g, ["S3"], "L4", ["B2"])
    lic(g, ["S4"], "L5", ["B4"])
    lic(g, ["S4", "S3"], "L6", ["B2", "B4"])
    lic(g, ["S4", "S9"], "L7")
    lic(g, ["S9"], "L8")
    lic(g, ["S12"], "L9")
    lic(g, ["S13", "S15"], "L10", ["B3"])
    lic(g, ["S13", "S15"], "L11", ["B3"])
    lic(g, ["S13", "S15"], "L12", ["B3"])
    lic(g, ["S15"], "L13", ["B3"])
    lic(g, ["S13"], "L14", ["B5"], mode="elected")
    lic(g, ["S4", "S3"], "L16", ["B2", "B4"])
    lic(g, ["S15", "S13"], "L17", ["B3"], mode="elected")   # the holding: heralds teach it
    lic(g, ["L17"], "L18", mode="determined")                # the content, Lens
    lic(g, ["L11"], "N1", ["B5"], mode="elected")

    # ---- Persistent Relations (recorded, with their product or its absence stated) ----
    rel(g, "R1", ["B5", "B3"], justification="The Seat and its Realm regulate each other through Concord (loops F1 and F2); the regulation is the relation's whole product.")
    rel(g, "R2", ["B2", "L1"], justification="The Kindred and its Place constrain each other by Region alone; nothing new issues.")

    # ---- Loops and dynamics claims ----
    g["loops"] += [
        {"id": "F1", "domains": ["D-crown", "D-wilds", "D-estates"], "polarity": "reinforcing", "delay": "one season",
         "text": "Echo of an Unfit Seat blights the Land (D-wilds), dearth presses on the communities (D-estates), which contest the Seat (D-crown), bringing further Unfit holders."},
        {"id": "F2", "domains": ["D-crown", "D-estates", "D-fief"], "polarity": "balancing", "delay": "one generation",
         "text": "A Seat-holder grants Dignity by Rite (D-crown to D-estates to D-fief); the lowering is Strain on the holder (D-fief to D-crown), which restrains further Grants."},
        {"id": "F3", "domains": ["D-art", "D-temper"], "polarity": "balancing", "delay": "one day",
         "text": "A working draws Humour (D-art to D-temper); the deficiency limits the next working (D-temper to D-art)."},
    ]
    g["dynamics"] += [
        {"conceit": "L14", "type": "stability", "supported_by": None},
        {"conceit": "L16", "type": "recurrence", "forced_by": "S4"},
        {"conceit": "L11", "type": "growth", "supported_by": "F1"},
    ]

    # ---- Closure Register ----
    question(g, "Q1", "modal", "Can a thing be held out of its Place?", "admitted", ["S1"])
    question(g, "Q2", "modal", "Can a being bearing Discord persist, and by what?", None)
    question(g, "Q3", "modal", "Can a working compel a thing of higher Station than the worker?", None)
    question(g, "Q4", "modal", "Who is Fit to a Seat, and who decides?", None)
    question(g, "Q5", "modal", "Can a Seat stand vacant without end?", None)
    question(g, "Q6", "modal", "Can the total Dignity of a Realm change?", None)
    question(g, "Q7", "modal", "Is there a bound on the Strain a thing can bear?", None)
    question(g, "Q8", "modal", "Can the cost of a working, or the Strain of a Seat, fall on another?", None)
    question(g, "Q9", "modal", "What does a being bearing Discord do to relieve it?", None)
    question(g, "Q10", "modal", "Can a Wanderer's course be altered by any working?", "prohibited", ["S4"])
    question(g, "Q11", "modal", "Can a Seat have two holders at once?", "prohibited", ["S13"])
    question(g, "Q12", "modal", "Can Dignity pass between persons other than by Grant?", "prohibited", ["S12"])
    question(g, "Q13", "modal", "What do the Humours, whose deficiency a working leaves, consist of and how are they restored?", None)
    question(g, "Q16", "modal", "Which Complexions can form a Kindred, bred true from generation to generation?", None)
    question(g, "Q14", "actual", "Does a Kindred of Water and Earth exist?", "open", [], modal="Q16")
    question(g, "Q15", "actual", "Is any Seat of Aldmere vacant at the Opening?", "determined", ["B5"])

    # ---- Terms ----
    term(g, "Place", "S1", ["Kind"]); term(g, "Strain", "S1", ["Place"]); term(g, "Grain", "S1", ["Strain"])
    term(g, "Element", "S3", []); term(g, "Complexion", "S3", ["Element"])
    term(g, "Region", "S3", ["Element", "Place"]); term(g, "Discord", "S3", ["Element", "Strain"])
    term(g, "Temperate", "S3", ["Complexion"])
    term(g, "Wanderer", "S4", []); term(g, "Quality", "S4", ["Element"]); term(g, "Ascendant", "S4", ["Wanderer"])
    term(g, "Influence", "S4", ["Wanderer", "Quality", "Strain", "Grain"])
    term(g, "Likeness", "S9", []); term(g, "Correspondence", "S9", ["Likeness"])
    term(g, "Working", "S9", ["Likeness", "Humour"])
    term(g, "Mark", "S12", []); term(g, "Dignity", "S12", ["Mark"]); term(g, "Station", "S12", ["Dignity"])
    term(g, "Grant", "S12", ["Dignity"])
    term(g, "Seat", "S13", ["Place"]); term(g, "Realm", "S13", ["Seat"]); term(g, "Vacancy", "S13", ["Seat", "Strain"])
    term(g, "Call", "S13", ["Seat", "Fit", "Vacancy"])
    term(g, "Reach", "S15", ["Seat", "Mark"]); term(g, "Echo", "S15", ["Strain", "Reach", "Land"])
    g["primitives"] = ["Kind", "Land"]
    # ---- Ledger opened by the Survey of Round 1 (V1: intake and typing) ----
    g["ledger"] += [
        {"id": "C1", "type": "L", "status": "open",
         "text": "S12 (strict): Dignity passes between holders only by Grant. S13 (strict): the Fit holder takes the Seat with the Dignity that attends it, with no Grant. S1 (strict): a thing not held moves toward its Place, so the Dignity of a dead holder moves without Grant. Three strict branches, one conclusion each way."},
        {"id": "C2", "type": "P", "severity": "P2", "status": "open",
         "text": "Optimizer: S9 (default) acts on a Likeness of any thing, whatever its Station. A competent wizard works the Likeness of a king and the king obeys; L14 (six centuries of undisturbed Seats) and L9 are then not equilibria."},
    ]
    return g

if __name__ == "__main__":
    import sys
    g = build_r1()
    save(g, sys.argv[1])
