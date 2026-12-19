import sys, json, importlib.util, os, glob
SK=glob.glob('/root/.claude/skills/synced/*/worldbuilding-analysis')[0]
spec=importlib.util.spec_from_file_location("cg",SK+"/scripts/conceit_graph.py"); cg=importlib.util.module_from_spec(spec); spec.loader.exec_module(cg)
from collections import defaultdict
def universe(data):
    g=cg.Graph(data); sys_ids=set(g.committed_sys())
    by=defaultdict(list)
    for s in sys_ids: by[g.domain_of(s)].append(s)
    co={frozenset((a,b)) for grp in by.values() for a in grp for b in grp if a<b}
    high=set();every=set()
    for ch in data["channels"]:
        cross={frozenset((a,b)) for a in by.get(ch["from"],[]) for b in by.get(ch["to"],[])}
        every|=cross
        if ch.get("capacity")=="high": high|=cross
    return sys_ids,co,high,every
def missing(data,witnesses):
    sys_ids,co,high,every=universe(data)
    done=set()
    for w in witnesses:
        ex=[e for e in w["exercises"] if e in sys_ids]
        done|={frozenset((a,b)) for a in ex for b in ex if a<b}
    return sorted(tuple(sorted(p)) for p in co-done),sorted(tuple(sorted(p)) for p in high-done),sorted(tuple(sorted(p)) for p in every-done),len(co),len(high),len(every)
