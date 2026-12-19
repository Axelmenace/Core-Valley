import json, subprocess, os, re, shutil
SK=os.environ["SK"]; OUT="out/setting-a-heft"
subprocess.run(["python3","final_build.py",f"{OUT}/graph.json"],check=True)
g=json.load(open(f"{OUT}/graph.json"))
seal=subprocess.run(["python3",f"{SK}/scripts/conceit_graph.py","seal",f"{OUT}/graph.json"],capture_output=True,text=True).stdout.strip()
chk=subprocess.run(["python3",f"{SK}/scripts/conceit_graph.py","check",f"{OUT}/graph.json"],capture_output=True,text=True).stdout
open(f"{OUT}/checks/check.final.txt","w").write(chk); open(f"{OUT}/checks/seal.txt","w").write(seal+"\n")
for n in range(5):
    subprocess.run(["python3","build.py",str(n),f"{OUT}/graphs/graph.r{n}.json"],check=True)
    open(f"{OUT}/checks/check.r{n}.txt","w").write(subprocess.run(["python3",f"{SK}/scripts/conceit_graph.py","check",f"{OUT}/graphs/graph.r{n}.json"],capture_output=True,text=True).stdout)
open(f"{OUT}/checks/order.txt","w").write(subprocess.run(["python3",f"{SK}/scripts/conceit_graph.py","order",f"{OUT}/graph.json"],capture_output=True,text=True).stdout)
open(f"{OUT}/graph.dot","w").write(subprocess.run(["python3",f"{SK}/scripts/conceit_graph.py","dot",f"{OUT}/graph.json"],capture_output=True,text=True).stdout)
C={c["id"]:c for c in g["conceits"]}
def tagof(c):
    if c["tier"]=="SYS":
        t=f"[SYS·{c['force']}" + (f"·{c['kind']}" if c.get('kind') in("policy","gradient","restriction") else "") + "]"
    elif c["tier"]=="NAR": t="[NAR·illustration]"
    elif c.get("role")=="substrate": t="[LORE·sub]"
    else:
        lic=[l for l in g["licenses"] if l["to"]==c["id"]]
        gen=[e for e in g["generations"] if e["receiver"]==c["id"]]
        t="[LORE·emergent]" if gen else ("[LORE·elected]" if lic and lic[0].get("mode")=="elected" else "[LORE·determined]")
    if str(c.get("stance","")).startswith("lens:"): t+="@Lens("+c["stance"].split(":")[1]+")"
    return t
def genesis(c):
    i=c["id"]
    if c["tier"]=="SYS": return "stip: axiom"
    if c.get("role")=="substrate": return "stip: substrate (Initial State)" if not i.startswith("E") else "stip: substrate (Election)"
    gen=[e for e in g["generations"] if e["receiver"]==i]
    if gen:
        e=gen[0]; return f"gen: {{{', '.join(e['senders'])}}} -> {i} | cov: {e['covered_by']} | via: {e['relation']}"
    lic=[l for l in g["licenses"] if l["to"]==i]
    if lic:
        l=lic[0]; return f"lic: {' + '.join(l['from'])} over {', '.join(l['substrate']) or 'none'} | {l['mode']}"
    return "?"
# ---------- registers.md
R=["# Registers: Heft (Setting A)\n",f"Graph seal: `{seal}`\n"]
R.append("## 1. Axiom Base\n\n| Id | Domain | Force | Kind | Statement |\n|---|---|---|---|---|")
for c in g["conceits"]:
    if c["tier"]=="SYS": R.append(f"| {c['id']} | {c['domain']} | {c['force']} | {c.get('kind','')} | {c['text'].replace('|','/')} |")
R.append("\n## 2. Tendency Rules (Norm, Deviation, Movers)\n")
for c in g["conceits"]:
    if c["tier"]=="SYS" and c.get("norm"):
        R.append(f"**{c['id']}**\n- Norm: {c['norm']}\n- Deviation: {c['deviation']}\n- Movers: {c['movers']}\n")
R.append("## 3. Discretion Table (S16, a Sovereign's will)\n\n| Threat / Reserve / Horizon | Regime |\n|---|---|")
for row in C["S16"]["table"]:
    k,v=row.split(" -> "); R.append(f"| {k} | {v} |")
