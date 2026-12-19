from common import *
import copy
from r3 import setc
from sweep import sweep

# parameters as the graph states them after the Round 4 patches
P_PATCHED = dict(shed=1.0, bg_all=False, wyrm_hoard_kg=800, l38_says_none=False, l45_wrong=False, l49_free_only=False,
                 unhallow_n1_years=9, s16_window=True, s14_patched=True, l61_young_one_in_six=False,
                 unhallow_alloc='pro rata', gold_aldmere=4000, gold_dwarf=8000)

def build_r4(g3, sweeps=None):
    g = copy.deepcopy(g3)

    # ---------------- C13 (Q): the Heavens' background accrual breaks every Kindred at Place
    setc(g, "S4", text="Seven Wanderers, the Moon, Mercury, Venus, the Sun, Mars, Jupiter and Saturn, circuit the Heavens on fixed periods, incorruptibly and without exogenous cause: the Moon in twenty-eight days, Mercury, Venus and the Sun in a year, Mars in two years, Jupiter in twelve and Saturn in thirty. Each sheds on the world below an Influence of fixed Quality: Saturn's answers Earth, Jupiter's Air, Mars's Fire, the Moon's Water, the Sun's Temperance, and Venus's and Mercury's Water and Air. A Wanderer is ascendant on the one day in seven that it rules, in the order Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon, and Jupiter and Saturn are both ascendant on every day of the year in which they meet, which is every twentieth year. On a day a Wanderer is ascendant, a body whose most abundant Element answers its Quality accrues two grains of Strain, and workings of that Quality cost the worker a third less. A Temperate body, having no most abundant Element, answers the Sun alone.")
    setc(g, "S19", text="Strain accrues and is shed at fixed rates. A thing displaced from its Place accrues one grain a day for each tenth of a Region of displacement, and at its Place sheds one grain a day of the Strain of displacement, of the Heavens and of Distemper. The Strain of Discord, of a holder who is not Fit and of Shortfall is not shed, and ends only with its cause or by Relief. A body bearing Discord accrues one grain a day for each hundredth by which its Discord measure passes a third; two bodies bearing Discord of one another each accrue ten grains a day at touch, falling in proportion to a league. A holder who is not Fit accrues one grain a day for each hundred Marks of Dignity that attend the Seat, and a person whose Dignity falls short of the Station of their Place accrues one grain a day for each hundred Marks of the shortfall. The Tolerance of a Temperate body is three thousand grains, of any other body three thousand times its Temperance, and each Mark of Dignity held adds one grain; the Temperance of a Temperate body is one, and of any other one less its Discord measure.")
    setc(g, "L6", text="In the year of a Great Conjunction Dwarves, whose Earth answers Saturn, accrue two grains a day beyond their wont and, shedding one, bear a net grain a day: 365 grains over the year; Elves, whose Air answers Jupiter, Venus and Mercury, bear a net one and a half grains a day: 573 grains over the year. A Dwarf bearing 2,035 grains or an Elf bearing 1,977 grains at its opening is broken within it: the old and sick of those Kindreds are carried off.")
    setc(g, "L16", text="In the year of a Great Conjunction Men, who answer only the Sun, accrue nothing beyond their wont: the year culls the old of the other Kindreds and not of Men.")
    setc(g, "L36", text="In the year of a Great Conjunction the Strain of an Unfit holder of a Seat of Aldmere, a Man, is as in any year; a holder who is a Dwarf or an Elf accrues a grain or more a day beyond it, and such Seats pass oftener.")

    # ---------------- C14 (Q): the wyrm and the Great Conjunction; B8 re-partitioned
    setc(g, "B8", text="Initial State. The Reach holds about sixteen tonnes of gold: four in the coin and plate of Aldmere, eight in Dwarven vaults, and four in the hoards of the five wyrms.")
    setc(g, "L43", text="The five wyrms of the Reach lie upon about eight hundred kilograms each, four tonnes in all, a quarter of the gold of the Reach: a wyrm must hold some seven hundred and ten kilograms to outlive the year of a Great Conjunction.")
    setc(g, "S7", norm="Gold, the most Temperate of metals, sheds one grain a day for each twenty kilograms in contact with the being, which lies upon it: a being accruing seventeen grains a day keeps a hoard of about three hundred and thirty kilograms, and in the year of a Great Conjunction, when Saturn is ascendant every day and halves the relief of gold, about seven hundred and ten.")

    # ---------------- C15 (P2) and C20 (Q): S16
    setc(g, "S16", text="A Realm is Founded by Rite, and receives three Marks of Dignity for each square league its Founding Hallows. Land that bears Echo for ten years in any twelve is Unhallowed, and its Dignity leaves the Realm with it, falling on every Seat of the Realm in proportion to its Dignity, and the Station and the Reach of each Seat with it. The Seat of a Realm that stands vacant seven years is Dissolved, and the Realm's Dignity with it. A Realm may be Merged into another by the Fit holder of that other, and the Dignities sum.")

    setc(g, "L63", text="Land that bears Echo for ten years in any twelve since it was Hallowed is Unhallowed and leaves its Realm with three Marks to the square league, taken from every Seat of the Realm in proportion.")
    # ---------------- C16 (P1 accepted) and L49
    setc(g, "L49", text="The free Dignity of Aldmere, forty Marks, Raises a wizard to twenty of knightly Station or four of baronial Station without lowering any Seat; beyond the forty, a Raising is paid by Seats, each short of its Station by what it grants and bounded by the Tolerance of its holder, which a baron or a knight bears for a lifetime and a Duke for six years.")

    # ---------------- C17 (P2): S14 against S6; N1 and L61
    setc(g, "S14", text="The Call falls on the eldest living child of the late holder who bears no Discord, and that claimant is Fit; where no child of the late holder lives, the Call falls on the claimant of nearest Complexion in the Realm.",
         norm="The Call falls on the eldest child of the late holder, who bears no Discord when the holder and the holder's spouse are of one Kindred.",
         deviation="Where the eldest child bears Discord by the seventh-part variation of Descent, which is in about one child in seven of an Elven cross and four in five of a Dwarven cross, the Call passes to the eldest who bears none; in about one succession in twenty no child lives, and the Seat stands vacant until the claimant nearest in Complexion in the Realm takes the Rite, or seven years pass.",
         movers="The marriage of a holder to one of another Kindred raises the share of children who bear Discord, and with it the number of successions in which the Call passes over the eldest; a holder's relief of a child's Discord by gold does not alter the Call, which asks only whether Discord is borne.")
    setc(g, "L61", text="The Call falls on the eldest child of the late holder in every succession in which that child bears no Discord, which is every succession of a holder and a spouse of one Kindred; it passes to a younger child where the eldest bears Discord, and to the claimant nearest in Complexion in about one succession in twenty, where no child lives.")
    setc(g, "N1", text="In Year -31, at the death of Aldric III, the Call fell on Bran his younger son, because Corin the elder bore Discord of his mother's Elven blood; Corin had the Dukes Seat him by a Rite forced upon them, bound three hundred retainers by Levy to bear the Strain of the Seat, and for nine years the Land within twelve leagues of the Lion Seat bore dearth, until Corin died of his Discord in Year -22 and the Seat passed to Bran.")
    for t in g["terms"]:
        if t["term"] == "Fit": t["uses"] = ["Call", "Complexion", "Discord"]

    # ---------------- C18 (L): L45
    setc(g, "L45", text="A Temperate wizard without Dignity bears three thousand grains of Distemper: a mighty working leaves two thirds, ten great workings or three mighty workings break him, and Regimen restores five grains a day.")
    setc(g, "L39", text="Dwarves and Men bear children of mean Discord measure 0.35: about four in five bear Discord, accruing about 2.2 grains a day; Dwarves and Elves bear children of mean measure 0.375: nearly all bear Discord, accruing about 4.3 grains a day and breaking in about fourteen months unless relieved by some eighty-five kilograms of gold.")
    setc(g, "L38", text="Elves and Men bear children of mean Complexion Earth 0.175, Water 0.15, Air 0.35 and Fire 0.325, at Region 2.8, bearing no Discord at the mean; by the seventh-part variation about one such child in seven bears Discord, accruing about 0.8 of a grain a day and breaking in about seven years unless relieved by some sixteen kilograms of gold.")

    # ---------------- Closure Register delta
    question(g, "Q34", "modal", "Can a holder of a Seat wed one of another Kindred?", "admitted", ["S6"])
    question(g, "Q35", "actual", "Do the holders of the Seats of Aldmere wed out of Kind?", "open", [], modal="Q34")
    question(g, "Q36", "modal", "Whose Dignity leaves the Realm with Unhallowed Land?", "admitted", ["S16"])
    question(g, "Q37", "modal", "Can an Unfit holder break the Echo by yielding the Seat?", "prohibited", ["S16"])

    # ---------------- Ledger: C13 to C20 (V2 with both gates; V4 accounting in the Round record)
    g["ledger"] += [
        {"id": "C13", "type": "Q", "status": "closed", "round": 4, "found_by": ["W1", "W3"], "outcome": "fecund reconciliation",
         "text": "S4 gives every body a grain on every day a Wanderer is ascendant, and two more to a body whose most abundant Element answers. S19 sheds one grain a day at Place. A Man (Temperate) nets +0.29 a day and breaks in 28.8 years of Heavens alone; a Dwarf in 23.0; an Elf (three Qualities answer) +0.86, in 8.2.",
         "context_minted": "S19 (Explication), S4 (Parameter)", "yield": ["L6", "L16", "L36"],
         "rationale": "Candidates: (1) Explication: none; the arithmetic is in the text. (2) Parameter on S4, strike the grain every body accrues; the answering bodies accrue two, which is under the shed of one a day for every Kindred (Men 0.29, Dwarves 0.29, Elves 0.86, wyrms 1.14); cost 2; Retraction Test passes (the struck clause supports nothing but L16); Fecundity yields the conjunction year as a cull of Dwarves and Elves that spares Men. (3) Parameter on S19, shed two a day: cost 2; fails Gate 1: it also sheds the Strain of Unfitness and cadets, which the Seats' arithmetic (L32, L33) needs unshed. Chosen (2), with the Explication of S19 that the Strain of Discord, of Unfitness and of Shortfall is not shed (cost 0)."},
        {"id": "C14", "type": "Q", "status": "closed", "round": 4, "found_by": ["W5", "W17"], "outcome": "fecund reconciliation",
         "text": "In a Great Conjunction year Saturn is ascendant every day and halves the relief of gold, and the Heavens add to a wyrm's accrual: a wyrm needs 710 kg of gold, against the 333 kg of L43. Five wyrms on 333 kg die in Year 17 and in every twentieth year. B8 also totals sixteen tonnes without the wyrms' 1.67 tonnes.",
         "context_minted": "B8", "yield": ["L43", "G5"],
         "rationale": "Candidates: (1) Election B8: four tonnes in the hoards of five wyrms, eight in Dwarven vaults, four in Aldmere; cost 2; Retraction passes; Fecundity: Wyrmholds hold a quarter of the gold of the Reach (G5), the greatest single stock in any hand. (2) Parameter on S7, strike Saturn's halving: cost 2; fails Gate 1: it unprices the Heavens' control of gold. (3) New System of wyrm birth that replaces the dead each cycle: cost 3. Chosen (1)."},
        {"id": "C15", "type": "P", "severity": "P2", "status": "closed", "round": 4, "found_by": ["W11"], "outcome": "fecund reconciliation",
         "text": "Optimizer: S16's unbroken Echo for ten years is reset by yielding the Seat to a Fit puppet for a day and taking it again by a forced Rite; the Unfit holder holds without end and S16, F1's limiter, is void.",
         "context_minted": "S16", "yield": ["Q37"],
         "rationale": "Candidates: (1) Parameter on S16, ten years in any twelve: cost 2; a day's yielding leaves 11 years 364 days of Echo in a twelve-year window; the holder must yield two years in twelve, which the Fit holder then holds free of Strain; Retraction passes; Fecundity yields Q37 and the boundary witness W18. (2) New System of Echo memory in the Land: cost 3. (3) Explication: none. Chosen (1)."},
        {"id": "C16", "type": "P", "severity": "P1", "status": "accepted", "round": 4, "found_by": ["W9"], "outcome": "accepted with Explication of L49",
         "text": "Optimizer: a coalition of lords may surrender 501 Marks, each granting from a Seat and short of its Station by what it gives, and Raise a wizard above the Lion Seat's 500; he then compels the king. L49 says the free forty Marks bound the Raised wizard.",
         "yield": ["L49"],
         "rationale": "L49 is rewritten (Explication, cost 0) to state what the Systems license: forty Marks raise without lowering a Seat, and beyond them the Seats pay by their holders' Tolerance. The path itself is a P1 strain: 51 barons each short ten Marks accrue 0.1 a day against 3,010, no Strain worth the name; the cost is the grantors' Station and the Reach of the surrendered Marks, which leaves every Echo and every holder's Reach. Nothing in the setting claims the Realm resists it; F2 (balancing) prices it. Accepted as the System as written."},
        {"id": "C17", "type": "P", "severity": "P2", "status": "closed", "round": 4, "found_by": ["W16"], "outcome": "fecund reconciliation",
         "text": "S14 gives the Call to a younger child in about one succession in six, by nearness of Complexion; S6 makes children's variation independent, so the eldest is the nearest only with chance 1/n, and for Men by Men every child lies within a seventh of the Temperate Complexion, so none is ever passed over.",
         "context_minted": "S14", "yield": ["L61", "N1", "Q34", "Q35"],
         "rationale": "Candidates: (1) Parameter on S14, the Call falls on the eldest who bears no Discord: derives the deviation from S6 and S3 (one child in seven of an Elven cross); cost 2; Retraction passes; Fecundity yields the reading of N1 (Corin bore Discord) and the open Q35. (2) Parameter on S6, variation by a seventh to a sixth-part: cost 2; fails Gate 1: Men by Men would then bear Discord. (3) Explication: none. Chosen (1)."},
        {"id": "C18", "type": "L", "status": "closed", "round": 4, "found_by": ["W7"], "outcome": "Explication",
         "text": "L45 says three great workings break a Temperate wizard of 3,000 grains; S8 prices a great working at 300 grains, so three cost 900.",
         "rationale": "Explication: ten great workings or three mighty workings break him. Cost 0; nothing depends on the old figure."},
        {"id": "C19", "type": "P", "severity": "P1", "status": "accepted", "round": 4, "found_by": ["W12"], "outcome": "accepted",
         "text": "Optimizer: a regent may slay every claimant nearer than himself in Complexion until the Call falls on him; he is then Fit and bears no Strain.",
         "rationale": "S14 makes Fitness nearness of Complexion, not virtue, and no System of the setting says the Fit are good. The path costs the Realm a Vacancy of about a season for each claimant slain (S13, S15), is bounded by the supply of claimants and by the seven-year Dissolution (S16), and leaves the Seat-Dignity with the Seat (S18). Accepted as the System as written."},
        {"id": "C20", "type": "Q", "status": "closed", "round": 4, "found_by": ["W13"], "outcome": "Scope (priority)",
         "text": "S16 says Unhallowed Land's Dignity leaves the Realm and does not say whose: Tormar's Seats hold 1,200 Marks against a Realm of 750 after the Waste of Tormar (450 Marks).",
         "context_minted": "S16", "yield": ["Q36", "L71"],
         "rationale": "Candidates: (1) Scope on S16, the loss falls on every Seat in proportion, and its Station and Reach with it: cost 1; Retraction passes; Fecundity yields Q36 and the balance of F1 (every Seat bears the Unfit holder's Echo). (2) The loss falls on the Seat whose Echo bore on the Land: cost 1; fails Gate 1: the Reach of one Seat overlaps others. (3) New System of Land-tenure: cost 3. Chosen (1)."},
    ]
    # Round 3 had left C7 and C12 closed; C6, C19 and C16 are the accepted P1 strains.
    for e in g["ledger"]:
        if e["id"] == "C6":
            e["found_by"] = ["W19"]

    # ---------------- Witnesses (the final sweep's records)
    if sweeps:
        last = sweeps[-1]
        g["witnesses"] = []
        for w in last:
            rec = {"id": w["id"], "class": w["cls"], "exercises": w["exercises"], "edges": w["edges"],
                   "outcome": w["outcome"], "title": w["title"], "derivation": w["lines"]}
            if w["outcome"] == "conflict":
                rec["ledger"] = w["conflict"]
            g["witnesses"].append(rec)
    return g

