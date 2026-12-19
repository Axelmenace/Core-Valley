# Iteration Log: Heft (Setting A)

Each Analysis is a Structural Profile of the graph at the end of a round (`graphs/graph.rN.json`, checker output in `checks/check.rN.txt`). Generative methods follow `references/07-generative-mode.md`: Axiomatic Extension, Closure-Driven Generation, and the Design and Emergence processes of the pipeline. Generative Mode terminates at Lore; Narrative appears only as `[NAR·illustration]`.

| Round | Method | Pipeline process | Conceits | Closure failures | Violations | Gaps |
|---|---|---|---|---|---|---|
| 0 | Base | (none) | 8 | 3 | 0 | 19 |
| 1 | Axiomatic Extension | Design | 37 | 12 | 0 | 18 |
| 2 | Closure-Driven Generation | Design (Discovery and Composition for each undecided question) | 61 | 2 | 0 | 4 |
| 3 | Emergence | Emergence | 67 | 1 | 0 | 2 |
| 4 | Closure-Driven Generation under the Verification Protocol | Design and Emergence (Reconfiguration) | 76 | 0 | 0 | 0 |

## Analysis 0: the Base (generic Western High Fantasy)

Content-first, Lore only. The eight Base statements: X1 magic is strongest in wild and ancient places; X2 Elves are ageless and magical by nature; X3 Dwarves delve in mountains and forge enchanted arms; X4 Dragons breathe fire and hoard gold; X5 Wizards cast spells by study and by gift; X6 the gods answer the prayers of their clerics; X7 a Dark Lord rises from time to time and is overthrown; X8 kings, lords and vassals hold the land and the peasantry owes labor to its lords.

```
Structural Profile
  Wholeness       Systems in the axiom base: 0; graph components: 8
  Closure         modal questions 3, closure failures 3; sparsity register: none
  Economy         generative ratio None; highest load: none
  Grounding       supported share of committed non-roots None; Lore determined 0, elected 0, emergent 0 (determination ratio None)
  Self-regulation loops declared 0; regulation findings 0
  Consistency     certification C0; coverage systems_exercised 0/0, co_resident_pairs 0/0, high_capacity_pairs 0/0, generation_edges 0/0
                  C1 blocked by: latest sweep not a fixed point (sweep.last_new_conflicts must be 0)
Findings: 0 violations, 19 gaps, 0 notes
```

Findings (by kind): closure-failure 3, orphan 8, ungrounded-root 8. All eight statements are Lore with no genesis: ungrounded roots and orphans. The three modal questions the Base raises (the source and limit of magic; why Dragons hoard and why a Dark Lord falls; what the gods do and need) are undecided, so Closure fails. No System exists. This is the intended starting condition, not a defect of the Base.

Disposition: every X-statement is either struck or re-derived. X1 is struck (L1 holds that the Wilds are Heft-barren). X2 becomes L10 (Elves hold 202 Stints, no innate magic), X3 becomes L6 (Holds hold the greatest Standing Heft per person), X4 becomes L12, X5 becomes L18, X6 becomes L22 and L23, X7 becomes L33 and L34, and X8 becomes L30.

## Analysis 1: Axiomatic Extension

Seed S1, the Law of Heft: magic is the stored residue of Work. Design process, Configuration to Realization, Domain by Domain over the nine Fields and 21 persistent Channels. Eleven Systems (S1, S2, S3, S4, S5, S7, S9, S10, S13, S14, S15) and 26 Lore conceits, ten of them Substrate declarations. The Seed and the declared non-standard gradient S10 (Mind configures Metaphysics through Consent) make the Wholeness test pass: one System in the axiom base.

```
Structural Profile
  Wholeness       Systems in the axiom base: 1; graph components: 3
  Closure         modal questions 26, closure failures 12; sparsity register: A1, A2, A3, A4, A5, A6
  Economy         generative ratio 1.45; highest load: S4 critical 8 / downstream 8; S1 critical 6 / downstream 6; S14 critical 4 / downstream 4
  Grounding       supported share of committed non-roots 1.0; Lore determined 14, elected 2, emergent 0 (determination ratio 0.875)
  Self-regulation loops declared 0; regulation findings 0
  Consistency     certification C0; coverage systems_exercised 0/11, co_resident_pairs 0/4, high_capacity_pairs 0/20, generation_edges 0/0
                  C1 blocked by: Systems never exercised: S1, S10, S13, S14, S15, S2, S3, S4, S5, S7, S9; latest sweep not a fixed point (sweep.last_new_conflicts must be 0)
Findings: 0 violations, 18 gaps, 49 notes
```

