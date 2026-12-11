# Axiomatica

**A Structuralist Worldbuilding Framework** (Revision 05) — structural engineering for fictional worlds.

Axiomatica analyzes, verifies, and develops fictional settings as formal structures rather than lore encyclopaedias. It installs as its own plugin (`worldbuilding`), separate from Operative Mode.

- **Separates law, history, and belief.** Distinguishes what *must* hold (**System**), what *happened* to emerge (**Lore**), and what characters merely *believe* (**Lens**), so unreliable in-world myths stop creating false contradictions with your rules.
- **Respects intentional blank space.** Treats *undecided rules* as structural defects and *unpopulated space* as finished by design — never pressuring you to invent lore you want left open.
- **Tests worlds like code, scaled to the question.** Runs anything from a 5-line *Glance* on a single rule to a full *Certification* (`C0`–`C4`), backed by a Python dependency-graph checker (`conceit_graph.py`) that finds circular definitions, unsupported lore, optimizer exploits, runaway feedback loops, and the blast radius if you cut an axiom.

Built for systemic fantasy/sci-fi writers, TTRPG and sandbox GMs, game/narrative-systems designers, and top-down worldbuilders.

## Layout

```
worldbuilding/
  .claude-plugin/plugin.json   The plugin manifest ("worldbuilding")
  skills/
    worldbuilding-analysis/    Revision 05, the current skill
      SKILL.md                 Entry point: the Structuralist standpoint, levels, the framework in brief, protocols, outputs
      references/01–10         Ontology, pipeline, Conceit Graph, Structural Profile, Analysis and Verification Protocols,
                               Generative Mode, transmission, glossary, and the audit of Revision 04 with its migration map
      assets/                  Conceit Graph template (.json), report skeleton, registers, Ledger, Completion Certificate,
                               examples/ (the Salt Marches: a toy graph and the Survey written from it)
      scripts/                 conceit_graph.py (check, strike, order, seal, dot)
  projects/
    arania/                    Revision 05 Audit of Arania (Worldbuilding Project 49) and its Conceit Graph
```

Revision 04, the version Revision 05 replaces, is kept verbatim at [`../archive/worldbuilding-framework-revision-04.md`](../archive/worldbuilding-framework-revision-04.md), where the skill's own text says it lives, beside Operative Mode's Draft 0.3.

## Installing

**Claude Code, as a plugin.** At the prompt of a Claude Code session:

```
/plugin install worldbuilding --marketplace axelmenace/core-valley
```

**Claude Code, as a plain skill.** Copy the folder into your personal or project skills directory:

```
cp -r worldbuilding/skills/worldbuilding-analysis ~/.claude/skills/      # all projects
cp -r worldbuilding/skills/worldbuilding-analysis .claude/skills/        # this project only
```

**claude.ai / Claude desktop.** Download [`worldbuilding-analysis.zip`](https://github.com/Axelmenace/Core-Valley/releases/download/axiomatica-v5.0.0/worldbuilding-analysis.zip) from the [`axiomatica-v5.0.0` release](https://github.com/Axelmenace/Core-Valley/releases/tag/axiomatica-v5.0.0) (or build it from source by running `./tools/package-skills.sh` from the repository root), then upload it under Settings → Capabilities → Skills. If you are upgrading an earlier copy and claude.ai rejects the duplicate skill name, delete the old version first.

## The checker

`conceit_graph.py` needs only Python 3 and the standard library. Without code execution the framework runs its graph checks by hand.

```
python worldbuilding/skills/worldbuilding-analysis/scripts/conceit_graph.py check worldbuilding/projects/arania/graph-v49.json
```

`check` runs every mechanical check, `strike` shows what loses its license if a Conceit is struck, `order` gives a definitional order for a codex, `seal` prints the graph's SHA-256 seal, and `dot` writes Graphviz source.

## Version history

| Revision | Where | Notes |
|---|---|---|
| 04 | `archive/` | Two-phase pipeline, Conceit Graph, Verification Protocol, Structuralist Position; one file |
| 05 | `worldbuilding/skills/worldbuilding-analysis/` | Modal Test, Licensure (Determined/Elected), Stance, Closure Test and Sparsity Register, Structural Profile, Type Q, Certification Ladder, medium-indexed transmission, the checker. See `references/10-revision-05-notes.md` |
