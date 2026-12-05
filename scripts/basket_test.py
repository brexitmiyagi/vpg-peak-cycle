# Does the same shekel effect show up across other US-listed companies with Israeli cost bases?
# 12 firms that file 10-Qs with quarterly XBRL and discuss NIS-denominated costs. Firm fixed effects, errors clustered by firm.
import datetime as d, numpy as np, statsmodels.api as sm
from inputs import rows
fx = [(d.date.fromisoformat(r['date']), float(r['usd_ils'])) for r in rows('fx_daily_2009.csv')]
def avg(a, b):
    x = [v for t, v in fx if a <= t <= b]; return sum(x)/len(x) if x else None
data = {}
for r in rows('basket_quarterly_xbrl.csv'):
    rev = float(r['revenue'])
    if rev <= 0: continue
    a, b = d.date.fromisoformat(r['quarter_start']), d.date.fromisoformat(r['quarter_end'])
    data.setdefault(r['ticker'], []).append(dict(end=b, rev=rev, om=float(r['operating_income'])/rev, fx=avg(a, b)))
P = []
for k, Q in data.items():
    for q in Q:
        p = [x for x in Q if 350 <= (q['end']-x['end']).days <= 380]
        if p: P.append(dict(t=k, end=q['end'], dom=q['om']-p[0]['om'], dfx=np.log(q['fx']/p[0]['fx']), drev=np.log(q['rev']/p[0]['rev'])))
T = sorted(data)
def panel(rs, lab):
    rs = [r for r in rs if abs(r['dom']) < 1]
    y = np.array([r['dom'] for r in rs]); lo, hi = np.percentile(y, [2, 98]); y = np.clip(y, lo, hi)
    X = np.column_stack([[r['dfx'] for r in rs], [r['drev'] for r in rs]]); tk = [r['t'] for r in rs]
    for k in set(tk):
        i = [j for j, t in enumerate(tk) if t == k]; y[i] -= y[i].mean(); X[i] -= X[i].mean(axis=0)
    m = sm.OLS(y, X).fit(cov_type='cluster', cov_kwds={'groups': np.array([T.index(t) for t in tk])})
    print(f"{lab}: {len(y)} firm-quarters, {len(set(tk))} firms; shekel coef {m.params[0]:+.3f} (t {m.tvalues[0]:.2f}), revenue coef {m.params[1]:+.3f} (t {m.tvalues[1]:.2f})")
panel(P, 'all 12')
panel([r for r in P if r['t'] != 'VPG'], 'without VPG')
for k in T:
    rs = [r for r in P if r['t'] == k and abs(r['dom']) < 1]
    y = np.array([r['dom'] for r in rs]); X = sm.add_constant(np.column_stack([[r['dfx'] for r in rs], [r['drev'] for r in rs]]))
    m = sm.OLS(y, X).fit(cov_type='HAC', cov_kwds={'maxlags': 4})
    print(f"  {k}: {len(rs)} quarters, shekel coef {m.params[1]:+.3f} (t {m.tvalues[1]:.2f})")
