# 2027 EPS sensitivity: Sensors book-to-bill held at one level through 2027, against the shekel.
# Sensors revenue response: next-quarter Sensors revenue growth = a + b x (book-to-bill - 1), fitted on VPG's
#   10-Q segment tables 2022Q2-2026Q3 (segment_backlog.csv).
# Margin on the change: Sensors gross profit regressed on Sensors revenue over the same quarters (incremental
#   gross margin); opex held at my base. Shekel: 0.164 operating-margin points per 1% (margin_regression.py).
# Base is my quarterly model (quarterly_estimates.py, run it first), 2027 adjusted EPS at 25% tax.
import numpy as np
from inputs import I, rows
S = sorted([r for r in rows('segment_backlog.csv') if r['segment'] == 'Sensors'], key=lambda r: r['quarter'])
rev = np.array([float(r['revenue'])/1e6 for r in S]); btb = np.array([float(r['book_to_bill']) for r in S])
gp = rev*np.array([float(r['gross_margin_pct']) for r in S])/100
b, a = np.polyfit(btb[:-1]-1, rev[1:]/rev[:-1]-1, 1)
inc_gm, _ = np.polyfit(rev, gp, 1)
print(f"next-quarter Sensors revenue growth = {a:+.3f} + {b:.3f} x (book-to-bill - 1), n={len(rev)-1}")
print(f"incremental Sensors gross margin on revenue changes: {inc_gm:.1%}")
SH = I['diluted_shares_q3_2026']/1e6; TAX = 0.25; OM_FX = 0.164
base_sens = [41.5, 43.0, 44.0, 44.0]     # my 2027 Sensors revenue by quarter (quarterly_estimates.py)
import os
base_eps = float(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results', 'my_2027_eps.txt')).read()); base_rev27 = 373.5
def sens_path(level):
    r, out, prev_btb = 39.5, [], 1.25    # Q4 2026 estimate: Sensors $39.5m, book-to-bill 1.25
    for _ in range(4):
        r = r*(1 + a + b*(prev_btb-1)); out.append(r); prev_btb = level
    return out
levels = [1.25, 1.15, 1.05, 0.95, 0.85]
print(f"\n2027 adjusted EPS (25% tax); rows = Sensors book-to-bill through 2027, columns = shekel vs Q4-2026 level")
print(f"{'book-to-bill':>12s} {'shekel 10% stronger':>20s} {'unchanged':>10s} {'10% weaker':>11s}")
for L in levels:
    d_rev = sum(sens_path(L)) - sum(base_sens)
    d_oi = d_rev*inc_gm
    eps0 = base_eps + d_oi*(1-TAX)/SH
    fx = OM_FX*10/100*(base_rev27 + d_rev)*(1-TAX)/SH
    print(f"{L:12.2f} {eps0-fx:20.2f} {eps0:10.2f} {eps0+fx:11.2f}")
print("Seeking Alpha consensus 2027 normalized EPS: $1.65 (3 analysts, read 5 Dec 2026)")
