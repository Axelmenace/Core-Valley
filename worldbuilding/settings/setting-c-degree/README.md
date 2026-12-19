# Degree: A Cosmos of Natural Place (Setting C)

One of three independent settings developed from generic Western High Fantasy under Axiomatica R05 (the worldbuilding-analysis skill). The Delta is that the medieval cosmos is physically true: every thing has a natural Place, strain is counted in grains, and a feudal Chain of Dignity is a conserved quantity bound to that cosmos.

**Status: certified C4 (Saturated)**, sealed `sha256:360f1f8b68f7ddb64428a13a7a761079ebf3a244c45d89c6743714ff3c84be91`, 2026-12-19. 22 Systems, 75 Lore, 1 Narrative illustration. 28 witnesses, 10 sweeps, 27 Ledger entries (23 closed, 4 accepted at P1), Debt Register empty. The certificate is a statement about the witnesses written, not a consistency proof.

## Read in this order

| File | What it is |
|---|---|
| `codex.md` | The setting, in definitional order, in the author's expository voice. Start here. |
| `certificates/C4-2026-12-19.md` | The certificate: requirements, evidence, accepted items, statement |
| `analyses/01-survey-round1.md` | Survey of Round 1 (7 Systems, C0) |
| `analyses/02-audit-round2.md` | Audit of Round 2 (19 Systems) |
| `analyses/03-certification-report.md` | Conflict table, reconciliation, round accounting, coverage, the path to C4 |
| `registers.md` | Axiom Base, Substrate, Lens, Domains and Channels, Closure and Sparsity registers |
| `lore.md` | Every Lore Conceit with its genesis note |
| `ledger.md` | The Reconciliation Ledger, C1 to C27 |
| `witnesses.md` | All 28 witnesses with derivations, seeds and draw counts |
| `graph.json` | The sealed Conceit Graph (identical to `rounds/r7.json`) |
| `rounds/r1.json` to `r7.json` | The graph at the end of each round |
| `tools/` | The builders that produced the rounds and ran the sweeps |

## The rounds

| Round | Method | Result |
|---|---|---|
| 1 | Axiomatic Extension from the Seed S1 (Natural Place); Survey | 7 Systems, 35 Conceits, C0; 10 closure failures; C1, C2 opened |
| 2 | Closure-Driven Generation: a System for each undecided modal question | 19 Systems, 0 closure failures; C1, C2 closed; C3 to C6 opened |
| 3 | Audit; Emergence (Persistent Relations and Generation Edges G1 to G6); S20 to S22 | 22 Systems, one graph component, 0 gaps; C7 to C12 opened and, with C3 to C5, closed |
| 4 | First witness sweep (W1 to W19) | C13 to C20 found; 6 closed, 2 accepted |
| 5 | Second sweep (W1 to W25) | C21 to C23 found and closed; two clean sweeps on 25 witnesses |
| 6 | Fifth sweep (W1 to W27) | C24, C25 found and closed; certified C3 |
| 7 | Eighth sweep (W1 to W28), written for the last two unexercised cross-Domain pairs | C26 found and closed; C27 accepted; two clean sweeps; certified C4 |

## Rebuilding

```
mkdir -p /tmp/sw out/rounds
python3 tools/build_all.py out
cp out/rounds/r7.json out/graph.json
python3 -I <axiomatica>/scripts/conceit_graph.py check out/graph.json
```

The sweeps use fixed seeds, and the rebuilt `r7.json` is byte-identical to the one here.

## The Seed and the Systems in one paragraph

S1 (Natural Place) is the Seed: a thing held out of its Place bears Strain in proportion to the distance and the time. Strain is measured against a Tolerance (S2) and accrues and is shed at fixed rates (S19). The Elements and Complexion (S3), the seven Wanderers (S4) and the Intelligences (S5) give the cosmos its physics and its policy; Kindreds and Descent (S6), Discord and Relief by gold (S7), Humours and the Tithe (S8), Likeness (S9) and Precedence (S10) give the biology, the ecology and the Art. Rite (S11), Dignity (S12), the Seat and the Fit (S13, S14), Echo (S15), Founding and Hallowing (S16, S21), the Levy (S17), Seat-Dignity (S18), Lapse (S22) and the Echo under Levy (S20) give the Polity. Every other System is reached from S1 by co-reference.
