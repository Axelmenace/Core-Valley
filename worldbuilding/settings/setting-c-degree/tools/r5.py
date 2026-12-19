from common import *
import copy
from r3 import setc

def build_r5(g4, final_witnesses=None):
    g = copy.deepcopy(g4)
    setc(g, "S15", text="The Strain of a Seat's holder, and the Vacancy of a vacant Seat, which echoes as a holder who is not Fit would bear it, is echoed in the Land within the Seat's Reach, a square league for each Mark of Dignity that attends the Seat, as distemper of weather, soil and beast, diminishing with distance from the Seat; a Seat held by the Fit echoes nothing. Echo is measured in grains a day, equal at the Seat to the Strain borne there and falling in proportion to nil at the edge of the Reach; a beast within the Reach bears Echo as Strain, and the harvest of the Land falls by five in a hundred for each grain.")
    setc(g, "S21", text="A Founding is made by the Rite of a Founder, who need hold no Seat, before witnesses who swear to hold the Land. By it Land is Hallowed, a square league for each witness so sworn, and the Founder holds the Seat of the Realm so Founded, which calls him: the Founder is Fit. Land is Hallowed in no other way, and Land that has been Unhallowed may be Hallowed again in the same way.")
    setc(g, "S9", text="A working performed upon a Likeness of a thing acts upon the thing, in proportion to the Correspondence between Likeness and thing, and the worker pays for the working from the worker's own Humours unless the Tithe is assigned by Levy.")
    question(g, "Q38", "modal", "What measure has Echo on beast and harvest?", "admitted", ["S15"])
    question(g, "Q39", "modal", "Is the Founder of a Realm Fit?", "admitted", ["S21"])
    question(g, "Q40", "modal", "Who pays the Tithe of a working whose Tithe is assigned by Levy?", "admitted", ["S9", "S17"])
    g["ledger"] += [
        {"id": "C21", "type": "S", "status": "closed", "round": 5, "found_by": ["W25"], "outcome": "Scope (priority)",
         "text": "S9 (default): the worker pays for the working from his own Humours. S17 (default): the worker may assign the Tithe to another. Both apply to one working and disagree on who pays.",
         "context_minted": "S9", "yield": ["Q40"],
         "rationale": "Candidates: (1) Scope on S9, 'unless the Tithe is assigned by Levy': cost 1; Retraction passes (S17 stands, S9's rule stands where no Levy is made); Fecundity yields Q40. (2) Strike S17's Tithe clause: cost 2; fails Gate 1: the Choirs' novices (G4) rest on it. (3) Explication: none. Chosen (1)."},
        {"id": "C22", "type": "Q", "status": "closed", "round": 5, "found_by": ["W20"], "outcome": "Parameter on S15",
         "text": "S15 gives no measure of Echo on beasts or on the harvest, though the margins of a wyrm's relief in a conjunction year (W5) are a few grains a day: an undecided modal question, a Closure Failure.",
         "context_minted": "S15", "yield": ["Q38", "L10", "N1"],
         "rationale": "Candidates: (1) Parameter on S15: Echo is measured in grains a day, equal at the Seat to the Strain borne and falling in proportion to nil at the Reach's edge; beasts bear it as Strain, the harvest falls by five in a hundred a grain; cost 2; Retraction passes; Fecundity yields dearth for N1 (25% at the Seat) and the wyrm cull of Year -23 within six leagues. (2) Explication: none: S15's text has no number to explicate. (3) New System of weather: cost 3. Chosen (1)."},
        {"id": "C23", "type": "S", "status": "closed", "round": 5, "found_by": ["W22"], "outcome": "Scope on S21",
         "text": "S13 (strict): a holder whom no Call favours bears Strain. S21: a Founder takes the Seat by Rite, with no late holder, so S14 can call no one to it: every Founder is Unfit and the Founder of Aldmere (L68) would not outlive the Founding.",
         "context_minted": "S21", "yield": ["Q39", "L68"],
         "rationale": "Candidates: (1) Scope on S21: the Founding calls the Founder, who is Fit: cost 1; Retraction passes (S13 and S14 stand for every Seat after the first); Fecundity yields Q39 and L68's long tenure. (2) Parameter on S19, the Founder bears no Strain for a generation: cost 2; fails Gate 1: it unprices Founders only. (3) New System of the First Holder: cost 3. Chosen (1)."},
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
