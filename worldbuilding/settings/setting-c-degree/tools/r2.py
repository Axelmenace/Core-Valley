from common import *
import copy

def build_r2(g1):
    g = copy.deepcopy(g1)

    # ================= Closure-Driven Generation: the weakest System that decides each question =================
    sysc(g, "S2", "D-cosmos", "strict", "invariant",
         "Every thing has a Tolerance, the measure of Strain it can bear, which rises with the Temperance of its Complexion and with the Dignity it holds; a thing whose Strain reaches its Tolerance is broken, and what is broken returns to its Place: a living body falls dead to the Earth.",
         terms=["Tolerance", "Temperance"])
    sysc(g, "S19", "D-cosmos", "strict", "law",
         "Strain accrues and is shed at fixed rates. A thing displaced from its Place accrues one grain a day for each tenth of a Region of displacement, and at its Place sheds one grain a day. A body bearing Discord accrues one grain a day for each hundredth by which its Discord measure passes a third; two bodies bearing Discord of one another each accrue ten grains a day at touch, falling in proportion to a league. A holder who is not Fit accrues one grain a day for each hundred Marks of Dignity that attend the Seat, and a person whose Dignity falls short of the Station of their Place accrues one grain a day for each hundred Marks of the shortfall. The Tolerance of a Temperate body is three thousand grains, of any other body three thousand times its Temperance, and each Mark of Dignity held adds one grain; the Temperance of a Temperate body is one, and of any other one less its Discord measure.",
         terms=["Shortfall"])
    sysc(g, "S6", "D-kindreds", "default", "law",
         "The Complexion of a child is the mean of its parents' Complexions, varied by up to a seventh part, and a child takes the Place of its Line, which is the Station of the Seat its parent holds. A people whose Complexions, and the means of whose crosses with its own, bear no Discord breeds true and is a Kindred; any other Complexion lasts only while its Strain is relieved.",
         terms=["Descent", "Line", "Kindred"])
    sysc(g, "S7", "D-wilds", "tendency", "tendency",
         "A being bearing Discord seeks relief by lying against Temperate matter, and failing it takes the lacking Element from other bodies.",
         norm="Gold, the most Temperate of metals, sheds one grain a day for each twenty kilograms in contact with the being, which lies upon it: a being accruing seventeen grains a day keeps a hoard of about three hundred and thirty kilograms.",
         deviation="Silver sheds at half the rate of gold, lead and tin at a tenth; about one being in five keeps no hoard but feeds instead, taking a tenth of its own mass in flesh a week.",
         movers="The Sun ascendant doubles the relief of gold, Saturn ascendant halves it; exertion in the hunt doubles the accrual.",
         terms=["Relief", "Hoard"])
    sysc(g, "S8", "D-temper", "default", "law",
         "A person's Humours, Choler, Blood, Phlegm and Melancholy, answering Fire, Air, Water and Earth, hold the balance of that person's Complexion. A working draws from the worker the Humour of the Element of its Quality, as a Tithe in grains: ten for a minor working, three hundred for a great working, a thousand for a mighty working. The deficiency is Distemper, which is Strain, and is restored by Regimen of rest, diet and temperance at five grains a day in place of one.",
         terms=["Humour", "Tithe", "Distemper", "Regimen"])
    sysc(g, "S10", "D-art", "strict", "prohibition",
         "No working compels a thing of higher Station than the worker; a thing of higher Station may only be entreated, and its answer is its own.",
         terms=["Entreaty"])
    sysc(g, "S11", "D-estates", "strict", "law",
         "A Seating, a Grant of Dignity, a Founding, a Raising and a Renunciation are made only by Rite: an act performed in fixed form by a holder of a Seat before witnesses. A Rite binds whether it is freely given or forced, for its force is in its form. What is not made by Rite neither moves Dignity nor alters Place, and by Renunciation a person's Place is lowered to that of the Commons.",
         terms=["Rite", "Raising", "Renunciation"])
    sysc(g, "S14", "D-crown", "tendency", "tendency",
         "The Call falls on a claimant of the Line of the Seat's late holder, and that claimant is Fit.",
         norm="The Call falls on the eldest living child of the late holder.",
         deviation="In about one succession in six it falls on a younger child of nearer Complexion; in about one in twenty on none of the Line, and the Seat stands vacant until a claimant of nearer Complexion than any other living in the Realm takes the Rite, or seven years pass.",
         movers="A Rite of Designation by the late holder moves the Call to the designee in two cases of three; a younger child born on a day of the Wanderer of the Seat's Quality is twice as likely to be called.",
         terms=["Fit"])
    sysc(g, "S16", "D-fief", "default", "law",
         "A Realm is Founded by Rite upon Land that has been Hallowed, and receives three Marks of Dignity for each square league so Hallowed. Land that bears an unbroken Echo for ten years is Unhallowed, and its Dignity leaves the Realm with it. A Seat that stands vacant seven years is Dissolved, and the Realm's Dignity with it. A Realm may be Merged into another by the Fit holder of that other, and the Dignities sum.",
         terms=["Hallowing", "Founding", "Dissolution"])
    sysc(g, "S17", "D-art", "default", "law",
         "A worker may assign the Tithe of a working, and a holder the Strain of a Seat, to a being of lower Station who is bound by Rite to bear it; the being so bound bears it as its own Strain, doubled, and does not shed it while bound.",
         terms=["Levy"])
    sysc(g, "S18", "D-fief", "strict", "restriction",
         "Dignity is held by a Seat, or by a person, or stands free. The Dignity of a Seat stays with the Seat, has its use for whoever holds the Seat, and passes with the Seat from holder to holder by the Call or the Rite, and is no Grant. Personal Dignity moves only by Grant. The personal Dignity of one who dies without Grant moves to the Seat of the Realm, which is its Place, and that Seat holds it free: free Dignity adds nothing to the Station or the Reach of the Seat that holds it, and is Granted by that Seat's holder by Rite.",
         terms=["Seat-Dignity", "Free Dignity"])
    sysc(g, "S5", "D-heavens", "default", "policy",
         "An Intelligence of a Wanderer answers an entreaty according to its Table.",
         table="Inputs: whether the Wanderer is ascendant; whether the entreaty is of the Wanderer's Quality; the petitioner's Strain against a half of the petitioner's Tolerance; whether the entreaty would raise the petitioner's Station. Outcomes: an entreaty not of the Wanderer's Quality, or seeking a rise of Station, is denied. Ascendant, of its Quality, Strain under a half of Tolerance: granted in full. Ascendant, of its Quality, Strain over a half: granted in part. Not ascendant, of its Quality: granted in part one entreaty in three, otherwise denied.",
         terms=["Intelligence"])

    # ================= Substrate added in Round 2 =================
    lore(g, "B7", "D-wilds", "Initial State. Five wyrms, each of about ten tonnes, of Complexion Earth and Air forty-five hundredths each and Water and Fire five each, lair in the meres and fens of the Reach.", role="substrate")
    lore(g, "B8", "D-fief", "Initial State. The Reach holds about sixteen tonnes of gold: four in the coin and plate of Aldmere, twelve in Dwarven vaults.", role="substrate")

    # ================= Derived Lore (Phase I: Realization; each licensed, none stipulated) =================
    lore(g, "L30", "D-cosmos", "No being bears Strain without end: a thing whose Strain reaches its Tolerance is broken and falls to its Place, and every Realm's Strain is bounded by the breaking of those who bear it.")
    lore(g, "L32", "D-crown", "An Unfit holder of the Lion Seat accrues five grains a day against a Tolerance of 3,500 and breaks in about two years; of a Ducal Seat, 1.5 against 3,150 in about six years; of a County Seat, 0.4 against 3,040 in about twenty-one; the holder of a Baron's or a Knight's Seat, Unfit, lives out a lifetime.")
    lore(g, "L33", "D-kindreds", "The younger children of a Seat's holder bear the Place of the Line and no Dignity: a Ducal cadet is a hundred and fifty Marks short and accrues 1.5 grains a day, and breaks in about five and a half years; a Comital cadet 0.4, in twenty; a Baronial cadet 0.1, in eighty-two; a Knight's cadet 0.02, in four hundred.")
    lore(g, "L34", "D-estates", "The cadets of the greatest houses are the first to be Raised, to Renounce, or to seek a Seat abroad.")
    lore(g, "L35", "D-heavens", "The Intelligences of the Wanderers answer entreaty by a fixed Table: their answers are neither mercy nor anger, are the same for king and beggar, and never raise the petitioner's Station.")
    lore(g, "L36", "D-crown", "In the year of a Great Conjunction an Unfit holder of the Lion Seat accrues seven grains a day, and breaks in about five hundred days; Seats pass oftener in such years.")
    lore(g, "L37", "D-kindreds", "Men, Dwarves and Elves are Kindreds: no cross of any with its own bears Discord. A people of Discordant Complexion lasts only while relieved.")
    lore(g, "L38", "D-kindreds", "Elves and Men bear children who bear no Discord, of Complexion near Earth 0.175, Water 0.15, Air 0.35 and Fire 0.325, at Region 2.8; half-elves breed with Men or Elves and live as they.")
    lore(g, "L39", "D-kindreds", "Dwarves and Men bear children of Discord measure 0.35, who accrue 1.7 grains a day and break in about three years unless relieved by some thirty-three kilograms of gold; Dwarves and Elves bear children of measure 0.375, who accrue 4.2 grains a day and break in about fifteen months unless relieved by some eighty-three kilograms.")
    lore(g, "L41", "D-wilds", "A wyrm bears Discord measure 0.5 at Region 2.1: it lairs in meres, fens and sea-caves, accrues about seventeen grains a day against a Tolerance of 1,500, and breaks in ninety days unless relieved by some three hundred and thirty kilograms of gold.")
    lore(g, "L42", "D-wilds", "A wyrm robbed of its hoard breaks within a season unless it feeds, and Men have slain wyrms by taking their gold; about one wyrm in five keeps no hoard and preys instead.")
    lore(g, "L43", "D-wilds", "The five wyrms of the Reach lie upon about one and two thirds tonnes of gold, a tenth of the gold of the Reach.")
    lore(g, "L44", "D-wilds", "Silver relieves at half the rate of gold, lead and tin at a tenth; a wyrm kept on lead needs three tonnes.")
    lore(g, "L45", "D-temper", "A Temperate wizard without Dignity bears three thousand grains of Distemper: a mighty working leaves two thirds, three great workings break him, and Regimen restores five grains a day.")
    lore(g, "L46", "D-temper", "A wizard spent in one Humour is Distempered in it: choleric if of Fire, sanguine if of Air, phlegmatic if of Water, melancholic if of Earth.")
    lore(g, "L47", "D-art", "Wizards of no Dignity compel only things of no Dignity, beasts, commoners, matter and Likenesses; knights, barons, counts, dukes and kings they may only entreat.")
    lore(g, "L48", "D-art", "A wizard Raised to ten Marks compels knights and barons but not counts, and a wizard Raised to two Marks compels knights and not barons.")
    lore(g, "L49", "D-art", "Aldmere's forty free Marks bound its Raised wizards to twenty of knightly Station or four of baronial Station, and no more.")
    lore(g, "L52", "D-estates", "Cadets of Seat-holders Renounce Place by Rite to the Choirs and are relieved of the Strain of Place.")
    lore(g, "L53", "D-estates", "The folk of a Realm stand in three Estates: those who entreat, in the Choirs; those who hold Seats; and those who labour, in the Commons.")
    lore(g, "L55", "D-estates", "Lords of Aldmere have forced kings to Grant by force of arms, and the Grant stands; the king who grants beyond his surplus bears Strain by his shortfall.")
    lore(g, "L56", "D-fief", "The Dignity of a person who dies without Grant escheats to the Lion Seat.")
    lore(g, "L57", "D-fief", "A lord who would choose his heirs makes a Testament, a Grant by Rite, before he dies; lords make Testaments before battle.")
    lore(g, "L58", "D-fief", "Aldmere's Dignity is forty-eight hundred Marks: three for each of its sixteen hundred Hallowed square leagues.")
    lore(g, "L59", "D-fief", "The Seats of Aldmere hold 4,760 of its 4,800 Marks: forty stand free, and every Mark granted beyond those forty must come from a Seat, which leaves its holder short.")
    lore(g, "L60", "D-fief", "A Seat-holder who grants Dignity beyond his surplus is short of the Station of his Seat and accrues Strain; grants are bounded by what lies above the Seat's own Dignity.")
    lore(g, "L61", "D-crown", "The Call falls on the eldest child of the late holder in most successions, on a younger child in about one in six, and on none of the Line in about one in twenty.")
    lore(g, "L62", "D-crown", "No interregnum lasts beyond seven years: the Seat is Dissolved and the Realm with it.")
    lore(g, "L63", "D-crown", "Land that bears an unbroken Echo for ten years is Unhallowed and leaves its Realm with three Marks to the square league.")
    lore(g, "L64", "D-crown", "The Seats of a Realm pass whole, one holder to one holder, by the Call; only the Dignity of persons is divided among heirs, by Testament.")
    lore(g, "L22", "D-estates", "Clerics of the Seven Choirs entreat the Wanderers and are sometimes answered with wonders.") if False else None

    # L22 was an ungrounded root in Round 1; it is now licensed
    # (the Conceit already exists: no re-adding)

    # ================= Licenses =================
    lic(g, ["S2"], "L30")
    lic(g, ["S2", "S13", "S19"], "L32", ["B3"])
    lic(g, ["S6", "S19", "S2"], "L33", ["B3"])
    lic(g, ["S11", "S19"], "L34", ["L33"], mode="elected")
    lic(g, ["S5"], "L35")
    lic(g, ["S2", "S4", "S13", "S19"], "L36", ["B3", "B4"])
    lic(g, ["S6", "S3"], "L37", ["B2"])
    lic(g, ["S6", "S3", "S19"], "L38", ["B2"])
    lic(g, ["S6", "S3", "S19", "S7"], "L39", ["B2"])
    lic(g, ["S3", "S7", "S19", "S2"], "L41", ["B7"])
    lic(g, ["S7", "S19", "S2"], "L20", ["B7"])
    lic(g, ["S7", "S19", "S2"], "L42", ["B7"])
    lic(g, ["S7", "S19"], "L43", ["B7", "B8"])
    lic(g, ["S7"], "L44", [])
    lic(g, ["S8", "S2", "S19"], "L45", ["B2"])
    lic(g, ["S8"], "L46")
    lic(g, ["S10", "S12"], "L47", ["B3"])
    lic(g, ["S10", "S12"], "L48", ["B3"])
    lic(g, ["S10", "S12", "S16"], "L49", ["B3"])
    lic(g, ["S5", "S10"], "L22", ["B1"])
    lic(g, ["S11", "S19"], "L52", ["L33"], mode="elected")
    lic(g, ["S11"], "L53", [], mode="elected")
    lic(g, ["S11", "S12", "S13"], "L55", ["B3"], mode="elected")
    lic(g, ["S18"], "L56")
    lic(g, ["S11", "S18"], "L57")
    lic(g, ["S16"], "L58", ["B3"])
    lic(g, ["S12", "S16"], "L59", ["B3"])
    lic(g, ["S12", "S19", "S18"], "L60")
    lic(g, ["S14", "S13"], "L61")
    lic(g, ["S16", "S13"], "L62")
    lic(g, ["S16", "S15"], "L63")
    lic(g, ["S18", "S13"], "L64")
    # L14 now has a Fitness System behind it
    lic(g, ["S13", "S14"], "L14", ["B5"], mode="elected")

    # ================= Loops: the rest of the Channel cycles, analyzed =================
    for l in g["loops"]:
        if l["id"] == "F1":
            l["limiter"] = "S2"
    g["loops"] += [
        {"id": "F4", "domains": ["D-kindreds", "D-wilds"], "polarity": "balancing", "delay": "ten years",
         "text": "Folk settle and hunt (D-kindreds to D-wilds); beasts that bear Discord take flesh and herds (D-wilds to D-kindreds); each bounds the other."},
        {"id": "F5", "domains": ["D-crown", "D-estates"], "polarity": "balancing", "delay": "one season",
         "text": "A vacant Seat calls; the Estates seat the Fit by Rite (D-estates to D-crown), which ends the Vacancy that moved them (D-crown to D-estates)."},
        {"id": "F6", "domains": ["D-crown", "D-wilds", "D-estates", "D-fief"], "polarity": "reinforcing", "delay": "two seasons", "limiter": "S12",
         "text": "Echo brings dearth (D-wilds); the afflicted communities press the Seat for Grants (D-estates to D-fief); grants leave the Seat short (D-fief to D-crown), raising Strain and Echo. Dignity conservation floors it."},
        {"id": "F7", "domains": ["D-kindreds", "D-fief", "D-crown", "D-wilds"], "polarity": "balancing", "delay": "one generation",
         "text": "Births raise claimants on Dignity (D-kindreds to D-fief); shortfall raises Strain on Seats (D-fief to D-crown), whose Echo (D-crown to D-wilds) takes the Folk (D-wilds to D-kindreds)."},
    ]
    g["dynamics"] = [
        {"conceit": "L14", "type": "stability", "supported_by": "F5"},
        {"conceit": "L5", "type": "recurrence", "forced_by": "S4"},
        {"conceit": "L36", "type": "recurrence", "forced_by": "S4"},
        {"conceit": "L11", "type": "growth", "supported_by": "F1"},
    ]

    # ================= Closure Register: verdicts delivered =================
    verdict = {"Q2": ("distributed", ["S7"]), "Q3": ("prohibited", ["S10"]), "Q4": ("distributed", ["S14"]),
               "Q5": ("prohibited", ["S16"]), "Q6": ("admitted", ["S16", "S12"]), "Q7": ("prohibited", ["S2"]),
               "Q8": ("admitted", ["S17"]), "Q9": ("distributed", ["S7"]), "Q13": ("admitted", ["S8"]),
               "Q16": ("admitted", ["S6", "S3"])}
    for q in g["questions"]:
        if q["id"] in verdict:
            q["verdict"], q["by"] = verdict[q["id"]]
    question(g, "Q17", "modal", "At what rates does Strain accrue and recede?", "admitted", ["S19"])
    question(g, "Q18", "modal", "Can a Rite be forced?", "admitted", ["S11"])
    question(g, "Q19", "modal", "Can an entreaty raise the petitioner's Station?", "prohibited", ["S5"])
    question(g, "Q20", "modal", "Can Place be altered other than by Rite?", "prohibited", ["S11"])
    question(g, "Q21", "modal", "Can a Realm be Founded on any Hallowed Land?", "admitted", ["S16"])
    question(g, "Q22", "modal", "Can a Seat's Dignity be divided among heirs?", "prohibited", ["S18"])
    question(g, "Q23", "modal", "Can a people of Discordant Complexion breed true?", "prohibited", ["S6"])
    question(g, "Q24", "modal", "Can a cadet be relieved of the Strain of Place?", "admitted", ["S11"])
    question(g, "Q25", "actual", "Is there a Realm of Men south of Aldmere?", "open", [], modal="Q21")
    question(g, "Q26", "actual", "Does a seventh Ducal Seat of Aldmere stand?", "determined", ["B3"])

    # ================= Terms =================
    term(g, "Tolerance", "S2", ["Strain", "Dignity", "Temperance"]); term(g, "Temperance", "S2", ["Complexion", "Temperate", "Discord"])
    term(g, "Shortfall", "S19", ["Dignity", "Station"])
    term(g, "Line", "S6", ["Seat"]); term(g, "Descent", "S6", ["Complexion", "Line"]); term(g, "Kindred", "S6", ["Complexion", "Discord"])
    term(g, "Relief", "S7", ["Discord", "Strain", "Temperate"]); term(g, "Hoard", "S7", ["Relief"])
    term(g, "Humour", "S8", ["Element", "Complexion"]); term(g, "Tithe", "S8", ["Humour", "Grain"])
    term(g, "Distemper", "S8", ["Humour", "Strain"]); term(g, "Regimen", "S8", ["Distemper"])
    term(g, "Entreaty", "S10", ["Station"])
    term(g, "Rite", "S11", ["Seat"]); term(g, "Raising", "S11", ["Rite", "Dignity", "Place"]); term(g, "Renunciation", "S11", ["Rite", "Place"])
    term(g, "Fit", "S14", ["Call", "Line"])
    term(g, "Hallowing", "S16", ["Land", "Mark"]); term(g, "Founding", "S16", ["Rite", "Hallowing", "Realm"]); term(g, "Dissolution", "S16", ["Seat", "Realm"])
    term(g, "Levy", "S17", ["Rite", "Station", "Strain", "Tithe"])
    term(g, "Seat-Dignity", "S18", ["Dignity", "Seat"]); term(g, "Free Dignity", "S18", ["Dignity", "Seat", "Grant"])
    term(g, "Intelligence", "S5", ["Wanderer", "Entreaty"])
    for t in g["terms"]:
        if t["term"] == "Call":
            t["uses"] = ["Seat", "Vacancy"]
        if t["term"] == "Working":
            t["uses"] = ["Likeness", "Humour"]

    # ================= Ledger: C1 and C2 reconciled (V2, V3); the Audit's findings open =================
    for e in g["ledger"]:
        if e["id"] == "C1":
            e.update({"status": "closed", "outcome": "fecund reconciliation", "context_minted": "S18",
                      "yield": ["L56", "L57", "L64"],
                      "rationale": "Candidates: (1) Explication, read 'between holders' as between persons: closes the Seat branch, not the death branch; cost 0. (2) Scope condition S18, Seat-Dignity apart from personal Dignity, escheat to the Seat that is its Place; cost 1; Retraction Test passes (L9 survives); Fecundity yields escheat, Testament, whole succession. (3) Election that the dead hold Dignity in the grave: cost 2, retracts S12's measure. Chosen: (2)."})
        if e["id"] == "C2":
            e.update({"status": "closed", "outcome": "fecund reconciliation", "context_minted": "S10",
                      "yield": ["L47", "L48", "L49", "L22"],
                      "rationale": "Candidates: (1) Scope condition S10 Precedence; cost 1; Retraction passes (workings on things of equal or lower Station survive in full); Fecundity yields the Raised magi, the bound of twenty, the Choirs. (2) Parameter: Tithe scaled by the target's Station; cost 2; fails Gate 1 for a king's Station is not priced out by grains. (3) New System of wards on thrones; cost 3. Chosen: (1)."})
    g["ledger"] += [
        {"id": "C3", "type": "Q", "status": "open",
         "text": "N1 has Corin hold the Lion Seat Unfit for fourteen years. S2 with S13 and S19 give five grains a day against 3,500: about two years (L32)."},
        {"id": "C4", "type": "P", "severity": "P3", "status": "open",
         "text": "Optimizer: S17 lets an Unfit holder assign the Strain of the Seat to bound retainers; a hundred retainers bear it for a lifetime. S2 no longer bounds tyranny, F1's declared limiter fails, and L32's two years is no equilibrium."},
        {"id": "C5", "type": "L", "status": "open",
         "text": "S11 (strict): a Seating is made only by Rite. S13 (strict): the Fit takes the Seat; N1: Corin took it by force. Does taking a Seat without Rite seat, and who then bears Strain?"},
        {"id": "C6", "type": "P", "severity": "P1", "status": "accepted",
         "rationale": "Optimizer: Renunciation costs a cadet nothing but Place, yet cadets of Ducal houses in Lore keep Place for years at a grain and a half a day. A reader's charitable default resolves it: Renunciation is the common course (L52); those who keep Place do so for a Seat they believe within reach, and the Strain is a price they bear knowingly.",
         "text": "Why do cadets of great houses not all Renounce?"},
    ]
    return g

if __name__ == "__main__":
    import sys
    from r1 import build_r1
    g = build_r2(build_r1())
    save(g, sys.argv[1])
