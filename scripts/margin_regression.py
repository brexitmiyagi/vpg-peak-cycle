# 15 years of VPG quarters: does the shekel move the margin once you control for volume?
# Year-on-year changes, quarter vs the same quarter a year earlier. Newey-West errors (4 lags) because the changes overlap.
import csv, datetime as d, numpy as np, statsmodels.api as sm
from inputs import I, rows
fx = [(d.date.fromisoformat(r['date']), float(r['usd_ils']), float(r['eur_usd']), float(r['usd_inr'])) for r in rows('fx_daily_2009.csv')]
def avg(a, b, k):
    x = [r[k] for r in fx if a <= r[0] <= b]; return sum(x)/len(x)
Q = []
for r in rows('vpg_quarterly_xbrl.csv'):
    a, b = d.date.fromisoformat(r['quarter_start']), d.date.fromisoformat(r['quarter_end']); rev = float(r['revenue'])
    Q.append(dict(end=b, rev=rev, gm=float(r['gross_profit'])/rev, om=float(r['operating_income'])/rev, ils=avg(a, b, 1), eur=avg(a, b, 2), inr=avg(a, b, 3)))
Y = []
for q in Q:
    p = [x for x in Q if 350 <= (q['end']-x['end']).days <= 380]
    if p:
        p = p[0]
        Y.append(dict(end=q['end'], dgm=q['gm']-p['gm'], dom=q['om']-p['om'], dils=np.log(q['ils']/p['ils']),
                      deur=np.log(q['eur']/p['eur']), dinr=np.log(q['inr']/p['inr']), drev=np.log(q['rev']/p['rev'])))
print(f"{len(Q)} quarters from {Q[0]['end']} to {Q[-1]['end']}; {len(Y)} year-on-year changes")
def fit(rs, dep, cols):
    y = np.array([r[dep] for r in rs]); X = sm.add_constant(np.column_stack([[r[c] for r in rs] for c in cols]))
    return sm.OLS(y, X).fit(cov_type='HAC', cov_kwds={'maxlags': 4})
def show(m, cols, lab):
    print(f"{lab}: n {int(m.nobs)}, R2 {m.rsquared:.2f}; " + "; ".join(f"{c} {b:+.3f} (t {t:.2f})" for c, b, t in zip(['const']+cols, m.params, m.tvalues)))
for dep in ('dgm', 'dom'):
    for cols in (['dils'], ['dils', 'drev'], ['dils', 'drev', 'deur', 'dinr']):
        show(fit(Y, dep, cols), cols, dep)
for lab, rs in (('2011-2019', [r for r in Y if r['end'].year <= 2019]), ('2020-2026', [r for r in Y if r['end'].year >= 2020])):
    show(fit(rs, 'dgm', ['dils', 'drev']), ['dils', 'drev'], 'dgm ' + lab)
tr = [r for r in Y if r['end'].year <= 2020]; te = [r for r in Y if r['end'].year >= 2021]
m = fit(tr, 'dgm', ['dils', 'drev'])
pred = [m.params[0] + m.params[1]*r['dils'] + m.params[2]*r['drev'] for r in te]; act = [r['dgm'] for r in te]
print(f"out of sample: fit to 2011-2020, predict {len(te)} quarters 2021-2026: correlation {np.corrcoef(pred, act)[0,1]:.2f}, direction right {sum((p > 0) == (a > 0) for p, a in zip(pred, act))} of {len(te)}")
mg = fit(Y, 'dgm', ['dils', 'drev']); mo = fit(Y, 'dom', ['dils', 'drev'])
rev = 340.9e6
print(f"a 10% weaker shekel (USD/ILS up 10%): gross margin {mg.params[1]*np.log(1.1)*100:+.2f} pts, about ${mg.params[1]*np.log(1.1)*rev/1e6:.1f}m a year; operating margin {mo.params[1]*np.log(1.1)*100:+.2f} pts, about ${mo.params[1]*np.log(1.1)*rev/1e6:.1f}m")
lo, hi = mg.params[1]-mg.bse[1], mg.params[1]+mg.bse[1]
print(f"gross margin effect, one standard error either side: {lo*np.log(1.1)*100:+.2f} to {hi*np.log(1.1)*100:+.2f} pts per 10%")
# fitted vs actual for the chart
import os
from inputs import HERE
with open(os.path.join(HERE, '..', 'results', 'margin_fit_series.csv'), 'w') as f:
    f.write('quarter_end,actual_change_pts,model_pts,shekel_part_pts\n')
    for r in Y:
        fitv = mg.params[0] + mg.params[1]*r['dils'] + mg.params[2]*r['drev']
        f.write(f"{r['end']},{r['dgm']*100:.2f},{fitv*100:.2f},{mg.params[1]*r['dils']*100:.2f}\n")
show(fit(Y, 'dgm', ['drev']), ['drev'], 'dgm revenue only')
spot = fx[-1]; q3 = avg(d.date(2026, 7, 5), d.date(2026, 10, 3), 1)
up = mo.params[1]*np.log(spot[1]/q3)
print(f"spot {spot[0]} USD/ILS {spot[1]:.4f} vs Q3 2026 average {q3:.4f}: operating margin {up*100:+.2f} pts, about ${up*rev/1e6:.1f}m a year on ${rev/1e6:.1f}m revenue")
# baseline: does a naive "margin follows revenue" rule call the same quarters as well?
naive = [((r['drev'] > 0) == (r['dgm'] > 0)) for r in te]
print(f"naive baseline (sign of revenue change), same 23 quarters: {sum(naive)} of {len(te)}")
mr = fit(tr, 'dgm', ['drev']); predr = [mr.params[0] + mr.params[1]*r['drev'] for r in te]
print(f"revenue-only model fit to 2011-2020: direction right {sum((p > 0) == (a > 0) for p, a in zip(predr, act))} of {len(te)}, correlation {np.corrcoef(predr, act)[0,1]:.2f}")
# acquisitions: VPG closed deals in 2013, 2015, 2016, 2019, 2021 and 2024 (10-K cash flow statements); dummy for quarters within a year after
acq = {2013, 2015, 2016, 2019, 2021, 2024}
for r in Y: r['acq'] = 1.0 if (r['end'].year in acq) else 0.0
show(fit(Y, 'dgm', ['dils', 'drev', 'acq']), ['dils', 'drev', 'acq'], 'dgm with acquisition-year dummy')
