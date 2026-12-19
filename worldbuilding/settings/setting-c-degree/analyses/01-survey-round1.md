# Survey of Round 1: Degree (Setting C)

Level: Survey (Axiomatica R05, Steps 0 to 4 compactly). Graph analyzed: `rounds/r1.json`, seal `sha256:a87086aad07ad2862b8e15987011241eb1307c3b744226307d40a47d522b95d8`. Checker output reproduced with `python3 scripts/conceit_graph.py check rounds/r1.json`.

## 1. Orientation

- **Base.** Generic Western High Fantasy: a pseudo-medieval Reach of feudal Realms; Men, Elves, Dwarves, wyrms, wizards, a Dark Lord (B1).
- **Delta.** The medieval cosmos is physically true: four Elements each with a natural Region, seven Wanderers, Complexion and Humours, and a Chain of Dignity. The Seed is S1, Natural Place. Strain is counted in grains.
- **Medium.** Codex-borne. Round 1 has Systems and Lore; one Narrative illustration (N1, `[NAR·illustration]`) is licensed from the Lore, as the project brief allows Narrative at the illustration level only.

## 2. Axiom Base (7 Systems) and Seed

| Id | Domain | Force | Content in one line |
|---|---|---|---|
| S1 | D-cosmos | strict | Every thing has a Place by Kind; displacement bears Strain; a thing not held moves to its Place. **Seed.** |
| S3 | D-elements | strict | Every body is a mixture of four Elements (Complexion); each Element has a Region. |
| S4 | D-heavens | strict | Seven Wanderers circuit on fixed periods without exogenous cause. |
| S9 | D-art | default | A working on a Likeness acts on the thing; the worker pays from the Humours. |
| S12 | D-fief | strict | Dignity is conserved, measured in Marks, passes only by Grant. |
| S13 | D-crown | strict | A Seat has one holder; the Fit take it by Rite; a vacant Seat bears Vacancy. |
| S15 | D-crown | default, gradient | The Strain of a Seat is echoed in the Land within its Reach. |

Substrate: B1 (Base and Delta), B2 (three Kindreds), B3 (Aldmere), B4 (the Opening), B5 (the Vael Line), B6 (Tormar). Lens register: L18 (the heralds hold that kings rule by Heaven's favour; Lens, licenses nothing Authorial).

## 3. Structural Profile

| Property | Reading | Location |
|---|---|---|
| Wholeness | One System base; **9 graph components** | The Heavens, the Elements, the Art and Dignity are not yet joined to Place by license |
| Closure | 14 modal questions, **10 closure failures**; sparsity register Q14 | Q2 to Q9, Q13, Q16 undecided |
| Economy | Generative ratio 2.29; highest load S13 (7), S15 (7), S3 (6) | Polity and Elements carry the load |
| Grounding | Supported share 1.0; determination ratio 0.875; **4 ungrounded Lore roots** | L20 to L23 |
| Self-regulation | 3 loops declared; 2 regulation findings | F1 reinforcing loop unbounded; L14 stability with no loop |
| Consistency | **C0**; open conflicts C1, C2; no System exercised | Ledger |

## 4. Findings by leverage

1. **Closure failure cluster Q2 to Q9** (the Strain economy). Whether a Discordant being can persist, whether a working can compel a higher Station, who is Fit, whether a Seat can stand vacant without end, whether the Dignity of a Realm can change, whether Strain is bounded, whether it can fall on another, and what Discord does to relieve itself are all undecided. These are the questions the cosmos is built to answer, so leaving them open is the principal defect (Closure, load 7).
2. **C1, type L.** S12 (Dignity passes only by Grant), S13 (the Fit take the Seat with its Dignity, no Grant) and S1 (a thing not held moves to its Place, so a dead holder's Dignity moves unGranted) give three strict branches and a conclusion each way. This needs a patch in Round 2.
3. **C2, type P2.** The Optimizer Test on S9: a competent wizard works the Likeness of a king and the king obeys, so the six centuries of undisturbed Seats (L14) are not an equilibrium.
4. **F1 is an unbounded reinforcing loop.** The Echo of an Unfit Seat blights the Land (D-wilds), dearth presses on the communities (D-estates), which contest the Seat (D-crown), bringing further Unfit holders. No limiter is recorded, so the System predicts runaway. F2 (Grant restrained by lowering) and F3 (a working drawing Humour that limits the next working) are balancing and sound.
5. **Island structure.** Nine components for one System base means the graph is not yet one connected structure: Systems of different Domains share no co-referenced term, so the base reads as seven rules side by side and not as one System. The closure failures Q13 (what Humours consist of) and Q16 (which Complexions breed true) both name terms that cross Domains (Humour, Complexion, Place), so deciding them is the natural join.
6. **Undefined terms.** S9 uses "Humour" and S13 uses "Fit" without a definition. Define or declare them primitive.
7. **Four ungrounded Lore roots (L20 to L23).** They are patterns of the realized run with no System licensing them. State the System each instantiates, or stipulate them as Substrate.

## 5. Sparsity Register

Q14 is the only declared sparsity at this round. It is an actual question (does a given Seat stand vacant?) over decided modal space. Unpopulated is finished, and it is recorded here so that it is not later mistaken for a gap. The covering question Q16 is itself undecided, so the checker raises a gap against Q14 until Q16 closes; that is a Closure failure, not a sparsity.

## 6. Next level

An Audit would type C1 and C2 and set the patch order, which is the Round 2 task. The Generative pipeline continues in parallel: Closure-Driven Generation takes each failure Q2 to Q9, Q13, Q16 and writes the weakest System that decides it.
