# Witness sweep

Every witness re-derives the claims of the Systems it exercises from those Systems' own parameters (`tools/sweep.py`). A witness is `clean` if no conflict arises, or `conflict` with the Ledger entry it opened. The final graph records the last sweep. Earlier sweeps are in the log.

## Sweep log

| Sweep | Graph | Witnesses | Seed | Draws | New conflicts |
|---|---|---|---|---|---|
| 1 | r3 | 19 | 7 | 200,000 | C13, C14, C15, C16, C17, C18, C19, C20 |
| 2 | r4 | 25 | 11 | 200,000 | C21, C22, C23 |
| 3 | r5 | 25 | 19 | 300,000 | none |
| 4 | r5 | 25 | 29 | 400,000 | none |
| 5 | r5 | 27 | 37 | 300,000 | C24, C25 |
| 6 | r6 | 27 | 41 | 300,000 | none |
| 7 | r6 | 27 | 53 | 500,000 | none |
| 8 | r6 | 28 | 61 | 300,000 | C26 |
| 9 | r7 | 28 | 67 | 300,000 | none |
| 10 | r7 | 28 | 71 | 500,000 | none |

Sweeps 6 and 7 are two consecutive sweeps with no new conflict over all 27 witnesses, with fresh Monte Carlo seeds. Sweeps 3 and 4 had already found none over W1 to W25, before W26 and W27 were written for the attempt at C4; they are recorded but not counted.

## Coverage

### W1 · boundary · clean

A Dwarf at the surface, in a delve, and in a Great Conjunction year.

Exercises S1, S2, S3, S4, S19.

- Dwarf: Region 1.65, d 0.20 (no Discord, below 1/3), Temperance 0.80, Tolerance 2400.
- At the surface (Region 2.5): displacement 0.85 Region, 8.5 grains a day; with the Heavens 8.79; broken in 273 days.
- In a delve (at Place): Heavens 0.286 a day ordinary against shed 1.0: net -0.714; in a conjunction year 2.000 against 1.0: net +1.000, 365 grains over the year.
- A Dwarf already bearing more than 2035 grains breaks in the year: the old and sick are carried off (L6).

### W2 · boundary · clean

An Elf and a Dwarf at a league, at half a league and at touch; an Elf in a delve.

Exercises S1, S2, S3, S19.

- Elf: Region 3.15, d 0.15, Tolerance 2550. Most abundant Elements: Elf Air, Dwarf Earth: opposed, so they bear Discord of one another within a league.
- Contact accrual each: at 1.0 league 0.0, at 0.5 league 5.0, at touch 10.0 grains a day (S19).
- B2 and L4: no Elven wood within a league of a Dwarven Hold, so the least separation gives 0.0: the boundary is exact and Kindreds do not strain one another at home.
- An Elf in a delve (Region 1.65 against 3.15): 15.0 grains a day, broken in 170 days; as a guest in a Hold, touching the Dwarves: 25.0 a day, 102 days; the Dwarf host: 10.0 a day, 240 days.

### W3 · long-run · clean

Men, Dwarves and Elves at Place across a lifetime of ordinary years and Great Conjunctions.

Exercises S2, S3, S4, S6, S19.

- Men: Tolerance 3000; Heavens 0.286 a day ordinary, 0.286 in a conjunction year; net of shed 1.0: -0.714 and -0.714.
- Dwarves: Tolerance 2400; Heavens 0.286 a day ordinary, 2.000 in a conjunction year; net of shed 1.0: -0.714 and +1.000.
- Elves: Tolerance 2550; Heavens 0.857 a day ordinary, 2.571 in a conjunction year; net of shed 1.0: -0.143 and +1.571.

### W4 · extremal · clean

A wyrm without a hoard, on gold, on lead; the hoardless one in five.

Exercises S2, S3, S4, S7, S19; Edges G5.

