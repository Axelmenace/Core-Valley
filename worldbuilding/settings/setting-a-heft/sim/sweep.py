"""Witness sweep: recompute each numeric witness claim from the final parameters and assert it.
Run: python3 sweep.py   (exit 0 means every assertion held; prints the table recorded in witnesses.md)"""
import math
ln2=math.log(2)
P=dict(onset=1/3, release=0.30, floor=0.1, corrode=0.03, recover=0.01, corrode_mult=3,
       yield_tended=4, yield_wild=0.04, consent={"Wage":.92,"Tenure":.80,"Corvee":.45,"Conscription":.15,"Bondage":.05},
       days={"Willing":250,"Compelled":330})
out=[]
# S11 (explicated): the Norm is the share of AGENTS who Consent. Consenting Agents work 250 days, Compelled Agents 330.
sound_days=lambda r: P["consent"][r]*250
sour_days=lambda r: (1-P["consent"][r])*330
sour_share=lambda r: sour_days(r)/(sound_days(r)+sour_days(r))
def chk(tag,cond,msg):
    out.append((tag,"PASS" if cond else "FAIL",msg)); assert cond,(tag,msg)

# W9 boundary: Tenure's Sour share sits between release and onset
sour_ten=sour_share("Tenure")
chk("W9",sour_ten<P["onset"],f"Tenure Sour {sour_ten:.3f} < onset 1/3, margin {P['onset']-sour_ten:.3f}")
chk("W9b",sour_ten<P["release"],"Tenure can release a Corroded Place (0.248 < 0.30)")
# Bondage / Conscription / Corvee are above onset
for r in ("Corvee","Conscription","Bondage"):
    chk("W13",sour_share(r)>=P["onset"],f"{r} Sour share of minted Stints {sour_share(r):.3f} >= onset")
shares=[round(100*sour_share(r)) for r in ("Wage","Tenure","Corvee","Conscription","Bondage")]
chk("W13b",shares==[10,25,62,88,96],f"Sour shares of minted Stints by Regime (L4): {shares}")
# Body equilibria (S5, S7)
eq={}
for n,m,t in [("Human",70,1),("Dwarf",90,4),("Elf",70,20),("Wyrm",6000,400)]:
    eq[n]=round(10*m/100*t/ln2)
chk("W11",eq["Elf"]==202 and eq["Human"]==10 and eq["Dwarf"]==52,f"Body equilibria {eq}; Elf-slaying yields {eq['Elf']} Stints < one laborer-year (250 Worker-days)")
chk("W11b",eq["Wyrm"]==346247,"Wyrm Body equilibrium 346,247 Stints")
# Dragon accumulation (S5)
def dragon(S0,years):
    S=S0;B=0.0;lg=ln2/4000;lw=ln2/400
    for y in range(1,years+1):
        inflow=min(0.0005*S,600.0); S=S*(1-lg)-inflow; B=B*(1-lw)+inflow
    return round(B)