Findings (by kind): biconditional 21, closure-failure 12, closure-warrant 2, orphan 2, sparsity-uncovered 4, unanalyzed-cycle 26. Closure opened to 12 failures because extension raised the modal questions the new Systems pose (Sour Heft, Corrosion, Regimes, Patrons, Compulsion, Menace, population above Yield) without deciding them; this is the expected cost of extension. S10 and S2 were orphans (no Lore depended on them): L36 now rests on B8 and L16, L4 and L31 cite S2. The 21 biconditional NOTEs (Channels with no crossing Relation) were taken up in Round 3 by Relations R15 to R23.

## Analysis 2: Closure-Driven Generation

Each undecided modal question was answered by the weakest System that decides it: S6 (Corrosion, deciding Q11, Q12), S8 (Sour-Tolerance, Q15), S11 (Regime shares, Q13), S12 (Hallows and Patrons, Q17 to Q19), S16 (the Discretion Table, Q14) and S17 (Menace, Q26). S1 and S13 were amended (S1 names Retention and the Vigor of Agents only; S13 names Drawing's cost). Six Systems, 17 in all; 18 Lore conceits added (three of them Substrate), among them a Lens item (L25) and its Authorial record (L26).

```
Structural Profile
  Wholeness       Systems in the axiom base: 1; graph components: 1
  Closure         modal questions 26, closure failures 2; sparsity register: A1, A2, A3, A4, A5, A6
  Economy         generative ratio 1.76; highest load: S4 critical 10 / downstream 10; S1 critical 9 / downstream 9; S12 critical 6 / downstream 6
  Grounding       supported share of committed non-roots 1.0; Lore determined 27, elected 3, emergent 0 (determination ratio 0.9)
  Self-regulation loops declared 0; regulation findings 0
  Consistency     certification C0; coverage systems_exercised 0/17, co_resident_pairs 0/11, high_capacity_pairs 0/42, generation_edges 0/0
                  C1 blocked by: Systems never exercised: S1, S10, S11, S12, S13, S14, S15, S16, S17, S2, S3, S4, S5, S6, S7, S8, S9; latest sweep not a fixed point (sweep.last_new_conflicts must be 0)
Findings: 0 violations, 4 gaps, 49 notes
```

Findings (by kind): biconditional 21, closure-failure 2, closure-warrant 2, sparsity-uncovered 2, unanalyzed-cycle 26. Two closure failures remained: Q24 (can a Compulsion Regime persist, and for how long) and Q25 (can a Polity hold more persons than its own Tended land feeds). Both need dynamics and a Persistent Relation to be decided, so they were carried to Emergence.

## Analysis 3: Emergence

Phase II. Interaction over persistent Channels was recorded as 23 Persistent Relations; four Generation Edges issued from Relations: G1 (L11 and L9 give L12, the Dragon, covered by S5), G2 (L4 and L14 give L15, the Blighted Lineage, covered by S8), G3 (L21 and L7 give L22, the Patron, covered by S12) and G5 (L31 and L20 give L33, the Compulsion Realm). Four loops were analyzed: F1 reinforcing (Compulsion, limiter S6), F2 balancing (Corrosion lowers Yield and the Reserve changes the Regime), F3 balancing (Tenure keeps the Place Sound), F4 reinforcing (Keeping deposits Heft, limiter S4). Dynamics: L30 stability from F3, L33 growth from F1, L22 growth from F4.

```
Structural Profile
  Wholeness       Systems in the axiom base: 1; graph components: 1
  Closure         modal questions 26, closure failures 1; sparsity register: A1, A2, A3, A4, A5, A6
  Economy         generative ratio 2.12; highest load: S4 critical 13 / downstream 13; S1 critical 10 / downstream 10; S11 critical 7 / downstream 7
  Grounding       supported share of committed non-roots 1.0; Lore determined 29, elected 3, emergent 4 (determination ratio 0.906)
  Self-regulation loops declared 4; regulation findings 0
  Consistency     certification C0; coverage systems_exercised 0/17, co_resident_pairs 0/11, high_capacity_pairs 0/42, generation_edges 0/4
                  C1 blocked by: Systems never exercised: S1, S10, S11, S12, S13, S14, S15, S16, S17, S2, S3, S4, S5, S6, S7, S8, S9; latest sweep not a fixed point (sweep.last_new_conflicts must be 0)
Findings: 0 violations, 2 gaps, 24 notes
```

Findings (by kind): closure-failure 1, closure-warrant 2, sparsity-uncovered 1, unanalyzed-cycle 22. One closure failure remained (Q25). The 22 unanalyzed-cycle NOTEs are feedback cycles over the Channel graph with no claimed dynamics; the four cycles that carry quantities were declared as loops (F1 to F4), and the 22 the checker still lists are structural cycles over Channels over which no Lore asserts a dynamic. Disposition: accepted as NOTEs. The three closure-warrant NOTEs (Q16, Q23, Q27) record prohibitions that rest on default Systems (S7, S15, S6 with S9); the verdicts stand and are recorded in the certificate.

Adjacency repairs made during this round (each caught by the checker): R8 linked L16 (Mind) to L28 (Economy) across a non-adjacent pair, L28 removed; R13 linked L15 (Biology) to Polity units, rewired to L33, L34, L20; R21 linked L5 (Physics) to L16 (Mind), split into R21 and R23. Domain coherence for Biology, Physics and Technology was restored by adding co-participants to R7, R9, R10 and R11.

## Analysis 4: Verification-driven Reconfiguration

The Long-run witness (a 12-Realm ring, 2,000 years) and the numeric sweep were run before anything was declared consistent. Twelve conflicts were found and reconciled (`ledger.md`): the parameter patches S6 onset 1/3, release 3/10 and Yield floor 0.1; the scope patches (S4 exceptions, S6 over S12, S13 for Patrons, S16 for market Places); the explication of S11's Norm over Agents; the context patch G4 (Hold and Reach trade, L38); and the Lore L38 to L42. Election E5 (border Walls) was added after the ring showed that an unwalled ring is Hobbesian (about 12 Compulsion episodes per 2,000 years) and a walled ring holds none; L37 states this and E5 is an authorial decision recorded for the author.

```
Structural Profile
  Wholeness       Systems in the axiom base: 1; graph components: 1
  Closure         modal questions 28, closure failures 0; sparsity register: A1, A2, A3, A4, A5, A6
  Economy         generative ratio 2.41; highest load: S4 critical 17 / downstream 17; S1 critical 13 / downstream 13; S11 critical 10 / downstream 10
  Grounding       supported share of committed non-roots 1.0; Lore determined 33, elected 3, emergent 5 (determination ratio 0.917)
  Self-regulation loops declared 4; regulation findings 0
  Consistency     certification C0; coverage systems_exercised 0/17, co_resident_pairs 0/11, high_capacity_pairs 0/42, generation_edges 0/5
                  C1 blocked by: Systems never exercised: S1, S10, S11, S12, S13, S14, S15, S16, S17, S2, S3, S4, S5, S6, S7, S8, S9; latest sweep not a fixed point (sweep.last_new_conflicts must be 0)
Findings: 0 violations, 0 gaps, 25 notes
```

Findings (by kind): closure-warrant 3, unanalyzed-cycle 22. Zero closure failures; Q25 is decided (admitted) by the trade compact. The Round 4 graph carries no witnesses, so the checker places it at C0 and lists the Systems not yet exercised. The final graph (`graph.json`) adds the witnesses, ledger and sweep record and is certified at C4 (`certificate.md`, `checks/check.final.txt`).

## Closure delta across rounds

| Round | Closure failures | Sparsity entries covered | Change |
|---|---|---|---|
| 0 | 3 | 0 | Base raises Q-base1 to Q-base3, no System |
| 1 | 12 | 6 declared, 4 uncovered | Extension raises twelve modal questions |
| 2 | 2 | all covered but A3, A4 | Q11 to Q19, Q26 decided by S6, S8, S11, S12, S16, S17 |
| 3 | 1 | all covered but A4 | Q24 decided by Emergence (F1, G5) |
| 4 | 0 | all six covered | Q25 decided by the trade compact (G4) |

## Findings by the Verification Protocol that changed the design

1. The un-walled ring is Hobbesian: a derived result that moved a boundary condition (Election E5) into the Substrate.
2. Tenure sat on S6's threshold: Corrosion by onset 1/4 would have contradicted the Lore that Tenure is stable. The partition (Wage 10%, Tenure 25% Sour) now sits below 1/3 and the Compelled Regimes (62%, 88%, 96%) above it.
3. A Corroded Place could never be released at release 1/6 or 1/8 because Tenure's own Sour share exceeds both. Release at 3/10 lets Tenure release a Place.
4. S11's Norm and L4's shares were written over different objects (Stints against Agents); the explication reconciled them and corrected one figure (Conscription 85% to 88%).

