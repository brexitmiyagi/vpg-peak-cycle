# Does VPG's share price peak before its earnings do? For each of the last three cycles, find the quarter with
# the highest trailing four-quarter operating income (and revenue), date it to the 10-Q/10-K filing about 40 days
# (Q4: about 60 days) after the quarter ends, and compare with the date of the highest close in the same cycle.
# Then: how did the stock do between its own peak and the day the peak earnings were reported?
import datetime as dt
from inputs import rows
Q = rows('vpg_quarterly_xbrl.csv')
P = {r['date']: float(r['adjclose']) for r in rows('vpg_daily_yahoo_2010_2026.csv')}
days = sorted(P)
oi = {r['quarter_end']: float(r['operating_income']) for r in Q}
rv = {r['quarter_end']: float(r['revenue']) for r in Q}
qs = sorted(oi)
ttm_oi = {qs[i]: sum(oi[q] for q in qs[i-3:i+1]) for i in range(3, len(qs))}
ttm_rv = {qs[i]: sum(rv[q] for q in qs[i-3:i+1]) for i in range(3, len(qs))}
def reported(q):
    d = dt.date.fromisoformat(q)
    return (d + dt.timedelta(days=60 if d.month == 12 else 40)).isoformat()
def px(d):
    k = [x for x in days if x >= d]; return k[0], P[k[0]]
cycles = [('2012-07-01', '2016-06-30'), ('2016-07-01', '2020-06-30'), ('2020-07-01', '2024-12-31')]
leads = []
for a, b in cycles:
    qq = [q for q in ttm_oi if a <= q <= b]
    q_oi = max(qq, key=lambda q: ttm_oi[q]); q_rv = max(qq, key=lambda q: ttm_rv[q])
    win = [d for d in days if a <= d <= b]
    d_px = max(win, key=lambda d: P[d])
    rep = reported(q_oi)
    lead = (dt.date.fromisoformat(rep) - dt.date.fromisoformat(d_px)).days/30.44
    leads.append(lead)
    _, p_rep = px(rep)
    after = [d for d in days if d > rep][:252]
    p12 = P[after[-1]] if after else None
    print(f"cycle {a[:4]}-{b[:4]}: share price peak {d_px} (${P[d_px]:.2f}); trailing operating income peaked in the quarter to {q_oi}, "
          f"reported about {rep}; trailing revenue peaked in the quarter to {q_rv}")
    print(f"   price peak came {lead:.1f} months before the peak earnings were reported; the stock was {p_rep/P[d_px]-1:+.0%} from its peak by then, "
          f"and {p12/p_rep-1:+.0%} over the following 12 months")
print(f"\naverage lead {sum(leads)/len(leads):.1f} months (n={len(leads)}); prices are dividend-adjusted closes")
