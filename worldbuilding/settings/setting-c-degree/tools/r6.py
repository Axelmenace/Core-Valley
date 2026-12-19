from common import *
import copy
from r3 import setc

def build_r6(g5, final_witnesses=None):
    g = copy.deepcopy(g5)
    setc(g, "S10", text="No working compels a thing of higher Station than the worker; a thing of higher Station may only be entreated, and its answer is its own. No working compels or forbids a Rite, or the taking of a Seat by one on whom the Call falls.")
    setc(g, "S16", text="A Realm is Founded by Rite, and receives three Marks of Dignity for each square league its Founding Hallows. Land that bears Echo for ten years in any twelve since it was Hallowed is Unhallowed, and its Dignity leaves the Realm with it, falling on every Seat of the Realm in proportion to its Dignity, and the Station and the Reach of each Seat with it. The Seat of a Realm that stands vacant seven years is Dissolved, and the Realm's Dignity with it. A Realm may be Merged into another by the Fit holder of that other, and the Dignities sum.")
    lore(g, "L78", "D-art", "The Rite is the sanctuary of Station: no working compels or forbids a Rite or the taking of a Seat by one on whom the Call falls, so no wizard dissolves a Realm by forbearance or climbs to a throne by compelled Grants.")
    lic(g, ["S10", "S11", "S13"], "L78")
    lore(g, "L79", "D-fief", "A marcher Realm Founded upon the Waste of Tormar holds its 450 Marks for ten years of Echo and keeps the Land only if the Echo ends within them: its tenure is set by the Seat of Tormar, not by itself.")
    lic(g, ["S16", "S21", "S20", "S15"], "L79", ["B6"])
    question(g, "Q41", "modal", "Can a working compel or forbid a Rite?", "prohibited", ["S10"])
    question(g, "Q42", "modal", "Does the count of Echo restart when Land is Hallowed again?", "admitted", ["S16"])
    g["ledger"] += [
        {"id": "C24", "type": "S", "status": "closed", "round": 6, "found_by": ["W26"], "outcome": "Scope on S16",
         "text": "S21 (strict): Unhallowed Land may be Hallowed again. S16 as patched (C15): Echo ten years in any twelve Unhallows. The Waste has borne thirty years of Maldred's Echo, so Land Hallowed afresh upon it is Unhallowed the same day: G6 and L77 cannot issue.",
         "context_minted": "S16", "yield": ["L79", "Q42"],
         "rationale": "Candidates: (1) Scope on S16, 'since it was Hallowed': the count begins afresh at Hallowing; cost 1; Retraction passes (C15's window stands for Land already Hallowed); Fecundity yields L79, the ten-year clock of a marcher Realm. (2) Explication: none; the texts say what they say. (3) Parameter on S21, Unhallowed Land cannot be Hallowed while Echo falls: cost 2; fails Gate 1: it removes G6. Chosen (1)."},
        {"id": "C25", "type": "P", "severity": "P3", "status": "closed", "round": 6, "found_by": ["W27"], "outcome": "context minted on S10",
         "text": "Optimizer: S10 bounds compulsion by Station only. (a) A wizard of no Dignity compels the nearest claimant to forbear the Rite for seven years and Dissolves Aldmere (S13, S16); (b) a Raised wizard of ten Marks compels barons, then counts, to Grant by forced Rite (S11) and climbs to the king's Station.",
         "context_minted": "S10", "yield": ["L78", "Q41"],
         "rationale": "P3 cannot be accepted. Candidates: (1) Scope on S10: no working compels or forbids a Rite, or the taking of a Seat by one on whom the Call falls; cost 1; Retraction Test: struck, (a) and (b) return, so it is load-bearing; Fecundity yields L78 and Q41 and keeps L49's bound. (2) Parameter on S12, a Grant never raises the grantee above the grantor's Station: cost 2; fails Gate 1: it stops lawful Raising and does not touch (a). (3) New System of wards on Seats: cost 3. Chosen (1)."},
    ]
    if final_witnesses is not None:
        g["witnesses"] = []
        for w in final_witnesses:
            rec = {"id": w["id"], "class": w["cls"], "exercises": w["exercises"], "edges": w["edges"],
                   "outcome": w["outcome"], "title": w["title"], "derivation": w["lines"]}
            if w["outcome"] == "conflict":
                rec["ledger"] = w["conflict"]
            g["witnesses"].append(rec)
    return g
