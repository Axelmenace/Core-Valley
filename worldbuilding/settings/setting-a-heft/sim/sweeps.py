import os,sys
os.environ["ONSET"]="0.3333333"; os.environ["RELEASE"]="0.3"
import statistics as st, subprocess
from ring import run
from ring2 import episodes
def sweep(k,base):
    new=[]
    r=subprocess.run([sys.executable,"sweep.py"],capture_output=True,text=True)
    if r.returncode: new.append("numeric sweep failed")
    # walled ring, 40 seeds x 2000 y
    eps=0;cor=0;n=0;ymin=1
    for sd in range(base,base+40):
        R,h=run(2000,sd,walls=True); eps+=len(episodes(h)); cor+=sum(1 for x in h if x[5]); n+=len(h); ymin=min(ymin,min(x[3] for x in h))
    if eps: new.append(f"walled ring produced {eps} Compulsion episodes")
    if cor/n>0.01: new.append(f"walled ring Corroded share {cor/n:.3f}")
    # unwalled ring is Hobbesian
    e2=[len(episodes(run(2000,sd,walls=False)[1])) for sd in range(base,base+40)]
    if st.mean(e2)<3: new.append("unwalled ring no longer Hobbesian")
    # seeded Bondage realm
    rel=[];on=[];pm=[];ok=0
    for sd in range(base,base+40):
        R,h=run(900,sd,walls=True,seedreal=0)
        seq=[x for x in h if x[1]==0]
        c=next((t for t,i,reg,y,P,cc,f in seq if cc),None)
        end=next(t for t,i,reg,y,P,cc,f in seq if reg not in ("Conscription","Bondage") and t>5)
        r_=next((t for t,i,reg,y,P,cc,f in seq if t>end and not cc),None)
        if c is not None: on.append(c)
        if r_ is not None: rel.append(r_)
        pm.append(min(x[4] for x in seq)/seq[0][4])
    if not (20<=st.median(on)<=35): new.append(f"onset median {st.median(on)}")
    if len(rel)<0.85*40: new.append(f"only {len(rel)}/40 released")
    if min(pm)<=0.02: new.append("population hit the floor of zero")
    print(f"sweep {k}: walled episodes {eps}, walled Corroded share {cor/n:.4f}, unwalled episodes/run {st.mean(e2):.1f}, "
          f"seeded onset median {st.median(on)} ({min(on)}-{max(on)}), released {len(rel)}/40 median {st.median(rel):.0f}, min pop ratio {min(pm):.3f}, new conflicts {len(new)} {new}")
    return len(new)
a=sweep(2,2000); b=sweep(3,3000)
sys.exit(0 if a==0 and b==0 else 1)
