# Analysis Report: Degree, A Cosmos of Natural Place (Setting C), Audit of Round 2

Audit (Axiomatica R05, Steps 0 to 8). Graph analyzed: `rounds/r2.json`, seal `sha256:c98f790ca718cec6468636cc06736cfb9c8d00b7db8f7afd9524b8280a6f2af3`. The Audit was run at the opening of Round 3, so its Coherence Issues are the conflicts then open (C3, C4, C5), the conflict accepted earlier (C6), and the conflicts the Audit itself found (C8 to C12; C7 is the V4 consequence of the patch to C3 and is entered where it arose). Full conflict text is in `ledger.md`.

---

## 1. Scope and Orientation

| | |
|---|---|
| Corpus | One graph, 79 Conceits: 19 Systems, 59 Lore, 1 Narrative illustration (N1). Priority order: Systems over Lore over Narrative (the Dominance Rule). |
| In-world documents | One: the heralds' teaching of Heaven's favour (L17, holding; L18, content). Lens. |
| Purpose / Level | Development to certification / Audit |
| Temperament | Structure-first; Axel's Structuralist project. Narrative appears only as `[NAR·illustration]`. |
| Base setting | Generic Western High Fantasy (B1) |
| Delta | The medieval cosmos is physically true: Natural Place (S1) with four Elements and their Regions (S3), seven Wanderers (S4), Complexion and Humours (S8), Strain in grains (S1, S2, S19), and the Chain of Dignity (S12, S13, S18). |
| Medium | Codex-borne |
| Legibility | Tiers stated by genesis note on every Conceit |

## 2. Axiom Base, Substrate and Lens Register

| Id | Statement (short) | Force | Domain | Status |
|---|---|---|---|---|
| S1 | Natural Place; displacement bears Strain | strict | D-cosmos | stated (Seed) |
| S2 | Tolerance rises with Temperance and Dignity; a thing at its Tolerance is broken | strict | D-cosmos | stated |
| S19 | Strain accrues and is shed at fixed rates | strict | D-cosmos | stated |
| S3 | Four Elements, Complexion, Regions | strict | D-elements | stated |
| S4 | Seven Wanderers on fixed periods | strict | D-heavens | stated |
| S5 | Intelligences answer entreaties by a Discretion Table | default, policy | D-heavens | stated |
| S6 | A child's Complexion is the mean of its parents', varied; Place by Line | default | D-kindreds | stated |
| S7 | Discord seeks relief in Temperate matter, gold | tendency | D-wilds | stated |
| S8 | Humours answer the Elements; a working draws a Humour | default | D-temper | stated |
| S9 | A working on a Likeness acts on the thing | default | D-art | stated |
| S10 | No working compels a thing of higher Station | strict, prohibition | D-art | minted by C2 |
| S17 | The Tithe or Strain may be assigned to a lower bound being | default | D-art | stated |
| S11 | Seating, Grant, Founding, Raising, Renunciation only by Rite | strict | D-estates | stated |
| S12 | Dignity conserved, passes only by Grant | strict, invariant | D-fief | stated |
| S16 | Founding, Hallowing, Unhallowing, Dissolution | default | D-fief | stated |
| S18 | Seat-Dignity stays with the Seat; personal Dignity; Free Dignity | strict, restriction | D-fief | minted by C1 |
| S13 | A Seat has one holder; the Fit take it by Rite; Vacancy | strict, invariant | D-crown | stated |
| S14 | The Call falls by Descent, with Deviation | tendency | D-crown | stated |
| S15 | The Strain of a Seat is echoed in its Reach | default, gradient | D-crown | stated |

**Seed:** S1, Natural Place. Every other System is reached from it by co-reference.

