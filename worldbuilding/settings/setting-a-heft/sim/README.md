# sim: builders and witnesses for Setting A (Heft)

These are the scripts that produced `graph.json` and the quantities cited in the witnesses. They are working scripts, kept for reproducibility.

| Script | Does |
|---|---|
| `systems.py`, `lore.py`, `quest.py`, `wit.py` | The setting's data: Systems, Substrate, Lore, Narrative, questions, relations, edges, loops, witness table. Each item carries `_r` (the round that introduced it) and optional `_vary` overrides by round. |
| `build.py N out.json` | Builds the graph as it stood at the end of round N (0 to 4). |
| `final_build.py out.json` | Adds the ledger C1 to C12, the witnesses and the sweep record to the Round 4 graph. |
| `sweep.py` | Recomputes 22 numeric witness claims from the final parameters and asserts them (exit 0 if all hold). |
| `sweeps.py` | Sweeps 2 and 3: re-runs the numeric sweep and the 12-Realm ring on fresh seeds and asserts that no new conflict appears. |
| `ring.py`, `ring2.py`, `ring3.py`, `ring4.py` | The 12-Realm ring simulation (Long-run witness W13, W15). `ONSET` and `RELEASE` environment variables set S6's thresholds. Use `ONSET=0.3333333 RELEASE=0.3` for the final parameters. |
| `calc1.py` | Body equilibria, Dragon accumulation, Hold Standing, Patron timing, Drawer-day. |
| `cover.py` | Reports System pairs not yet co-exercised by the witness table. |
| `gen_docs.py`, `gen_log.py` | Generate `registers.md`, `ledger.md`, `witnesses.md`, `certificate.md` and `iteration-log.md` from the graph (paths assume the working layout `out/setting-a-heft/`). |

The checker is the Axiomatica script `scripts/conceit_graph.py` (Revision 05). Set `SK` to the skill directory before running `gen_docs.py`.