if __name__ == "__main__":
    import sys, json
    from r1 import build_r1
    from r2 import build_r2
    from r3 import build_r3
    g3 = build_r3(build_r2(build_r1()))
    s1 = sweep(dict(shed=1.0, bg_all=True, wyrm_hoard_kg=333, l38_says_none=False, l45_wrong=True, l49_free_only=True,
                    unhallow_n1_years=9, s16_window=False, s14_patched=False, l61_young_one_in_six=True,
                    unhallow_alloc=None, gold_aldmere=4000, gold_dwarf=12000), seed=7, N=200000)
    s2 = sweep(P_PATCHED, seed=11, N=200000)
    s3 = sweep(P_PATCHED, seed=19, N=400000)
    g = build_r4(g3, [s1, s2, s3])
    ids = lambda s: sorted({w["conflict"] for w in s if w["outcome"] == "conflict"})
    known1 = {e["id"] for e in g3["ledger"]}
    new1 = sorted(set(ids(s1)) - known1)
    known2 = known1 | set(new1)
    new2 = sorted(set(ids(s2)) - known2); new3 = sorted(set(ids(s3)) - known2)
    print("sweep1 new:", new1, "| sweep2 new:", new2, "| sweep3 new:", new3)
    g["sweep"] = {"last_new_conflicts": len(new3), "fixed_point_sweeps": (1 if not new2 else 0) + (1 if (not new2 and not new3) else 0),
                  "log": [{"sweep": 1, "seed": 7, "draws": 200000, "new_conflicts": new1}, {"sweep": 2, "seed": 11, "draws": 200000, "new_conflicts": new2}, {"sweep": 3, "seed": 19, "draws": 400000, "new_conflicts": new3}]}
    save(g, sys.argv[1])
    json.dump({"s1": s1, "s2": s2, "s3": s3}, open(sys.argv[2], "w"), indent=1)