d={s:dragon(s,1000) for s in (400_000,1_200_000,6_000_000)}
chk("W4",55000<dragon(400_000,500)<56000 and d[400_000]==62931,f"Dragon Body at 1,000 y on 400k Store {d[400_000]}")
chk("W16",d[6_000_000]<346247,"even on the 6M Gold Store a Wyrm's Body at 1,000 y ({}) stays below the Body equilibrium".format(d[6_000_000]))
# Hold standing (S1,S4,S14)
rate=6000*250*2*0.6; hold=rate*400/ln2*(1-2**(-200/400))
chk("W8",abs(hold-3.042e8)<5e5,f"Hold Standing {hold:.3e} Stints")
cap=1800*P["yield_tended"]
chk("W8b",cap==7200 and 12000>cap,f"Hold feeds {cap} persons on 1,800 ha, holds 12,000: deficit {12000-cap} met by trade (G4)")
# Patron timing (S12)
t10=-400*math.log2(1-1e6/(10*250*400/ln2)) if 1e6<10*250*400/ln2 else None
chk("W5",round(t10)==682 and round(100*250*400/ln2*(1-2**(-90/400)))==2083323,f"Patron: 100 Keepers in stone reach 2.08M at 90 y; 10 Keepers need {round(t10)} y")
chk("W17",round(10*math.log2(10))==33 and round(800*math.log2(10))==2658,"Patron lost after 33 y (timber) or 2,658 y (stone)")
# Drawer-day (S13)
chk("W2",50*0.5==25 and 200*3/25==24,"Drawer-day = 25 Worker-days of Effect; a 200 m3 breach is 24 Drawer-days")
# W10 optimizer: Short-Horizon Sovereign, Threat None, Reserve Sufficient. Reserve is Sound Heft (S15).
per=lambda r,days: sound_days(r)
ten=per("Tenure",250); bon=per("Bondage",330)
chk("W10",ten/bon>10,f"Sound Stints per Worker-year: Tenure {ten:.1f}, Bondage {bon:.1f} (ratio {ten/bon:.1f}); Bondage is dominated for Reserve at every Horizon")
# raw-count comparison, Bondage Yield decays after onset 26 y at 3%/y
def total(reg_days,decay_from,T,sound=1.0):
    s=0
    for t in range(T):
        y=1.0 if t<decay_from else max(P["floor"],(1-P["corrode"])**(t-decay_from))
        s+=reg_days*y
    return s
rawd=lambda r:sound_days(r)+sour_days(r)
raw={T:(total(rawd("Tenure"),10**9,T),total(rawd("Bondage"),26,T)) for T in (20,26,30,65,90)}
cross=next(T for T in range(1,200) if total(rawd("Bondage"),26,T)<total(rawd("Tenure"),10**9,T))
chk("W10b",cross<=65,f"By raw Stints Bondage leads only before year {cross}; beyond it Tenure leads (65 y: Tenure {raw[65][0]:.0f} vs Bondage {raw[65][1]:.0f} Stints per head)")
# W10c: Drawable-equivalent value. A Sound Stint costs 1/50 Vigor-day to Draw, a Sour Stint 1/50+0.2 (S13), so a Sour Stint is worth 1/11 of a Sound one to a non-tolerant Drawer.
sw=(1/50)/(1/50+0.2)
val=lambda r,days: sound_days(r)+sour_days(r)*sw
chk("W10c",abs(sw-1/11)<1e-9 and val("Tenure",250)>4*val("Bondage",330),f"Drawable-equivalent Stints per Worker-year: Tenure {val('Tenure',250):.1f}, Bondage {val('Bondage',330):.1f}; Tenure leads at every Horizon unless the Drawers are Sour-Tolerant (loop F1)")
# W6: residence span of one Corrosion episode against S8's 8-generation minimum (B2 generation lengths)
span=290-26
gens={n:span/g for n,g in (("Human",25),("Dwarf",80),("Elf",200))}
chk("W6",gens["Human"]>=8 and gens["Human"]<20 and gens["Dwarf"]<8 and gens["Elf"]<8,f"Generations of residence in one Corrosion episode ({span} y): Human {gens['Human']:.1f}, Dwarf {gens['Dwarf']:.1f}, Elf {gens['Elf']:.1f} against S8 minimum 8 and Norm 20")
# Wage dominance for Sound (S11,S16 market clause)
chk("W18",sound_days("Wage")>sound_days("Tenure"),"Wage mints more Sound Stints per Worker-year than Tenure; Table never outputs Wage without the market clause (C9)")
# Yield floor (S6/S9)
y=1.0
for t in range(1000): y=max(P["floor"],y*(1-P["corrode"]))
chk("W14",abs(y-0.1)<1e-9 and P["yield_tended"]*y==0.4,"Corroded Place Yield decays to the 0.1 floor: 0.4 persons/ha")
# Release: recovery 1%/y from floor to 0.9 takes
t=0;y=0.1
while y<0.9: y*=1.01; t+=1
chk("W15",200<t<260,f"Yield regains 0.9 from the floor in {t} y at 1%/y compounding")
for r in out: print(*r)
print("ALL PASS; assertions:",len(out))
