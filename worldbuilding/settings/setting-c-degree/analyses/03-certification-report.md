# Certification Report: Degree, A Cosmos of Natural Place (Setting C)

Level reached: **C4 (Saturated)**. Target: certification under the conditions of the worldbuilding-analysis skill. C3 was first reached at the end of Round 6 and sealed; Round 7 closed the last two cross-Domain pairs, found and reconciled one further conflict in doing so, and the checker now reports C4 on the final graph.

Graph certified: `graph.json` (identical to `rounds/r7.json`), seal `sha256:360f1f8b68f7ddb64428a13a7a761079ebf3a244c45d89c6743714ff3c84be91`. The certificate is `certificates/C4-2026-12-19.md`. The earlier C3 graph (`rounds/r6.json`, seal `sha256:ad7ec5351982d69d21653b2e1f90b0e96310564f426ebcbe218af209938401fc`) is superseded and is kept only as the record of Round 6.

Records referred to: `ledger.md` (full reconciliation text of C1 to C27), `witnesses.md` (all 28 witnesses with their derivations, seeds and draw counts), `registers.md`, `lore.md`.

## 1. Conflict table

All twenty-seven conflicts are typed. "Force" is the Force of the branches in conflict. "Found by" names the audit or the witness.

| Id | Type | Force of branches | Found by | Round | Outcome |
|---|---|---|---|---|---|
| C1 | L | strict, strict, strict | Survey | 1 | closed, S18 minted |
| C2 | P2 | default against Lore | Survey | 1 | closed, S10 minted |
| C3 | Q | numbers | Audit | 3 | closed, B9 (Election) |
| C4 | P3 | default, default | Audit | 3 | closed, S20 (scope) |
| C5 | L | strict, strict | Audit | 3 | closed, Explication |
| C6 | P1 | default | Optimizer reading, recorded as W19 | 2 | accepted |
| C7 | Q | V4, charged to C3's patch | V4 | 3 | closed, parameter on N1 |
| C8 | S | default against Closure | Audit | 3 | closed, S22 minted |
| C9 | L | one term, two readings | Audit | 3 | closed, Explication |
| C10 | L | strict | Audit | 3 | closed, S21 minted |
| C11 | P2 | default against Lore | Audit | 3 | closed, Explication |
| C12 | S | strict against default | Audit | 3 | closed, Explication |
| C13 | Q | strict numbers | W1, W3 | 4 | closed, parameter on S4, Explication of S19 |
| C14 | Q | strict numbers | W5, W17 | 4 | closed, B8 (Election) |
| C15 | P2 | default | W11 | 4 | closed, parameter on S16 |
| C16 | P1 | default | W9 | 4 | accepted, Explication of L49 |
| C17 | P2 | tendency against default | W16 | 4 | closed, parameter on S14 |
| C18 | L | arithmetic | W7 | 4 | closed, Explication |
| C19 | P1 | tendency | W12 | 4 | accepted |
| C20 | Q | default | W13 | 4 | closed, scope on S16 |
| C21 | S | default against default | W25 | 5 | closed, scope on S9 |
| C22 | Q | gradient | W20 | 5 | closed, parameter on S15 |
| C23 | S | strict against default | W22 | 5 | closed, scope on S21 |
| C24 | S | default | W26 | 6 | closed, scope on S16 |
| C25 | P3 | strict against default | W27 | 6 | closed, scope on S10 |
| C26 | P2 | tendency against Narrative | W28 | 7 | closed, parameter on N1, L80 and Q43 yielded |
| C27 | P1 | V4, charged to C26's patch | W28 | 7 | accepted |

Twenty-three closed, four accepted at P1 (C6, C16, C19, C27). No conflict is open. The Debt Register is empty.

Type totals: L 5 (C1, C5, C9, C10, C18), S 5 (C8, C12, C21, C23, C24), P 11 (C2, C4, C6, C11, C15, C16, C17, C19, C25, C26, C27), Q 6 (C3, C7, C13, C14, C20, C22). Of the eleven P, four are P1 and accepted, five are P2 (C2, C11, C15, C17, C26), and C4 and C25 are P3. A P3 must be closed and may not be accepted, and both were.