R.append("\nScope clause: in a Place that holds a market, under Threat None or Raid and Reserve Sufficient, the Regime is Wage in place of Tenure (ledger C9).\n")
R.append("## 4. Substrate (Base, Initial State, Boundary, Elections)\n\n| Id | Domain | Declaration |\n|---|---|---|")
for c in g["conceits"]:
    if c.get("role")=="substrate": R.append(f"| {c['id']} | {c['domain']} | {c['text']} |")
R.append("\nElections (E1 to E5) are the author's choices and join the Substrate. Every Lore tagged elected rests on one or more of them: L9 on E1, L11 on E2 and E1, L26 on E3. E4 and E5 fix Calder's Menace and the Walls.\n")
R.append("## 5. Lens Register\n\n| Id | Holder | Content | Authorial record |\n|---|---|---|---|")
for c in g["conceits"]:
    if str(c.get("stance","")).startswith("lens:"): R.append(f"| {c['id']} | {c['stance'].split(':')[1]} | {c['text']} | L26 (elected, E3) |")
R.append("\nL25 is Lens content: the setting does not assert it. L26 is the Authorial record that the Keepers hold it. S12 and L41 say what the Patron actually does (Draws from the Hallow's Standing), so L25 is a belief the Cosmos falsifies by its own accounting; it licenses nothing Authorial.\n")
R.append("## 6. Domain Sheets\n\n| Domain | Field | Systems | Lore | Channels out (capacity) |\n|---|---|---|---|---|")
for d in g["domains"]:
    s=[c["id"] for c in g["conceits"] if c["domain"]==d["id"] and c["tier"]=="SYS"]
    l=[c["id"] for c in g["conceits"] if c["domain"]==d["id"] and c["tier"]=="LORE" and c.get("role")!="substrate"]
    ch=[f"{x['to']} ({x.get('capacity','medium')})" for x in g["channels"] if x["from"]==d["id"]]
    R.append(f"| {d['id']} {d['name']} | {d['field']} | {', '.join(s) or '-'} | {len(l)} | {', '.join(ch) or '-'} |")
R.append("\n## 7. Closure Register\n\n| Id | Kind | Question | Verdict | Warrant |\n|---|---|---|---|---|")
for q in g["questions"]: R.append(f"| {q['id']} | {q['kind']} | {q['text']} | {q['verdict']} | {', '.join(q['by']) or (q.get('modal','') and 'covered by '+q['modal'])} |")
R.append("\n### Taxonomies\n")
for t in g["taxonomies"]:
    R.append(f"**{t['id']}** axes {t['axes']}; exhaustive {t['exhaustive']}, exclusive {t['exclusive']}")
    for k,v in t["cells"].items(): R.append(f"- {k}: {v}")
    R.append("")
R.append("The prohibited cells of T1 (Sound and Sour Heft in a Wild Place) follow from S1 and L1: Heft needs Work, and the Wilds hold none.\n")
R.append("## 8. Sparsity Register (Open actual questions; intentional, not defects)\n\n| Id | Question | Covering modal question |\n|---|---|---|")
for q in g["questions"]:
    if q["kind"]=="actual" and q["verdict"]=="open": R.append(f"| {q['id']} | {q['text']} | {q.get('modal')} ({[x['verdict'] for x in g['questions'] if x['id']==q.get('modal')][0]}) |")
