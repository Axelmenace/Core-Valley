# Builders

These scripts build the seven rounds' graphs and run the witness sweeps. They are the record of how `graph.json` was made, not a library.

```
python3 tools/build_all.py <setting dir>      # needs /tmp/sw and <setting dir>/rounds to exist; about 30 seconds
cp <setting dir>/rounds/r7.json <setting dir>/graph.json
python3 tools/docs.py <setting dir>           # regenerates registers.md, lore.md, ledger.md, witnesses.md
python3 -I <axiomatica>/scripts/conceit_graph.py check graph.json
```

`build_all.py` imports `r1` to `r7` in order, each patching the graph of the round before, and calls `sweep.py`, which holds the 28 witnesses and the parameters P that a patch flips. Sweeps use fixed seeds (recorded in `graph.json`), so a rebuild reproduces the sealed graph.
