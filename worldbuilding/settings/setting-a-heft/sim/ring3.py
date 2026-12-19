import os; os.environ["ONSET"]="0.3333333"
import statistics as st
from ring import *
from ring2 import episodes
def summarize(walls,label,seeds=60,years=2000,seedreal=None):
    eps_n=[];dur=[];c0l=[];ymin=[];rec=[];spread=[];pm=[]
    for sd in range(seeds):
        R,h=run(years,sd,walls=walls,seedreal=seedreal)
        eps=episodes(h); eps_n.append(len(eps))
        realms={e[0] for e in eps}; spread.append(len(realms))
        for i,t0,k,seq in eps:
            c0=next((j for j in range(t0,len(seq)) if seq[j][4]),None)
            if c0 is None: continue
            c0l.append(c0-t0); dur.append(k-t0)
            win=seq[t0:min(len(seq),t0+400)]
            ymin.append(min(s[2] for s in win)); pm.append(min(s[3] for s in win)/seq[t0][3])
            r=next((j for j in range(k,len(seq)) if seq[j][2]>=0.9),None)
            if r is not None: rec.append(r-k)
    q=lambda a:None if not a else (round(st.median(a),2),round(min(a),2),round(max(a),2))
    print(label,"| episodes/run mean",round(st.mean(eps_n),2),"| n",len(dur),"| yrs C/B hold (med,min,max)",q(dur),"| yrs to corrosion",q(c0l),"| min yield",q(ymin),"| min pop ratio",q(pm),"| yrs from regime end to yield>=0.9",q(rec),"| realms hit/run",round(st.mean(spread),2))
if __name__=="__main__":
    summarize(True,"all walled")
    summarize({0,1},"realms 0,1 unwalled (walls=set of unwalled)")
    summarize(False,"none walled")
    summarize(True,"all walled, seed Bondage realm 0 x30y",seeds=40,years=600,seedreal=0)
    summarize({0,1},"0,1 unwalled, seed Bondage at 0",seeds=40,years=600,seedreal=0)
