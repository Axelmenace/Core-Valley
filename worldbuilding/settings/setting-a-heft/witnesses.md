# Witnesses: Heft (Setting A)

Graph seal: `sha256:1841e6f744e7e60cc81d784688ebcdf9e8b08c8ca371960ec8f468cad0bb9517`

Coverage at seal: 17/17 Systems, 11/11 co-resident pairs, 42/42 high-capacity cross-Domain pairs, 5/5 Generation Edges, every persistent cross-Domain pair (65). Numeric claims below are recomputed by `sim/sweep.py` (22 assertions, all pass). Long-run claims are recomputed by `sim/sweeps.py`.

| Id | Class | Exercises | Edges | Outcome | Ledger |
|---|---|---|---|---|---|
| W1 | standard | S1, S2, S3, S10, S11 | - | clean | - |
| W2 | standard | S1, S2, S3, S4, S13 | - | conflict | C8 |
| W3 | standard | S1, S4, S5, S7 | - | clean | - |
| W4 | standard | S1, S4, S5, S7, S14 | G1 | clean | - |
| W5 | standard | S1, S3, S4, S12, S13 | G3 | conflict | C10 |
| W6 | standard | S2, S6, S7, S8, S9, S11 | G2 | clean | - |
| W7 | standard | S6, S8, S13, S15, S16, S17 | G5 | clean | - |
| W8 | standard | S1, S4, S9, S14 | G4 | conflict | C1 |
| W9 | boundary | S1, S2, S6, S10, S11 | - | conflict | C2 |
| W10 | optimizer | S2, S6, S10, S11, S15, S16 | - | conflict | C11 |
| W11 | optimizer | S5, S7, S10, S13, S14 | - | conflict | C7 |
| W12 | optimizer | S1, S3, S14, S17 | - | clean | - |
| W13 | long-run | S1, S2, S3, S4, S6, S9, S10, S11, S13, S15, S16, S17 | - | conflict | C3 |
| W14 | extremal | S6, S9, S11, S15 | - | conflict | C4 |
| W15 | long-run | S6, S8, S9, S11, S15, S16, S17 | - | conflict | C5 |
| W16 | magnitude | S1, S9, S13, S14 | - | clean | - |
| W17 | boundary | S2, S4, S6, S11, S12 | - | conflict | C6 |
| W18 | standard | S2, S10, S11, S14, S16 | - | conflict | C9 |
| W19 | standard | S1, S10, S13 | - | clean | - |
| W20 | standard | S1, S4, S9, S14, S15 | - | clean | - |
| W21 | standard | S3, S4, S12, S13 | - | clean | - |
| W22 | standard | S3, S10, S12, S13 | - | clean | - |
| W23 | standard | S2, S3, S4, S5, S6, S7, S8, S9, S10 | - | clean | - |
| W24 | boundary | S3, S12, S15, S16, S17 | - | clean | - |
| W25 | standard | S3, S5, S7, S12 | - | clean | - |
| W26 | optimizer | S2, S4, S6, S11, S14 | - | conflict | C12 |

## Derivations

**W1** (standard). A Worker at Skill 1 mints one Stint a day (S1); the Threat Test (S10) fixes Temper; the End fixes Bent (S3); S11 gives the Sour share: Tenure 200 Sound and 66 Sour Stints per Worker-year, a Sour share of 24.8%. Clean.

**W2** (standard). A 200 m3 masonry breach is 600 Worker-days at 3 Worker-days per m3; a Drawer-day (50 Stints Drawn, Effect half of them) is 25 Worker-days of Effect, so the breach is 24 Drawer-days, and only Making Stints serve (S3). Make-work mints nothing because it does not Retain (S1): C8, closed by explication.

**W3** (standard). Seepage into a Body is 10 Stints per 100 kg per year at most (S5); Standing equals inflow times Tenure over ln 2 (S7, S4). Equilibria: Human 10, Dwarf 52, Elf 202, Wyrm 346,247 Stints. Clean.

**W4** (standard). A Wyrm on a Dense Store (Seepage 0.05% a year, capped at 600 Stints) holds 55,484 Stints at 500 years and 62,931 at 1,000 years on the 400,000 Store; Gold disperses at 4,000-year half-life (S4); Edge G1 yields L12. Clean.

**W5** (standard). A stone Hallow of 100 Keepers (250 Stints each a year, 400-year half-life) stands at 2,083,323 Stints at 90 years; 10 Keepers need 682 years to reach one million; a timber Hallow needs 555 Keepers (S12, S4). Edge G3 yields L22. S13 is Strict (only an Agent Draws) while S12 says a Patron Spends: C10.

**W6** (standard). One Corrosion episode keeps a Place Corroded some 264 years; at B2's generation lengths that is 10.6 Human, 3.3 Dwarf and 1.3 Elven generations against S8's range of 8 to 40 (Norm 20). Edge G2 yields L15. Clean.

**W7** (standard). A Bondage Realm in the 12-Realm ring (S6, S8, S13, S15, S16, S17) is Menace Existence to its neighbors; Edge G5 yields L33. A lone Bondage Realm with no outside Menace reverts to Tenure by the Table, so a Compulsion Realm needs a Menacing neighbor or an Election seed: a derived result, not a conflict.

**W8** (standard). The largest Hold stands at 12,000 persons on 1,800 Tended hectares, which feed 7,200 (S9): C1, closed by the trade compact (Edge G4, L38).

**W9** (boundary). Tenure's Sour share (0.248) lies 0.085 below S6's onset of one third and 0.052 below its release of 0.30 (sweep.py W9): C2, the onset was one quarter before the patch.

