"""Witness sweep for Setting C (Degree). Each witness re-derives the claims of the Systems it exercises
from the Systems' own parameters. P holds the parameters as the graph states them; a patch flips them.
Returns a list of witness records; nothing here is a verdict until the record is read."""
import random, math, itertools

REG = dict(E=1, W=2, A=3, F=4)
WAND = ['Saturn', 'Jupiter', 'Mars', 'Sun', 'Venus', 'Mercury', 'Moon']
QUAL = {'Saturn': 'E', 'Jupiter': 'A', 'Mars': 'F', 'Moon': 'W', 'Sun': 'T', 'Venus': 'WA', 'Mercury': 'WA'}

def C(e, w, a, f): return dict(E=e, W=w, A=a, F=f)
KIND = {'man': C(.25, .25, .25, .25), 'dwarf': C(.65, .15, .10, .10), 'elf': C(.10, .05, .45, .40), 'wyrm': C(.45, .05, .45, .05)}

def region(c): return sum(c[k] * REG[k] for k in c)
def dmeasure(c): return min(c['F'], c['W']) + min(c['A'], c['E'])
def temperate(c): return all(abs(v - .25) <= .1 + 1e-9 for v in c.values())
def discord(c): return (not temperate(c)) and dmeasure(c) >= 1 / 3 - 1e-12
def accrual_discord(c): return max(0.0, (dmeasure(c) - 1 / 3) * 100) if discord(c) else 0.0
def temperance(c): return 1.0 if temperate(c) else 1 - dmeasure(c)
def tolerance(c, marks=0): return 3000 * temperance(c) + marks
def mean(a, b): return {k: (a[k] + b[k]) / 2 for k in a}
def norm(c):
    s = sum(c.values()); return {k: v / s for k, v in c.items()}
def vary(c, rnd): return norm({k: v * (1 + rnd.uniform(-1 / 7, 1 / 7)) for k, v in c.items()})

def answers(c, w):
    q = QUAL[w]
    if temperate(c): return q == 'T'
    top = max(c.values()); tops = [k for k, v in c.items() if abs(v - top) < 1e-9]
    return q != 'T' and any(t in q for t in tops)

def heavenly(c, conj, bg_all):
    """Average grains a day accrued from the ascendant Wanderers over a year."""
    tot = 0
    for day in range(7):
        asc = {WAND[day]} | ({'Saturn', 'Jupiter'} if conj else set())
        for w in asc:
            tot += (1 if bg_all else 0) + (2 if answers(c, w) else 0)
    return tot / 7

def gold_factor(conj):
    """Mean factor on gold's relief: Sun ascendant doubles, Saturn ascendant halves."""
    f = 0
    for day in range(7):
        asc = {WAND[day]} | ({'Saturn', 'Jupiter'} if conj else set())
        x = 1.0
        if 'Sun' in asc: x *= 2
        if 'Saturn' in asc: x *= .5
        f += x
    return f / 7

def W(id, cls, ex, title, edges=None):
    return dict(id=id, cls=cls, exercises=ex, edges=edges or [], title=title, lines=[], outcome='clean', conflict=None)

def fail(w, key, why):
    w['outcome'] = 'conflict'; w['conflict'] = key; w['lines'].append('FINDING: ' + why)