## 2. Reconciliation report

Per conflict, the candidate patches, the cost class chosen, and both gate results are in `ledger.md`. The cost-class tally of the patches actually applied:

| Cost | Class | Conflicts |
|---|---|---|
| 0 | Explication | C5, C9, C11, C12, C18, part of C13 (S19), part of C16 (L49) |
| 1 | Scope or priority | C1 (S18), C2 (S10), C4 (S20), C20, C21, C23, C24, C25 |
| 2 | Substrate, context or Parameter | C3 (B9), C7, C13 (S4), C14 (B8), C15, C17, C22, C26 (N1) |
| 3 | New System | C8 (S22), C10 (S21) |
| none | Accepted | C6, C16 (the path itself), C19, C27 |

Three observations.

1. **The cheapest patch that passed both gates was chosen every time.** Where an Explication passed the Retraction Test and the Fecundity Criterion it was taken. The two cost-3 patches (S21 and S22) were taken only because the Explication candidate left a modal question undecided (Q29 and Q27) and so would have reopened a Closure Failure. In C26 the Explication candidate (that Men do not seek relief by gold) failed the Retraction Test because it retracts L38.
2. **Every patch charged against another patch was dealt with in the same round.** C7 was charged to C3's patch by the V4 co-application with S16, and was closed by a parameter on N1 (fourteen years to nine), not by retracting the patch to C3. C27 was charged to C26's patch, and was accepted at P1 with a stated charitable default.
3. **Fecundity is not uniform.** Patches that mint a System or Election yield Lore: S18 yields L56, L57, L64; S10 yields L47, L48, L49, L22; S21 yields L68, L77 and G6; S22 yields L65, L73 and G3; B8 yields L43 and G5; S14 yields L61, Q34, Q35; the parameter on N1 in C26 yields L80 and Q43. Patches by Explication yield nothing and need nothing. No patch is in the Debt Register.

### The accepted items

- **C6 (P1).** Cadets of great houses do not all Renounce, though Renunciation costs only Place. Accepted: Renunciation is the common course (L52), and those who keep Place do so for a Seat they believe within reach, bearing a Strain that is a price knowingly paid.
- **C16 (P1).** A coalition of lords can surrender 501 Marks to Raise a wizard above the Lion Seat. Accepted with L49 rewritten: the Systems license that path at a cost (fifty-one grantors each short ten Marks, and the Reach of the surrendered Marks lost); the claim that the free forty Marks bounded the Raised wizard was withdrawn.
- **C19 (P1).** A regent can slay every claimant nearer than himself in Complexion until the Call falls on him. Accepted: S14 makes Fitness nearness of Complexion and not virtue; the path costs the Realm a Vacancy of about a season per slain claimant and is bounded by the supply of claimants and the seven-year Dissolution.
- **C27 (P1).** No System decides what a Seat-holder may take of a lord's gold, so the optimizing king of N1 might force the Dukes to give sixteen kilograms as he forced them to Seat him. Accepted: the law of property is not among the questions the Systems decide, and the charitable default is that the Dukes held the vaults against a king whom they had Seated only under compulsion.

## 3. Round accounting

| Round | Work | Opened | Closed | Accepted | Open at end | Debt Register |
|---|---|---|---|---|---|---|
| 1 | Seed S1 and six further Systems; Survey | C1, C2 | none | none | 2 | 0 |
| 2 | Closure-Driven Generation to 19 Systems | C3, C4, C5, C6 | C1, C2 | C6 | 3 (C3, C4, C5) | 0 |
| 3 | Audit; Emergence (G1 to G6); S20 to S22 | C7 to C12 | C3, C4, C5, C7 to C12 | none | 0 | 0 |
| 4 | First sweep (W1 to W19) | C13 to C20 | C13, C14, C15, C17, C18, C20 | C16, C19 | 0 | 0 |
| 5 | Second sweep (W1 to W25) | C21, C22, C23 | C21, C22, C23 | none | 0 | 0 |
| 6 | Fifth sweep (W1 to W27) | C24, C25 | C24, C25 | none | 0 | 0 |
| 7 | Eighth sweep (W1 to W28) | C26, C27 | C26 | C27 | 0 | 0 |