R.append("\n## 9. Debt Register\n\n| Entry | Opened | Status at seal | History |\n|---|---|---|---|\n| C10 | Sweep 1 (S13 scope clause for Patrons), ad hoc | closed | Entered as debt on the first sweep because the clause was written to resolve the conflict and nothing else. Promoted to closed when W21 showed that the clause yields L41 (Patron preservation), which passes the Fecundity Criterion. |\n\nOutstanding debt at seal: none. Accepted items: C7 (P1).\n")
R.append("## 10. Generation Edges, Relations, Loops, Dynamics\n")
R.append("| Edge | Senders | Receiver | Covered by | Relation |\n|---|---|---|---|---|")
for e in g["generations"]: R.append(f"| {e['id']} | {', '.join(e['senders'])} | {e['receiver']} | {e['covered_by']} | {e['relation']} |")
R.append("\n| Loop | Polarity | Limiter | Delay | Text |\n|---|---|---|---|---|")
for l in g["loops"]: R.append(f"| {l['id']} | {l['polarity']} | {l.get('limiter','-')} | {l['delay']} | {l['text']} |")
R.append("\n| Dynamics | Type | Supported by |\n|---|---|---|")
for d in g["dynamics"]: R.append(f"| {d['conceit']} | {d['type']} | {d['supported_by']} |")
R.append("\n| Relation | Participants | Emergence or justification |\n|---|---|---|")
for r in g["relations"]: R.append(f"| {r['id']} | {', '.join(r['participants'])} | {r.get('emergence') or r.get('justification')} |")
open(f"{OUT}/registers.md","w").write("\n".join(R)+"\n")
# ---------- ledger.md
L=["# Reconciliation Ledger: Heft (Setting A)\n",f"Graph seal: `{seal}`\n","Entries are append-only. Conflicts are typed L, S, P (P1 to P3) or Q. Patch cost order: Explication < Scope/priority < Substrate/context = Parameter < New System. Gate 1 is the Retraction Test and Gate 2 the Fecundity Criterion (V3).\n"]
W={w["id"]:w for w in g["witnesses"]}
for e in g["ledger"]:
    L.append(f"### {e['id']}  Type {e['type']}{(' '+e['severity']) if e.get('severity') else ''}  Status {e['status']}\n")
    L.append(f"- Found by: {e['found_by']} ({W[e['found_by']]['class']} witness, exercising {', '.join(W[e['found_by']]['exercises'])})")
    L.append(f"- Conflict: {e['text']}")
    L.append(f"- Reconciliation: {e['rationale']}")
    L.append(f"- Outcome: {e['outcome']}" + (f"; context minted: {e['context_minted']}" if e.get('context_minted') else "") + (f"; yield: {e['yield']}" if e.get('yield') else ""))
    L.append("- Status date: 2026-12-19 "+e['status']+"\n")
