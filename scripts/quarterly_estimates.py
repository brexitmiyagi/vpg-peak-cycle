# My quarterly estimates, Q4 2026 to Q4 2027, on VPG's adjusted basis (revenue before tariff refunds,
# adjusted EPS), next to Nasdaq's adjusted consensus. Published before Q4 results so they can be scored.
# Starting point is Q3 2026: adjusted revenue $87.4m, adjusted gross margin 39.3%, adjusted operating margin
# 4.9%, adjusted EPS $0.14 (Q3 press release). Assumptions are mine and stated line by line.
import os
from inputs import I
HERE = os.path.dirname(os.path.abspath(__file__))
SH = I['diluted_shares_q3_2026']/1e6
GM_FX = 0.124; OM_FX = 0.164           # margin points per 1% weaker shekel (margin_regression.py)
fx_q4 = 4.8                             # Q4-to-date average USD/ILS vs Q3 average, % (fx_daily_2009.csv, to Dec 3)
OTHER = 0.8                             # interest and other expense, $m a quarter (my assumption)
TAX = 0.25                              # tax rate: middle of VPG's 19-33% range in quarters with pre-tax >= $6m
TAX_HI = 0.32                           # top of that range, for the sensitivity column
q = [  # quarter, Sensors, Weighing (adjusted), Measurement Systems, Sensors book-to-bill, base adjusted gross margin before FX
    ('Q4 2026', 39.5, 27.0, 22.0, 1.25, 39.6),
    ('Q1 2027', 41.5, 27.5, 21.5, 1.15, 40.2),
    ('Q2 2027', 43.0, 28.0, 22.0, 1.10, 40.6),
    ('Q3 2027', 44.0, 28.0, 22.5, 1.05, 41.0),
    ('Q4 2027', 44.0, 28.0, 23.5, 1.00, 41.0),
        # 2028: a mild slowdown. Sensors book-to-bill 1.00 in Q1, then 0.95 from Q2; Sensors revenue follows with a
    # one-quarter lag at -0.2% + 22.5% x (book-to-bill - 1) a quarter (sensitivity_2027.py fit), i.e. about -1.3%.
    ('Q1 2028', 44.0, 28.0, 23.6, 1.00, 41.0),
    ('Q2 2028', 44.0, 28.0, 23.7, 0.95, 41.0),
    ('Q3 2028', 43.4, 28.0, 23.8, 0.95, 41.0),
    ('Q4 2028', 42.9, 28.0, 23.9, 0.95, 41.0),
]
cons = {'Q4 2026': 0.157, 'Q1 2027': 0.29, 'Q2 2027': 0.367, 'Q3 2027': 0.473, 'Q4 2027': 0.517,   # Seeking Alpha normalized EPS consensus, 3 analysts, read 5 Dec 2026
        'Q1 2028': float('nan'), 'Q2 2028': float('nan'), 'Q3 2028': float('nan'), 'Q4 2028': float('nan')}   # Nasdaq, read Dec 5
opex = 30.1                             # Q3 adjusted opex: 87.4 x 39.3% - 87.4 x 4.9%
print(f"{'quarter':8s} {'revenue':>8s} {'Sensors':>8s} {'S b-t-b':>7s} {'adj GM':>7s} {'adj OM':>7s} {'EPS@25%':>8s} {'EPS@32%':>8s} {'consensus':>9s}")
tot = 0
for i, (n, s, w, m, btb, gm0) in enumerate(q):
    rev = s+w+m
    gm = gm0 + GM_FX*fx_q4            # hold Q4-to-date shekel level through 2027
    if '2028' in n:   # 2028: costs move with revenue (half of any revenue change), from the Q4 2027 level
        ox = ox27 * (1 + 0.5*(rev/rev27q4 - 1))
    else:
        ox = opex*(1.01**(i+1)) - (1.5 if i >= 1 else 0)   # 1% a quarter cost growth, $1.5m a quarter of cost-program savings from 2027
    if n == 'Q4 2027': ox27, rev27q4 = ox, rev
    oi = rev*gm/100 - ox
    if '2028' in n and s < 44.0:      # Sensors revenue below the Q4 2027 level loses the incremental gross margin
        oi -= (44.0 - s)*(0.584 - gm/100)
    eps = (oi-OTHER)*(1-TAX)/SH; eps_hi = (oi-OTHER)*(1-TAX_HI)/SH
    if '2027' in n: tot += eps; tot_hi = globals().get('tot_hi', 0) + eps_hi; globals()['tot_hi'] = tot_hi
    if '2028' in n: globals()['e28'] = globals().get('e28', 0) + eps; globals()['oi28'] = globals().get('oi28', 0) + oi; globals()['rev28'] = globals().get('rev28', 0) + rev
    print(f"{n:8s} {rev:8.1f} {s:8.1f} {btb:7.2f} {gm:6.1f}% {oi/rev:6.1%} {eps:8.2f} {eps_hi:8.2f} {cons[n]:9.2f}")