The number of conflicts each sweep found falls and then vanishes on an unchanged graph, which is the criterion of a fixed point:

| Sweep | Graph | Seed | Draws | Witnesses | New conflicts |
|---|---|---|---|---|---|
| 1 | r3 | 7 | 200,000 | 19 | C13 to C20 (8) |
| 2 | r4 | 11 | 200,000 | 25 | C21 to C23 (3) |
| 3 | r5 | 19 | 300,000 | 25 | none |
| 4 | r5 | 29 | 400,000 | 25 | none |
| 5 | r5 | 37 | 300,000 | 27 | C24, C25 (2) |
| 6 | r6 | 41 | 300,000 | 27 | none |
| 7 | r6 | 53 | 500,000 | 27 | none |
| 8 | r6 | 61 | 300,000 | 28 | C26 (1) |
| 9 | r7 | 67 | 300,000 | 28 | none |
| 10 | r7 | 71 | 500,000 | 28 | none |

A fixed point is a property of a graph against a witness set, and enlarging the witness set restarts the count. This happened twice. Sweeps 3 and 4 were a candidate fixed point on r5 until sweep 5 added W26 and W27 and found two conflicts. Sweeps 6 and 7 were a fixed point on r6 against 27 witnesses, and C3 was certified on that reading, until sweep 8 added W28 and found a conflict that the earlier 27 witnesses had not reached. The certified graph is r7, and sweeps 9 and 10 are the two consecutive fixed-point sweeps over the full 28 witnesses.

The adversarial classes of V6 are all represented: boundary 5, extremal 1, optimizer 7, long-run 3, magnitude 1, standard 11 (28 in all). Four witnesses end in a recorded conflict on the final graph (W9, W12, W19 and W28; C16, C19, C6 and C27, all accepted P1). The rest end clean on the graph in force when the sweep was made; the conflicts the sweeps found were found by W1, W3, W5, W7, W11, W13, W16, W17, W20, W22, W25, W26, W27 and W28 on earlier graphs and are listed above.

## 4. Coverage against the target level

Checker output on `graph.json`:

| Requirement | C4 target | Reached |
|---|---|---|
| Every System exercised | 22 of 22 | 22 of 22 |
| Co-resident pairs co-exercised | all | 20 of 20 |
| High-capacity persistent-Channel cross pairs co-exercised | all | 43 of 43 |
| Every persistent-Channel cross pair co-exercised | all | 72 of 72 (the checker reports no unexercised pair) |
| Every Generation Edge exercised | all | 6 of 6 |
| Every Persistent Relation examined | all | all 34 (the checker reports no gap) |
| Resolved Optimizer witness | at least one | seven optimizer witnesses (W8, W9, W11, W12, W25, W27, W28); the conflicts they found (C15, C16, C19, C21, C25, C26, C27) are all closed or accepted |
| Resolved Long-run witness | at least one | three (W3, W5, W16), all resolved |
| Resolved Magnitude witness | at least one | W17 |
| Queue and debt | empty | no open conflict; Debt Register empty |
| Fixed-point sweeps | two consecutive | two (sweeps 9 and 10 on r7) |

Checker readout: 98 Conceits (22 Systems, 75 Lore, 1 Narrative); 10 Domains; 19 Channels; 62 licenses; 6 Generation Edges; 34 Persistent Relations; 0 violations; 0 gaps; 6 notes (closure-warrant only: Q5, Q19, Q23, Q27, Q28, Q37). Closure: 37 modal questions, 0 closure failures. Sparsity Register: Q14, Q25, Q33, Q35. Determination ratio 0.898. One graph component. Highest critical load: S19 (23), S2 (20), S13 (18).

## 5. The path to C4

At the end of Round 6 the checker reported C3 with C4 blocked by two of 72 persistent-Channel cross pairs unexercised: S7 with S11 and S7 with S21. S7 is the Tendency System of Discord and Relief (D-wilds). S11 and S21 are the Systems of Rite and of Founding (D-estates). The Channel from D-wilds to D-estates is persistent.