def sweep(P, seed=7, N=100000, upto=99):
    P = {**dict(echo_quantified=True, founder_fit=True, s9_levy=True, hallow_resets_count=True, rite_beyond_art=True, c26_patched=False), **P}
    out = []
    rnd = random.Random(seed)
    man, dwarf, elf, wyrm = (KIND[k] for k in ('man', 'dwarf', 'elf', 'wyrm'))
    sh = P['shed']; bg = P['bg_all']

    # W1 boundary: the Dwarf at the surface, in a delve, and in a Great Conjunction year
    w = W('W1', 'boundary', ['S1', 'S2', 'S3', 'S4', 'S19'], 'A Dwarf at the surface, in a delve, and in a Great Conjunction year')
    tol = tolerance(dwarf); disp = abs(2.5 - region(dwarf)) * 10
    h0, h1 = heavenly(dwarf, False, bg), heavenly(dwarf, True, bg)
    w['lines'] += [f'Dwarf: Region {region(dwarf):.2f}, d {dmeasure(dwarf):.2f} (no Discord, below 1/3), Temperance {temperance(dwarf):.2f}, Tolerance {tol:.0f}.',
                   f'At the surface (Region 2.5): displacement {2.5 - region(dwarf):.2f} Region, {disp:.1f} grains a day; with the Heavens {disp + h0:.2f}; broken in {tol / (disp + h0):.0f} days.',
                   f'In a delve (at Place): Heavens {h0:.3f} a day ordinary against shed {sh}: net {h0 - sh:+.3f}; in a conjunction year {h1:.3f} against {sh}: net {h1 - sh:+.3f}, {365 * (h1 - sh):.0f} grains over the year.',
                   f'A Dwarf already bearing more than {tol - 365 * (h1 - sh):.0f} grains breaks in the year: the old and sick are carried off (L6).']
    if h0 - sh > 0: fail(w, 'C13', f'a Dwarf at Place accrues {h0 - sh:+.3f} a day in an ordinary year: broken in {tol / (h0 - sh) / 365:.1f} years with no cause but the Heavens.')
    out.append(w)

    # W2 boundary: Elf and Dwarf at a league; the Elf in a delve
    w = W('W2', 'boundary', ['S1', 'S2', 'S3', 'S19'], 'An Elf and a Dwarf at a league, at half a league and at touch; an Elf in a delve')
    tol = tolerance(elf)
    def contact(dist): return 10 * max(0.0, 1 - dist) if dist <= 1 else 0.0
    delve = abs(region(dwarf) - region(elf)) * 10
    w['lines'] += [f'Elf: Region {region(elf):.2f}, d {dmeasure(elf):.2f}, Tolerance {tol:.0f}. Most abundant Elements: Elf Air, Dwarf Earth: opposed, so they bear Discord of one another within a league.',
                   f'Contact accrual each: at 1.0 league {contact(1.0):.1f}, at 0.5 league {contact(.5):.1f}, at touch {contact(0):.1f} grains a day (S19).',
                   f'B2 and L4: no Elven wood within a league of a Dwarven Hold, so the least separation gives {contact(1.0):.1f}: the boundary is exact and Kindreds do not strain one another at home.',
                   f'An Elf in a delve (Region {region(dwarf):.2f} against {region(elf):.2f}): {delve:.1f} grains a day, broken in {tol / delve:.0f} days; as a guest in a Hold, touching the Dwarves: {delve + contact(0):.1f} a day, {tol / (delve + contact(0)):.0f} days; the Dwarf host: {contact(0):.1f} a day, {tolerance(dwarf) / contact(0):.0f} days.']
    out.append(w)

    # W3 long-run: three Kindreds against the Heavens over a lifetime
    w = W('W3', 'long-run', ['S2', 'S3', 'S4', 'S6', 'S19'], 'Men, Dwarves and Elves at Place across a lifetime of ordinary years and Great Conjunctions')
    for name, c in (('Men', man), ('Dwarves', dwarf), ('Elves', elf)):
        g0 = heavenly(c, False, bg); g1 = heavenly(c, True, bg); t = tolerance(c)
        w['lines'].append(f'{name}: Tolerance {t:.0f}; Heavens {g0:.3f} a day ordinary, {g1:.3f} in a conjunction year; net of shed {sh}: {g0 - sh:+.3f} and {g1 - sh:+.3f}.')
        if g0 - sh > 0:
            fail(w, 'C13', f'{name} accrue {g0 - sh:+.3f} grains a day at Place and break in {t / (g0 - sh) / 365:.1f} years of Heavens alone.')
    out.append(w)

    # W4 extremal: the wyrm and its hoard
    w = W('W4', 'extremal', ['S2', 'S3', 'S4', 'S7', 'S19'], 'A wyrm without a hoard, on gold, on lead; the hoardless one in five', edges=['G5'])
    a = accrual_discord(wyrm) + max(0, heavenly(wyrm, False, bg) - sh)
    t = tolerance(wyrm)
    kg_gold = a * 20; kg_lead = a * 200
    w['lines'] += [f'Wyrm: Region {region(wyrm):.2f}, d {dmeasure(wyrm):.2f} (Discord), Temperance {temperance(wyrm):.2f}, Tolerance {t:.0f}; most abundant Elements Earth and Air tie.',
                   f'Accrual {accrual_discord(wyrm):.2f} from Discord and {max(0, heavenly(wyrm, False, bg) - sh):.2f} net from the Heavens: {a:.2f} a day. Without relief: {t / a:.0f} days.',
                   f'Relief by gold (one grain a day per twenty kilograms, S7): {kg_gold:.0f} kg ordinary; by lead (a tenth): {kg_lead / 1000:.1f} tonnes; by silver (a half): {kg_gold * 2:.0f} kg.',
                   'About one wyrm in five keeps no hoard and feeds instead, a tenth of its mass a week: a ten tonne wyrm takes a tonne of flesh a week.',
                   'A Wyrmhold (G5) is the mere with a wyrm upon its hoard: who takes the hoard breaks the wyrm in about ninety days; who takes the wyrm takes the hoard.']
    out.append(w)

    # W5 long-run: the wyrm through the Great Conjunction
    w = W('W5', 'long-run', ['S2', 'S4', 'S7', 'S12', 'S19'], 'Five wyrms and the gold of the Reach across the twenty year cycle')
    need_o = a * 20 / gold_factor(False)
    gc = accrual_discord(wyrm) + max(0, heavenly(wyrm, True, bg) - sh)
    need_c = gc * 20 / gold_factor(True)
    held = P['wyrm_hoard_kg']
    total = 16000
    w['lines'] += [f'Gold factor on relief: ordinary {gold_factor(False):.3f} (Sun doubles one day in seven, Saturn halves one day in seven); in a conjunction year {gold_factor(True):.3f}, since Saturn is ascendant every day and only the Sun\'s day restores it.',
                   f'Accrual in a conjunction year: {gc:.2f} a day; the hoard needed: {need_o:.0f} kg ordinary, {need_c:.0f} kg in a conjunction year.',
                   f'Hoard held by each wyrm in this graph: {held} kg; five wyrms: {5 * held / 1000:.2f} tonnes of the {total / 1000:.0f} tonnes of the Reach ({5 * held / total:.1%}).']
    if held < need_c:
        net = gc - held / 20 * gold_factor(True)
        fail(w, 'C14', f'a wyrm on {held} kg nets {net:+.1f} grains a day in a conjunction year and breaks in {tolerance(wyrm) / net:.0f} days: all five wyrms die in Year 17 and in every twentieth year, against L43.')
    else:
        w['lines'].append(f'Each wyrm survives the conjunction year with margin {held - need_c:.0f} kg; the five hold {5 * held / 1000:.1f} tonnes, which B8 allots.')
    out.append(w)

    # W6 standard: the half-bloods (Monte Carlo)
    w = W('W6', 'standard', ['S2', 'S3', 'S6', 'S7', 'S19'], 'Elf and Man, Dwarf and Man, Dwarf and Elf: the seventh-part variation')
    rows = {}
    for a_, b_ in (('elf', 'man'), ('dwarf', 'man'), ('dwarf', 'elf'), ('man', 'man'), ('dwarf', 'dwarf'), ('elf', 'elf')):
        m = mean(KIND[a_], KIND[b_]); n = 0; acc = 0.0
        for _ in range(N):
            c = vary(m, rnd)
            if discord(c): n += 1; acc += accrual_discord(c)
        rows[(a_, b_)] = (n / N, acc / n if n else 0)
        w['lines'].append(f'{a_} x {b_}: mean d {dmeasure(m):.3f}, Region {region(m):.2f}; P(Discord) {n / N:.3f}; mean accrual among the Discordant {acc / n if n else 0:.2f} a day; gold for relief {20 * (acc / n if n else 0):.0f} kg ({N} draws, seed {seed}).')
    ok = (abs(rows[('elf', 'man')][0] - .15) < .02 and abs(rows[('dwarf', 'man')][0] - .79) < .02 and rows[('dwarf', 'elf')][0] > .97
          and all(rows[k][0] == 0 for k in (('man', 'man'), ('dwarf', 'dwarf'), ('elf', 'elf'))))
    if P['l38_says_none'] and rows[('elf', 'man')][0] > 0:
        fail(w, 'C11', 'L38 says half-elves bear no Discord; S6 and S3 give about 15 in 100.')
    out.append(w)

    # W7 standard: a working's Tithe and Distemper
    w = W('W7', 'standard', ['S2', 'S4', 'S6', 'S8', 'S9'], 'An Elf wizard and a Man wizard: Tithe, ascendant days, Regimen')
    for nm, c in (('Man', man), ('Elf', elf)):
        t = tolerance(c)
        w['lines'].append(f'{nm} wizard without Dignity: Tolerance {t:.0f}. Great workings (300 grains) to break: {math.ceil(t / 300)} ordinary, {math.ceil(t / 200)} on an ascendant day of the Quality (a third less); mighty (1000): {math.ceil(t / 1000)} ordinary, {math.ceil(t / 667)} ascendant.')
    w['lines'].append('Regimen restores 5 grains a day in place of 1: a great working is restored in 60 days, a mighty one in 200. Workings answering Fire draw Choler (the Elf is choleric), Air draws Blood.')
    if P['l45_wrong']:
        fail(w, 'C18', 'L45 says three great workings break a Temperate wizard: three great workings are 900 of 3,000 grains. Ten great workings or three mighty ones break him.')
    out.append(w)

    # W8 optimizer: the wizard works the Likeness of a king
    w = W('W8', 'optimizer', ['S5', 'S8', 'S9', 'S10', 'S12'], 'The wizard who works the Likeness of a king, a count and a baron')
    w['lines'] += ['S9 acts through Correspondence of any Likeness; S10 refuses compulsion of a thing of higher Station than the worker, so a wizard of Station s compels things of Station at most s.',
                   'A wizard of no Dignity compels only the Dignityless: beasts, commoners, matter. A wizard Raised to 10 Marks compels a baron (10) and a knight (2), not a count (40); of 2 Marks, a knight, not a baron (L47, L48).',
                   'What the wizard may do instead is entreat: a king may be entreated and his answer is his own (S10); the Intelligences answer by the Table of S5 and never raise Station.',
                   'Raising is by Rite (S11) from Dignity that exists (S12): the free Dignity of Aldmere is 40 Marks, which raises 4 barons\' worth or 20 knights\' worth.']
    out.append(w)

    # W9 optimizer: the coalition that Raises a wizard beyond the free Marks
    w = W('W9', 'optimizer', ['S10', 'S11', 'S12', 'S17', 'S18', 'S19', 'S2'], 'A coalition of lords surrenders Marks to Raise a wizard above the Lion Seat')
    need = 501
    barons = math.ceil(need / 10)
    sf = 10 / 100
    w['lines'] += [f'To compel the king a wizard needs Station above the Lion Seat\'s 500: {need} Marks. Free Marks: 40. The rest must come from Seats by Grant (S12), each grantor lowered by what is given.',
                   f'{barons} barons granting 10 Marks each: each is short 10 Marks, accruing {sf:.2f} a day against Tolerance 3,010: {3010 / sf / 365:.0f} years; the Strain is trivial. A Duke granting 150 is short 150: 1.5 a day, {3150 / 1.5 / 365:.1f} years: the Strain, not the law, deters Dukes.',
                   'The Reach of each granting Seat falls with its Dignity (S15): the Land of the surrendered Marks leaves every Seat\'s Echo and gains nothing.',
                   'Nothing in S10 to S19 forbids the coalition: it is a licensed path. L49 says the free Marks bound a Raised wizard to twenty of knightly Station or four of baronial Station "and no more": that is false of the Systems.']
    if P['l49_free_only']:
        fail(w, 'C16', 'L49 bounds the Raised wizard by the free 40 Marks; S12 and S18 permit Grants from Seats, bounded only by the grantors\' Tolerance.')
    else:
        w['lines'].append('L49 as patched states the bound correctly: free Marks raise without lowering a Seat; beyond them each Mark is paid by a Seat short by it. The coalition path itself remains a licensed P1 strain (C16, accepted): its price is the grantors\' Station and the Land\'s Reach, which the Realm bears.')
        w['outcome'] = 'conflict'; w['conflict'] = 'C16'
    out.append(w)

    # W10 standard: the N1 succession
    w = W('W10', 'standard', sorted(['S2', 'S11', 'S12', 'S13', 'S14', 'S15', 'S16', 'S17', 'S18', 'S19', 'S20'] + (['S7'] if P['c26_patched'] else []), key=lambda x: int(x[1:])), 'Corin and Bran: the Lion Seat from Year -31 to Year -22')
    cor = dict(E=.181, W=.160, A=.361, F=.298)
    d_c = dmeasure(cor)
    tol_c = tolerance(cor, 500)
    unfit = 5.0
    w['lines'] += [f'The Call (S14): the eldest living child who bears no Discord. Corin, eldest, bears Discord (his mother\'s Elven blood: d {d_c:.3f}, accruing {accrual_discord(cor):.2f} a day, a draw of the 15 in 100 of L38), so the Call falls on Bran.' if P['s14_patched'] else
                   'The Call (S14 as written): the claimant of nearest Complexion; the Norm is the eldest child, the Deviation a younger child nearer in about one succession in six.']
    w['lines'] += ['S13 and S11: the Call does not seat; a Rite does. Corin has the Dukes Seat him by a Rite forced upon them, and a forced Rite binds (S11): Corin holds the Lion Seat, bears Strain as one whom no Call favours.',
                   f'S19: an Unfit holder accrues 1 grain a day per 100 Marks that attend the Seat: {unfit:.0f} a day, not shed; Corin\'s Tolerance {tol_c:.0f}; with the Seat\'s Strain alone he breaks in {tol_c / (unfit + accrual_discord(cor)):.0f} days (about two years).',
                   'S17 with B9: he assigns the Strain of the Seat to 300 bound retainers: 10 grains a day over 300, 0.033 a day each, 110 grains in nine years of a Tolerance of 3,000. His own Discord is not the Seat\'s Strain and is not assignable: ' + f'{accrual_discord(cor):.2f} a day against {tol_c:.0f}, so he breaks of it in {tol_c / accrual_discord(cor) / 365:.1f} years unless relieved by {accrual_discord(cor) * 20:.0f} kg of gold: N1 has him die in the ninth year, at the licensed bound.',
                   'S15 and S20: the Echo follows the Seat\'s Strain whoever bears it; the Land within the Reach (500 square leagues, radius 12.6 leagues) bears dearth for as long as the Seat is so held.',
                   'S16: Echo unbroken ten years Unhallows the Land: nine years is below the line, 1,500 Marks stay with Aldmere; the Seat passes at Corin\'s death to Bran with its Dignity, and the passing is no Grant (S18), so S12\'s sum is unmoved.']
    if P['c26_patched']:
        w['lines'].append(f'S7 with L80 (C26): relief of his Discord needs {accrual_discord(cor) * 20:.0f} kg of gold laid against him, {accrual_discord(cor) * 20 / gold_factor(True):.0f} kg in the conjunction of Year -23. The gold of Aldmere lay in the vaults of the Dukes, whom he had forced to Seat him, and they gave him none (N1 as patched): no Rite, Dignity or Seat relieves Discord (S19), so the Discord is unrelieved and he breaks of it, as N1 has it.')
    if P['unhallow_n1_years'] >= 10:
        fail(w, 'C7', f'N1 holds {P["unhallow_n1_years"]} years of unbroken Echo: S16 Unhallows 500 square leagues, 1,500 Marks leave Aldmere.')
    out.append(w)

    # W11 optimizer: the Unfit holder who resets the Echo
    w = W('W11', 'optimizer', ['S11', 'S13', 'S14', 'S15', 'S16', 'S17', 'S20'], 'An Unfit holder who yields the Seat for a day in the ninth year')
    if P['s16_window']:
        w['lines'] += ['S16 as patched: Land that bears Echo ten years in any twelve is Unhallowed.',
                       'A day\'s yielding to a Fit holder leaves 11 years 364 days of Echo in a twelve-year window: Unhallowed. To keep the Land, the Unfit must yield two full years in every twelve: the Fit holder holds the Seat two years, free of Strain; the Unfit then needs a forced Rite again and another Levy.']
    else:
        w['lines'] += ['S16 as written: unbroken Echo for ten years.',
                       'The Unfit holder has the Dukes Seat a Fit puppet for a day in the ninth year, then a forced Rite seats him again: the Echo is broken, the count begins afresh, and the cycle repeats without end.']
        fail(w, 'C15', 'unbroken Echo is reset by one day without Strain; S16 no longer bounds the Unfit holder, F1\'s limiter is void.')
    out.append(w)

    # W12 optimizer: the regent, the puppet, the assassin
    w = W('W12', 'optimizer', ['S11', 'S12', 'S13', 'S14', 'S15', 'S18'], 'A regent seats a Fit puppet, and slays the nearer claimants')
    w['lines'] += ['The Fit holder bears no Strain and the Land no Echo; the regent holds no Seat, so no Seat-Dignity: his personal Dignity is nil, and by S10 he compels nothing above the Dignityless.',
                   'If the puppet dies the Seat is vacant (S13); the Call falls on the nearest living claimant (S14). The regent may slay every claimant nearer than himself; if he is of the Line, the Call falls on him, he takes the Seat by Rite, and he is Fit: no Strain, no Echo.',
                   'The Seat-Dignity passes with the Seat (S18) and no Grant moves; S12 holds.',
                   'This is the System as written: Fitness is nearness of Complexion, not virtue. The path is licensed, costs the Realm a Vacancy of a season each time (S13, S15), and is bounded by the supply of claimants and the seven-year Dissolution (S16). It is a P1 strain, not a conflict: the Systems never claimed that the Fit are good.']
    w['outcome'] = 'conflict'; w['conflict'] = 'C19'
    out.append(w)

    # W13 standard: Tormar
    w = W('W13', 'standard', ['S2', 'S13', 'S14', 'S15', 'S16', 'S17', 'S19', 'S20'], 'Maldred of Tormar: thirty years, the Waste and the Host', edges=['G1', 'G2'])
    tol = tolerance(man, 150); rate = 1.5
    days = 30 * 365
    total = days * rate * 2
    w['lines'] += [f'Maldred, not Fit, holds a Seat attending 150 Marks: accrues {rate} a day against {tol:.0f}: broken in {tol / rate / 365:.2f} years unassigned; he has held thirty (B6).',
                   f'S17: assigned to bound retainers, doubled: {total:.0f} grains over thirty years; each of Tolerance 3,000: no fewer than {math.ceil(total / 3000)} retainers (L72); more if any is to outlast the thirty years with margin.',
                   'S15 and S20: the Echo follows the Seat\'s Strain; unbroken thirty years, the Land within the 150 square leagues of the Reach is Unhallowed at year ten (S16): the Waste of Tormar (G1), 450 Marks of Tormar\'s 1,200.',
                   'The Waste yields nothing; the bound retainers (the Host) bear Strain and cannot be released without the Strain falling back on the Seat (S17): they eat by raiding the marches of Aldmere (G2).']
    if P['unhallow_alloc'] is None:
        fail(w, 'C20', 'S16 says the Unhallowed Land\'s Dignity leaves the Realm, and does not say from whom: Tormar\'s Seats hold 1,200 Marks against a Realm now of 750.')
    else:
        w['lines'].append('S16 as patched: the 450 Marks leave every Seat of Tormar in proportion, 37.5% of each Seat-Dignity, and its Station and Reach with it: the Seats hold 750, the Realm holds 750.')
    out.append(w)

    # W14 standard: a marcher Realm
    w = W('W14', 'standard', ['S11', 'S12', 'S13', 'S16', 'S18', 'S21'], 'A free company Founds a marcher Realm upon the Waste; the smallest Founding', edges=['G6'])
    w['lines'] += ['S21: a Founder who holds no Seat swears witnesses; Land is Hallowed a square league per sworn witness. A company of 150 Hallows 150 square leagues: S16 gives 3 Marks a league, 450 Marks; the Founder holds the Seat of the Realm so Founded.',
                   'S18: the Dignity of the Seat so Founded attends it; any Seats beneath are Raised by Rite out of the 450 (S11, S12); the sum stays 450 while the Land stands.',
                   'Smallest Founding: one sworn witness, one square league, 3 Marks, a Seat of 2 Marks and 1 free: a knight\'s holding. Merging into Aldmere (S16): 4,800 + 450 = 5,250 Marks; the Lion Seat (500) remains the Seat of the Realm.']
    out.append(w)

    # W15 standard: the Choirs
    w = W('W15', 'standard', ['S4', 'S5', 'S8', 'S10', 'S17'], 'The Choir of Saturn on the day of Saturn: entreaty, Tithe and the Levy of novices', edges=['G4'])
    w['lines'] += ['S5 Table: an entreaty of the Wanderer\'s Quality, on its ascendant day, with the petitioner\'s Strain under half his Tolerance, is granted in full; over half, in part; not ascendant, in part one entreaty in three; not of its Quality or seeking a rise of Station, denied.',
                   'S4: Saturn is ascendant one day in seven, and every day of a Great Conjunction year. S10: an entreaty compels nothing, so a king may be entreated (his answer his own); S5 makes the Intelligences\' answer independent of the petitioner\'s Station.',
                   'S8 and S17: a great working of the Choir costs 300 grains, 200 on the ascendant day; assigned by Levy to a novice bound by Rite, who bears it doubled: 400 grains of a Tolerance of 3,000, restored by Regimen at 5 a day in 80 days.',
                   'Hence a Choir is an order of those who hold no Seat, keep Regimen, entreat on the ascendant day, and carry the Tithe by Levy: G4.']
    out.append(w)

    # W16 long-run: six hundred years of the Lion Seat
    w = W('W16', 'long-run', ['S6', 'S11', 'S12', 'S13', 'S14', 'S16', 'S18', 'S22'], 'The Vael Line across twenty-four successions', edges=['G3'])
    n = 24
    p_ok = (19 / 20) ** n
    exp_child = n / 20
    w['lines'] += [f'Twenty-four successions in six hundred years at twenty-five a generation. S14: no child of the late holder lives in about one succession in twenty: expected {exp_child:.1f} such successions; probability of none {p_ok:.1%}, of at least one {1 - p_ok:.1%}.',
                   'In each such succession the Seat is vacant (S13) until the claimant nearest in Complexion takes it by Rite: that claimant is Fit and bears no Strain, so takes at once; Dissolution (S16, seven years) needs that no claimant takes for seven years, which the Fit have no reason to forgo.',
                   'L14 (the Vael Line held the Seat without lapse of the Realm) is Elected, and lies in the licensed space: it is neither forced nor excluded. The collateral Line is still the Vael Line by Descent.',
                   'Cadets (S6, S18): about two per holder; the Ducal cadet is 150 Marks short and accrues 1.5 a day (not shed, S19): broken in 5.75 years unless Renounced (S11): the supply of free companies and Choirs (G3, G4).']
    if not P['l61_young_one_in_six']:
        w['lines'].append('S14 as patched: the Call passes over the eldest only if the eldest bears Discord. Men by Men: never (W6, 0 in 200,000 draws). Man by Elf: 15 in 100 (a younger child is called when the eldest bears it). Man by Dwarf: 79 in 100, and the younger child usually bears it too, so the Call falls on the eldest who does not. The frequency in Aldmere is the frequency of such marriages: Open (Q34).')
    if P['l61_young_one_in_six']:
        fail(w, 'C17', 'S14 as written makes a younger child nearer in one succession in six; S6 makes each child\'s variation independent, so the eldest is the nearest only with chance 1/n (a half of two children); and for Men by Men every child lies within a seventh of the Temperate Complexion, so no child is ever passed over. The frequencies cannot both stand.')
    out.append(w)

    # W17 magnitude: Dignity, Reach and gold of Aldmere
    w = W('W17', 'magnitude', ['S7', 'S12', 'S15', 'S16', 'S18', 'S22'], 'The Dignity, the Reach and the gold of Aldmere')
    seats = 500 + 6 * 150 + 24 * 40 + 120 * 10 + 600 * 2
    tiers = [('Lion', 500), ('Ducal', 900), ('Comital', 960), ('Baronial', 1200), ('Knightly', 1200)]
    w['lines'] += [f'Dignity: 3 Marks a square league over 1,600 leagues = 4,800 (S16); Seats {seats}; free {4800 - seats}; sum {seats + 4800 - seats} (S12, S18).',
                   'Reach (S15): a league per Mark. The sum of Reach is ' + str(seats) + f' square leagues over 1,600: {seats / 1600:.3f} Seats cover each league on average, which is 3 less the free 40 Marks, as S15 and S16 give by identity.',
                   'By tier: ' + '; '.join(f'{n_} {r} leagues ({r / 1600:.0%})' for n_, r in tiers) + '. Each tier covers at most the Realm once, and an Echo of the Lion Seat reaches a third of Aldmere.',
                   f'Gold: {16000} kg in the Reach (B8): {P["gold_aldmere"] / 1000:.0f} t in Aldmere, {P["gold_dwarf"] / 1000:.0f} t in Dwarven vaults, {5 * P["wyrm_hoard_kg"] / 1000:.2f} t in wyrm hoards; sum {(P["gold_aldmere"] + P["gold_dwarf"] + 5 * P["wyrm_hoard_kg"]) / 1000:.2f} t.',
                   f'Wyrm hoards needed for a conjunction year: {need_c:.0f} kg each, {5 * need_c / 1000:.2f} t; held {5 * P["wyrm_hoard_kg"] / 1000:.2f} t.']
    if P['gold_aldmere'] + P['gold_dwarf'] + 5 * P['wyrm_hoard_kg'] > 16000 + 1e-6:
        fail(w, 'C14', 'the gold of the Reach overruns B8.')
    out.append(w)

    # W18 boundary: the vacancy thresholds
    w = W('W18', 'boundary', ['S13', 'S15', 'S16', 'S22'], 'A vacant Ducal Seat at six years and at seven; a vacant Lion Seat at seven')
    w['lines'] += ['S22: a minor Seat vacant seven years lapses and its Dignity moves free to the Seat of the Realm; S16: the vacant Seat of the Realm is Dissolved at seven with the Realm.',
                   'The Echo of Vacancy for a Ducal Seat covers 150 square leagues for at most seven years: below the ten years of Unhallowing (S16), so Vacancy alone never Unhallows: the thresholds 7 and 10 stand in the order 7 < 10 which this witness requires.',
                   'At six years 364 days the Seat is vacant and the Echo falls; at seven it lapses and the Echo ends with the Seat. A Lion Seat vacant seven years takes the Realm with it: 4,800 Marks leave, which the thresholds make unreachable in practice (L62).']
    out.append(w)

    # W19 boundary/standard: cadets' strain of Place, C6 re-check
    w = W('W19', 'standard', ['S2', 'S6', 'S11', 'S12', 'S19'], 'The cadets: Strain of Place by Seat and the Renunciation')
    rows = []
    for nm, m in (('Lion', 500), ('Ducal', 150), ('Comital', 40), ('Baronial', 10), ('Knightly', 2)):
        acc = m / 100; t = 3000 + 0
        rows.append(f'{nm} cadet: {m} Marks short, {acc} a day, Tolerance 3,000 (no Dignity), broken in {"never in a lifetime" if acc < .1 else f"{t / acc / 365:.1f} years"}.')
    w['lines'] += rows + ['Renunciation by Rite (S11) lowers Place to the Commons and ends the shortfall: cost is the loss of Station, not Strain. A cadet may keep Place at 5.75 years of life: P1 strain accepted (C6).']
    w['outcome'] = 'conflict'; w['conflict'] = 'C6'
    out.append(w)

    # ------------------------------------------------------------------ witnesses added in Round 5
    # W20 standard: a wyrm within the Echo of the Lion Seat during N1
    w = W('W20', 'standard', ['S2', 'S3', 'S7', 'S13', 'S14', 'S15', 'S19', 'S20'], 'A wyrm in the Echo of Corin\'s nine years, through the Great Conjunction of Year -23 and the Call on Bran')
    if P['echo_quantified']:
        E0 = 5.0; R = math.sqrt(500 / math.pi)
        base = accrual_discord(wyrm) + max(0, heavenly(wyrm, False, bg) - sh)
        conj = accrual_discord(wyrm) + max(0, heavenly(wyrm, True, bg) - sh)
        hoard = P['wyrm_hoard_kg']
        relief_o = hoard / 20 * gold_factor(False); relief_c = hoard / 20 * gold_factor(True)
        mo, mc_ = relief_o - base, relief_c - conj
        r_die = R * (1 - mc_ / E0)
        w['lines'] += [f'S15 as patched: Echo is measured in grains a day, equal to the Strain borne in the Seat\'s name at the Seat (S20 with S19: {E0:.0f} a day for an Unfit Lion holder) and falling linearly to nil at the edge of the Reach, radius {R:.1f} leagues; beasts bear it as Strain; the harvest falls by five in a hundred for each grain.',
                       f'A wyrm of 800 kg: relief {relief_o:.1f} a day ordinary against accrual {base:.2f}: margin {mo:.1f}; in a conjunction year relief {relief_c:.1f} against {conj:.2f}: margin {mc_:.1f}.',
                       f'An Echo above {mc_:.1f} grains a day, within {r_die:.1f} leagues of the Seat, breaks a wyrm in a conjunction year: Year -23 lies inside N1 (Years -31 to -22), so a wyrm lairing within six leagues of the Lion Seat died in it; one beyond did not. Where the five wyrms lie is Open (Q25 family).',
                       f'The harvest at the Seat falls by {5 * E0:.0f} in a hundred, and at six leagues by {5 * E0 * (1 - 6 / R):.0f}: dearth, not famine (L10, N1).',
                       'At Corin\'s death the Call has fallen on Bran, the eldest who bears no Discord (S14); he takes the Seat by Rite, is Fit, and the Echo ends (S13, S15).']
    else:
        w['lines'] += ['S15 says Echo shows as distemper of weather, soil and beast, diminishing with distance, and gives no measure.',
                       'A wyrm\'s margin of relief in a conjunction year is a few grains a day; whether the Echo of the Lion Seat breaks it depends on the measure, which S15 leaves undecided: a Closure Failure over a decided modal space (the beast bears Echo).']
        fail(w, 'C22', 'S15 gives no measure of Echo on beasts or on the harvest; the margins of W5 are decided or broken by it.')
    out.append(w)

    # W21 boundary: the Levy that ends, the vacancy that lapses
    w = W('W21', 'boundary', ['S13', 'S15', 'S16', 'S17', 'S20', 'S22'], 'An Unfit Ducal holder with a Levy dies in the fourth year; the Seat stands vacant until it lapses')
    w['lines'] += ['An Unfit Ducal holder (150 Marks) bears 1.5 grains a day; he assigns it to bound retainers (S17), and the Echo follows the Seat\'s Strain, not the bearers (S20): four years of Echo on the 150 square leagues of the Reach.',
                   'He dies: the Levy ends with the assignor (S17) and the Seat\'s Strain falls to the Seat: it is vacant, and the Echo of Vacancy continues (S13, S15). The Call is on his heir, who takes the Rite at once or does not.',
                   'If no claimant takes it, the Seat lapses at seven years (S22): four plus seven is eleven years of Echo in a twelve-year window: the Land is Unhallowed at the tenth year (S16), before the lapse: 450 Marks leave the Realm, shared by every Seat in proportion. The thresholds 7 and 10 do not by themselves prevent Unhallowing; they prevent Vacancy alone from causing it.',
                   'This is a licensed outcome, not a conflict: the heir who forgoes a Seat that is Fit for him bears the Realm\'s Unhallowing, which F5 and F1 price.']
    out.append(w)

    # W22 boundary: the first succession of a Founded Realm
    w = W('W22', 'boundary', ['S11', 'S12', 'S13', 'S14', 'S15', 'S16', 'S18', 'S21', 'S22'], 'The Founder of a marcher Realm, his Seat, his heir, and a lapsed Seat', edges=['G6'])
    if P['founder_fit']:
        w['lines'] += ['S21 as patched: the Founder, whom the Founding calls, is Fit: he bears no Strain and the Realm no Echo.',
                       'At his death S14 gives the Call to the eldest living child who bears no Discord; a Seat of the Realm so Founded has the Dignity the Founding gave it (S16, three Marks the league), which passes with it (S18).',
                       'A minor Seat of the new Realm, vacant seven years, lapses (S22) and its Dignity moves free to the Seat of the Realm; if the Seat of the Realm is itself vacant the Dignity lies in it, free, and goes with the Realm if it is Dissolved at seven years (S16).']
    else:
        w['lines'] += ['S21: the Founder holds the Seat by Rite. S13: a holder whom no Call favours bears Strain; S14 gives the Call to a child of the late holder, and a Founder has no late holder: no Call can fall on him.',
                       'A Founder of 100 Marks would accrue one grain a day for ever; of the Lion Seat\'s 500, five, breaking him in under two years (L32): the Founder of Aldmere (L68) would not have outlived the Founding.']
        fail(w, 'C23', 'S13 and S21 leave the Founder Unfit: every Founder bears the Strain of the Seat he founded.')
    out.append(w)

    # W23 standard: Station falls with Unhallowing and returns by Lapse
    w = W('W23', 'standard', ['S10', 'S11', 'S12', 'S16', 'S18', 'S22'], 'A Raised wizard of ten Marks in a Realm whose Seats lose three eighths and then gain free Marks')
    w['lines'] += ['Tormar after the Waste: every Seat falls to 62.5% of its Dignity (S16, C20): a baron\'s Seat of 10 Marks to 6.25, a count\'s 40 to 25, a knight\'s 2 to 1.25, the Seat of 150 to 93.75.',
                   'A wizard Raised to ten Marks holds personal Dignity, not a Seat\'s: it does not fall (S18, S16 names Seats). By S10 he compels things of Station at most ten: after the loss he compels the Seats of barons (6.25) and knights, and still not counts (25): the Realm\'s loss of Dignity raises the share of the Seats a given wizard compels.',
                   'A Seat that lapses (S22) gives its Dignity free to the Seat of the Realm, which may Raise by Rite (S11) from it: a lapsed Ducal Seat frees 150 Marks, which raises a wizard to a Duke\'s Station and no more; the Seats do not gain.',
                   'The sum: 4,800 - 450 + 0 = the Realm\'s Dignity while its Land stands (S12): a Raising and a lapse move Marks and do not make them.']
    out.append(w)

    # W24 standard: the Table of the Intelligences against Tolerance by Kindred
    w = W('W24', 'standard', ['S2', 'S3', 'S4', 'S5'], 'An Elf, a Dwarf and a Man entreat on the days of the Wanderers')
    rows = []
    for nm, c, q in (('Elf', elf, 'Jupiter'), ('Dwarf', dwarf, 'Saturn'), ('Man', man, 'Sun')):
        t = tolerance(c)
        rows.append(f'{nm}: Tolerance {t:.0f}, half {t / 2:.0f}; entreating {q} (Quality of the {nm}\'s answering Element), on {q}\'s day: granted in full while the Strain is under {t / 2:.0f}, in part above it; on another day, in part one entreaty in three; a rise of Station, denied.')
    w['lines'] += rows + ['The answer to a petitioner depends on his Strain through his Tolerance, which depends on his Complexion through his Discord measure (S3): an Elf of d 0.15 has Tolerance 2,550; the same Elf at touch of a Dwarf has Strain that moves him under half sooner than a Man.',
                          'The Intelligences\' answers are neither mercy nor wrath: the Table is the same for a king and a beggar (L35).']
    out.append(w)

    # W25 optimizer: assigning the Tithe of a working by Levy
    w = W('W25', 'optimizer', ['S2', 'S8', 'S9', 'S10', 'S17'], 'A wizard assigns the Tithe of a mighty working to bound apprentices')
    w['lines'] += ['S9: the worker pays for the working from his own Humours. S8: a working draws the Tithe from the worker. S17: a worker may assign the Tithe to a being of lower Station bound by Rite, who bears it doubled.',
                   'A mighty working costs 1,000 grains, 667 on an ascendant day of its Quality. Assigned to bound apprentices, each of Tolerance 3,000 bears it doubled: 2,000 for a single apprentice, so ten apprentices bear 200 each: a wizard works a mighty working every day for a decade at no cost to himself.',
                   'S10 still bounds the target by the worker\'s Station, not by his Tithe: the Levy buys quantity, not rank.',
                   'The effect on the Realm: a Choir or a wizard keeps ten novices bound by Rite; the cost is in novices\' Regimen (5 grains a day against 200 grains: forty days each).']
    if not P['s9_levy']:
        fail(w, 'C21', 'S9 (default) says the worker pays from his own Humours; S17 (default) lets the worker assign the Tithe to another. Both default; both apply to one working; they disagree on who pays.')
    out.append(w)
    # ------------------------------------------------------------------ witnesses added in Round 6 (the attempt at C4)
    # W26 standard: a Founding on the Waste while Maldred's Echo still falls
    w = W('W26', 'standard', ['S2', 'S13', 'S15', 'S16', 'S17', 'S19', 'S20', 'S21'], 'A free company Founds upon the Waste of Tormar while Maldred still holds the Seat', edges=['G6'])
    R = math.sqrt(150 / math.pi)
    w['lines'] += [f'The Waste (G1) is the 150 square leagues of the Reach of the Seat of Tormar: radius {R:.1f} leagues. Maldred is not Fit, accrues 1.5 a day, and assigns it by Levy; by S20 the Echo of the Seat follows the Strain of the Seat whoever bears it, so Echo of 1.5 grains a day at the centre still falls on the Waste.',
                   'S21: a company of 150 sworn witnesses Hallows 150 square leagues, and S16 gives them 450 Marks; their Founder holds the Seat and, being called by the Founding, is Fit: he bears no Strain and his Seat echoes nothing.',
                   'The Land, however, lies within another Seat\'s Reach and bears that Seat\'s Echo: harvest down 7.5% at the centre, beasts bearing up to 1.5 grains a day.']
    if P['hallow_resets_count']:
        w['lines'] += ['S16 as patched: the count of Echo begins afresh when Land is Hallowed. The new Realm holds its 450 Marks for ten years of Echo, and keeps the Land if the Echo ends within them (Maldred broken or released, S17; or the Seat of Tormar called to a Fit holder, S13, S14).',
                       'The marcher Realm is therefore a Realm under a clock of ten years set by another Realm\'s Unfit Seat: a structural fact, with no plot in it.']
    else:
        w['lines'] += ['S16 as written (ten years in any twelve): the Waste has borne Echo for thirty years, so the Land is Unhallowed on the day it is Hallowed: the Founding gives 450 Marks and S16 takes them back at once.']
        fail(w, 'C24', 'S21 lets Unhallowed Land be Hallowed again and S16\'s count of Echo, unreset, Unhallows it at once: G6 (L77) cannot issue.')
    out.append(w)

    # W27 optimizer: the Art and the Rite
    w = W('W27', 'optimizer', ['S2', 'S9', 'S10', 'S11', 'S12', 'S13', 'S14', 'S16', 'S17', 'S18', 'S21', 'S22'], 'A wizard of no Dignity compels the heir of the Lion Seat to forbear; a Raised wizard compels Grants')
    minor = 10; days7 = 7 * 365
    w['lines'] += ['(a) S12: Dignity fixes Station, and an heir holds no Dignity until he takes the Seat: his Station is nil. S10 forbids compulsion of a thing of higher Station than the worker, so a wizard of no Dignity compels an heir. The Call falls on the nearest claimant (S14); if that claimant is compelled to forbear the Rite, the Seat stands vacant (S13).',
                   f'The Tithe of a minor working a day for seven years is {minor * days7:,} grains: assigned by Levy to bound apprentices (S17, doubled): {2 * minor * days7:,} grains over Tolerances of 3,000, no fewer than {math.ceil(2 * minor * days7 / 3000)} apprentices. At seven years the Lion Seat is Dissolved with Aldmere (S16): 4,800 Marks leave; by S22 a vacant minor Seat lapses likewise.',
                   '(b) A wizard Raised to ten Marks compels barons (Station ten): a forced Rite binds (S11), so he has each baron Grant ten Marks: his Station 20, 30, 40: he compels counts, who Grant forty each; by about fourteen such Grants he holds 501 and compels the king. Every Grant is conserved (S12), each grantor short by what he gave and bearing 0.1 a day or less: a compelled climb to the whole Realm\'s Dignity with no willing lord.',
                   '(c) A working on the Likeness of Land or of a Seat moves nothing else: S21 (strict) Hallows only by Founding, S16 Unhallows only by Echo, S18 and S11 (strict) move Dignity and Place only by Rite or the Call, S22 lapses a Seat only by vacancy. The Art reaches Realms only through compelled Rites and compelled forbearance.']
    if P['rite_beyond_art']:
        w['lines'] += ['S10 as patched: no working compels or forbids a Rite, or the taking of a Seat by one on whom the Call falls. (a) and (b) are closed; the willing coalition of W9 (C16) remains.']
    else:
        fail(w, 'C25', 'S10 bounds compulsion by Station only: a wizard of no Dignity dissolves Aldmere by compelling one heir for seven years, and a Raised wizard climbs to the king\'s Station by compelled Grants. P3: S10 (strict) as written protects no Seat and no Rite.')
    out.append(w)
    # W28 optimizer: the gold, the Rite and the Founding
    w = W('W28', 'optimizer', ['S2', 'S7', 'S11', 'S12', 'S16', 'S17', 'S19', 'S21'], 'A Discordant holder seated by a forced Rite, and a Discordant Founder: what gold does and what the Rite and the Founding do not')
    cor = dict(E=.181, W=.160, A=.361, F=.298)
    acc = accrual_discord(cor); kg_o = acc * 20; kg_c = kg_o / gold_factor(True)
    w['lines'] += [f'(a) A holder seated by a forced Rite (S11) who bears Discord: Corin, d {dmeasure(cor):.3f}, accrues {acc:.2f} a day, not shed (S19), Tolerance {tolerance(cor, 500):.0f} with the 500 Marks of the Lion Seat (S2). S7: gold sheds one grain a day for each twenty kilograms laid against the being: {kg_o:.0f} kg relieves him wholly in an ordinary year, {kg_c:.0f} kg in a Great Conjunction year, against four tonnes of gold in the coin and plate of Aldmere (B8): about {4000 / kg_c:.0f} times what he needs in the worst year.',
                   'The Seat does not relieve its holder\'s Discord, for the Dignity that attends the Seat raises Tolerance (S2) and is no Relief (S19), and S17 assigns the Strain of the Seat, not the holder\'s own Discord (W10). An optimizing holder, Seated by force, therefore takes sixteen kilograms of gold and lives past the tenth year of Echo, or the Land is Unhallowed (S16, C7).']
    if P['c26_patched']:
        w['lines'].append('N1 as patched (C26): the gold lay in the ducal vaults and the Dukes withheld it from the king they had been forced to Seat. S7 and S11 then co-apply as N1 states; that no System decides what a king may take of a lord\'s gold is the residual P1 of C27, accepted.')
        w['outcome'] = 'conflict'; w['conflict'] = 'C27'
    else:
        fail(w, 'C26', f'N1 has Corin die of an unrelieved Discord with the gold of Aldmere in the Realm: {kg_o:.0f} kg of gold relieves him and S7 licenses it, so his death of Discord in the ninth year is not licensed.')
    half = mean(dwarf, elf); acc_h = accrual_discord(half); tol_h = tolerance(half); tol_f = tol_h + 450
    w['lines'] += [f'(b) A Discordant Founder: a child of Dwarf and Elf, mean Complexion Earth {half["E"]:.3f}, Water {half["W"]:.3f}, Air {half["A"]:.3f}, Fire {half["F"]:.3f}, d {dmeasure(half):.3f}, accruing {acc_h:.2f} a day, Tolerance {tol_h:.0f}: broken in {tol_h / acc_h:.0f} days unfounded.',
                   f'S21: a company of 150 sworn witnesses Hallows 150 square leagues and S16 gives 450 Marks; the Founder holds the Seat of the Realm and is Fit, so the Seat adds no Strain (S13, S19). The Dignity he holds raises his Tolerance to {tol_f:.0f} (S2): broken in {tol_f / acc_h:.0f} days. The Founding is no Relief (S19): it buys {450 / acc_h:.0f} days, and each further witness three Marks, {3 / acc_h:.2f} of a day.',
                   f'S7: gold relieves him, {acc_h * 20:.0f} kg in an ordinary year, {acc_h * 20 / gold_factor(True):.0f} kg in a conjunction year, against eight tonnes in Dwarven vaults and four in Aldmere (B8). A Discordant Founder is thus viable only on gold, and the Founding changes his life by months and not by years: S7 with S21 co-apply, and the Rite of the Founding (S11) conditions neither the Discord nor its Relief.']
    out.append(w)
    out = [w for w in out if int(w['id'][1:]) <= upto]
    return out