L.append("## Round accounting\n\n| Round | Patches minted | Conflicts closed | Opened directly | Opened by a patch (charged) | Net | Debt Register delta |\n|---|---|---|---|---|---|---|")
L.append("| 4 sweep 1 (witnesses W1 to W26) | 11 (C7 accepted without patch) | 12 (11 closed, 1 accepted) | 9 (C1, C2, C6 to C12 minus the three charged below) | 3 (C3 charged to the C2 patch, C4 to the C3 patch, C5 to the C3 and C4 patches) | +9 | +1 (C10) then -1 (promoted by W21): 0 |")
L.append("| 4 sweep 2 (all witnesses re-run, fresh seeds 2000 to 2039) | 0 | 0 | 0 | 0 | 0 | 0 |")
L.append("| 4 sweep 3 (all witnesses re-run, fresh seeds 3000 to 3039) | 0 | 0 | 0 | 0 | 0 | 0 |")
L.append("\nThe sweep-1 row counts C1, C2, C6, C7, C8, C9, C10, C11 and C12 as found directly by a witness (nine) and C3, C4 and C5 as exposed by the patches that preceded them (three), twelve in all. The net is closures (12) less charged conflicts (3). The round is not degenerating.\n")
L.append("## Ledger metrics\n\n- Conflicts: 12 (Q 5: C1 to C5; S 4: C6, C9, C10, C11; P 3: C7 P1, C8 P2, C12 P2).\n- Patch classes: explication 4 (C5, C8, C11, C12), scope/priority 3 (C6, C9, C10), parameter 3 (C2, C3, C4), context 1 (C1), new System 0, accepted as it stands 1 (C7).\n- Fecundity: 5 of 12 patches mint new licensed Lore or an Edge (C1: L38 and G4; C4: L42; C6: L40; C9: L39; C10: L41). C2 and C3 confirm derived Lore (L30 and L4's partition; L34's recovery profile) without minting new Lore.\n- Surgeries: 0. Open: 0. Debt outstanding: 0.\n")
open(f"{OUT}/ledger.md","w").write("\n".join(L)+"\n")
# ---------- witnesses.md
DER={
"W1":"A Worker at Skill 1 mints one Stint a day (S1); the Threat Test (S10) fixes Temper; the End fixes Bent (S3); S11 gives the Sour share: Tenure 200 Sound and 66 Sour Stints per Worker-year, a Sour share of 24.8%. Clean.",
"W2":"A 200 m3 masonry breach is 600 Worker-days at 3 Worker-days per m3; a Drawer-day (50 Stints Drawn, Effect half of them) is 25 Worker-days of Effect, so the breach is 24 Drawer-days, and only Making Stints serve (S3). Make-work mints nothing because it does not Retain (S1): C8, closed by explication.",
"W3":"Seepage into a Body is 10 Stints per 100 kg per year at most (S5); Standing equals inflow times Tenure over ln 2 (S7, S4). Equilibria: Human 10, Dwarf 52, Elf 202, Wyrm 346,247 Stints. Clean.",
"W4":"A Wyrm on a Dense Store (Seepage 0.05% a year, capped at 600 Stints) holds 55,484 Stints at 500 years and 62,931 at 1,000 years on the 400,000 Store; Gold disperses at 4,000-year half-life (S4); Edge G1 yields L12. Clean.",
"W5":"A stone Hallow of 100 Keepers (250 Stints each a year, 400-year half-life) stands at 2,083,323 Stints at 90 years; 10 Keepers need 682 years to reach one million; a timber Hallow needs 555 Keepers (S12, S4). Edge G3 yields L22. S13 is Strict (only an Agent Draws) while S12 says a Patron Spends: C10.",
"W6":"One Corrosion episode keeps a Place Corroded some 264 years; at B2's generation lengths that is 10.6 Human, 3.3 Dwarf and 1.3 Elven generations against S8's range of 8 to 40 (Norm 20). Edge G2 yields L15. Clean.",
"W7":"A Bondage Realm in the 12-Realm ring (S6, S8, S13, S15, S16, S17) is Menace Existence to its neighbors; Edge G5 yields L33. A lone Bondage Realm with no outside Menace reverts to Tenure by the Table, so a Compulsion Realm needs a Menacing neighbor or an Election seed: a derived result, not a conflict.",
"W8":"The largest Hold stands at 12,000 persons on 1,800 Tended hectares, which feed 7,200 (S9): C1, closed by the trade compact (Edge G4, L38).",
"W9":"Tenure's Sour share (0.248) lies 0.085 below S6's onset of one third and 0.052 below its release of 0.30 (sweep.py W9): C2, the onset was one quarter before the patch.",
"W10":"A Short-Horizon lord at Threat None and Sufficient Reserve could choose Bondage over Tenure. Reserve is Sound Heft (S15): Tenure yields 200 Sound Stints per Worker-year, Bondage 12.5 (ratio 16). By Drawable-equivalent value (a Sour Stint is worth one eleventh of a Sound one to a non-tolerant Drawer, S13) Tenure 206.0 against Bondage 41.0. By raw count Bondage leads only before year 57. Bondage is dominated unless the Drawers are Sour-Tolerant (loop F1). The comparison exposed that S11's Norm was written over Stints while L4 derives it over Agents: C11.",
"W11":"Slaying an Elf releases the 202 Stints in its Body, less than a laborer-year; the Wyrm (346,247 Stints) is the only Body worth the hunt: C7, P1 accepted.",
"W12":"A Sovereign who buys a Wall (100,000 m3 at 3 Worker-days per m3, Skill 2: 600,000 Stints) lowers the neighbor's Menace by one grade (S17); the Wall keeps 504,538 Stints after a century (S4, stone). Value tracks Stints (S14), so no loophole mints Heft by purchase. Clean.",
"W13":"Long-run witness: twelve Realms in a ring, 2,000 years, 60 seeds. Walled ring: 0 Compulsion episodes (Conscription or Bondage held 25 years or more); Corrosion still begins rarely there (3 onsets in 10 seeds of 2,000 years, 0.2% to 0.4% of Realm-years Corroded in sweeps 2 and 3), each after 3 to 14 years of Corvée in failed harvests mixed with Tenure, and each releases. Unwalled: about 12 per 2,000 years (11.7, 12.7, 14.1 across runs). Exposed C3 (a Corroded Place held at Tenure never released at release 1/6 or 1/8). Patched.",
"W14":"Extremal witness: Yield decays at 3% a year; without a floor the Place reaches zero Yield and the Realm zero population: C4, floor 0.1 (0.4 persons a hectare).",
"W15":"Long-run witness: a seeded Bondage Realm, 60 seeds, 900 years. Corrosion onset median year 26 (24 to 29); Regime ends year 34 to 39; population falls to a median 0.07 of its start; release median year 292 (200 to 556); Yield at 0.9 median year 575 (440 to 862, 47 of 60 inside the window); population back to 0.8 median year 640. L34's first durations did not match: C5.",
"W16":"Magnitude witness: the Hold's Standing of 3.04 x 10^8 Stints after 200 years (1.8 million Stints minted a year into Dense Loci, 400-year half-life); the 6 million Gold Store is about 24,000 Worker-years; the Wyrm Body on it stays below its 346,247 equilibrium (285,130 at 1,000 years); a Drawer-day is 25 Worker-days. No quantity exceeds what S1 permits. Clean.",
"W17":"A Corroded Patron's Hallow is subject to S12 (halve Dispersal) and S6 (triple it): C6, S6 prevails; yields L40.",
"W18":"S16's Table never outputs Wage though S11 defines it and a market Place would hold it: C9, scope clause; yields L39. Wage mints 230 Sound Stints a year against Tenure's 200.",
"W19":"No animal is Attuned (S10, S13); a Drawer pays one Vigor-day per 50 Stints Drawn; Drawing a living Body is barred (S7). Clean.",
"W20":"Calder: 120,000 Tended hectares feed 480,000, the Realm stands at 400,000 (83%); Dominion lapses 90 years after Tending ceases; Conquest takes Dominion and Objects, never Standing Heft (S15). Clean.",
"W21":"A Patron Draws Keeping Heft from its Hallow at 1% of Standing a year to preserve what lies within its bounds. The scope clause of S13 is not ad hoc: it yields L41. C10 promoted from debt to closed.",
"W22":"A Patron's Keepers must Consent (S10) for the Rite to mint Sound Keeping Stints; a Hallow of Compelled Keepers mints Sour Keeping Heft and Corrodes (feeds L40). Clean.",
"W23":"Chain through S2 to S10: Sour Stints minted under Conscription Corrode a Place (S6), the resident Lineage bears Sour-Tolerance (S8), Tolerant Drawers Draw the Sour Store without Rebound (S13). Clean.",
"W24":"A Hallow at a border: its Keeping Stints are not Making Heft, so it does not lower a neighbor's Menace (S17 movers name Walls and Cutting Drawers); its Dominion needs Tending (S15). Clean.",
"W25":"Keepers' Bodies take Seepage from the Hallow (S5) at 10 Stints per 100 kg a year at most; the Keeping Heft in a living Body is Drawable only by its own Agent (S7). Seizing a Hallow's Heft needs contact, sight and Keeping Bent (S3, S13). Clean.",
"W26":"An optimizer would Draw Sour Stores instead of minting. A non-tolerant Drawer pays 0.2 Vigor-days per Sour Stint (S13), so a Sour Stint is worth one eleventh of a Sound one: C12, closed by explication.",
}
Wt=["# Witnesses: Heft (Setting A)\n",f"Graph seal: `{seal}`\n","Coverage at seal: 17/17 Systems, 11/11 co-resident pairs, 42/42 high-capacity cross-Domain pairs, 5/5 Generation Edges, every persistent cross-Domain pair (65). Numeric claims below are recomputed by `sim/sweep.py` (22 assertions, all pass). Long-run claims are recomputed by `sim/sweeps.py`.\n","| Id | Class | Exercises | Edges | Outcome | Ledger |\n|---|---|---|---|---|---|"]
for w in g["witnesses"]: Wt.append(f"| {w['id']} | {w['class']} | {', '.join(w['exercises'])} | {', '.join(w['edges']) or '-'} | {w['outcome']} | {w.get('ledger','-')} |")
Wt.append("\n## Derivations\n")
for w in g["witnesses"]: Wt.append(f"**{w['id']}** ({w['class']}). {DER[w['id']]}\n")
Wt.append("## Sweeps\n\n- Sweep 1: the battery above on the Round 4 graph before patches: 12 conflicts minted (C1 to C12).\n- Sweep 2: every witness re-run on the patched graph, ring seeds 2000 to 2039: 0 new conflicts.\n- Sweep 3: every witness re-run, ring seeds 3000 to 3039: 0 new conflicts.\n\nRecorded in the graph as `sweep: {last_new_conflicts: 0, fixed_point_sweeps: 2}`. Outputs: `checks/sweeps.txt`.\n")
open(f"{OUT}/witnesses.md","w").write("\n".join(Wt)+"\n")
# ---------- certificate.md
m=re.search(r"certification (C\d)",chk); lvl=m.group(1)
cov=re.search(r"coverage (.*)",chk).group(1)
Ct=f"""# Completion Certificate: Heft (Setting A)

```
Setting:            Heft (Setting A), derived from generic Western High Fantasy
Graph seal:         {seal}
                    (python3 scripts/conceit_graph.py seal graph.json)
Level:              {lvl} Saturated
Custom parameters:  none
Issued:             2026-12-19
```

## Requirements met

| Requirement | Level | Evidence |
|---|---|---|
| No framework violations | C0 | checker: 0 violations, 0 gaps, 25 notes |
| Every committed System exercised | C1 | coverage: {cov} |
| Conflict queue empty (closed, or P1/P2 accepted with rationale) | C1 | Ledger C1 to C12: 11 closed, 1 accepted (C7, P1) |
| Debt Register empty | C1 | C10 promoted to closed by W21 |
| Latest full sweep minted zero conflicts | C1 | Sweep 3: 0 |
| Co-resident pairs co-exercised | C2 | 11/11 |
| High-capacity cross-Domain pairs co-exercised | C3 | 42/42 |
| Every Generation Edge exercised; every Persistent Relation examined | C3 | 5/5 Edges (W4, W5, W6, W7, W8); 24/24 Relations carry an emergence Edge or a justification |
| Resolved Optimizer and Long-run witnesses | C3 | Optimizer W10, W11, W26 (resolved by C11, C7, C12); Long-run W13, W15 (resolved by C3, C5) |
| Every cross-Domain pair co-exercised; Magnitude witness; two consecutive fixed-point sweeps | C4 | 65/65 pairs; W16; Sweeps 2 and 3 |

## Accepted items

| Ledger id | Type | Rationale |
|---|---|---|
| C7 | P1 | Elf-slaying yields about 202 Stints, below a laborer-year. The strain is on in-world motive and follows directly from S5 and S7; it is the reason L10 holds that Elves are not hunted for Heft. |

## Notes carried (not conflicts)

- 22 unanalyzed-cycle NOTEs: Channel cycles over persistent Channels with no declared loop. The four declared loops (F1 to F4) are the cycles that carry quantities; the rest are Channel-graph cycles with no claimed dynamics, and no Lore asserts any dynamic over them.
- 3 closure-warrant NOTEs (Q16, Q23, Q27): prohibitions that rest only on default Systems (S7, S15, S6 with S9). A defeater of those Systems would reopen them.
- Caveat on the Long-run witness: it is a simulation of a 12-Realm ring built from S6, S8, S9, S11, S13, S15, S16 and S17 and the Substrate; the Sovereign's will is modeled by the Discretion Table, and the walled-ring result depends on Election E5.

## Statement

This System is certified at the level above, for the graph whose seal is stated, as of the date of issue. The certificate is not a consistency proof; no such proof exists for a rich informal System. It states that the System has been exercised to this level without unresolved conflict. Any later derivation that mints a conflict reopens it, and the reopening is a finding, not an embarrassment.
"""
open(f"{OUT}/certificate.md","w").write(Ct)
print(seal,lvl,cov)
