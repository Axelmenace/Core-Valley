import json, sys
from build import build
from wit import W
LEDGER=[
 dict(id="C1",type="Q",status="closed",outcome="context patch",found_by="W8",
  text="A Dwarf Hold of 12,000 persons holds 1,800 Tended hectares, which feed 7,200 at S9's Norm of 4 persons per Tended hectare: the Hold exceeds its Yield by 4,800 persons.",
  rationale="Candidates in cost order: (a) Parameter, raise the Norm to 7 per hectare (rejected: breaks Calder, Reach and every Place whose Yield S9 already fixes; fails the Retraction Test because the Norm was tuned against nothing else); (b) Substrate, cut the Hold to 7,200 persons (rejected: contradicts B7 and the Hold's Standing Heft, L6); (c) Context, the Hold buys the deficit from the Reach with Stints of Making Heft (S14 sets the Value), which is a trade compact and a Persistent Relation. Chosen: (c). Retraction Test: striking the compact reopens the Q conflict. Fecundity: the compact mints L38 and the Edge G4, neither of which was designed in.",
  context_minted="L38; Relation R24; Edge G4 (S14 covers)", **{"yield":"L38 and G4 (Hold-Reach trade)"}),
 dict(id="C2",type="Q",status="closed",outcome="parameter patch",found_by="W9",
  text="With S6's onset at one quarter, Tenure's Sour share of minted Stints (0.248) sits on the threshold: the ring simulation holds a Tenure Realm Corroded in 91% of Realm-years, contradicting L30 (Tenure is stable).",
  rationale="Parameter patch: onset raised to one third. Margin 0.085 over Tenure's 0.248 (sweep.py W9). Retraction Test: reverting reopens the conflict. Fecundity: the 1/3 onset is what lets Corvée (62%), Conscription (88%) and Bondage (96%) Corrode while Wage and Tenure do not, so L4 states a partition and not a rate."),
 dict(id="C3",type="Q",status="closed",outcome="parameter patch",found_by="W13",
  text="With S6's release at one eighth, then at one sixth, a Corroded Place held under Tenure never releases, because Tenure's own Sour share (0.248) exceeds the release threshold; Blight is permanent and Q12 (can a Corroded Locus recover?) is admitted by S6 but never realized.",
  rationale="Parameter patch: release at three tenths, between Tenure's 0.248 and the onset 1/3, so release and onset bracket Tenure. Long-run ring (60 seeds): release median 292 years after the seeded Bondage Realm's first year (200 to 556), Yield at nine tenths median year 575, population at 0.8 median year 640. Fecundity: release is what makes L34's recovery profile (a Waste recovers in about 260 years after its Regime ends) a derived Lore and not a stipulated one."),
 dict(id="C4",type="Q",status="closed",outcome="parameter patch",found_by="W14",
  text="Corroded Yield decays at 3% a year with no floor: Yield and then population reach zero, and S15's Dominion lapse has no ground left to lapse over.",
  rationale="Parameter patch: floor of one tenth of the Norm, 0.4 persons per hectare (S9), and 1% a year of regain once released (S6). Q27 (can a Corroded Place lose all its Yield?) is closed as Prohibited. Fecundity: yields L42 (the Waste, which feeds 0.4 persons a hectare and is resettled first by Sour-Tolerant populations). The 0.1 floor is reached in about 76 years at 3% compounding (sweep.py W14), and recovery from it to nine tenths takes 221 years (W15)."),
 dict(id="C5",type="Q",status="closed",outcome="explication",found_by="W15",
  text="L34 gave recovery times that the long-run simulation did not reproduce (the original durations were written before the simulation was run).",
  rationale="Explication only: L34 is rewritten from the measured distribution (Corrosion at 24 to 29 years, regime end in a generation and a half, population falling to a thirteenth, release a median 260 years after the regime ends, Yield at nine tenths some 280 years after release). No System changes."),
 dict(id="C6",type="S",status="closed",outcome="scope/priority patch",found_by="W17",
  text="S12 (a Patron halves its Hallow's Dispersal) and S6 (a Corroded Locus Disperses at three times) both govern a Corroded Hallow; neither text says which defeats.",
  rationale="Scope/priority patch: S6 defeats S12 in a Corroded Hallow, and S4 now names both exceptions. Fecundity: a Hallow of Compelled Keepers cannot become a Patron, which mints L40 (Patrons of Compelled Keepers), a Lore the design did not carry."),
 dict(id="C7",type="P",severity="P1",status="accepted",outcome="accepted with rationale",found_by="W11",
  text="Slaying an Elf yields about 202 Stints (the Body equilibrium at Tenure 20), less than a Laborer's 250 Worker-days: an Elf-slayer has a poor motive from Heft alone.",
  rationale="Accepted as a P1: the strain is on in-world motive, not on any System. S7 fixes Body Tenure and S5 fixes Seepage; the figure follows. The consequence is Lore (L10): Elves are not hunted for Heft, and the Wyrm (346,247 Stints at equilibrium) is the only Body worth the hunt."),
 dict(id="C8",type="P",severity="P2",status="closed",outcome="explication",found_by="W2",
  text="A Worker might mint Heft by make-work (moving earth and moving it back).",
  rationale="Explication from S1's Retains clause: only that part of a Change which Retains beyond the Stint mints, so make-work mints nothing. No patch."),
 dict(id="C9",type="S",status="closed",outcome="scope patch",found_by="W18",
  text="S16's Discretion Table never outputs Wage, though S11 defines Wage and the Wage is the Regime a market Place would hold.",
  rationale="Scope patch: S16 gains a clause that in a Place holding a market, under Threat None or Raid and a Sufficient Reserve, the Regime is Wage in place of Tenure. Closes Q28. Fecundity: yields L39 (the Wage) and the Wage's Sound share of 0.90."),
 dict(id="C10",type="S",status="closed",outcome="scope patch",found_by="W5",
  text="S13 is Strict (only an Agent Draws) while S12 says a Patron Spends its Hallow's Standing.",
  rationale="Scope patch: S13 reads 'Only an Agent, or a Patron within its Hallow's bounds (S12), Draws from a Locus', and S12 says a Patron Draws as an Attuned Agent does. Entered in the Debt Register as an ad hoc patch on its first sweep. Promoted to closed when W21 showed the patch yields L41 (Patron preservation), passing the Fecundity Criterion."),
 dict(id="C11",type="S",status="closed",outcome="explication",found_by="W10",
  text="S11 states its Norm as the share of Stints a Regime mints Sound, but L4 and the long-run simulation derive Sour shares (10, 25, 62, 88, 96 percent) from the share of Agents who Consent and the days each works (250 against 330). The two readings differ: Tenure is 0.80 Sound as written, 0.752 as derived.",
  rationale="Explication: the Norm is the Consenting share of Agents, and the Sound share of Stints follows as 250c over 250c plus 330(1-c). S11's text and norm are restated; no parameter moves. L4's Conscription figure is corrected from 85 to 88 percent. sweep.py asserts the five derived shares."),
 dict(id="C12",type="P",severity="P2",status="closed",outcome="explication",found_by="W26",
  text="An optimizer would Draw Sour Stores to avoid minting: why do Sovereigns not Draw the Sour Stores of Corroded Places and Battlefields?",
  rationale="Explication from L20 and S13: a non-tolerant Drawer pays 0.2 Vigor-days per Sour Stint Drawn, which makes a Sour Stint worth one eleventh of a Sound one; only Sour-Tolerant Drawers (S8) Draw Sour Stores at full rate. No patch."),
]
def final(sweep):
    g=build(4)
    g["witnesses"]=[dict(id=i,**{"class":c},exercises=e,edges=ed,outcome=o,**({"ledger":l} if l else {})) for i,c,e,ed,o,l in W]
    g["ledger"]=LEDGER
    g["sweep"]=sweep
    g["recorded"]="2026-12-19"
    return g
if __name__=="__main__":
    out=sys.argv[1]
    json.dump(final({"last_new_conflicts":0,"fixed_point_sweeps":2}),open(out,"w"),indent=1,ensure_ascii=False)
