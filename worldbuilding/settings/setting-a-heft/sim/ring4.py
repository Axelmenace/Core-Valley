import os; os.environ["ONSET"]="0.3333333"
import statistics as st
from ring import *
res=[]
for sd in range(60):
    R,h=run(900,sd,walls=True,seedreal=0)
    seq=[x for x in h if x[1]==0]
    # regime end: first t after 0 with reg not in C/B
    end=next(t for t,i,reg,y,P,c,f in seq if reg not in ("Conscription","Bondage") and t>5)
    onset=next((t for t,i,reg,y,P,c,f in seq if c),None)
    ymin=min(x[3] for x in seq); tmin=next(x[0] for x in seq if x[3]==ymin)
    rel=next((t for t,i,reg,y,P,c,f in seq if t>end and not c),None)
    rec=next((t for t,i,reg,y,P,c,f in seq if t>tmin and y>=0.9),None)
    pmin=min(x[4] for x in seq)/seq[0][4]
    pback=next((t for t,i,reg,y,P,c,f in seq if t>tmin and P>=0.8*seq[0][4]),None)
    res.append((end,onset,rel,rec,pmin,pback))
def q(i,sc=1): 
    a=[r[i] for r in res if r[i] is not None]
    return (round(st.median(a),2),round(min(a),2),round(max(a),2),len(a)) if a else None
print("regime end year",q(0)); print("corrosion onset",q(1)); print("release year",q(2)); print("yield>=0.9 year",q(3)); print("min pop ratio",q(4)); print("pop back to 0.8",q(5))