**W10** (optimizer). A Short-Horizon lord at Threat None and Sufficient Reserve could choose Bondage over Tenure. Reserve is Sound Heft (S15): Tenure yields 200 Sound Stints per Worker-year, Bondage 12.5 (ratio 16). By Drawable-equivalent value (a Sour Stint is worth one eleventh of a Sound one to a non-tolerant Drawer, S13) Tenure 206.0 against Bondage 41.0. By raw count Bondage leads only before year 57. Bondage is dominated unless the Drawers are Sour-Tolerant (loop F1). The comparison exposed that S11's Norm was written over Stints while L4 derives it over Agents: C11.

**W11** (optimizer). Slaying an Elf releases the 202 Stints in its Body, less than a laborer-year; the Wyrm (346,247 Stints) is the only Body worth the hunt: C7, P1 accepted.

**W12** (optimizer). A Sovereign who buys a Wall (100,000 m3 at 3 Worker-days per m3, Skill 2: 600,000 Stints) lowers the neighbor's Menace by one grade (S17); the Wall keeps 504,538 Stints after a century (S4, stone). Value tracks Stints (S14), so no loophole mints Heft by purchase. Clean.

**W13** (long-run). Long-run witness: twelve Realms in a ring, 2,000 years, 60 seeds. Walled ring: 0 Compulsion episodes (Conscription or Bondage held 25 years or more); Corrosion still begins rarely there (3 onsets in 10 seeds of 2,000 years, 0.2% to 0.4% of Realm-years Corroded in sweeps 2 and 3), each after 3 to 14 years of Corvée in failed harvests mixed with Tenure, and each releases. Unwalled: about 12 per 2,000 years (11.7, 12.7, 14.1 across runs). Exposed C3 (a Corroded Place held at Tenure never released at release 1/6 or 1/8). Patched.

**W14** (extremal). Extremal witness: Yield decays at 3% a year; without a floor the Place reaches zero Yield and the Realm zero population: C4, floor 0.1 (0.4 persons a hectare).

**W15** (long-run). Long-run witness: a seeded Bondage Realm, 60 seeds, 900 years. Corrosion onset median year 26 (24 to 29); Regime ends year 34 to 39; population falls to a median 0.07 of its start; release median year 292 (200 to 556); Yield at 0.9 median year 575 (440 to 862, 47 of 60 inside the window); population back to 0.8 median year 640. L34's first durations did not match: C5.

**W16** (magnitude). Magnitude witness: the Hold's Standing of 3.04 x 10^8 Stints after 200 years (1.8 million Stints minted a year into Dense Loci, 400-year half-life); the 6 million Gold Store is about 24,000 Worker-years; the Wyrm Body on it stays below its 346,247 equilibrium (285,130 at 1,000 years); a Drawer-day is 25 Worker-days. No quantity exceeds what S1 permits. Clean.

**W17** (boundary). A Corroded Patron's Hallow is subject to S12 (halve Dispersal) and S6 (triple it): C6, S6 prevails; yields L40.

**W18** (standard). S16's Table never outputs Wage though S11 defines it and a market Place would hold it: C9, scope clause; yields L39. Wage mints 230 Sound Stints a year against Tenure's 200.

**W19** (standard). No animal is Attuned (S10, S13); a Drawer pays one Vigor-day per 50 Stints Drawn; Drawing a living Body is barred (S7). Clean.

**W20** (standard). Calder: 120,000 Tended hectares feed 480,000, the Realm stands at 400,000 (83%); Dominion lapses 90 years after Tending ceases; Conquest takes Dominion and Objects, never Standing Heft (S15). Clean.

**W21** (standard). A Patron Draws Keeping Heft from its Hallow at 1% of Standing a year to preserve what lies within its bounds. The scope clause of S13 is not ad hoc: it yields L41. C10 promoted from debt to closed.

**W22** (standard). A Patron's Keepers must Consent (S10) for the Rite to mint Sound Keeping Stints; a Hallow of Compelled Keepers mints Sour Keeping Heft and Corrodes (feeds L40). Clean.

**W23** (standard). Chain through S2 to S10: Sour Stints minted under Conscription Corrode a Place (S6), the resident Lineage bears Sour-Tolerance (S8), Tolerant Drawers Draw the Sour Store without Rebound (S13). Clean.

**W24** (boundary). A Hallow at a border: its Keeping Stints are not Making Heft, so it does not lower a neighbor's Menace (S17 movers name Walls and Cutting Drawers); its Dominion needs Tending (S15). Clean.

**W25** (standard). Keepers' Bodies take Seepage from the Hallow (S5) at 10 Stints per 100 kg a year at most; the Keeping Heft in a living Body is Drawable only by its own Agent (S7). Seizing a Hallow's Heft needs contact, sight and Keeping Bent (S3, S13). Clean.

**W26** (optimizer). An optimizer would Draw Sour Stores instead of minting. A non-tolerant Drawer pays 0.2 Vigor-days per Sour Stint (S13), so a Sour Stint is worth one eleventh of a Sound one: C12, closed by explication.

## Sweeps

- Sweep 1: the battery above on the Round 4 graph before patches: 12 conflicts minted (C1 to C12).
- Sweep 2: every witness re-run on the patched graph, ring seeds 2000 to 2039: 0 new conflicts.
- Sweep 3: every witness re-run, ring seeds 3000 to 3039: 0 new conflicts.

Recorded in the graph as `sweep: {last_new_conflicts: 0, fixed_point_sweeps: 2}`. Outputs: `checks/sweeps.txt`.