- Wyrm: Region 2.10, d 0.50 (Discord), Temperance 0.50, Tolerance 1500; most abundant Elements Earth and Air tie.
- Accrual 16.67 from Discord and 0.14 net from the Heavens: 16.81 a day. Without relief: 89 days.
- Relief by gold (one grain a day per twenty kilograms, S7): 336 kg ordinary; by lead (a tenth): 3.4 tonnes; by silver (a half): 672 kg.
- About one wyrm in five keeps no hoard and feeds instead, a tenth of its mass a week: a ten tonne wyrm takes a tonne of flesh a week.
- A Wyrmhold (G5) is the mere with a wyrm upon its hoard: who takes the hoard breaks the wyrm in about ninety days; who takes the wyrm takes the hoard.

### W5 · long-run · clean

Five wyrms and the gold of the Reach across the twenty year cycle.

Exercises S2, S4, S7, S12, S19.

- Gold factor on relief: ordinary 1.071 (Sun doubles one day in seven, Saturn halves one day in seven); in a conjunction year 0.571, since Saturn is ascendant every day and only the Sun's day restores it.
- Accrual in a conjunction year: 20.24 a day; the hoard needed: 314 kg ordinary, 708 kg in a conjunction year.
- Hoard held by each wyrm in this graph: 800 kg; five wyrms: 4.00 tonnes of the 16 tonnes of the Reach (25.0%).
- Each wyrm survives the conjunction year with margin 92 kg; the five hold 4.0 tonnes, which B8 allots.

### W6 · standard · clean

Elf and Man, Dwarf and Man, Dwarf and Elf: the seventh-part variation.

Exercises S2, S3, S6, S7, S19.

- elf x man: mean d 0.325, Region 2.82; P(Discord) 0.150; mean accrual among the Discordant 0.80 a day; gold for relief 16 kg (500000 draws, seed 71).
- dwarf x man: mean d 0.350, Region 2.07; P(Discord) 0.789; mean accrual among the Discordant 2.23 a day; gold for relief 45 kg (500000 draws, seed 71).
- dwarf x elf: mean d 0.375, Region 2.40; P(Discord) 0.984; mean accrual among the Discordant 4.25 a day; gold for relief 85 kg (500000 draws, seed 71).
- man x man: mean d 0.500, Region 2.50; P(Discord) 0.000; mean accrual among the Discordant 0.00 a day; gold for relief 0 kg (500000 draws, seed 71).
- dwarf x dwarf: mean d 0.200, Region 1.65; P(Discord) 0.000; mean accrual among the Discordant 0.00 a day; gold for relief 0 kg (500000 draws, seed 71).
- elf x elf: mean d 0.150, Region 3.15; P(Discord) 0.000; mean accrual among the Discordant 0.00 a day; gold for relief 0 kg (500000 draws, seed 71).

### W7 · standard · clean

An Elf wizard and a Man wizard: Tithe, ascendant days, Regimen.

Exercises S2, S4, S6, S8, S9.

- Man wizard without Dignity: Tolerance 3000. Great workings (300 grains) to break: 10 ordinary, 15 on an ascendant day of the Quality (a third less); mighty (1000): 3 ordinary, 5 ascendant.
- Elf wizard without Dignity: Tolerance 2550. Great workings (300 grains) to break: 9 ordinary, 13 on an ascendant day of the Quality (a third less); mighty (1000): 3 ordinary, 4 ascendant.
- Regimen restores 5 grains a day in place of 1: a great working is restored in 60 days, a mighty one in 200. Workings answering Fire draw Choler (the Elf is choleric), Air draws Blood.

### W8 · optimizer · clean

The wizard who works the Likeness of a king, a count and a baron.

Exercises S5, S8, S9, S10, S12.

- S9 acts through Correspondence of any Likeness; S10 refuses compulsion of a thing of higher Station than the worker, so a wizard of Station s compels things of Station at most s.
- A wizard of no Dignity compels only the Dignityless: beasts, commoners, matter. A wizard Raised to 10 Marks compels a baron (10) and a knight (2), not a count (40); of 2 Marks, a knight, not a baron (L47, L48).
- What the wizard may do instead is entreat: a king may be entreated and his answer is his own (S10); the Intelligences answer by the Table of S5 and never raise Station.
- Raising is by Rite (S11) from Dignity that exists (S12): the free Dignity of Aldmere is 40 Marks, which raises 4 barons' worth or 20 knights' worth.