The first reading of those two pairs was that no scenario applies both honestly: relief is of a Discordant being, a Rite or Founding is of a holder, and a Founder is Fit. That reading was wrong, and the way it was wrong is the finding. Asking what an optimizing Discordant holder of a Seat does with S7 gave C26. N1 has Corin, a Discordant king Seated by a forced Rite (S11), die of his Discord in the ninth year. S7 and L38 say that sixteen kilograms of gold relieve a half-elf wholly, and B8 puts four tonnes of gold in Aldmere. An optimizing Corin takes sixteen kilograms and lives past the tenth year, when S16 Unhallows the Land. N1 as written was therefore not licensed by the Systems. A Narrative illustration that no witness had put through S7 had survived five sweeps.

A checker accepts a witness that merely lists both Systems. A witness written to list them without the one System's output entering the other's input would have raised coverage without testing co-application. W28 is not that. In part (a) S7's relief enters the outcome of a Seat held by a forced Rite (S11) and changes N1's end. In part (b) S7's relief conditions a Founder (S21), whose Dignity adds only months of Tolerance and no Relief. Part (b) found no conflict and part (a) found C26.

The patch to C26 is a parameter on N1 (the Dukes, whom Corin had forced, kept the gold from him), with L80 (the keeper of the gold keeps the Discordant) and Q43 (nothing but gold relieves Discord) yielded. The V4 co-application charged C27 to it (no System decides what a king may take of a lord's gold), accepted at P1. Two sweeps with fresh draws on the patched graph found no further conflict.

**Certificate:** C4, issued in `certificates/C4-2026-12-19.md`, sealed to the hash above. It is a certificate that no conflict has been found by the witnesses written; it is not a proof that none exists. The C3 certificate that would have been issued on r6 is not issued: the graph it would have sealed contains N1 as written before C26.

## 6. Ledger delta

Initial ledger: empty. Final ledger: 27 entries, 23 closed, 4 accepted. Systems: 7 at the Survey, 19 at the Audit, 22 at the seal. Systems and Elections minted or scoped by reconciliation, as named in the ledger: S18, S10, S20, S22, S21, S14, S16, S9, S15, S19 (Explication), S4 (parameter), and the Elections B8 and B9. The one Election-like parameter on a Narrative item is the Dukes' withholding of gold in N1 (C26).

## 7. What the sweeps showed about the setting

Five structural lessons are recorded here, as findings about the structure and not about the author's choices.

1. **Magnitudes decided the architecture more often than logic did.** Of twenty-seven conflicts, six are Q, and the first sweep's findings (C13, C14, C20) are all numeric. The Strain economy has several rates (accrual, shed, Tithe, Echo, Relief) that compete, and a mismatch of one order of magnitude between any two is a conflict. Any later change to a rate must therefore re-run the magnitude witnesses W1, W3, W5, W16 and W17.
2. **The single most overloaded rule was S19 (critical load 23).** It is the rule that lets a thing at Place recover. Its Explication in C13 (what is and is not shed) is what makes Discord, Unfitness and Shortfall lifetime burdens and Displacement recoverable; every later result about Seats and Kindreds depends on it.
3. **Optimizer witnesses found the most consequential conflicts.** C2, C4, C15, C16, C19, C25, C26 each came from asking what a competent agent with the System's levers would do. C25 (a Dignityless wizard compelling the heir to forbear) was found only by the second long optimizer sweep, and C26 only by the witness written for the last unexercised pair, which is why the witness set was enlarged after clean pairs of sweeps.
4. **Closure and Verification are separate levels of work.** Closure at Round 2 (zero closure failures) did not predict how many Verification conflicts Round 4 would find (eight). A setting that is closed has decided what can be; it has not yet been tested on what follows.
5. **A coverage gap is a place where a witness has not yet looked, not a place where nothing can happen.** The two pairs left at C3 were first judged empty, and held a conflict. The rule that follows is to write the witness for each unexercised pair before judging it inapplicable.