open(os.path.join(HERE, "..", "results", "my_2027_eps.txt"), "w").write(f"{tot:.4f}\n")
print(f"2027 adjusted EPS {tot:.2f} at 25% tax, {tot_hi:.2f} at 32%, vs consensus {sum(v for k, v in cons.items() if '2027' in k):.2f}")
print("Q4 guide: $84m-$91m at constant Q3 currency rates, excluding tariff refunds (Q3 press release)")
print("the gross margin is on the adjusted basis: Q3 was 39.3% adjusted and 40.2% as reported, because $2.3m of tariff refunds reduced reported revenue but not gross profit")

# What a 10% move in the shekel does to my 2027 EPS (margin regression: 1.64 operating-margin points per 10%).
rev27 = sum(s_+w+m for n, s_, w, m, *_ in q if '2027' in n)
d_oi = OM_FX*10/100*rev27
for tx in (TAX, 0.32):
    print(f"10% move in the shekel: 2027 operating income {d_oi:+.1f}m on revenue {rev27:.1f}m, EPS {d_oi*(1-tx)/SH:+.2f} at {tx:.0%} tax ({SH:.2f}m diluted shares)")
print(f"back to the Q3 average shekel (Q4-to-date is {fx_q4}% weaker): EPS {-OM_FX*fx_q4/100*rev27*(1-TAX)/SH:+.2f} at {TAX:.0%} tax")

# 2028, my numbers: adjusted EPS from the quarters above, then to GAAP using the Street's own adjusted-to-GAAP gap
# for 2028 (Nasdaq adjusted $2.64 less SA GAAP $2.44 = $0.20: share-based pay and restructuring), plus management's
# humanoid plan ($13.5m revenue in 2028) at a 30% operating margin.
# 2028 tax: VPG's rate ran 19% to 33% in the 15 quarters since 2019 with at least $6m of pre-tax profit, so I use
# 25% as the centre and 19% and 32% as the range. Pre-tax = operating income less $0.8m a quarter of other expense.
gap = I['street_adj_eps_2028'] - I['street_eps_2028']
pre28 = oi28 - 4*OTHER
out = {}
for tx in (0.19, 0.25, 0.32):
    hum = 13.5*0.30*(1-tx)/SH
    out[tx] = pre28*(1-tx)/SH - gap + hum
    print(f"2028 at {tx:.0%} tax: revenue {rev28:.1f}m, operating income {oi28:.1f}m ({oi28/rev28:.1%}), adjusted EPS {pre28*(1-tx)/SH:.2f}, less Street adj-to-GAAP gap {gap:.2f}, plus humanoid plan {hum:.2f} = GAAP EPS {out[tx]:.2f}")
print(f"Street GAAP 2028 EPS {I['street_eps_2028']:.2f}")
with open(os.path.join(HERE, '..', 'results', 'my_2028_eps.txt'), 'w') as f: f.write(f"{out[0.25]:.4f},{out[0.19]:.4f},{out[0.32]:.4f}\n")