### W9 · optimizer · conflict (C16)

A coalition of lords surrenders Marks to Raise a wizard above the Lion Seat.

Exercises S10, S11, S12, S17, S18, S19, S2.

- To compel the king a wizard needs Station above the Lion Seat's 500: 501 Marks. Free Marks: 40. The rest must come from Seats by Grant (S12), each grantor lowered by what is given.
- 51 barons granting 10 Marks each: each is short 10 Marks, accruing 0.10 a day against Tolerance 3,010: 82 years; the Strain is trivial. A Duke granting 150 is short 150: 1.5 a day, 5.8 years: the Strain, not the law, deters Dukes.
- The Reach of each granting Seat falls with its Dignity (S15): the Land of the surrendered Marks leaves every Seat's Echo and gains nothing.
- Nothing in S10 to S19 forbids the coalition: it is a licensed path. L49 says the free Marks bound a Raised wizard to twenty of knightly Station or four of baronial Station "and no more": that is false of the Systems.
- L49 as patched states the bound correctly: free Marks raise without lowering a Seat; beyond them each Mark is paid by a Seat short by it. The coalition path itself remains a licensed P1 strain (C16, accepted): its price is the grantors' Station and the Land's Reach, which the Realm bears.

### W10 · standard · clean

Corin and Bran: the Lion Seat from Year -31 to Year -22.

Exercises S2, S7, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20.

