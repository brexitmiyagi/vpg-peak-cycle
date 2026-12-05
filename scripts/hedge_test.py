# Which hedge takes the most risk out of a VPG short? Weekly log returns (every fifth trading day, Yahoo adjusted
# closes), beta-hedged, over the last 52 and 156 weeks. Chip-equipment basket = equal-weight AMAT, LRCX, KLAC.
import numpy as np
from inputs import rows
r = rows('hedge_daily.csv')
cols = ['VPG', 'ST', 'SMH', 'SOXX', 'PSCI', 'IWM', 'XLI', 'AMAT', 'LRCX', 'KLAC']
P = {c: np.array([float(x[c]) for x in r]) for c in cols}
idx = list(range(len(r)-1, -1, -5))[::-1]
def ret(c, ii): return np.diff(np.log(P[c][ii]))
names = {'ST': 'Sensata', 'SMH': 'VanEck Semiconductor ETF', 'SOXX': 'iShares Semiconductor ETF', 'PSCI': 'Invesco S&P SmallCap Industrials ETF', 'IWM': 'iShares Russell 2000 ETF', 'XLI': 'Industrial Select Sector SPDR', 'BASKET': 'equal-weight AMAT/LRCX/KLAC'}
for n in (52, 156):
    ii = idx[-(n+1):]; v = ret('VPG', ii)
    print(f"last {n} weeks: VPG annualised vol {v.std(ddof=1)*52**.5:.0%}")
    hedges = {k: ret(k, ii) for k in ['ST', 'SMH', 'SOXX', 'PSCI', 'IWM', 'XLI']}
    hedges['BASKET'] = (ret('AMAT', ii)+ret('LRCX', ii)+ret('KLAC', ii))/3
    res = []
    for k, h in hedges.items():
        b = np.cov(v, h)[0,1]/np.var(h, ddof=1); e = v - b*h
        res.append((1-e.var()/v.var(), k, b, np.corrcoef(v, h)[0,1], e.std(ddof=1)*52**.5))
    for rem, k, b, c, ev in sorted(res, reverse=True):
        print(f"   {names[k]:38s} beta {b:4.2f}  corr {c:.2f}  removes {rem:.0%} of variance  hedged vol {ev:.0%}")
