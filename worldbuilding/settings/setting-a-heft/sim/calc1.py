import math
ln2=math.log(2)
# Body equilibria
for n,m,t in [("Human",70,1),("Dwarf",90,4),("Elf",70,20),("Wyrm",6000,400)]:
    inflow=10*m/100
    print(n,"inflow",inflow,"equilibrium",round(inflow*t/ln2))
# Dragon accumulation: Wyrm Body (tau 400) on a Gold Store (H=4000) with dense seepage 0.05%/y capped at 600/y
def dragon(S0,years=1500):
    S=S0;B=0.0;lg=ln2/4000;lw=ln2/400
    out={}
    for y in range(1,years+1):
        inflow=min(0.0005*S,600.0)
        S=S*(1-lg)-inflow
        B=B*(1-lw)+inflow
        if y in (250,500,1000,1500): out[y]=(round(S),round(B))
    return out
for S0 in (400_000,1_200_000,6_000_000):
    print("store",S0,dragon(S0))
# Hold: 12000 persons, 6000 workers, 250 days, Skill 2, 60% into Dense (stone/iron, H=400), 200 years
rate=6000*250*2*0.6
H=400
standing=rate*H/ln2*(1-2**(-200/H))
print("Hold standing",f"{standing:.3e}", "minted/yr dense",rate)
# Wall: raising 100,000 m3 at 3 worker-days/m3, Skill 2 => Stints
raise_stints=100_000*3*2
print("castle raising stints",raise_stints,"after 100y",round(raise_stints*2**(-100/400)))
# Patron: Standing from Keepers in a stone Hallow
for k in (10,100):
    rate=k*250
    for t in (90,): 
        print("keepers",k,"stone standing at 90y",round(rate*400/ln2*(1-2**(-90/400))))
    # time to 1e6
    need=1e6/(rate*400/ln2)
    print(" time to 1e6 in stone:", None if need>=1 else round(-400*math.log2(1-need)))
for k in (555,):
    rate=k*250; print("timber keepers",k,"eq standing",round(rate*5/ln2))
# Patron lost: 1e6 -> 1e5 at halved rate
print("lost timber (H=10):",round(10*math.log2(10)),"stone (H=800):",round(800*math.log2(10)))
# Elf slayer profitability: 202 Stints vs laborer-year (250 days)
print("elf body 202 stints = days of laborer", 202)
# Drawer day
print("drawer-day effect worker-days:", 50*0.5)
# breach 200 m3 masonry at 3 worker-days/m3
print("breach worker-days", 200*3, "drawer-days", 200*3/25)