- The Call (S14): the eldest living child who bears no Discord. Corin, eldest, bears Discord (his mother's Elven blood: d 0.341, accruing 0.77 a day, a draw of the 15 in 100 of L38), so the Call falls on Bran.
- S13 and S11: the Call does not seat; a Rite does. Corin has the Dukes Seat him by a Rite forced upon them, and a forced Rite binds (S11): Corin holds the Lion Seat, bears Strain as one whom no Call favours.
- S19: an Unfit holder accrues 1 grain a day per 100 Marks that attend the Seat: 5 a day, not shed; Corin's Tolerance 2477; with the Seat's Strain alone he breaks in 430 days (about two years).
- S17 with B9: he assigns the Strain of the Seat to 300 bound retainers: 10 grains a day over 300, 0.033 a day each, 110 grains in nine years of a Tolerance of 3,000. His own Discord is not the Seat's Strain and is not assignable: 0.77 a day against 2477, so he breaks of it in 8.9 years unless relieved by 15 kg of gold: N1 has him die in the ninth year, at the licensed bound.
- S15 and S20: the Echo follows the Seat's Strain whoever bears it; the Land within the Reach (500 square leagues, radius 12.6 leagues) bears dearth for as long as the Seat is so held.
- S16: Echo unbroken ten years Unhallows the Land: nine years is below the line, 1,500 Marks stay with Aldmere; the Seat passes at Corin's death to Bran with its Dignity, and the passing is no Grant (S18), so S12's sum is unmoved.
- S7 with L80 (C26): relief of his Discord needs 15 kg of gold laid against him, 27 kg in the conjunction of Year -23. The gold of Aldmere lay in the vaults of the Dukes, whom he had forced to Seat him, and they gave him none (N1 as patched): no Rite, Dignity or Seat relieves Discord (S19), so the Discord is unrelieved and he breaks of it, as N1 has it.

### W11 · optimizer · clean

An Unfit holder who yields the Seat for a day in the ninth year.

Exercises S11, S13, S14, S15, S16, S17, S20.

- S16 as patched: Land that bears Echo ten years in any twelve is Unhallowed.
- A day's yielding to a Fit holder leaves 11 years 364 days of Echo in a twelve-year window: Unhallowed. To keep the Land, the Unfit must yield two full years in every twelve: the Fit holder holds the Seat two years, free of Strain; the Unfit then needs a forced Rite again and another Levy.

### W12 · optimizer · conflict (C19)

A regent seats a Fit puppet, and slays the nearer claimants.

Exercises S11, S12, S13, S14, S15, S18.

- The Fit holder bears no Strain and the Land no Echo; the regent holds no Seat, so no Seat-Dignity: his personal Dignity is nil, and by S10 he compels nothing above the Dignityless.
- If the puppet dies the Seat is vacant (S13); the Call falls on the nearest living claimant (S14). The regent may slay every claimant nearer than himself; if he is of the Line, the Call falls on him, he takes the Seat by Rite, and he is Fit: no Strain, no Echo.
- The Seat-Dignity passes with the Seat (S18) and no Grant moves; S12 holds.
- This is the System as written: Fitness is nearness of Complexion, not virtue. The path is licensed, costs the Realm a Vacancy of a season each time (S13, S15), and is bounded by the supply of claimants and the seven-year Dissolution (S16). It is a P1 strain, not a conflict: the Systems never claimed that the Fit are good.

### W13 · standard · clean

Maldred of Tormar: thirty years, the Waste and the Host.

Exercises S2, S13, S14, S15, S16, S17, S19, S20; Edges G1, G2.

- Maldred, not Fit, holds a Seat attending 150 Marks: accrues 1.5 a day against 3150: broken in 5.75 years unassigned; he has held thirty (B6).
- S17: assigned to bound retainers, doubled: 32850 grains over thirty years; each of Tolerance 3,000: no fewer than 11 retainers (L72); more if any is to outlast the thirty years with margin.
- S15 and S20: the Echo follows the Seat's Strain; unbroken thirty years, the Land within the 150 square leagues of the Reach is Unhallowed at year ten (S16): the Waste of Tormar (G1), 450 Marks of Tormar's 1,200.
- The Waste yields nothing; the bound retainers (the Host) bear Strain and cannot be released without the Strain falling back on the Seat (S17): they eat by raiding the marches of Aldmere (G2).
- S16 as patched: the 450 Marks leave every Seat of Tormar in proportion, 37.5% of each Seat-Dignity, and its Station and Reach with it: the Seats hold 750, the Realm holds 750.

### W14 · standard · clean

A free company Founds a marcher Realm upon the Waste; the smallest Founding.

Exercises S11, S12, S13, S16, S18, S21; Edges G6.

- S21: a Founder who holds no Seat swears witnesses; Land is Hallowed a square league per sworn witness. A company of 150 Hallows 150 square leagues: S16 gives 3 Marks a league, 450 Marks; the Founder holds the Seat of the Realm so Founded.
- S18: the Dignity of the Seat so Founded attends it; any Seats beneath are Raised by Rite out of the 450 (S11, S12); the sum stays 450 while the Land stands.
- Smallest Founding: one sworn witness, one square league, 3 Marks, a Seat of 2 Marks and 1 free: a knight's holding. Merging into Aldmere (S16): 4,800 + 450 = 5,250 Marks; the Lion Seat (500) remains the Seat of the Realm.

### W15 · standard · clean

The Choir of Saturn on the day of Saturn: entreaty, Tithe and the Levy of novices.

Exercises S4, S5, S8, S10, S17; Edges G4.

- S5 Table: an entreaty of the Wanderer's Quality, on its ascendant day, with the petitioner's Strain under half his Tolerance, is granted in full; over half, in part; not ascendant, in part one entreaty in three; not of its Quality or seeking a rise of Station, denied.
- S4: Saturn is ascendant one day in seven, and every day of a Great Conjunction year. S10: an entreaty compels nothing, so a king may be entreated (his answer his own); S5 makes the Intelligences' answer independent of the petitioner's Station.
- S8 and S17: a great working of the Choir costs 300 grains, 200 on the ascendant day; assigned by Levy to a novice bound by Rite, who bears it doubled: 400 grains of a Tolerance of 3,000, restored by Regimen at 5 a day in 80 days.
- Hence a Choir is an order of those who hold no Seat, keep Regimen, entreat on the ascendant day, and carry the Tithe by Levy: G4.

### W16 · long-run · clean

The Vael Line across twenty-four successions.

Exercises S6, S11, S12, S13, S14, S16, S18, S22; Edges G3.

- Twenty-four successions in six hundred years at twenty-five a generation. S14: no child of the late holder lives in about one succession in twenty: expected 1.2 such successions; probability of none 29.2%, of at least one 70.8%.
- In each such succession the Seat is vacant (S13) until the claimant nearest in Complexion takes it by Rite: that claimant is Fit and bears no Strain, so takes at once; Dissolution (S16, seven years) needs that no claimant takes for seven years, which the Fit have no reason to forgo.
- L14 (the Vael Line held the Seat without lapse of the Realm) is Elected, and lies in the licensed space: it is neither forced nor excluded. The collateral Line is still the Vael Line by Descent.
- Cadets (S6, S18): about two per holder; the Ducal cadet is 150 Marks short and accrues 1.5 a day (not shed, S19): broken in 5.75 years unless Renounced (S11): the supply of free companies and Choirs (G3, G4).
- S14 as patched: the Call passes over the eldest only if the eldest bears Discord. Men by Men: never (W6, 0 in 200,000 draws). Man by Elf: 15 in 100 (a younger child is called when the eldest bears it). Man by Dwarf: 79 in 100, and the younger child usually bears it too, so the Call falls on the eldest who does not. The frequency in Aldmere is the frequency of such marriages: Open (Q34).

### W17 · magnitude · clean

The Dignity, the Reach and the gold of Aldmere.

Exercises S7, S12, S15, S16, S18, S22.

- Dignity: 3 Marks a square league over 1,600 leagues = 4,800 (S16); Seats 4760; free 40; sum 4800 (S12, S18).
- Reach (S15): a league per Mark. The sum of Reach is 4760 square leagues over 1,600: 2.975 Seats cover each league on average, which is 3 less the free 40 Marks, as S15 and S16 give by identity.
- By tier: Lion 500 leagues (31%); Ducal 900 leagues (56%); Comital 960 leagues (60%); Baronial 1200 leagues (75%); Knightly 1200 leagues (75%). Each tier covers at most the Realm once, and an Echo of the Lion Seat reaches a third of Aldmere.
- Gold: 16000 kg in the Reach (B8): 4 t in Aldmere, 8 t in Dwarven vaults, 4.00 t in wyrm hoards; sum 16.00 t.
- Wyrm hoards needed for a conjunction year: 708 kg each, 3.54 t; held 4.00 t.

### W18 · boundary · clean

A vacant Ducal Seat at six years and at seven; a vacant Lion Seat at seven.

Exercises S13, S15, S16, S22.

- S22: a minor Seat vacant seven years lapses and its Dignity moves free to the Seat of the Realm; S16: the vacant Seat of the Realm is Dissolved at seven with the Realm.
- The Echo of Vacancy for a Ducal Seat covers 150 square leagues for at most seven years: below the ten years of Unhallowing (S16), so Vacancy alone never Unhallows: the thresholds 7 and 10 stand in the order 7 < 10 which this witness requires.
- At six years 364 days the Seat is vacant and the Echo falls; at seven it lapses and the Echo ends with the Seat. A Lion Seat vacant seven years takes the Realm with it: 4,800 Marks leave, which the thresholds make unreachable in practice (L62).

### W19 · standard · conflict (C6)

The cadets: Strain of Place by Seat and the Renunciation.

Exercises S2, S6, S11, S12, S19.

- Lion cadet: 500 Marks short, 5.0 a day, Tolerance 3,000 (no Dignity), broken in 1.6 years.
- Ducal cadet: 150 Marks short, 1.5 a day, Tolerance 3,000 (no Dignity), broken in 5.5 years.
- Comital cadet: 40 Marks short, 0.4 a day, Tolerance 3,000 (no Dignity), broken in 20.5 years.
- Baronial cadet: 10 Marks short, 0.1 a day, Tolerance 3,000 (no Dignity), broken in 82.2 years.
- Knightly cadet: 2 Marks short, 0.02 a day, Tolerance 3,000 (no Dignity), broken in never in a lifetime.
- Renunciation by Rite (S11) lowers Place to the Commons and ends the shortfall: cost is the loss of Station, not Strain. A cadet may keep Place at 5.75 years of life: P1 strain accepted (C6).

### W20 · standard · clean

A wyrm in the Echo of Corin's nine years, through the Great Conjunction of Year -23 and the Call on Bran.

Exercises S2, S3, S7, S13, S14, S15, S19, S20.

- S15 as patched: Echo is measured in grains a day, equal to the Strain borne in the Seat's name at the Seat (S20 with S19: 5 a day for an Unfit Lion holder) and falling linearly to nil at the edge of the Reach, radius 12.6 leagues; beasts bear it as Strain; the harvest falls by five in a hundred for each grain.
- A wyrm of 800 kg: relief 42.9 a day ordinary against accrual 16.81: margin 26.0; in a conjunction year relief 22.9 against 20.24: margin 2.6.
- An Echo above 2.6 grains a day, within 6.0 leagues of the Seat, breaks a wyrm in a conjunction year: Year -23 lies inside N1 (Years -31 to -22), so a wyrm lairing within six leagues of the Lion Seat died in it; one beyond did not. Where the five wyrms lie is Open (Q25 family).
- The harvest at the Seat falls by 25 in a hundred, and at six leagues by 13: dearth, not famine (L10, N1).
- At Corin's death the Call has fallen on Bran, the eldest who bears no Discord (S14); he takes the Seat by Rite, is Fit, and the Echo ends (S13, S15).

### W21 · boundary · clean

An Unfit Ducal holder with a Levy dies in the fourth year; the Seat stands vacant until it lapses.

Exercises S13, S15, S16, S17, S20, S22.

- An Unfit Ducal holder (150 Marks) bears 1.5 grains a day; he assigns it to bound retainers (S17), and the Echo follows the Seat's Strain, not the bearers (S20): four years of Echo on the 150 square leagues of the Reach.
- He dies: the Levy ends with the assignor (S17) and the Seat's Strain falls to the Seat: it is vacant, and the Echo of Vacancy continues (S13, S15). The Call is on his heir, who takes the Rite at once or does not.
- If no claimant takes it, the Seat lapses at seven years (S22): four plus seven is eleven years of Echo in a twelve-year window: the Land is Unhallowed at the tenth year (S16), before the lapse: 450 Marks leave the Realm, shared by every Seat in proportion. The thresholds 7 and 10 do not by themselves prevent Unhallowing; they prevent Vacancy alone from causing it.
- This is a licensed outcome, not a conflict: the heir who forgoes a Seat that is Fit for him bears the Realm's Unhallowing, which F5 and F1 price.

### W22 · boundary · clean

The Founder of a marcher Realm, his Seat, his heir, and a lapsed Seat.

Exercises S11, S12, S13, S14, S15, S16, S18, S21, S22; Edges G6.

- S21 as patched: the Founder, whom the Founding calls, is Fit: he bears no Strain and the Realm no Echo.
- At his death S14 gives the Call to the eldest living child who bears no Discord; a Seat of the Realm so Founded has the Dignity the Founding gave it (S16, three Marks the league), which passes with it (S18).
- A minor Seat of the new Realm, vacant seven years, lapses (S22) and its Dignity moves free to the Seat of the Realm; if the Seat of the Realm is itself vacant the Dignity lies in it, free, and goes with the Realm if it is Dissolved at seven years (S16).

### W23 · standard · clean

A Raised wizard of ten Marks in a Realm whose Seats lose three eighths and then gain free Marks.

Exercises S10, S11, S12, S16, S18, S22.

- Tormar after the Waste: every Seat falls to 62.5% of its Dignity (S16, C20): a baron's Seat of 10 Marks to 6.25, a count's 40 to 25, a knight's 2 to 1.25, the Seat of 150 to 93.75.
- A wizard Raised to ten Marks holds personal Dignity, not a Seat's: it does not fall (S18, S16 names Seats). By S10 he compels things of Station at most ten: after the loss he compels the Seats of barons (6.25) and knights, and still not counts (25): the Realm's loss of Dignity raises the share of the Seats a given wizard compels.
- A Seat that lapses (S22) gives its Dignity free to the Seat of the Realm, which may Raise by Rite (S11) from it: a lapsed Ducal Seat frees 150 Marks, which raises a wizard to a Duke's Station and no more; the Seats do not gain.
- The sum: 4,800 - 450 + 0 = the Realm's Dignity while its Land stands (S12): a Raising and a lapse move Marks and do not make them.

### W24 · standard · clean

An Elf, a Dwarf and a Man entreat on the days of the Wanderers.

Exercises S2, S3, S4, S5.

- Elf: Tolerance 2550, half 1275; entreating Jupiter (Quality of the Elf's answering Element), on Jupiter's day: granted in full while the Strain is under 1275, in part above it; on another day, in part one entreaty in three; a rise of Station, denied.
- Dwarf: Tolerance 2400, half 1200; entreating Saturn (Quality of the Dwarf's answering Element), on Saturn's day: granted in full while the Strain is under 1200, in part above it; on another day, in part one entreaty in three; a rise of Station, denied.
- Man: Tolerance 3000, half 1500; entreating Sun (Quality of the Man's answering Element), on Sun's day: granted in full while the Strain is under 1500, in part above it; on another day, in part one entreaty in three; a rise of Station, denied.
- The answer to a petitioner depends on his Strain through his Tolerance, which depends on his Complexion through his Discord measure (S3): an Elf of d 0.15 has Tolerance 2,550; the same Elf at touch of a Dwarf has Strain that moves him under half sooner than a Man.
- The Intelligences' answers are neither mercy nor wrath: the Table is the same for a king and a beggar (L35).

### W25 · optimizer · clean

A wizard assigns the Tithe of a mighty working to bound apprentices.

Exercises S2, S8, S9, S10, S17.

- S9: the worker pays for the working from his own Humours. S8: a working draws the Tithe from the worker. S17: a worker may assign the Tithe to a being of lower Station bound by Rite, who bears it doubled.
- A mighty working costs 1,000 grains, 667 on an ascendant day of its Quality. Assigned to bound apprentices, each of Tolerance 3,000 bears it doubled: 2,000 for a single apprentice, so ten apprentices bear 200 each: a wizard works a mighty working every day for a decade at no cost to himself.
- S10 still bounds the target by the worker's Station, not by his Tithe: the Levy buys quantity, not rank.
- The effect on the Realm: a Choir or a wizard keeps ten novices bound by Rite; the cost is in novices' Regimen (5 grains a day against 200 grains: forty days each).

### W26 · standard · clean

A free company Founds upon the Waste of Tormar while Maldred still holds the Seat.

Exercises S2, S13, S15, S16, S17, S19, S20, S21; Edges G6.

- The Waste (G1) is the 150 square leagues of the Reach of the Seat of Tormar: radius 6.9 leagues. Maldred is not Fit, accrues 1.5 a day, and assigns it by Levy; by S20 the Echo of the Seat follows the Strain of the Seat whoever bears it, so Echo of 1.5 grains a day at the centre still falls on the Waste.
- S21: a company of 150 sworn witnesses Hallows 150 square leagues, and S16 gives them 450 Marks; their Founder holds the Seat and, being called by the Founding, is Fit: he bears no Strain and his Seat echoes nothing.
- The Land, however, lies within another Seat's Reach and bears that Seat's Echo: harvest down 7.5% at the centre, beasts bearing up to 1.5 grains a day.
- S16 as patched: the count of Echo begins afresh when Land is Hallowed. The new Realm holds its 450 Marks for ten years of Echo, and keeps the Land if the Echo ends within them (Maldred broken or released, S17; or the Seat of Tormar called to a Fit holder, S13, S14).
- The marcher Realm is therefore a Realm under a clock of ten years set by another Realm's Unfit Seat: a structural fact, with no plot in it.

### W27 · optimizer · clean

A wizard of no Dignity compels the heir of the Lion Seat to forbear; a Raised wizard compels Grants.

Exercises S2, S9, S10, S11, S12, S13, S14, S16, S17, S18, S21, S22.

- (a) S12: Dignity fixes Station, and an heir holds no Dignity until he takes the Seat: his Station is nil. S10 forbids compulsion of a thing of higher Station than the worker, so a wizard of no Dignity compels an heir. The Call falls on the nearest claimant (S14); if that claimant is compelled to forbear the Rite, the Seat stands vacant (S13).
- The Tithe of a minor working a day for seven years is 25,550 grains: assigned by Levy to bound apprentices (S17, doubled): 51,100 grains over Tolerances of 3,000, no fewer than 18 apprentices. At seven years the Lion Seat is Dissolved with Aldmere (S16): 4,800 Marks leave; by S22 a vacant minor Seat lapses likewise.
- (b) A wizard Raised to ten Marks compels barons (Station ten): a forced Rite binds (S11), so he has each baron Grant ten Marks: his Station 20, 30, 40: he compels counts, who Grant forty each; by about fourteen such Grants he holds 501 and compels the king. Every Grant is conserved (S12), each grantor short by what he gave and bearing 0.1 a day or less: a compelled climb to the whole Realm's Dignity with no willing lord.
- (c) A working on the Likeness of Land or of a Seat moves nothing else: S21 (strict) Hallows only by Founding, S16 Unhallows only by Echo, S18 and S11 (strict) move Dignity and Place only by Rite or the Call, S22 lapses a Seat only by vacancy. The Art reaches Realms only through compelled Rites and compelled forbearance.
- S10 as patched: no working compels or forbids a Rite, or the taking of a Seat by one on whom the Call falls. (a) and (b) are closed; the willing coalition of W9 (C16) remains.

### W28 · optimizer · conflict (C27)

A Discordant holder seated by a forced Rite, and a Discordant Founder: what gold does and what the Rite and the Founding do not.

Exercises S2, S7, S11, S12, S16, S17, S19, S21.

- (a) A holder seated by a forced Rite (S11) who bears Discord: Corin, d 0.341, accrues 0.77 a day, not shed (S19), Tolerance 2477 with the 500 Marks of the Lion Seat (S2). S7: gold sheds one grain a day for each twenty kilograms laid against the being: 15 kg relieves him wholly in an ordinary year, 27 kg in a Great Conjunction year, against four tonnes of gold in the coin and plate of Aldmere (B8): about 149 times what he needs in the worst year.
- The Seat does not relieve its holder's Discord, for the Dignity that attends the Seat raises Tolerance (S2) and is no Relief (S19), and S17 assigns the Strain of the Seat, not the holder's own Discord (W10). An optimizing holder, Seated by force, therefore takes sixteen kilograms of gold and lives past the tenth year of Echo, or the Land is Unhallowed (S16, C7).
- N1 as patched (C26): the gold lay in the ducal vaults and the Dukes withheld it from the king they had been forced to Seat. S7 and S11 then co-apply as N1 states; that no System decides what a king may take of a lord's gold is the residual P1 of C27, accepted.
- (b) A Discordant Founder: a child of Dwarf and Elf, mean Complexion Earth 0.375, Water 0.100, Air 0.275, Fire 0.250, d 0.375, accruing 4.17 a day, Tolerance 1875: broken in 450 days unfounded.
- S21: a company of 150 sworn witnesses Hallows 150 square leagues and S16 gives 450 Marks; the Founder holds the Seat of the Realm and is Fit, so the Seat adds no Strain (S13, S19). The Dignity he holds raises his Tolerance to 2325 (S2): broken in 558 days. The Founding is no Relief (S19): it buys 108 days, and each further witness three Marks, 0.72 of a day.
- S7: gold relieves him, 83 kg in an ordinary year, 146 kg in a conjunction year, against eight tonnes in Dwarven vaults and four in Aldmere (B8). A Discordant Founder is thus viable only on gold, and the Founding changes his life by months and not by years: S7 with S21 co-apply, and the Rite of the Founding (S11) conditions neither the Discord nor its Relief.
