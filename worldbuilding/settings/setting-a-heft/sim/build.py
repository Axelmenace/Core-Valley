import json, copy, sys
from systems import *
from lore import *
from quest import *

def keep(items, n):
    out=[]
    for it in items:
        if it.get("_r",1) > n: continue
        if it.get("_gone") and n >= it["_gone"]: continue
        d = copy.deepcopy(it)
        for r,ov in sorted(d.get("_vary",{}).items()):
            if n >= r: d.update(ov)
        out.append(d)
    return out

def clean(d):
    return {k:v for k,v in d.items() if not k.startswith("_") and k not in ("from_","sub","gen","dom_x","mode")}

def build(n):
    g = {"setting":"Heft (Setting A)","revision":"R05","recorded":"2026-12-19","medium":"codex","seed":["S1"] if n>=1 else [],"fields":[]}
    g["domains"]=DOMAINS
    g["channels"]=[clean(c) for c in keep(CHANNELS,n)] if n>=1 else []
    cons=[]; licenses=[]
    if n==0:
        cons=[clean(c) for c in keep(X,0)]
    else:
        items = keep(SYSTEMS,n)+keep(SUBSTRATE,n)+keep(LORE,n)+keep(NARRATIVE,n)
        have={i["id"] for i in items}
        for it in items:
            cons.append(clean(it))
            if it["tier"] in ("LORE","NAR") and it.get("role") is None:
                frm=[f for f in it.get("from_",[]) if f in have]; sub=[s for s in it.get("sub",[]) if s in have]
                if frm:
                    licenses.append({"from":frm,"to":it["id"],"substrate":sub,"mode":it.get("mode","determined")})
    g["conceits"]=cons; g["licenses"]=licenses
    g["generations"]=[clean(e) for e in keep(EDGES,n)]
    g["relations"]=[clean(r) for r in keep(RELATIONS,n)]
    g["loops"]=[clean(l) for l in keep(LOOPS,n)]
    g["dynamics"]=[clean(d) for d in keep(DYNAMICS,n)]
    qs=[]
    for q in keep(QUESTIONS,n):
        q=dict(q)
        if q["kind"]=="modal" and n<q["_dec"]: q["verdict"]=None; q["by"]=[]
        qs.append(clean(q))
    # hide questions whose subject has no content yet
    g["questions"]=qs if n>=1 else [{"id":"Q-base1","kind":"modal","text":"Where does the magic of a wizard come from, and what limits it?","verdict":None,"by":[]},
        {"id":"Q-base2","kind":"modal","text":"Why do Dragons hoard, and why is a Dark Lord overthrown?","verdict":None,"by":[]},
        {"id":"Q-base3","kind":"modal","text":"What do the gods do, and what do they need?","verdict":None,"by":[]}]
    g["taxonomies"]=[clean(t) for t in keep(TAXONOMIES,n)] if n>=1 else []
    g["terms"]=[clean(t) for t in keep(TERMS,n)] if n>=1 else []
    g["primitives"]=PRIMITIVES if n>=1 else []
    g["codex_order"]=[c for c in CODEX_ORDER if c in {x["id"] for x in cons}]
    g["witnesses"]=[]; g["ledger"]=[]; g["sweep"]={"last_new_conflicts":None,"fixed_point_sweeps":0}
    return g

if __name__=="__main__":
    n=int(sys.argv[1]); out=sys.argv[2]
    json.dump(build(n),open(out,"w"),indent=1,ensure_ascii=False)
