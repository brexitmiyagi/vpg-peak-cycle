# Three cases, probability-weighted, and the odds the price implies for the bull case.
# Bear, rebuilt from the 2022-24 downturn: from the 2026E segment base (bottom_up_2027.py), Sensors falls 15%
#   (mild) to 36% (its 2022Q2-2024Q4 peak-to-trough), Weighing 0% to 16% and Measurement Systems 0% to 4%
#   (their 2022 to 2024 second-half-average declines), with operating margin of 8% (mild) or 5% (severe;
#   VPG ran 5.5% in 2024 and 4.5% in 2025). Earnings get VPG's median year-end P/E from 2016-25 in years EPS
#   was at least $0.70 (22.2x: trough-year multiples run high), as an end-2028 value discounted two years.
# Base: my own 2028 GAAP EPS (quarterly_estimates.py, includes management's humanoid plan).
# Bull: management's three-year plan lands in full (EPS $3.19, bottom_up_2027.py).
# One multiple rule for all three: the same 22.2x on 2028 EPS, as an end-2028 value discounted two years at 10%.
# 22.2x is generous to the base and bull cases, because trough-year multiples pull the median up.
import os
from inputs import I
HERE = os.path.dirname(os.path.abspath(__file__))
px = I['price_used']; SH = I['diluted_shares_q3_2026']; TAX = 0.25
seg = {'Sensors': 144.6e6, 'Weighing': 110.5e6, 'MS': 85.8e6}
PE = 22.2
def bear(ds, dw, dm, m):
    rev = seg['Sensors']*(1-ds) + seg['Weighing']*(1-dw) + seg['MS']*(1-dm)
    eps = rev*m*(1-TAX)/SH
    return rev, eps, eps*PE/1.1**2
mild = bear(0.15, 0.0, 0.0, 0.08); severe = bear(0.36, 0.16, 0.04, 0.05)
for lab, (rev, eps, v) in (('mild', mild), ('severe', severe)):
    print(f"bear {lab}: revenue ${rev/1e6:.1f}m, EPS ${eps:.2f}, value ${v:.2f}")
print(f"for reference, VPG closed 2024, the last trough, at $23.47 on EPS of $0.74")
my28, my28_lo_tax, my28_hi_tax = [float(x) for x in open(os.path.join(HERE, '..', 'results', 'my_2028_eps.txt')).read().split(',')]
vals = {'bear': (mild[2]+severe[2])/2, 'base': my28*PE/1.1**2, 'bull': 3.19*PE/1.1**2}
print(f"base uses my 2028 GAAP EPS ${my28:.2f}; bull uses ${3.19:.2f}; all at {PE}x, discounted two years")
probs = {'bear': 0.30, 'base': 0.45, 'bull': 0.25}
for k in vals: print(f"{k}: ${vals[k]:.2f} ({vals[k]/px-1:+.0%}), probability {probs[k]:.0%}")
w = sum(vals[k]*probs[k] for k in vals)
print(f"probability-weighted value ${w:.2f} ({w/px-1:+.0%}) against ${px:.2f}")
rest = (vals['bear']*probs['bear'] + vals['base']*probs['base'])/(probs['bear']+probs['base'])
print(f"holding the bear/base split, the price needs {(px-rest)/(vals['bull']-rest):.0%} odds on the bull case")
# fair-value range: base-case tax at 19% or 32% (bear and bull unchanged), and the weights moved 10 points either way
rng = []
for e in (my28_hi_tax, my28, my28_lo_tax):
    for pb, pbase, pbull in ((0.40, 0.45, 0.15), (0.30, 0.45, 0.25), (0.20, 0.45, 0.35)):
        rng.append(pb*vals['bear'] + pbase*e*PE/1.1**2 + pbull*vals['bull'])
print(f"fair-value range across base tax 19-32% and bear/bull weights +/-10 points: ${min(rng):.2f} to ${max(rng):.2f}")
print("the probabilities are my judgement; change them and rerun")