**Substrate:** B1 (Base and Delta), B2 (three Kindreds), B3 (Aldmere), B4 (the Opening), B5 (the Vael Line), B6 (Tormar), B7 (five wyrms), B8 (gold of the Reach: four tonnes in Aldmere, twelve in Dwarven vaults; the wyrms' hoards are not yet counted, which the Round 4 sweep exposes as C14), B9 not yet minted.

**Lens register:** L17 (Authorial holding) with L18 (Lens content): kings rule by the favour of Heaven. L18 licenses nothing Authorial and conflicts with no System: S13 and S15 make the Fit and the Unfit observable through Echo, and the heralds read that as Heaven's judgment.

## 3. Tier Map

The full table with genesis notes is in `lore.md` (Lore) and `registers.md` (Systems, Substrate, Domains). Per Domain at this round: D-crown 14 Lore, D-estates 9, D-fief 7, D-wilds 7, D-heavens 5, D-kindreds 5, D-art 5, D-elements 4, D-temper 2, D-cosmos 1. Polity carries the most Lore because the Seed's strain economy is read most directly in Seats.

**Generation Edges:** none yet (0). Emergence has not been run; Round 3 introduces G1 to G6 once the covering Systems are exercised.

**Persistent Relations:** two recorded (R1 B5 to B3, the Vael Line and Aldmere, regulating each other through Concord; R2 B2 to L1, a Kindred and its Place, constraining each other by Region alone). R2 issues nothing and is justified as such.

**Flags.**
- *Orphaned or ungrounded:* B6, L21, L23, S17 have degree zero over licenses and Generation Edges; L21 and L23 are Lore with no non-Stipulated genesis.
- *Islanded:* five graph components over one System base.
- *Stance:* no Stance confusion; L18 is correctly Lens.
- *Tier skip:* none at this round. N1 is licensed from L11 (Elected) over B5. Round 3 later extends it to L66 and L67 over B9 when the Election exists.

## 4. Structural Profile

```
Wholeness        1 System base; 5 graph components. Islands remain in D-art (S17), D-heavens, D-kindreds
Closure          22 modal questions, 0 closure failures. Sparsity Register: Q14, Q25
Economy          generative ratio 2.53. Highest load: S13 (13), S19 (13), S2 (10)
Grounding        supported share 1.0; determination ratio 0.875; 2 ungrounded Lore roots (L21, L23)
Self-regulation  7 loops declared (F1 and F6 reinforcing, the rest balancing); 0 regulation findings
Consistency      C0. Open conflicts C3, C4, C5; no System yet exercised
```

- *Wholeness.* Closing the Closure Failures of Round 1 with Systems that co-reference Place, Complexion, Dignity and Strain joined nine components to five. The remaining islands are the Systems of Domains whose Lore is not yet linked by Generation Edges.
- *Closure.* Round 1's ten failures are decided: Q2, Q4, Q9 are Distributed by tendency Systems (S7, S14); Q3, Q5, Q7, Q10, Q11, Q12, Q19, Q20, Q22, Q23 are Prohibited; Q1, Q6, Q8, Q13, Q16, Q17, Q18, Q21, Q24 are Admitted. Three of the Prohibitions (Q5, Q19, Q23) rest only on defeasible Systems, which the checker notes. That is a note, not a defect: a defeater would reopen them.
- *Economy.* S13 and S19 have the highest critical load. A defect in either strikes thirteen Conceits, so they must be exercised first (Verification).
- *Self-regulation.* F1 (Echo to dearth to contest) is reinforcing and is bounded by S16 (Unhallowing). F6 (Echo, dearth, pressed Grants, Strain) is reinforcing and is floored by S12, Dignity conservation. Both limiters are recorded; the sweep must test that they hold in magnitude.
- *Consistency.* C0 only. Verification has not begun.

## 5. Coherence Issues

| Id | Kind | Nodes | Finding | Type hint (Force of branches) | To V1 |
|---|---|---|---|---|---|
| C3 | Magnitude conflict | N1, S2, S13, S19, L32 | Corin held the Lion Seat Unfit fourteen years; the Strain is five grains a day against 3,500: about two years | numbers, no branch | Q |
| C4 | Optimizer strain | S17, S2, F1, L32 | An Unfit holder assigns the Seat's Strain to a hundred bound retainers, who bear it for a lifetime; S2 no longer bounds tyranny | default against default | P3 |
| C5 | Logical | S11, S13, N1 | S11 (strict) requires a Rite; S13 (strict) has the Fit take the Seat; N1 has Corin take it by force | strict against strict | L |
| C6 | Optimizer strain | L52, S19 | Cadets of Ducal houses keep Place for years at a grain and a half a day when Renunciation costs only Place | default | P1 |
| C8 | Scope collision | S16 | Seven years' vacancy Dissolves the Realm; read of any Seat it dissolves Aldmere at the first vacant Baron's Seat | default against Closure | S |
| C9 | Logical | S14, L61 | Fit is "of the Line" but S14's Deviation calls a claimant not of the Line | two readings of one term | L |
| C10 | Logical | S11, S16 | A Rite is performed by a holder of a Seat; a first Founding has no Seat and no holder | strict | L |
| C11 | Plausibility | S6, L38, L39 | L38 (determined) says half-elves bear no Discord; S6's variation gives them Discord in about 15 cases in 100 | default against Lore | P2 |
| C12 | Scope collision | S12, S16 | S12 (strict): the Realm's sum of Dignity is constant; S16 (default): Unhallowing and Founding change it | strict against default | S |
| C7 | Magnitude conflict (V4) | N1, S16, B9 | With B9 in place from C3's patch, Corin holds Unfit with unbroken Echo for fourteen years; S16 Unhallows five hundred square leagues, leaving 3,300 Marks against Seats of 4,760 | charged to C3's patch | Q |

Each of these was patched in Round 3 and closed; the reconciliation, cost class and both gate results of each are in `ledger.md`. C6 was accepted at P1 (see `analyses/03-certification-report.md`).

## 6. Transmission

*Deductive regime* (codex-borne). Definitional order from `conceit_graph.py order` begins with Element, Complexion, Humour, Likeness, Correspondence, Mark, Dignity, Grant, Hallowing, Place and runs to Temperance and Tithe. Two features follow.
- *Forward reference.* Place (S1) is the Seed term but is not first in definitional order, because Place is defined using Kind, and Kind is not a coined term. The Orientation section of the codex therefore opens with the Seed and states Place as primitive, then lets Element and Complexion follow.
- *Derivational load.* The longest chain (Tithe, Humour, Complexion, Element) is four terms and is within one reading's span. Registration at the declared reader-state, a reader who has not read the Systems of D-art, requires S9 and S8 to be read before S17.

## 7. Gap Table

| ID | Kind | Location | Finding | Structural consequence | Leverage |
|---|---|---|---|---|---|
| G-a | Orphan | S17 (D-art) | Degree zero over licenses | The assignment rule licenses no Lore yet, so no witness can exercise it | high (C4 turns on it) |
| G-b | Ungrounded root | L21, L23 (D-estates, D-fief) | Lore with no non-Stipulated genesis | Retention cannot confirm them; they are claims without a covering System | medium |
| G-c | Orphan | B6 (D-crown) | Initial State licenses no Lore | Tormar's history is stipulated but unused | low |
| G-d | Verification | all 19 Systems | Not exercised by any witness | Consistency is only C0 | high |
| G-e | Generation | 0 Generation Edges | No emergent Lore | The pipeline's second pathway is unused; Persistent Relations have not been examined | high |

**Sparsity Register** (decided, unpopulated by design; not gaps)

| Question | Modal verdict covering it |
|---|---|
| Q14 Does a Kindred of Water and Earth exist? | Q16 admitted: any Complexion within the bounds of S6 may form a Kindred; none need exist |
| Q25 Is there a Realm of Men south of Aldmere? | Q21 admitted: any Hallowed Land may be Founded; none need be |

## 8. Recommendations

Ordered by leverage. Each is a rule to add, a scope to state, a Force to declare, a loop to analyze or a quantity to check.

1. State a Scope on S10 and S17 that fixes whose Station bounds a Levy, and add the Echo-follows-Strain rule (S20) so that assignment cannot move Strain without moving its Echo (closes C4).
2. Declare the Election that sets how Corin bore the Lion Seat's Strain, as B9, and extend N1's license to the Elected Lore that depends on it (closes C3).
3. Make explicit in S13 that "takes" means takes by Rite, and in S14 that Fit is nearness of Complexion with the Line as its usual carrier (Explications, cost 0; closes C5, C9).
4. Add a System that decides a Founding by a Founder who holds no Seat, and a Scope that minor Seats lapse (closes C10, C8, and gives the Generation Edges a supply of Free Dignity).
5. Rewrite L38 and L39 as distributions licensed by S6 and S3 (Explication; closes C11).
6. State in S12 that the sum is constant while the Realm's Land stands (Explication; closes C12).
7. Quantity to check: the Strain of a Wanderer's ascendancy against the shed rate of S19 for each Kindred, the rate of gold's relief of Discord against the Reach's stock, and the Echo's reach against the Land of each Seat. These are Magnitude witnesses for the V6 sweep.
8. Run the witness sweep: exercise S13 and S19 first (highest load), then each co-resident pair and each high-capacity persistent-Channel pair.
