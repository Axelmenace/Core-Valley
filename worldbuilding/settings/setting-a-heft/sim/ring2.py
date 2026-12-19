import os; os.environ["ONSET"]="0.3333333"
import statistics as st
from ring import *
def episodes(h,N=12):
    by={}
    for t,i,reg,y,P,c,f in h: by.setdefault(i,[]).append((t,reg,y,P,c,f))
    eps=[]
    for i,seq in by.items():
        t0=None; cnt=0
        for k,(t,reg,y,P,c,f) in enumerate(seq):
            if reg in("Conscription","Bondage"):
                if t0 is None: t0=k
                cnt+=1
            else:
                if t0 is not None and cnt>=25: eps.append((i,t0,k,seq))
                t0=None; cnt=0
        if t0 is not None and cnt>=25: eps.append((i,t0,len(seq),seq))
    return eps
def stats(walls,seeds=60,years=2000):
    onset_to_corr=[];dur=[];ymin=[];pfall=[];release=[];n=0;span=0;ep_counts=[]
    for sd in range(seeds):
        R,h=run(years,sd,walls=walls)
        eps=episodes(h)
        ep_counts.append(len(eps))
        for i,t0,k,seq in eps:
            # corrosion onset after t0
            c0=next((j for j in range(t0,len(seq)) if seq[j][4]),None)
            if c0 is None: continue
            onset_to_corr.append(c0-t0)
            dur.append(k-t0)
            ys=[s[2] for s in seq[t0:min(len(seq),t0+200)]]
            ymin.append(min(ys))
            p0=seq[t0][3]; pm=min(s[3] for s in seq[t0:min(len(seq),t0+200)])
            pfall.append(pm/p0)
            # release: first time after k where corr False
            rel=next((j for j in range(k,len(seq)) if not seq[j][4]),None)
            if rel is not None: release.append(rel-k)
    q=lambda a:(round(st.median(a),1),round(min(a),1),round(max(a),1)) if a else None
    return dict(walls=walls,mean_episodes_per_2000y=round(st.mean(ep_counts),2),n=len(dur),corr_after_onset=q(onset_to_corr),regime_duration=q(dur),min_yield=q(ymin),pop_ratio_min=q(pfall),release_after_regime_end=q(release))
if __name__=="__main__":
    for w in (False,True): print(stats(w))
    # seeded Bondage in walled ring
    for w in (False,True):
        outs=[]
        for sd in range(30):
            R,h=run(300,sd,walls=w,seedreal=0)
            reg_by_t={}
            for t,i,reg,y,P,c,f in h: reg_by_t.setdefault(i,[]).append(reg)
            spread=sum(1 for i,seq in reg_by_t.items() if sum(1 for r in seq if r in("Conscription","Bondage"))>=25)
            outs.append(spread)
        print("seeded walls",w,"realms reaching >=25y compulsion (of 12):",st.mean(outs),min(outs),max(outs))
