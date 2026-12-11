# Core-Valley

Home of:

- the **Operative Mode Framework**: a coordination protocol for collaborative fiction (roleplay, simulation, co-authorship) in which the User fixes what they care about, the AI Operator elects the rest, and everything stays auditable over long Play;
- **Axiomatica: A Structuralist Worldbuilding Framework** (Revision 05), in its own section, [`worldbuilding/`](worldbuilding/): structural engineering for fictional worlds — separate underlying rules from lore and in-world belief, respect intentional blank space, and mechanically check your setting's dependency graph.

## Layout

```
skills/
  operative-mode/            Draft 0.4, the current installable skill
    SKILL.md                 Entry point: ceremony levels, deployment sequence, invariants, Play rules
    references/01–13         The framework text, §0–§25 plus Posture Library and 0.3→0.4 migration
    assets/                  Mode Instrument, Light Mode Sheet, Kernel/Brief, State Record,
                             Activation Instruction, Standing Preferences, Play Menu (.md + .json),
                             Magic Specification sheet, examples/ (Arania: four linked magic systems)
    scripts/                 draw.py (Tool Draw / Oracle), menu_draw.py (Play Menu rolls), seal.py (Hash Seals)
archive/
  operative-mode-framework-draft-0.3.md   Deployable Working Draft 0.3, kept for reference and migration
  worldbuilding-framework-revision-04.md  Worldbuilding Framework Revision 04, replaced by Axiomatica (Rev 05)
worldbuilding/               Axiomatica: A Structuralist Worldbuilding Framework, its own plugin ("worldbuilding")
  skills/worldbuilding-analysis/   Revision 05, the current skill, with conceit_graph.py
  projects/arania/           Revision 05 Audit of Arania (Project 49) and its Conceit Graph
site/
  index.html                 The Operative Mode website: one self-contained file (built; do not edit by hand)
  src/                       Its source: page.html, style.css, data.js, app/*.js
apps/
  astrolabe/                 Astrolabe, a writing app for short stories, novellas, novels and serials
    index.html               One self-contained file (built; do not edit by hand)
    src/                     Its source: shell.html, style.css, js/*.js
mods/
  astrolabe-theme/           A Claude Code theme mod: Astrolabe's palette, backdrop and sound for the Claude apps
.claude-plugin/              Plugin + marketplace manifests, so the repo installs as a Claude Code plugin
tools/package-skills.sh      Builds dist/<skill>.zip for upload to claude.ai
tools/build-site.py          Builds site/index.html from site/src and the skill's Play Menu
tools/build-astrolabe.py     Builds apps/astrolabe/index.html from apps/astrolabe/src
```

## Axiomatica

**A Structuralist Worldbuilding Framework** (Revision 05), in [`worldbuilding/`](worldbuilding/), installs as its own plugin (`worldbuilding`), apart from Operative Mode. It treats worldbuilding as structural engineering: separate underlying rules (System) from history (Lore) and in-world belief (Lens), distinguish undecided rules from intentional blank space, and test coherence from a quick *Glance* up to `C0`–`C4` *Certification* with a Python Conceit Graph checker (`conceit_graph.py`). The section also holds the Revision 05 Audit of Arania. See [`worldbuilding/README.md`](worldbuilding/README.md).

```
/plugin install worldbuilding --marketplace axelmenace/core-valley
```

## Astrolabe

`apps/astrolabe/index.html` is a drafting and planning app for long-form fiction, styled after an astrolabe and a star chart. It has a binder of parts, chapters and scenes (arcs and episodes for serials), a manuscript page with focus and typewriter modes, a corkboard, an outline, a plot-thread matrix, a codex for characters, places, lore and tech, progress charts with goals, deadlines, sprints and serial release dates, snapshots, and export to Markdown, text and standard manuscript format. Open it from disk or any static host. See [`apps/astrolabe/README.md`](apps/astrolabe/README.md).

## Astrolabe theme for Claude

`mods/astrolabe-theme/` dresses the Claude desktop and mobile apps in Astrolabe's colours: brass and instrument teal on a night sky in dark mode, brass inked on vellum in light mode. Behind the conversation sits a star chart with a brass astrolabe in the top-right corner, its rete turning once every twelve minutes. Headings are engraved in serif, your messages sit in a brass-rimmed bubble, and an optional observatory soundscape plays once you press the speaker in the title bar. `/astrolabe still`, `/astrolabe plain` and `/astrolabe off` tone it down or put the app's own look back. See [`mods/astrolabe-theme/README.md`](mods/astrolabe-theme/README.md).

```
/plugin install astrolabe-theme --marketplace axelmenace/core-valley
```

## The website

`site/index.html` deploys a Mode end to end in the browser. Open it straight from disk, or serve the `site/` folder from any static host (GitHub Pages included).

