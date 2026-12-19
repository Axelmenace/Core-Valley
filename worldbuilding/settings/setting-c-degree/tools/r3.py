from common import *
import copy

def setc(g, cid, **kw):
    get(g, cid).update(kw)

def build_r3(g2):
    g = copy.deepcopy(g2)

    # ====================================================================
    # PHASE I (Design, closure-driven): patches for the conflicts opened by the Audit of Round 2
    # ====================================================================

    # --- C9 (L): S14 defines Fit by Line but its Deviation seats a claimant not of the Line. Explication: Fit is nearness of Complexion.
    setc(g, "S14", text="The Call falls on the claimant whose Complexion is nearest the Complexion of the Seat's late holder, and that claimant is Fit.",
         norm="The Call falls on the eldest living child of the late holder, whose Complexion by Descent is nearest.",
         deviation="In about one succession in six the seventh-part variation of Descent makes a younger child the nearer, and the Call falls on that child; in about one in twenty no child of the late holder lives, and the Seat stands vacant until the claimant nearest in Complexion in the Realm takes the Rite, or seven years pass.",
         movers="A Rite of Designation by the late holder moves the Call to the designee in two cases of three, because the designee is raised by the holder's own Regimen; a younger child born on a day of the Wanderer of the Seat's Quality is twice as likely to be the nearer.")
    for t in g["terms"]:
        if t["term"] == "Fit": t["uses"] = ["Call", "Complexion"]
        if t["term"] == "Line": t["uses"] = ["Seat"]

    # --- C5 (L): S13 'takes' means takes by Rite (S11); a forced Rite binds. Explication.
    setc(g, "S13", text="A Seat has at most one holder. The Seat of a Realm is the Seat of greatest Dignity within it. A Seat without a holder bears Vacancy, a Strain on its Realm that ends only when a holder takes the Seat, which a holder does by Rite alone. The Seat calls the holder who is Fit, who takes it with the Dignity that attends it and bears no Strain by it; a holder who is not Fit, whom no Call favours but whom a Rite has seated, bears Strain for as long as the Seat is held.")
    term(g, "Seat of the Realm", "S13", ["Seat", "Realm", "Dignity"])

    # --- C12 (S): S12 holds the Realm's sum constant; S16 changes it. Explication: constant while its Land stands.
    setc(g, "S12", text="Dignity is a conserved quantity, measured in Marks, which fixes the Station of its holder. Within one Realm, while its Land stands, the sum of Dignity is constant, and Dignity passes between holders only by Grant, which lowers the grantor by what it raises the grantee.")

    # --- C11 (P2): L38/L39 over-licensed. S6 is made explicit (Explication), the claims become distributions.
    setc(g, "S6", text="The Complexion of a child is the mean of its parents' Complexions, each Element varied evenly by up to a seventh part either way, and a child takes the Place of its Line, which is the Station of the Seat its parent holds. A people whose Complexions, and the means of whose crosses with its own, bear no Discord breeds true and is a Kindred; any other Complexion lasts only while its Strain is relieved.")
    setc(g, "L38", text="Elves and Men bear children of mean Complexion Earth 0.175, Water 0.15, Air 0.35 and Fire 0.325, at Region 2.8, bearing no Discord at the mean; by the seventh-part variation about one such child in seven bears Discord, accruing about 0.8 of a grain a day.")
    setc(g, "L39", text="Dwarves and Men bear children of mean Discord measure 0.35: about four in five bear Discord, accruing about 2.2 grains a day; Dwarves and Elves bear children of mean measure 0.375: nearly all bear Discord, accruing about 4.3 grains a day and breaking in two to four years unless relieved by some eighty kilograms of gold.")

    setc(g, "S11", text="A Seating, a Grant of Dignity, a Founding, a Raising and a Renunciation are made only by Rite: an act performed in fixed form before witnesses by a holder of a Seat or, in a Founding, by the Founder. A Rite binds whether it is freely given or forced, for its force is in its form. What is not made by Rite neither moves Dignity nor alters Place, and by Renunciation a person's Place is lowered to that of the Commons.")
    # --- C10 (L), C8 (S), C13 deferred to the sweep: S21 Founding, S22 Lapse, S16 reconciled
    setc(g, "S16", text="A Realm is Founded by Rite, and receives three Marks of Dignity for each square league its Founding Hallows. Land that bears an unbroken Echo for ten years is Unhallowed, and its Dignity leaves the Realm with it. The Seat of a Realm that stands vacant seven years is Dissolved, and the Realm's Dignity with it. A Realm may be Merged into another by the Fit holder of that other, and the Dignities sum.")
    sysc(g, "S21", "D-estates", "strict", "law",
         "A Founding is made by the Rite of a Founder, who need hold no Seat, before witnesses who swear to hold the Land. By it Land is Hallowed, a square league for each witness so sworn, and the Founder holds the Seat of the Realm so Founded. Land is Hallowed in no other way, and Land that has been Unhallowed may be Hallowed again in the same way.",
         terms=["Founder"])
    term(g, "Founder", "S21", ["Rite", "Seat"])
    sysc(g, "S22", "D-fief", "default", "law",
         "A Seat that is not the Seat of its Realm and stands vacant seven years lapses: it is no more a Seat, and its Dignity moves free to the Seat of the Realm.",
         terms=["Lapse"])
    term(g, "Lapse", "S22", ["Seat", "Free Dignity"])

    # --- C4 (P3) context: S20 scope/priority over S15 and S17
    sysc(g, "S20", "D-crown", "default", "law",
         "Where the Strain of a Seat is assigned by Levy, the Echo of the Seat follows the Strain of the Seat, whoever bears it.",
         terms=[])
    # S17: bond ends (closure Q28)
    setc(g, "S17", text="A worker may assign the Tithe of a working, and a holder the Strain of a Seat, to a being of lower Station who is bound by Rite to bear it; the being so bound bears it as its own Strain, doubled, and does not shed it while bound. A Levy ends with the death of the assignor or by his release in Rite, and the Strain then falls to the Seat or the worker.")
    # F1: limiter moves from S2 to S16
    for l in g["loops"]:
        if l["id"] == "F1":
            l["limiter"] = "S16"

    # ====================================================================
    # Substrate: Elections
    # ====================================================================
    lore(g, "B9", "D-crown", "Election. Corin, who held the Lion Seat from Year -31 by a Rite forced upon the Dukes, bound three hundred retainers by Levy to bear its Strain.", role="substrate")
    setc(g, "B6", text="Initial State. Tormar, a Realm north of Aldmere, was Founded in Year -540 upon four hundred square leagues with twelve hundred Marks of Dignity, and its Seat attends a hundred and fifty. Its Seat was taken thirty years before the Opening by Maldred, who is not of the Line that held it and is not Fit.")
    setc(g, "N1", text="In Year -31, at the death of Aldric III, the Call fell on Bran his younger son; Corin the elder had the Dukes Seat him by a Rite forced upon them, bound three hundred retainers to bear the Strain of the Seat, and for nine years the Land within twelve leagues of the Lion Seat bore dearth, until Corin died in Year -22 and the Seat passed to Bran.")

    # ====================================================================
    # Derived Lore (Design) licensed by the new Systems
    # ====================================================================
    setc(g, "L62", text="No Seat of a Realm stands vacant beyond seven years: it is Dissolved and the Realm with it.")
    lore(g, "L65", "D-fief", "A Seat of Aldmere that is not the Lion Seat and stands vacant seven years lapses, and its Dignity moves free to the Lion Seat: the lapse of a Ducal Seat frees a hundred and fifty Marks, of a Baron's Seat ten.")
    lore(g, "L66", "D-crown", "A Seat's Echo follows the Strain borne in its name: an Unfit holder who assigns the Strain by Levy is no less Unfit, and the Land within his Reach bears dearth as long as the Seat is so held.")
    lore(g, "L67", "D-crown", "Three hundred retainers bound by Levy bear an Unfit Lion holder's five grains a day, doubled, at a thirtieth of a grain each a day: some hundred and ten grains over nine years, of a Tolerance of three thousand.")
    lore(g, "L68", "D-estates", "The Founder of Aldmere Hallowed sixteen hundred square leagues in Year -612 before sixteen hundred sworn witnesses, and holds the Lion Seat of its Founding.")
    lore(g, "L70", "D-crown", "The Seat of Tormar has been held Unfit by Maldred for thirty years, and the Echo of its Strain has fallen unbroken for thirty years upon the hundred and fifty square leagues of its Reach.")
    lore(g, "L72", "D-crown", "Maldred, Unfit, accrues a grain and a half a day against a Tolerance of 3,150: he would break in under six years, and has held thirty, so the Strain of the Seat is assigned by Levy to no fewer than eleven bound retainers, each bearing it doubled.")
    lore(g, "L73", "D-fief", "Dignity that moves free to the Seat of a Realm, by escheat or lapse, is Granted by Rite to Raise heirs: the free Marks of a Realm are the only Raisings it makes without lowering a Seat.")
    # Emergent receivers (existing L21, L23 become receivers; new L71, L74, L75, L77)
    setc(g, "L21", text="The Host of Tormar, the retainers bound to the Seat of Tormar by Levy, is fed by raiding the marches of Aldmere, because the Waste yields nothing.")
    setc(g, "L23", text="Landless heirs of the greater houses gather in free companies and seek Raising by deeds upon the marches.")
    lore(g, "L71", "D-wilds", "The hundred and fifty square leagues of the Seat of Tormar's Reach are Unhallowed: the Waste of Tormar, which yields neither harvest nor increase and has lost four hundred and fifty Marks to Tormar.")
    lore(g, "L74", "D-estates", "The Choirs are seven in number, one for each Wanderer, each an order of the Renounced who entreat the Wanderer at its ascendant days; the Choir of Saturn is the oldest, of the Moon the most numerous.")
    lore(g, "L75", "D-wilds", "A Wyrmhold is a mere or fen with a wyrm upon its hoard: who takes the hoard breaks the wyrm in a season, and who takes the wyrm takes the hoard, so a Wyrmhold is entered as a theft or a hunt and never as a trade.")
    lore(g, "L76", "D-art", "An entreaty is no working: it draws no Tithe and compels nothing, and is made on the day its Wanderer is ascendant, since only then is it granted in full; the entreater keeps his Strain under half his Tolerance by Regimen.")
    lore(g, "L77", "D-fief", "A free company of a hundred and fifty sworn, Founding by Rite upon the Waste of Tormar, Hallows it afresh and raises a marcher Realm of four hundred and fifty Marks, whose Seat its Founder holds.")

    # ====================================================================
    # Licenses for Round 3 Design content
    # ====================================================================
    lic(g, ["S22", "S16", "S18"], "L65", ["B3"])
    lic(g, ["S20", "S15", "S17"], "L66")
    lic(g, ["S17", "S19", "S2", "S20"], "L67", ["B9", "B3"])
    lic(g, ["S21", "S16"], "L68", ["B3"])
    lic(g, ["S13", "S14", "S15", "S20", "S19", "S2"], "L70", ["B6"])
    lic(g, ["S17", "S19", "S2", "S12"], "L72", ["B6"])
    lic(g, ["S18", "S22", "S11", "S12"], "L73", ["B3"])
    lic(g, ["S5", "S10", "S4", "S8"], "L76")
    for l in g["licenses"]:
        if l["to"] == "N1":
            l["from"] = ["L11", "L66", "L67"]; l["substrate"] = ["B5", "B9"]
    # C3 Election B9 licenses the Corin episode under S2/S17/S20 (no further license needed)

    # ====================================================================
    # PHASE II: Emergence. Persistent Relations, Generation Edges
    # ====================================================================
    # Relations across every persistent Channel (justified, or issuing an Edge)
    R = [
        ("R3", ["S1", "S3"], "D-cosmos to D-elements: Place configures Region; L1 to L3 are Design, not Emergence."),
        ("R4", ["S4", "S3"], "D-heavens to D-elements: Influence meets Quality; its yield L6 and L16 is licensed Design."),
        ("R5", ["S4", "S9"], "D-heavens to D-art: Influence cheapens workings; the whole product is L7."),
        ("R6", ["S3", "S6"], "D-elements to D-kindreds: Complexion bounds the Kindreds; the product is L37, licensed."),
        ("R7", ["S3", "S7"], "D-elements to D-wilds: Discord of beasts is Complexion; the product is L41, licensed."),
        ("R8", ["S6", "S8"], "D-kindreds to D-temper: Complexion is the Humours in balance; the product is L45, licensed."),
        ("R9", ["S8", "S9"], "D-temper and D-art, both directions: Humours pay for workings, workings draw Humours; F3 regulates and nothing new issues."),
        ("R10", ["S6", "S18"], "D-kindreds to D-fief: heirs press on Dignity; the product is L33, licensed."),
        ("R11", ["S12", "S13"], "D-fief to D-crown: Dignity fixes the Station of holders; the product is L32, licensed."),
        ("R12", ["S11", "S12"], "D-estates to D-fief: Rite moves Dignity; the product is L55 to L57, licensed."),
        ("R13", ["S11", "S13"], "D-estates and D-crown, both directions: Seating by Rite, Rites by holders; F5 regulates and nothing new issues."),
        ("R14", ["S15", "S7"], "D-crown to D-wilds: Concord, the declared non-standard gradient; the Echo on beasts is a Design consequence (L10, L11)."),
        ("R15", ["L42", "L53"], "D-wilds to D-estates: dearth presses on the Estates; no institution issues beyond those of G2 to G6."),
        ("R16", ["L37", "L41"], "D-kindreds and D-wilds, both directions: settlement and predation; F4 bounds them and nothing new issues."),
        ("R17", ["S12", "S10"], "D-fief to D-art: the Station of the thing worked upon bounds the worker; the product is L47 to L49, licensed."),
    ]
    for rid, parts, just in R:
        rel(g, rid, parts, justification=just)

    # Intra-Domain Persistent Relations (they bind each Domain's members into one Domain)
    for rid, parts, just in [
        ("R30", ["S13", "S15"], "D-crown: the Strain of a Seat and its Echo; the product is L10 to L12, licensed Design."),
        ("R31", ["S13", "B3"], "D-crown: a Seat and the Realm it belongs to; the product is L13 and L14, licensed Design."),
        ("R32", ["B6", "S13"], "D-crown: the Seat of Tormar and the law of Seats; the product is L70, licensed Design, and G1 issues from R20."),
        ("R33", ["L72", "L70"], "D-crown: an Unfit holding and the Levy that bears it; no product beyond G2, which issues from R21."),
        ("R34", ["S6", "B2", "L37", "L33"], "D-kindreds: Descent over the Kindreds of the Opening fixes who breeds true (L37) and who is a cadet (L33); licensed Design."),
        ("R35", ["S3", "L1"], "D-elements: Complexion and Place fix the Region a Kindred keeps; the product is L1 to L3, licensed."),
        ("R36", ["S4", "L35"], "D-heavens: the ascendant days enter the Table of the Intelligences; the product is L35, licensed."),
        ("R37", ["S9", "S10", "L76"], "D-art: workings compel, entreaties do not, and the prohibition of S10 divides them; the product is L47, licensed."),
        ("R38", ["S7", "L41", "L42", "L43", "L71"], "D-wilds: beasts of Discord, their hoards and the strays bred by Echo upon the Waste share one Land, relieved by S7; the product is L41 to L44, licensed, and G5 issues from R24."),
        ("R39", ["S12", "S18", "L73"], "D-fief: Dignity, Seat-Dignity and free Dignity are one conserved quantity; the product is L56 to L60, licensed."),
        ("R40", ["S11", "L53", "L23"], "D-estates: the Rite that Raises is the one free companies seek; the product is L55 and L57, licensed."),
    ]:
        rel(g, rid, parts, justification=just)
    # Emergent relations
    rel(g, "R20", ["B6", "L70"], emergence="G1")
    rel(g, "R21", ["L72", "L71"], emergence="G2")
    rel(g, "R22", ["L33", "L73"], emergence="G3")
    rel(g, "R23", ["L35", "L76"], emergence="G4")
    rel(g, "R24", ["L41", "L43"], emergence="G5")
    rel(g, "R25", ["L23", "L71"], emergence="G6")
    gen(g, "G1", ["B6", "L70"], "L71", "S16", "R20")
    gen(g, "G2", ["L72", "L71"], "L21", "S17", "R21")
    gen(g, "G3", ["L33", "L73"], "L23", "S11", "R22")
    gen(g, "G4", ["L35", "L76"], "L74", "S5", "R23")
    gen(g, "G5", ["L41", "L43"], "L75", "S7", "R24")
    gen(g, "G6", ["L23", "L71"], "L77", "S21", "R25")

    # ====================================================================
    # Closure Register delta
    # ====================================================================
    question(g, "Q27", "modal", "Can a minor Seat stand vacant without end?", "prohibited", ["S22"])
    question(g, "Q28", "modal", "Does a Levy bind beyond the assignor's life?", "prohibited", ["S17"])
    question(g, "Q29", "modal", "Can Land be Hallowed otherwise than by a Founding?", "prohibited", ["S21"])
    question(g, "Q30", "modal", "Can Unhallowed Land be Hallowed again?", "admitted", ["S21"])
    question(g, "Q31", "modal", "Can a holder who is not Fit, whom no Call favours, hold a Seat?", "admitted", ["S13", "S11"])
    question(g, "Q32", "modal", "Can a Founding be made by one who holds no Seat?", "admitted", ["S21"])
    question(g, "Q33", "actual", "Does a marcher Realm stand upon the Waste of Tormar at the Opening?", "open", [], modal="Q30")
    for q in g["questions"]:
        if q["id"] == "Q21":
            q["text"] = "Can a Realm be Founded upon Land that is not yet Hallowed?"
            q["by"] = ["S16", "S21"]
    # Q6 (can the total Dignity of a Realm change): now S12 (constant while Land stands), S16, S21
    for q in g["questions"]:
        if q["id"] == "Q6":
            q["by"] = ["S12", "S16", "S21"]

    # ====================================================================
    # Ledger: V2 reconciliation records (three candidate patches at most, cost order, both gates)
    # ====================================================================
    def led(i):
        for e in g["ledger"]:
            if e["id"] == i: return e
        raise KeyError(i)
    led("C3").update({"status": "closed", "outcome": "fecund reconciliation (parameter on N1 after V4)", "round": 3,
        "context_minted": "B9", "yield": ["L66", "L67", "L70", "L71"],
        "rationale": "Candidates: (1) Explication: none, S2 and S19 are numeric. (2) Election B9: Corin bound retainers by Levy, so the Strain was borne by the bound and his two-year life is no bound; cost 2 (Substrate); Retraction Test passes; Fecundity yields L67, the Host of G2 and the Waste of G1 by S20. (3) Parameter on S19, five grains to a fortieth: cost 2, fails Gate 1 for it unprices every Seat. Chosen (2). V4 co-application with S16 (ten years' Echo Unhallows) charged conflict C7 to this patch, which a parameter on N1 closed."})
    led("C4").update({"status": "closed", "outcome": "fecund reconciliation (context)", "round": 3,
        "context_minted": "S20", "yield": ["L66", "L70", "L71"],
        "rationale": "P3 cannot be accepted. Candidates: (1) Scope/priority S20, the Echo follows the Seat's Strain whoever bears it; cost 1; Retraction Test passes: struck, the Levy loophole reopens; Fecundity yields the Waste and the Host (G1, G2) and gives F1 the limiter S16. (2) Parameter S17 doubling to tenfold: cost 2, fails Gate 1 for a hundred retainers still bear it. (3) New System of wards on Seats: cost 3. Chosen (1)."})
    led("C5").update({"status": "closed", "outcome": "Explication", "round": 3,
        "rationale": "S13 'takes' read as takes by Rite alone (S11); a forced Rite binds. The Fit are called, the Seated hold. Cost 0, no Fecundity needed; yield Q31 (a holder whom no Call favours)."})
    g["ledger"] += [
        {"id": "C7", "type": "Q", "status": "closed", "round": 3, "charged_to": "C3",
         "text": "V4: with Election B9, N1 holds the Lion Seat Unfit with unbroken Echo for fourteen years; S16 Unhallows Land bearing unbroken Echo ten years: five hundred square leagues, fifteen hundred Marks of Aldmere's four thousand eight hundred, leaving 3,300 against Seats of 4,760.",
         "outcome": "parameter", "rationale": "Candidates: (1) Parameter N1 fourteen to nine years; cost 2; Retraction passes; Fecundity: none needed for a Narrative parameter; chosen. (2) Parameter S16 ten to twenty years: cost 2, fails Gate 1: Tormar's Waste would not form. (3) Substrate: Aldmere's Land larger: cost 2, fails: three Marks to the square league is fixed."},
        {"id": "C8", "type": "S", "status": "closed", "round": 3, "outcome": "new System S22 (cost 3)",
         "text": "S16 (default): the Seat that stands vacant seven years is Dissolved with the Realm; read of any Seat it dissolves Aldmere at the first vacant Baron's Seat.",
         "context_minted": "S22", "yield": ["L65", "L73", "G3"],
         "rationale": "Candidates: (1) Explication, 'a Seat' read 'the Seat of a Realm': cost 0, leaves minor Seats undecided, a Closure Failure (Q27). (2) Scope S22, minor Seats lapse and their Dignity moves free: cost 3 in its own right, but closes Q27 and Gate 2 yields L65, L73 and the supply of free Marks for G3. Chosen (1) plus (2)."},
        {"id": "C9", "type": "L", "status": "closed", "round": 3, "outcome": "Explication",
         "text": "S14: Fit is of the Line; its Deviation calls a claimant not of the Line. Two readings of Fit.",
         "rationale": "Explication: Fit is nearness of Complexion, and the Line is its usual carrier by Descent. Cost 0. Makes Corin Unfit by Complexion though eldest."},
        {"id": "C10", "type": "L", "status": "closed", "round": 3, "outcome": "New System S21 (cost 3)", "context_minted": "S21", "yield": ["L68", "L77", "G6"],
         "text": "S11 (strict): a Rite is performed by a holder of a Seat; a first Founding has no Seat and no holder.",
         "rationale": "Candidates: (1) Explication: 'or a Founder': cost 0 but leaves Hallowing undecided (Q29). (2) S21: Founding by Rite of a Founder, Land Hallowed a league per sworn witness: cost 3, closes Q29, Q30, Q32; Fecundity: L68 and, with G6, the marcher Realm. Chosen (2)."},
        {"id": "C11", "type": "P", "severity": "P2", "status": "closed", "round": 3, "outcome": "Explication of S6 and rewrite of L38, L39",
         "text": "L38 (determined) says half-elves bear no Discord. S6's variation by a seventh part, taken evenly, gives them Discord in about 15 cases in 100 (Monte Carlo, 200,000 draws); half-dwarves 79 in 100; Dwarf and Elf 98 in 100.",
         "rationale": "Explication: S6 made explicit that the variation is even; L38 and L39 rewritten as distributions, which S6 and S3 license. Cost 0. Retraction Test: the claim 'bear no Discord' is retracted and nothing depends on it."},
        {"id": "C12", "type": "S", "status": "closed", "round": 3, "outcome": "Explication",
         "text": "S12 (strict): the Realm's sum is constant. S16 (default): Unhallowing and Founding change it.",
         "rationale": "Explication: S12's constancy holds while the Realm's Land stands. Cost 0."},
    ]

    # ====================================================================
    # Dynamics and loops
    # ====================================================================
    g["dynamics"] += [
        {"conceit": "L71", "type": "growth", "supported_by": "F1"},
        {"conceit": "L23", "type": "stability", "supported_by": "F7"},
    ]
    g["sweep"] = {"last_new_conflicts": None, "fixed_point_sweeps": 0}
    return g

if __name__ == "__main__":
    import sys
    from r1 import build_r1
    from r2 import build_r2
    g = build_r3(build_r2(build_r1()))
    save(g, sys.argv[1])
