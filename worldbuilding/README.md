# Axiomatica

**A Structuralist Worldbuilding Framework** (Revision 05) — structural engineering for fictional worlds.

Axiomatica analyzes, verifies, and develops fictional settings as formal structures rather than lore encyclopaedias. It is packaged as a standalone, model-agnostic instruction set and skill usable by any LLM, backed by a zero-dependency Python 3 checker.

- **Separates law, history, and belief.** Distinguishes what *must* hold (**System**), what *happened* to emerge (**Lore**), and what characters merely *believe* (**Lens**), so unreliable in-world myths stop creating false contradictions with your rules.
- **Respects intentional blank space.** Treats *undecided rules* as structural defects and *unpopulated space* as finished by design — never pressuring you to invent lore you want left open.
- **Tests worlds like code, scaled to the question.** Runs anything from a 5-line *Glance* on a single rule to a full *Certification* (`C0`–`C4`), backed by a Python dependency-graph checker (`conceit_graph.py`) that finds circular definitions, unsupported lore, optimizer exploits, runaway feedback loops, and the blast radius if you cut an axiom.

Built for systemic fantasy/sci-fi writers, TTRPG and sandbox GMs, game/narrative-systems designers, and top-down worldbuilders.

## Layout

```
worldbuilding/
  skills/
    axiomatica/                Revision 05, the current Axiomatica skill
      SKILL.md                 Entry point: Structuralist standpoint, levels, framework core, protocols, outputs
      references/01–10         Ontology, pipeline, Conceit Graph, Structural Profile, Analysis and Verification Protocols,
                               Generative Mode, transmission, glossary, and the audit of Revision 04 with its migration map
      assets/                  Conceit Graph template (.json), report skeleton, registers, Ledger, Completion Certificate,
                               examples/ (the Salt Marches: a toy graph and the Survey written from it)
      scripts/                 conceit_graph.py (check, strike, order, seal, dot)
```

Revision 04, the version Revision 05 replaces, is archived at [`../archive/worldbuilding-framework-revision-04.md`](../archive/worldbuilding-framework-revision-04.md).

## Using Axiomatica with any LLM

Axiomatica has no vendor lock-in and requires no special platform runtime. Use whichever integration matches your environment:

**Skill-capable agents and coding tools (`SKILL.md` standard).** Copy the `worldbuilding/skills/axiomatica/` directory into your agent's personal or project skills directory, or package it as a portable archive:

```bash
./tools/package-skills.sh      # builds dist/axiomatica.zip
```

You can also download packaged releases from [GitHub Releases](https://github.com/Axelmenace/Core-Valley/releases).

**Chat workspaces, custom assistants, and knowledge bases (no shell required).** Load `worldbuilding/skills/axiomatica/SKILL.md` as the project or assistant instructions, and attach the files in `references/` and `assets/` as knowledge files. Without code execution or a filesystem, Axiomatica performs the Conceit Graph checks manually and outputs `graph.json`, `ledger.md`, `registers.md`, and certificates as fenced code blocks you can save or verify locally.

**System prompt, API, or local LLMs (single-file mode).** `SKILL.md` is designed to work on its own as a self-contained operating core (~23 KB). Paste it directly into a system prompt or conversation, and supply individual files from `references/` or `assets/` only when you need full protocol tables or templates.

## The checker

`conceit_graph.py` needs only Python 3 and the standard library. Without code execution, Axiomatica runs the same checks by hand using the checklist in `references/03-conceit-graph.md`.

```bash
python3 worldbuilding/skills/axiomatica/scripts/conceit_graph.py check worldbuilding/skills/axiomatica/assets/examples/salt-marches.json
```

*(On Windows, use `python` or `py` in place of `python3`. Pass `-` instead of a file path to read a graph from standard input.)*

`check` runs every mechanical check (`--json` emits machine-readable output; `--strict` exits 1 on any violation), `strike` shows what loses its license if a Conceit is struck, `order` gives a definitional order for a codex, `seal` prints the graph's SHA-256 seal, and `dot` writes Graphviz source.

## Version history

| Revision | Where | Notes |
|---|---|---|
| 04 | `archive/` | Two-phase pipeline, Conceit Graph, Verification Protocol, Structuralist Position; one file |
| 05 | `worldbuilding/skills/axiomatica/` | Axiomatica: Modal Test, Licensure (Determined/Elected), Stance, Closure Test and Sparsity Register, Structural Profile, Type Q, Certification Ladder, medium-indexed transmission, model-agnostic packaging, and `conceit_graph.py`. See `references/10-revision-05-notes.md` |
