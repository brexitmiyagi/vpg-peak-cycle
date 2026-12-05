# The Street's numbers against what VPG's own 15-year history says, and a target on both.
import datetime as d, numpy as np, statsmodels.api as sm, statistics as st
from inputs import I, rows
fx = [(d.date.fromisoformat(r['date']), float(r['usd_ils'])) for r in rows('fx_daily_2009.csv')]
def avg(a, b):
    x = [v for t, v in fx if a <= t <= b]; return sum(x)/len(x)
Q = rows('vpg_quarterly_xbrl.csv')
# refit the operating-margin model (same as margin_regression.py)
qq = []
for r in Q:
    a, b = d.date.fromisoformat(r['quarter_start']), d.date.fromisoformat(r['quarter_end']); rev = float(r['revenue'])
    qq.append(dict(end=b, rev=rev, om=float(r['operating_income'])/rev, ils=avg(a, b)))
Y = []
for q in qq:
    p = [x for x in qq if 350 <= (q['end']-x['end']).days <= 380]
    if p: Y.append((q['om']-p[0]['om'], np.log(q['ils']/p[0]['ils']), np.log(q['rev']/p[0]['rev'])))
m = sm.OLS(np.array([y[0] for y in Y]), sm.add_constant(np.array([[y[1], y[2]] for y in Y]))).fit(cov_type='HAC', cov_kwds={'maxlags': 4})
c0, cfx, crev = m.params
last4 = qq[-4:]
rev_ttm = sum(q['rev'] for q in last4); oi_ttm = sum(q['om']*q['rev'] for q in last4)
fx_ttm = sum(q['ils'] for q in last4)/4; spot = fx[-1][1]
base = (oi_ttm + I['restructuring_9m_2026'])/rev_ttm
print(f"trailing four quarters: revenue ${rev_ttm/1e6:.1f}m, GAAP operating income ${oi_ttm/1e6:.1f}m; adding back 9M restructuring, margin {base:.2%}")
print(f"USD/ILS trailing average {fx_ttm:.4f}, spot {fx[-1][0]} {spot:.4f}")
TAX, SH = 0.35, I['diluted_shares_q3_2026']   # tax is my assumption: VPG's rate was 39.3% in 2025
om27 = base + cfx*np.log(spot/fx_ttm) + crev*np.log(I['street_rev_2027']/rev_ttm)
om28 = om27 + crev*np.log(I['street_rev_2028']/I['street_rev_2027'])
out = {}
for y, om, rv, se in ((2027, om27, I['street_rev_2027'], I['street_eps_2027']), (2028, om28, I['street_rev_2028'], I['street_eps_2028'])):
    eps = om*rv*(1-TAX)/SH; out[y] = eps
    street_om = se*SH/(1-TAX)/rv
    print(f"{y}: on Street revenue ${rv/1e6:.1f}m, history-based operating margin {om:.1%} -> EPS ${eps:.2f} vs Street ${se:.2f} ({eps/se-1:+.0%}); Street EPS implies about {street_om:.1%} operating margin at {TAX:.0%} tax")
# VPG's own good-year multiples: year-end P/E when GAAP EPS was above $1
h = rows('history_annual.csv')
import json
pes = {2017: 25.15/1.07, 2018: 30.23/1.75, 2019: 34.0/1.63, 2021: 37.12/1.48, 2022: 38.65/2.63, 2023: 34.07/1.88}
print("year-end P/E in years with GAAP EPS above $1: " + ", ".join(f"{y} {v:.1f}x" for y, v in pes.items()) + f"; median {st.median(pes.values()):.1f}x, high {max(pes.values()):.1f}x")
p = I['price_used']
print(f"at ${p}: {p/I['street_eps_2027']:.1f}x Street 2027, {p/I['street_eps_2028']:.1f}x Street 2028; Street average target ${I['street_target_avg']} (low ${I['street_target_low']})")
med, hi = st.median(pes.values()), max(pes.values())
for lab, e in (('Street 2028', I['street_eps_2028']), ('history-based 2028', out[2028])):
    print(f"target on {lab} EPS ${e:.2f}: median {med:.1f}x -> ${e*med/1.10:.2f}; high {hi:.1f}x -> ${e*hi/1.10:.2f} (end-2027 value discounted a year at 10%)")
print(f"net margin check: Street 2028 net income ${I['street_eps_2028']*SH/1e6:.1f}m = {I['street_eps_2028']*SH/I['street_rev_2028']:.1%} of revenue; VPG's best year (2022) was 9.9%, median 2011-2025 4.5%")
