# The same peak-timing test on eight US-listed electronic-component makers, chosen before running it:
# Vishay Intertechnology, Littelfuse, CTS, Bel Fuse, Rogers, Knowles, TTM Technologies, Vicor.
# Operating income from SEC XBRL (OperatingIncomeLoss; Q4 = full year less three quarters), prices from Yahoo
# (adjusted). Same three cycle windows as peak_timing.py. A peak within 45 days of a window edge is dropped,
# because the window, not the cycle, would be choosing it.
import datetime as dt, statistics as st
from inputs import rows
Q = rows('peer_quarterly_operating_income.csv'); PX = rows('peer_daily_prices.csv')
cycles = [('2012-07-01', '2016-06-30'), ('2016-07-01', '2020-06-30'), ('2020-07-01', '2024-12-31')]
D = dt.date.fromisoformat
def reported(q):
    d = D(q); return d + dt.timedelta(days=60 if d.month == 12 else 40)
leads, after12, at_rep = [], [], []
for t in sorted({r['ticker'] for r in Q}):
    qq = sorted({(r['quarter_end'], float(r['operating_income'])) for r in Q if r['ticker'] == t})
    ttm = {}
    for i in range(3, len(qq)):
        ends = [D(e) for e, _ in qq[i-3:i+1]]
        if (ends[-1] - ends[0]).days < 300: ttm[qq[i][0]] = sum(v for _, v in qq[i-3:i+1])
    P = {r['date']: float(r['adjclose']) for r in PX if r['ticker'] == t}
    days = sorted(P)
    for a, b in cycles:
        cand = [q for q in ttm if a <= q <= b]
        win = [d for d in days if a <= d <= b]
        if not cand or not win: continue
        q_pk = max(cand, key=lambda q: ttm[q]); d_px = max(win, key=lambda d: P[d])
        edge = min(abs((D(x) - D(y)).days) for x in (q_pk, d_px) for y in (a, b))
        if edge < 45:
            print(f"{t} {a[:4]}-{b[:4]}: dropped (peak at the window edge)"); continue
        rep = reported(q_pk)
        lead = (rep - D(d_px)).days/30.44
        k = [d for d in days if d >= rep.isoformat()]
        p_rep = P[k[0]]; later = k[:253]
        r12 = P[later[-1]]/p_rep - 1 if len(later) > 200 else None
        leads.append(lead); at_rep.append(p_rep/P[d_px]-1)
        if r12 is not None: after12.append(r12)
        print(f"{t} {a[:4]}-{b[:4]}: price peak {d_px}, peak earnings quarter {q_pk} (reported ~{rep}); price led by {lead:+.1f} months; "
              f"stock {p_rep/P[d_px]-1:+.0%} from peak at the report" + (f", {r12:+.0%} over the next 12 months" if r12 is not None else ""))
n = len(leads)
print(f"\n{n} company-cycles: the price peaked before the peak earnings report in {sum(l > 0 for l in leads)}; median lead {st.median(leads):.1f} months")
print(f"median distance below the price peak at the time of the report: {st.median(at_rep):+.0%}; median next-12-month return after it: {st.median(after12):+.0%} (n={len(after12)})")
