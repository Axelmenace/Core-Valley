import sys, json
from common import *
from r1 import build_r1
from r2 import build_r2
from r3 import build_r3
from r4 import build_r4, P_PATCHED
from r5 import build_r5
from r6 import build_r6
from r7 import build_r7
from sweep import sweep

W = sys.argv[1]
P_R3 = dict(shed=1.0, bg_all=True, wyrm_hoard_kg=333, l38_says_none=False, l45_wrong=True, l49_free_only=True,
            unhallow_n1_years=9, s16_window=False, s14_patched=False, l61_young_one_in_six=True,
            unhallow_alloc=None, gold_aldmere=4000, gold_dwarf=12000)
P_R4 = dict(P_PATCHED, echo_quantified=False, founder_fit=False, s9_levy=False)
P_R5 = dict(P_PATCHED, echo_quantified=True, founder_fit=True, s9_levy=True)

def conflicts(s): return sorted({w["conflict"] for w in s if w["outcome"] == "conflict"})

g1 = build_r1(); save(g1, f"{W}/rounds/r1.json")
g2 = build_r2(g1); save(g2, f"{W}/rounds/r2.json")
g3 = build_r3(g2); save(g3, f"{W}/rounds/r3.json")
known = {e["id"] for e in g3["ledger"]}

s1 = sweep(P_R3, seed=7, N=200000, upto=19)
new1 = sorted(set(conflicts(s1)) - known)
g4 = build_r4(g3, [s1]); known |= set(new1)
g4["sweep"] = {"last_new_conflicts": len(new1), "fixed_point_sweeps": 0,
               "log": [{"sweep": 1, "graph": "r3", "seed": 7, "draws": 200000, "witnesses": 19, "new_conflicts": new1}]}
save(g4, f"{W}/rounds/r4.json")

s2 = sweep(P_R4, seed=11, N=200000, upto=25)
new2 = sorted(set(conflicts(s2)) - known); known |= set(new2)
s3 = sweep(P_R5, seed=19, N=300000, upto=25)
new3 = sorted(set(conflicts(s3)) - known)
s4 = sweep(P_R5, seed=29, N=400000, upto=25)
new4 = sorted(set(conflicts(s4)) - known)
g5 = build_r5(g4, s4)
g5["sweep"] = {"last_new_conflicts": len(new4), "fixed_point_sweeps": (1 if not new3 else 0) + (1 if (not new3 and not new4) else 0),
               "log": g4["sweep"]["log"] + [
                   {"sweep": 2, "graph": "r4", "seed": 11, "draws": 200000, "witnesses": 25, "new_conflicts": new2},
                   {"sweep": 3, "graph": "r5", "seed": 19, "draws": 300000, "witnesses": 25, "new_conflicts": new3},
                   {"sweep": 4, "graph": "r5", "seed": 29, "draws": 400000, "witnesses": 25, "new_conflicts": new4}]}
save(g5, f"{W}/rounds/r5.json")
known |= set(new3) | set(new4)
P_R5b = dict(P_R5, hallow_resets_count=False, rite_beyond_art=False)
P_R6 = dict(P_R5, hallow_resets_count=True, rite_beyond_art=True)
s5 = sweep(P_R5b, seed=37, N=300000, upto=27)
new5 = sorted(set(conflicts(s5)) - known); known |= set(new5)
s6 = sweep(P_R6, seed=41, N=300000, upto=27)
new6 = sorted(set(conflicts(s6)) - known)
s7 = sweep(P_R6, seed=53, N=500000, upto=27)
new7 = sorted(set(conflicts(s7)) - known)
g6 = build_r6(g5, s7)
g6["codex_order"] = "S1 S3 S4 S12 S13 S15 S2 S19 S6 S7 S8 S9 S10 S5 S11 S14 S17 S18 S21 S16 S22 S20".split()
g6["sweep"] = {"last_new_conflicts": len(new7), "fixed_point_sweeps": (1 if not new6 else 0) + (1 if (not new6 and not new7) else 0),
               "log": g5["sweep"]["log"] + [
                   {"sweep": 5, "graph": "r5", "seed": 37, "draws": 300000, "witnesses": 27, "new_conflicts": new5},
                   {"sweep": 6, "graph": "r6", "seed": 41, "draws": 300000, "witnesses": 27, "new_conflicts": new6},
                   {"sweep": 7, "graph": "r6", "seed": 53, "draws": 500000, "witnesses": 27, "new_conflicts": new7}]}
# the r5 record keeps its own sweep summary (sweeps 3 and 4 were its fixed points before W26 and W27 existed)
save(g6, f"{W}/rounds/r6.json")
# Round 7: the C4 blocker (S7 with S11 and S21) leads to W28, which finds C26; C27 is charged to its patch
s8 = sweep(P_R6, seed=61, N=300000, upto=28)
new8 = sorted(set(conflicts(s8)) - known)
known |= set(new8) | {"C27"}
P_R7 = dict(P_R6, c26_patched=True)
s9 = sweep(P_R7, seed=67, N=300000, upto=28)
new9 = sorted(set(conflicts(s9)) - known)
s10 = sweep(P_R7, seed=71, N=500000, upto=28)
new10 = sorted(set(conflicts(s10)) - known)
g7 = build_r7(g6, s10)
g7["codex_order"] = g6["codex_order"]
g7["sweep"] = {"last_new_conflicts": len(new10), "fixed_point_sweeps": (1 if not new9 else 0) + (1 if (not new9 and not new10) else 0),
               "log": g6["sweep"]["log"] + [
                   {"sweep": 8, "graph": "r6", "seed": 61, "draws": 300000, "witnesses": 28, "new_conflicts": new8},
                   {"sweep": 9, "graph": "r7", "seed": 67, "draws": 300000, "witnesses": 28, "new_conflicts": new9},
                   {"sweep": 10, "graph": "r7", "seed": 71, "draws": 500000, "witnesses": 28, "new_conflicts": new10}]}
save(g7, f"{W}/rounds/r7.json")
print("round 7:", new8, new9, new10)
json.dump({"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6, "s7": s7, "s8": s8, "s9": s9, "s10": s10}, open("/tmp/sw/sweeps.json", "w"), indent=1)
print("new:", new1, new2, new3, new4, new5, new6, new7)
