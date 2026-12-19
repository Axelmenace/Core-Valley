from common import *
import copy
from r3 import setc

N1_R7 = ("In Year -31, at the death of Aldric III, the Call fell on Bran his younger son, because Corin the elder bore Discord of his mother's Elven blood; "
         "Corin had the Dukes Seat him by a Rite forced upon them, bound three hundred retainers by Levy to bear the Strain of the Seat, and for nine years the Land within twelve leagues of the Lion Seat bore dearth; "
         "the Dukes, whom he had forced, kept the gold of Aldmere in their own vaults and gave him none, until Corin died of his unrelieved Discord in Year -22 and the Seat passed to Bran.")

def build_r7(g6, final_witnesses=None):
    g = copy.deepcopy(g6)
    setc(g, "N1", text=N1_R7)
    lore(g, "L80", "D-wilds", "Among beings that bear Discord the keeper of the gold keeps the Discordant: relief is gold laid against the being, some sixteen kilograms for a Man of Elven blood in an ordinary year and some thirty in a Great Conjunction year, and neither Rite, nor Dignity, nor Seat relieves Discord. A Discordant holder of a Seat lives on the sufferance of those who hold the gold.")
    lic(g, ["S7", "S19", "S2", "S11"], "L80", ["B8"])
    for l in g["licenses"]:
        if l["to"] == "N1":
            l["from"] = ["L11", "L66", "L67", "L80"]; l["substrate"] = ["B5", "B9"]
    question(g, "Q43", "modal", "Can a Rite, a Seat or Dignity relieve Discord?", "prohibited", ["S19", "S7"])
    g["ledger"] += [
        {"id": "C26", "type": "P", "severity": "P2", "status": "closed", "round": 7, "found_by": ["W28"], "outcome": "Parameter on N1",
         "text": "Optimizer: S7 gives a Discordant being relief by sixteen kilograms of gold laid against it (L38), and B8 puts four tonnes of gold in Aldmere. A holder seated by a forced Rite (S11) who bears Discord, as Corin does, takes that gold and lives past the tenth year of Echo, or the Land is Unhallowed (S16). N1's death of Discord in the ninth year is not licensed. The pairs S7 with S11 and S7 with S21, the only persistent-Channel cross pairs no witness had co-exercised, were what led to the witness that found it.",
         "context_minted": "N1, L80", "yield": ["L80", "Q43"],
         "rationale": "Candidates: (1) Parameter on N1: the Dukes, whom Corin had forced to Seat him, kept the gold of Aldmere in their own vaults and gave him none; cost 2; Retraction Test: struck, Corin lives relieved and either N1's end or the Unhallowing of the Land at the tenth year follows, so the parameter is load-bearing; Fecundity yields L80 (the keeper of the gold keeps the Discordant) and Q43 (nothing but gold relieves Discord). (2) Explication of S7 that Men do not seek relief by gold: cost 0; fails the Retraction Test: it retracts L38, which says sixteen kilograms relieve a half-elf. (3) New System of the custody of gold: cost 3; fails Gate 2: it yields nothing that G5 and L43 do not already give. Chosen (1). V4 charged C27 to this patch."},
        {"id": "C27", "type": "P", "severity": "P1", "status": "accepted", "round": 7, "found_by": ["W28"], "outcome": "accepted", "charged_to": "C26",
         "text": "V4 on the patch to C26: no System decides what a Seat-holder may take of a lord's gold, so the optimizing king of N1 might force the Dukes to give sixteen kilograms as he forced them to Seat him.",
         "rationale": "The law of property is not among the questions the Systems decide: S11, S12 and S18 decide Dignity and Place, S7 decides what relieves Discord, and nothing decides the custody of gold beyond B8. The charitable default is that the Dukes held the vaults against a king whom they had Seated only under compulsion and whose death ended the hold of the Rite. Accepted at P1; the price of the path to the Realm is the Dukes' standing, which no System measures."},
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
