import json, sys, collections
W = sys.argv[1]
g = json.load(open(f"{W}/graph.json"))
C = {c["id"]: c for c in g["conceits"]}
lic = collections.defaultdict(list)
for l in g["licenses"]: lic[l["to"]].append(l)
gens = {e["receiver"]: e for e in g["generations"]}

def tag(c):
    t = c["tier"]
    if t == "SYS":
        k = c.get("kind")
        s = f"[SYS·{c['force']}" + (f"·{k}" if k in ("policy", "restriction", "gradient") else "") + "]"
        return s
    if c.get("role") in ("substrate",): return "[LORE·sub]"
    if t == "NAR": return "[NAR·illustration]"
    if c["id"] in gens: s = "[LORE·emergent]"
    elif any(l["mode"] == "elected" for l in lic[c["id"]]): s = "[LORE·elected]"
    else: s = "[LORE·determined]"
    if str(c.get("stance", "")).startswith("lens"): s += " @Lens(" + c["stance"].split(":", 1)[1] + ")"
    return s

def genesis(c):
    i = c["id"]
    if c.get("role") == "axiom": return "stip: axiom"
    if c.get("role") == "substrate": return "stip: substrate (Initial State)" if i != "B9" else "stip: substrate (Election)"
    if i in gens:
        e = gens[i]; return f"gen: {{{', '.join(e['senders'])}}} -> {i} | cov: {e['covered_by']} | via: {e['relation']}"
    if lic[i]:
        out = []
        for l in lic[i]:
            sub = (" over " + ", ".join(l["substrate"])) if l.get("substrate") else ""
            out.append(f"lic: {' + '.join(l['from'])}{sub} | {l['mode']}")
        return "; ".join(out)
    return "none"

# ---------------------------------------------------------------- registers.md
o = ["# Registers: Degree, A Cosmos of Natural Place (Setting C)", "",
     f"Sealed graph: `graph.json`, sha256 `{json.load(open(W + '/certificates/seal.json'))['seal']}`." if False else "Records of the sealed graph `graph.json` (see `certificates/` for the seal).", "",
     "## Axiom Base", "",
     "| Id | Domain | Tag | Statement |", "|---|---|---|---|"]
for c in g["conceits"]:
    if c["tier"] == "SYS":
        extra = ""
        if c.get("norm"): extra += f" **Norm:** {c['norm']} **Deviation:** {c['deviation']} **Movers:** {c['movers']}"
        if c.get("table"): extra += f" **Discretion Table:** {c['table']}"
        o.append(f"| {c['id']} | {c['domain']} | `{tag(c)}` | {c['text']}{extra} |")
o += ["", "**Seed:** S1 (Natural Place). Every other System is reached from S1 by co-reference; the graph has one component.", "",
      "## Substrate (Stipulated Initial State, Base and Elections)", "", "| Id | Domain | Statement |", "|---|---|---|"]
for c in g["conceits"]:
    if c.get("role") == "substrate":
        o.append(f"| {c['id']} | {c['domain']} | {c['text']} |")
o += ["", "## Lens register", "",
      "| Id | Holder | Holding (Authorial) | Content (Lens) |", "|---|---|---|---|",
      f"| L18 | heralds of Aldmere | L17: {C['L17']['text']} | {C['L18']['text']} |",
      "", "L18 licenses nothing Authorial and conflicts with no System: S13 and S15 make the Fit and the Unfit observable by their Echo, and the heralds' reading of that as Heaven's judgment is a Lens reading of a structural fact.", "",
      "## Domains and Channels", "", "| Domain | Name | Field |", "|---|---|---|"]
for d in g["domains"]: o.append(f"| {d['id']} | {d['name']} | {d['field']} |")
o += ["", "| Channel | Capacity | Persistence |", "|---|---|---|"]
for ch in g["channels"]:
    o.append(f"| {ch['from']} -> {ch['to']} | {ch['capacity']} | {'persistent' if ch.get('persistent', True) else 'Contact only'} |")
o += ["", "D-art -> D-heavens is Contact only: an entreaty reaches the Intelligences, but nothing below configures the Heavens (S4). D-crown -> D-wilds (Concord, S15) is the declared non-standard gradient: Polity configures Ecology.", "",
      "## Loops", "", "| Id | Domains | Polarity | Delay | Limiter | Account |", "|---|---|---|---|---|---|"]
for l in g["loops"]:
    o.append(f"| {l['id']} | {', '.join(l['domains'])} | {l['polarity']} | {l.get('delay','')} | {l.get('limiter','')} | {l['text']} |")
o += ["", "## Closure Register", "", "Modal questions must be Admitted, Distributed or Prohibited; actual questions may be Determined, Elected or Open.", "",
      "| Id | Kind | Question | Verdict | By |", "|---|---|---|---|---|"]
for q in g["questions"]:
    o.append(f"| {q['id']} | {q['kind']} | {q['text']} | {q['verdict']} | {', '.join(q['by']) or ('modal ' + q.get('modal','')) } |")
