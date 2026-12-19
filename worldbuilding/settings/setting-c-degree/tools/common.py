import json, copy

FIELDS = ["Metaphysics","Physics","Biology","Ecology","Mind","Culture","Technology","Economy","Polity"]

def new_graph():
    return {
        "setting": "Degree: A Cosmos of Natural Place (Setting C)",
        "revision": "R05",
        "recorded": "2026-12-19",
        "medium": "codex",
        "seed": ["S1"],
        "fields": [],
        "domains": [], "channels": [], "conceits": [], "licenses": [], "generations": [],
        "relations": [], "loops": [], "dynamics": [], "questions": [], "taxonomies": [],
        "terms": [], "primitives": [], "codex_order": [], "witnesses": [], "ledger": [],
        "sweep": {"last_new_conflicts": None, "fixed_point_sweeps": 0},
    }

def dom(g, id, name, field, parent=None):
    g["domains"].append({"id": id, "name": name, "field": field, "parent": parent})

def chan(g, a, b, cap, persistent=True):
    g["channels"].append({"from": a, "to": b, "capacity": cap, "persistent": persistent})

def sysc(g, id, domain, force, kind, text, role="axiom", terms=None, **kw):
    c = {"id": id, "tier": "SYS", "domain": domain, "role": role, "force": force, "kind": kind, "text": text}
    if terms: c["terms"] = terms
    c.update(kw)
    g["conceits"].append(c)

def lore(g, id, domain, text, role=None, **kw):
    c = {"id": id, "tier": "LORE", "domain": domain, "text": text}
    if role: c["role"] = role
    c.update(kw)
    g["conceits"].append(c)

def nar(g, id, domain, text, **kw):
    c = {"id": id, "tier": "NAR", "domain": domain, "text": text}
    c.update(kw)
    g["conceits"].append(c)

def lic(g, frm, to, substrate=None, mode="determined"):
    if isinstance(frm, str): frm = [frm]
    d = {"from": frm, "to": to, "mode": mode}
    if substrate: d["substrate"] = substrate if isinstance(substrate, list) else [substrate]
    g["licenses"].append(d)

def gen(g, id, senders, receiver, covered_by, relation):
    g["generations"].append({"id": id, "senders": senders, "receiver": receiver, "covered_by": covered_by, "relation": relation})

def rel(g, id, participants, **kw):
    d = {"id": id, "participants": participants, "standing": "persistent"}
    d.update(kw)
    g["relations"].append(d)

def term(g, t, defined_in, uses=None):
    g["terms"].append({"term": t, "defined_in": defined_in, "uses": uses or []})

def question(g, id, kind, text, verdict, by=None, modal=None):
    q = {"id": id, "kind": kind, "text": text, "verdict": verdict, "by": by or []}
    if modal: q["modal"] = modal
    g["questions"].append(q)

def get(g, id):
    for c in g["conceits"]:
        if c["id"] == id: return c
    raise KeyError(id)

def save(g, path):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(g, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
