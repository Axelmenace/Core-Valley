# Completion Certificate: Heft (Setting A)

```
Setting:            Heft (Setting A), derived from generic Western High Fantasy
Graph seal:         sha256:1841e6f744e7e60cc81d784688ebcdf9e8b08c8ca371960ec8f468cad0bb9517
                    (python3 scripts/conceit_graph.py seal graph.json)
Level:              C4 Saturated
Custom parameters:  none
Issued:             2026-12-19
```

## Requirements met

| Requirement | Level | Evidence |
|---|---|---|
| No framework violations | C0 | checker: 0 violations, 0 gaps, 25 notes |
| Every committed System exercised | C1 | coverage: systems_exercised 17/17, co_resident_pairs 11/11, high_capacity_pairs 42/42, generation_edges 5/5 |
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
