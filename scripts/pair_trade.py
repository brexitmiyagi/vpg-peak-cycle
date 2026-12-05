# Short VPG against long Sensata: hedge ratio, how much of VPG's risk the hedge removes, and the shekel leg.
import numpy as np
from inputs import I, rows
r = rows('pair_daily.csv')
d = [x['date'] for x in r]; v = np.array([float(x['vpg']) for x in r]); s = np.array([float(x['st']) for x in r])
f = np.array([float(x['usd_ils']) if x['usd_ils'] != 'nan' else np.nan for x in r])
idx = list(range(len(r)-1, -1, -5))[::-1]   # weekly, ending on the last date
def stats(n, lab):
    ii = idx[-(n+1):]; rv = np.diff(np.log(v[ii])); rs = np.diff(np.log(s[ii])); rf = np.diff(np.log(f[ii]))
    beta = np.cov(rv, rs)[0,1]/np.var(rs, ddof=1); c = np.corrcoef(rv, rs)[0,1]
    resid = rv - beta*rs
    ok = ~np.isnan(rf); bf = np.cov(rv[ok], rf[ok])[0,1]/np.var(rf[ok], ddof=1)
    print(f"{lab}: VPG weekly vol {rv.std(ddof=1)*52**.5:.0%}, Sensata {rs.std(ddof=1)*52**.5:.0%}, correlation {c:.2f}, beta to Sensata {beta:.2f}; pair vol {resid.std(ddof=1)*52**.5:.0%} (hedge removes {1-resid.var()/rv.var():.0%} of variance); VPG beta to USD/ILS {bf:.2f}")
    return beta
b1 = stats(52, 'last 52 weeks'); stats(156, 'last 156 weeks')
print(f"so per $100 short VPG, about ${100*b1:.0f} long Sensata on the one-year beta")
print(f"borrow: {I['vpg_borrow_fee_ibkr']:.2%} a year at Interactive Brokers (one source, no timestamp); short interest {1282758/344325:.1f} days of volume")
