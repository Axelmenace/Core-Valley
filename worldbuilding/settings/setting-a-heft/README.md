# Setting A: Heft (certified C4)

A setting derived from generic Western High Fantasy by Axiomatic Extension and Closure-Driven Generation under Axiomatica Revision 05, punctuated by structural analyses, and certified at C4 Saturated.

**The Seed.** The Law of Heft (S1): magic is the stored residue of Work. Heft is minted only by an Agent's Work on a Change that Retains; its Temper (Sound or Sour) is fixed by the Agent's Consent (S10); its Bent is the End of the Work (S3); it Disperses by Substance (S4), Seeps between Loci (S5), and Corrodes Places that hold too much Sour Heft (S6).

| File | Contents |
|---|---|
| `codex.md` | The setting in Axel's expository voice: 17 Systems, 42 Lore, 3 `[NAR·illustration]`, genesis notes, Closure delta, Sparsity Register, open authorial decisions, conceit table |
| `registers.md` | Axiom Base, Tendency Rules, Discretion Table, Substrate, Lens Register, Domain Sheets, Closure Register, Sparsity Register, Debt Register, Edges, Loops, Relations |
| `iteration-log.md` | Analyses 0 to 4: the Structural Profile at the end of each round |
| `witnesses.md` | W1 to W26 with derivations, and the three sweeps |
| `ledger.md` | Conflicts C1 to C12, reconciliations, round accounting, metrics |
| `certificate.md` | The C4 certificate, sealed to `graph.json` |
| `graph.json`, `graph.dot` | The final Conceit Graph and its Graphviz source |
| `graphs/graph.r0.json` to `graph.r4.json` | The graph at the end of each round |
| `checks/` | Checker output for each round and the final graph, the seal, the codex order, the sweep outputs |
| `sim/` | Builders, the ring simulation and the numeric sweep |

**Checker result at seal.** 0 violations, 0 gaps, 25 notes. Certification C4. Coverage: 17/17 Systems, 11/11 co-resident pairs, 42/42 high-capacity pairs, 5/5 Generation Edges. Seal `sha256:1841e6f744e7e60cc81d784688ebcdf9e8b08c8ca371960ec8f468cad0bb9517`.

**Reproduce the check.** `python3 <axiomatica>/scripts/conceit_graph.py check graph.json`
