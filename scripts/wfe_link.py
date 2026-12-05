# Does chip-equipment spending lead VPG's revenue? Applied Materials + Lam + KLA quarterly revenue (SEC XBRL,
# fiscal Q4s filled as full year less nine months, mapped to the nearest calendar quarter) against VPG revenue.
import numpy as np
from inputs import I, rows
W = {}; V = {}
for r in rows('wfe_quarterly.csv'):
    k = (int(r['year']), int(r['quarter'])); W[k] = float(r['big3_total'])
    if r['vpg_revenue']: V[k] = float(r['vpg_revenue'])
keys = sorted(W)
def yoy(D, k): p = (k[0]-1, k[1]); return np.log(D[k]/D[p]) if p in D and k in D else None
def pairs(lead):
    xs, ys = [], []
    for k in V:
        if k < (2011, 1) or k not in keys: continue
        i = keys.index(k)
        if i-lead < 0: continue
        a, b = yoy(W, keys[i-lead]), yoy(V, k)
        if a is not None and b is not None: xs.append(a); ys.append(b)
    return xs, ys
for lead in range(5):
    xs, ys = pairs(lead); print(f"equipment revenue growth {lead} quarters earlier vs VPG revenue growth: correlation {np.corrcoef(xs, ys)[0,1]:.2f} (n={len(xs)})")
xs, ys = pairs(3); b1, b0 = np.polyfit(xs, ys, 1)
print(f"VPG growth = {b0:+.3f} + {b1:.2f} x equipment growth three quarters earlier, R2 {np.corrcoef(xs, ys)[0,1]**2:.2f}")
for k in keys[-3:]:
    g = yoy(W, k)
    if g is None: continue
    print(f"big three {k[0]}Q{k[1]} {np.exp(g)-1:+.1%} -> VPG revenue three quarters later {np.exp(b0+b1*g)-1:+.1%}")
g = np.log(1+I['semi_wfe_growth_2027'])
print(f"SEMI's 2027 wafer-fab equipment growth {I['semi_wfe_growth_2027']:.1%} -> VPG revenue growth about {np.exp(b0+b1*g)-1:+.1%}; Street 2027 {I['street_rev_2027']/340.9e6-1:+.1%}, my base {385.5/340.9-1:+.1%}")
