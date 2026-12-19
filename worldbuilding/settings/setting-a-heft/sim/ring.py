import math, random, statistics as st, json, sys
LN2=math.log(2)
ORDER=["Wage","Tenure","Corvee","Conscription","Bondage"]
SOUND={"Wage":0.92,"Tenure":0.80,"Corvee":0.45,"Conscription":0.15,"Bondage":0.05}
TABLE={}
rows=["None/Sufficient/Long->Tenure","None/Sufficient/Short->Tenure","None/Short/Long->Tenure","None/Short/Short->Corvee",
"Raid/Sufficient/Long->Tenure","Raid/Sufficient/Short->Tenure","Raid/Short/Long->Corvee","Raid/Short/Short->Conscription",
"Invasion/Sufficient/Long->Conscription","Invasion/Sufficient/Short->Conscription","Invasion/Short/Long->Conscription","Invasion/Short/Short->Conscription",
"Existence/Sufficient/Long->Conscription","Existence/Sufficient/Short->Bondage","Existence/Short/Long->Bondage","Existence/Short/Short->Bondage"]
for r in rows:
    k,v=r.split("->"); TABLE[tuple(k.split("/"))]=v
THREATS=["None","Raid","Invasion","Existence"]
A=40000; SKILL=1.5; LAM=LN2/60
ONSET=float(__import__("os").environ.get("ONSET","0.25"))
RELEASE=float(__import__("os").environ.get("RELEASE",str(ONSET/2)))
class Realm:
    def __init__(s,i,util=0.83,walls=False):
        s.i=i; s.walls=walls; s.y=1.0; s.P=util*4*A; s.reg="Tenure"; s.calm=0
        W=0.5*s.P
        s.E0=W*250*SOUND["Tenure"]*SKILL/LAM
        s.S=s.E0; s.Z=0.0; s.corr=False; s.short=False; s.conshist=0
    def flows(s):
        W=0.5*s.P; sd=SOUND[s.reg]
        return W*250*sd*SKILL, W*330*(1-sd)*SKILL
def run(years,seed,walls=False,seedreal=None,N=12,util=0.83,log=False,quiet_tenure=False):
    rnd=random.Random(seed)
    R=[Realm(i,util,(walls if not isinstance(walls,(set,list)) else (i not in walls))) for i in range(N)]
    if seedreal is not None:
        R[seedreal].reg="Bondage"; R[seedreal].calm=-30  # held 30 years by an Election
    events=[]; hist=[]
    comp_years=[0]*N
    for t in range(years):
        # menace realized last-year state
        menace=[]
        for r in R:
            g=0
            if r.reg=="Bondage": g=3 if rnd.random()<0.5 else 0
            elif r.reg=="Conscription": g=2 if rnd.random()<0.25 else 0
            elif r.reg=="Corvee" or r.short: g=1 if rnd.random()<0.25 else 0
            menace.append(g)
        for r in R:
            nb=[R[(r.i-1)%N],R[(r.i+1)%N]]
            thr=max(menace[n.i] for n in nb)
            if r.walls and thr>0: thr-=1
            # weather
            w=min(1.5,max(0.5,rnd.gauss(1,0.2)))
            bonus=1.3 if (r.S/r.E0>=0.5*(r.P/(util*4*A)) and not r.corr) else 1.0
            food=4*A*r.y*w*bonus
            rho=food/r.P
            r.short = rho<1.0
            reserve="Short" if r.short else "Sufficient"
            hor="Long" if False else "Short"
            want=TABLE[(THREATS[thr],reserve,hor)]
            if ORDER.index(want)>ORDER.index(r.reg):
                r.reg=want; r.calm=0
            else:
                r.calm+=1
                if r.calm>=5: r.reg=want; r.calm=0
            # Work
            snd,sour=r.flows()
            lam=LAM*(3 if r.corr else 1)
            r.S=r.S*(1-lam)+snd; r.Z=r.Z*(1-lam)+sour
            frac=r.Z/(r.S+r.Z)
            if not r.corr and frac>=ONSET: r.corr=True
            elif r.corr and frac<RELEASE: r.corr=False
            r.y = max(0.1,r.y*0.97) if r.corr else min(1.0,r.y*1.01)
            cap=4*A*r.y
            g=max(-0.05,min(0.01,0.5*(4*A*r.y*w/ r.P-1.2)))   # growth toward food ratio 1.2
            r.P=max(2000.0,r.P*(1+g))
            if r.reg in ("Conscription","Bondage"): r.conshist+=1
            else: r.conshist=0
            hist.append((t,r.i,r.reg,round(r.y,3),round(r.P),r.corr,round(frac,3)))
    return R,hist
if __name__=="__main__":
    # baseline: no seed, 2000 years, many seeds
    for walls in (False,True):
        res=[]
        for sd in range(40):
            R,h=run(2000,sd,walls=walls)
            # compulsion realm episodes: conscription/bondage >=25 consecutive years in a realm
            ep=0; cors=0
            by={}
            for t,i,reg,y,P,c,f in h:
                by.setdefault(i,[]).append((reg,c))
            for i,seq in by.items():
                run_len=0; prev=False
                for reg,c in seq:
                    if reg in("Conscription","Bondage"): run_len+=1
                    else:
                        if run_len>=25: ep+=1
                        run_len=0
                if run_len>=25: ep+=1
            cor=sum(1 for t,i,reg,y,P,c,f in h if c)
            tn=sum(1 for t,i,reg,y,P,c,f in h if reg in ("Tenure","Wage"))
            cv=sum(1 for t,i,reg,y,P,c,f in h if reg=="Corvee")
            res.append((ep,cor/len(h),tn/len(h),cv/len(h)))
        print("walls",walls,"episodes per 2000y ring:",st.mean(r[0] for r in res),"corroded share",st.mean(r[1] for r in res),"tenure share",st.mean(r[2] for r in res),"corvee share",st.mean(r[3] for r in res))