o += ["", "Closure failures at seal: none (every modal question is decided).", "",
      "## Sparsity Register (Unpopulated is finished)", "", "| Id | Open actual question | Over decided modal space |", "|---|---|---|"]
for q in g["questions"]:
    if q["verdict"] == "open":
        o.append(f"| {q['id']} | {q['text']} | {q.get('modal')} |")
o += ["", "## Debt Register", "",
      "No debt is outstanding. Patches by cost class are in `ledger.md`; none was ad hoc at the Fecundity Criterion. Accepted P1 strains: C6 (cadets who keep Place), C16 (coalition Raising), C19 (regent who slays nearer claimants). Each carries a written rationale.", ""]
open(f"{W}/registers.md", "w").write("\n".join(o))

# ---------------------------------------------------------------- lore.md
o = ["# Lore and Narrative register", "",
     "Tags follow the Notation of Axiomatica R05. Genesis notes name how each element entered the graph. The Narrative item is an illustration of the structure, not an analytic object.", "",
     "| Id | Domain | Tag | Statement | Genesis |", "|---|---|---|---|---|"]
for c in g["conceits"]:
    if c["tier"] in ("LORE", "NAR") and c.get("role") != "substrate":
        o.append(f"| {c['id']} | {c['domain']} | `{tag(c)}` | {c['text']} | `{genesis(c)}` |")
o += ["", "## Persistent Relations", "", "| Id | Participants | Emergence or reason none issues |", "|---|---|---|"]
for r in g["relations"]:
    o.append(f"| {r['id']} | {', '.join(r['participants'])} | {('Edge ' + r['emergence']) if r.get('emergence') else r.get('justification','')} |")
o += ["", "## Generation Edges", "", "| Edge | Senders | Receiver | Covering System | Relation |", "|---|---|---|---|---|"]
for e in g["generations"]:
    o.append(f"| {e['id']} | {', '.join(e['senders'])} | {e['receiver']} | {e['covered_by']} | {e['relation']} |")
open(f"{W}/lore.md", "w").write("\n".join(o) + "\n")

# ---------------------------------------------------------------- ledger.md
o = ["# Reconciliation Ledger", "",
     "Conflicts are typed L (logical), S (scope collision), P (plausibility, P1 to P3) or Q (magnitude). Patches are charged in cost order: Explication 0, Scope or priority 1, Substrate or context or Parameter 2, New System 3, and each passes the Retraction Test and the Fecundity Criterion (V3).", ""]
for e in g["ledger"]:
    o.append(f"## {e['id']} · type {e['type']}" + (f" · {e['severity']}" if e.get('severity') else "") + f" · {e['status']}")
    o.append("")
    o.append(f"**Conflict.** {e['text']}")
    o.append("")
    if e.get("found_by"): o.append(f"**Found by.** {', '.join(e['found_by'])}.")
    if e.get("round"): o.append(f"**Round.** {e['round']}.")
    if e.get("outcome"): o.append(f"**Outcome.** {e['outcome']}.")
    if e.get("context_minted"): o.append(f"**Minted.** {e['context_minted']}.")
    if e.get("yield"): o.append(f"**Yield (Fecundity).** {', '.join(e['yield'])}.")
    if e.get("charged_to"): o.append(f"**Charged to.** {e['charged_to']} (V4).")
    if e.get("rationale"): o.append(f"**Reconciliation.** {e['rationale']}")
    o.append("")
open(f"{W}/ledger.md", "w").write("\n".join(o))

# ---------------------------------------------------------------- witnesses.md
o = ["# Witness sweep", "",
     "Every witness re-derives the claims of the Systems it exercises from those Systems' own parameters (`tools/sweep.py`). A witness is `clean` if no conflict arises, or `conflict` with the Ledger entry it opened. The final graph records the last sweep. Earlier sweeps are in the log.", "",
     "## Sweep log", "", "| Sweep | Graph | Witnesses | Seed | Draws | New conflicts |", "|---|---|---|---|---|---|"]
for s in g["sweep"]["log"]:
    o.append(f"| {s['sweep']} | {s['graph']} | {s['witnesses']} | {s['seed']} | {s['draws']:,} | {', '.join(s['new_conflicts']) or 'none'} |")
o += ["", "Sweeps 6 and 7 are two consecutive sweeps with no new conflict over all 27 witnesses, with fresh Monte Carlo seeds. Sweeps 3 and 4 had already found none over W1 to W25, before W26 and W27 were written for the attempt at C4; they are recorded but not counted.", "",
      "## Coverage", ""]
for w in g["witnesses"]:
    o += [f"### {w['id']} · {w['class']} · {w['outcome']}" + (f" ({w['ledger']})" if w.get("ledger") else ""), "",
          f"{w['title']}.", "",
          f"Exercises {', '.join(w['exercises'])}" + (f"; Edges {', '.join(w['edges'])}" if w['edges'] else "") + ".", ""]
    for l in w["derivation"]: o.append(f"- {l}")
    o.append("")
open(f"{W}/witnesses.md", "w").write("\n".join(o))
print("ok")
