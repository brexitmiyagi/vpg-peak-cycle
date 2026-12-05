# The stock trades with the Nasdaq. The shekel trades with the Nasdaq too, and VPG's margin trades against the shekel.
import statistics as st
from inputs import rows
r = rows('weekly_vpg_ndx_usdils.csv')
def ch(a, b): return b/a - 1
def corr(x, y):
    mx, my = st.mean(x), st.mean(y)
    return sum((a-mx)*(b-my) for a, b in zip(x, y))/((sum((a-mx)**2 for a in x)*sum((b-my)**2 for b in y))**.5)
for yr in ('2025', '2026'):
    pts = [(r[i]['week_date'], ch(float(r[i-1]['vpg']), float(r[i]['vpg'])), ch(float(r[i-1]['nasdaq100']), float(r[i]['nasdaq100'])),
            ch(float(r[i-1]['usd_ils']), float(r[i]['usd_ils']))) for i in range(1, len(r)) if r[i]['week_date'].startswith(yr)]
    v = [p[1] for p in pts]; n = [p[2] for p in pts]; s = [p[3] for p in pts]
    beta = sum((a-st.mean(n))*(b-st.mean(v)) for a, b in zip(n, v))/sum((a-st.mean(n))**2 for a in n)
    print(f"{yr}: {len(pts)} weeks; VPG vs Nasdaq-100 corr {corr(v, n):+.2f}, beta {beta:.2f}; USD/ILS vs Nasdaq-100 corr {corr(s, n):+.2f}")
