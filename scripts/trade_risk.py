# How likely is a stop to be hit before a thesis works, and what does a defined-risk put spread cost?
# Stop odds use the reflection principle for a driftless random walk in log price: P(touch) = 2 x N(-ln(stop/price) / (vol x sqrt(t))).
# Rough: real prices have drift, jumps and fat tails, and a weekly-close stop is a little less likely to trigger.
from math import log, sqrt, erf
from inputs import I, rows
N = lambda x: 0.5*(1+erf(x/sqrt(2)))
px = I['price_used']
for vol in (0.66, 0.95):
    for stop in (60, 68, 80):
        p = 2*N(-log(stop/px)/(vol*sqrt(1.0)))
        print(f"vol {vol:.0%}: stop ${stop} (+{stop/px-1:.0%}) touched within 12 months about {p:.0%} of the time")
    s = px*__import__('math').exp(vol*1.0364)   # 2 x N(-1.0364) = 30%
    print(f"   a stop with only a 30% chance of being touched in a year sits near ${s:.0f} at {vol:.0%} vol")
p = {(r['expiry'], int(r['strike'])): r for r in rows('vpg_puts_2026_12_04.csv')}
print("put spreads, Nasdaq option chain as of Dec 4 2026 (delayed; quotes are wide and open interest tiny):")
for exp, hi, lo in (('2027-05-21', 50, 35), ('2027-05-21', 45, 35), ('2027-03-19', 50, 40)):
    a, b = p[(exp, hi)], p[(exp, lo)]
    worst = float(a['ask'])-float(b['bid']); mid = (float(a['bid'])+float(a['ask']))/2-(float(b['bid'])+float(b['ask']))/2
    w = hi-lo
    print(f"   {exp} {hi}/{lo}: costs ${mid:.2f} at mid (${worst:.2f} at the worst fill), pays up to ${w:.2f}; payoff {w/mid-mid/mid:.1f}x to {w/worst-1:.1f}x net; break-even ${hi-mid:.2f} to ${hi-worst:.2f}; open interest {a['open_interest']} and {b['open_interest']}")