| Chamber | What it does |
|---|---|
| **Play Menu** | All eighteen option sets with their one-line descriptions, served in small portions: Story Type, one setting, Tone, then the refinements. Every pick is a Declaration marked U. "Roll for me" is a real draw (the procedure of `menu_draw.py`), and the Menu's validation rules (school with romance, Trope Fusion, three or more mechanics) are applied. |
| **Magic Menu** | §25 as a menu: how magic works and how common it is, Identity, Mechanism Core, Source and Flux, the six anchored Variables, the Price vector, Domains, and a working Effect Grammar that prices any effect by the Pricing Procedure and keeps a Codex (the SPEC-Lattice example prices Ford-Ice at Tier 5, 48 mana). Also the Disclosure Profile, Lens, Balance Record, Specification Validation, and a Level 3 hash seal. |
| **Deployment** | The nine steps of §12, from Declaration to Activation: ceremony level, Purpose Profile, Baseline Posture and Deltas on the Anchored Scales, Seats, Stake and Voice Cards, Clocks, Content Dials, the eight conjunctive Validation tests, the Pre-Mortem, Election, the Kernel, Touchstone and Operating Brief, Proving, Assent and Activation. It exports the Light Sheet or Full Instrument, Brief, Activation Instruction, Resumption Packet and the Record as JSON. |
| **The Table** | Play: Stakes, then Odds from the Ladder with named factors, then a d100 Tool Draw and its Band; Oracle Questions; Clocks that tick only on a named condition; Hash Seals; the draw log; Checkpoints with the Kernel first; the Canon Ledger, Stale Register and Part Close. |
| **Codex** | Invariants, the Checklist, the Intervention Ladder, Odds and Bands, the Consequence Gate, the Commitment Ladder, both Drift tables and the Posture Library. |

**Randomness and seals are real.** Draws come from `crypto.getRandomValues`, and seals use the same scheme as `scripts/seal.py` (`sha256(nonce + "|" + plaintext)` with a 32-byte nonce), so a seal file saved from the site verifies with `python scripts/seal.py verify SEAL-1.json`.

**The Operator.** Opened as a claude.ai artifact, the page reaches Claude directly: Claude elects the open values, writes and seals a Specification unread, renders the Proving Scene, states its own assent, and plays at the Table, drawing with the page's dice through page tools. Redo and Flag void the discarded continuation and everything it recorded (§14.6). Anywhere else, every one of those requests can be copied into a Claude conversation and the reply pasted back, and the Table hands off with one packet.

The Mode is kept in the browser's local storage. Export the Record to keep it anywhere, and import it to carry on. To rebuild after editing `site/src` or the Play Menu:

```
python tools/build-site.py
```

## Installing

**Claude Code, as a plugin**

```
/plugin marketplace add axelmenace/core-valley
/plugin install core-valley@core-valley
```

**Claude Code, as a plain skill.** Copy the folder into your personal or project skills directory:

```
cp -r skills/operative-mode ~/.claude/skills/        # all projects
cp -r skills/operative-mode .claude/skills/          # this project only
```

**claude.ai / Claude desktop.** Run `./tools/package-skills.sh`, then upload `dist/operative-mode.zip` under Settings → Capabilities → Skills. The same run builds `dist/worldbuilding-analysis.zip` from the worldbuilding section.

Axiomatica installs on its own — download [`worldbuilding-analysis.zip`](https://github.com/Axelmenace/Core-Valley/releases/download/axiomatica-v5.0.0/worldbuilding-analysis.zip) from the [`axiomatica-v5.0.0` release](https://github.com/Axelmenace/Core-Valley/releases/tag/axiomatica-v5.0.0) or see [`worldbuilding/README.md`](worldbuilding/README.md).

The scripts need only Python 3 and the standard library. They are optional: without code execution the skill falls back to User Rolls and lower Commitment Levels.

## Version history

**Operative Mode Framework**

| Draft | Where | Notes |
|---|---|---|
| 0.3 | `archive/` | Mode Sheet A.1–A.21, eleven proposition statuses, the "Open Encounter" worked example |
| 0.4 | `skills/operative-mode/` | Baseline + Deltas, Kernel and Touchstone, Pre-Mortem, Proving Scenes, Regression family of drift, Stake/Voice Cards, Commitment Ladder, Play Menu, magic system construction (§25). See `references/12-migration-from-0-3.md` |

**Axiomatica (Worldbuilding Framework)**: Revision 04 is in `archive/`, Revision 05 in `worldbuilding/skills/worldbuilding-analysis/`. See [`worldbuilding/README.md`](worldbuilding/README.md#version-history).

## Related

The Scriptorium novel-writing suite (`scriptorium-*` skills) borrows from this framework; its Novel Menu is the counterpart of the Play Menu. It lives outside this repo.
