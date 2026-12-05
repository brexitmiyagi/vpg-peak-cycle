# What the stock is worth if the three-year plan lands, half lands, or nothing changes.
# Value at end-2027 = 2028 EBITDA x multiple + net cash, per share, discounted one year at 10%.
import statistics
from inputs import I, SHARES, rows
rev26 = I['revenue_9m_2026'] + (I['q4_2026_guide_low'] + I['q4_2026_guide_high'])/2
g = (I['plan_growth_low'] + I['plan_growth_high'])/2
rev28 = rev26 * (1+g)**2
net_cash = I['cash_2026_10_03'] - I['revolver_2026_10_03']
ttm_m = (I['adj_ebitda_q4_2025']+I['adj_ebitda_q1_2026']+I['adj_ebitda_q2_2026']+I['adj_ebitda_q3_2026'])/rev26
hist = []
for r in rows('history_annual.csv'):
    ev = float(r['year_end_close'])*float(r['diluted_shares']) + float(r['long_term_debt']) - float(r['cash'])
    hist.append(ev/(float(r['operating_income'])+float(r['dep_and_amort'])))
med = statistics.median(hist); hi = sorted(hist)[-2]  # second highest, leaves out the 2025 humanoid year
plan_m = (I['plan_ebitda_margin_low']+I['plan_ebitda_margin_high'])/2
print(f"2026E revenue ${rev26/1e6:.1f}m, 2028E ${rev28/1e6:.1f}m at {g:.0%} a year; trailing adj EBITDA margin about {ttm_m:.1%}")
print(f"multiples: median {med:.1f}x, pre-2025 high {hi:.1f}x")
def v(margin, mult):
    return (rev28*margin*mult + net_cash)/SHARES/1.10
S = [('plan lands, old high multiple', plan_m, hi, .15), ('plan lands, median multiple', plan_m, med, .35),
     ('half the margin gain', (plan_m+ttm_m)/2, med, .35), ('margin stays where it is', ttm_m, med, .15)]
ev = 0
for name, mg, mu, w in S:
    x = v(mg, mu); ev += w*x
    print(f"{name:>32}: margin {mg:.1%} x {mu:.1f}x -> ${x:.2f}  (weight {w:.0%})")
p = I['price_used']
print(f"weighted value ${ev:.2f} vs ${p} = {ev/p-1:+.0%}")
n = I['atm_max_gross']/p
after = (ev*SHARES + I['atm_max_gross']*(1-I['atm_max_commission']))/(SHARES+n)
print(f"if the whole ATM sells at ${p}: weighted value per share becomes ${after:.2f}")
# the margin the price needs at the median multiple
need = ((p*1.10*SHARES) - net_cash)/med/rev28
print(f"at ${p} and {med:.1f}x the 2028 EBITDA margin needed is {need:.1%} (plan {I['plan_ebitda_margin_low']:.1%}-{I['plan_ebitda_margin_high']:.1%})")
# odds on the plan landing that today's price implies, keeping the 30/70 split inside each branch
vals = [v(mg, mu) for _, mg, mu, _ in S]
plan = .3*vals[0] + .7*vals[1]; miss = .7*vals[2] + .3*vals[3]
print(f"odds on the plan landing needed to justify ${p}: {(p-miss)/(plan-miss):.0%}")
# same scenarios with today's shekel: add the pooled FX estimate from fx_shekel.py ($5.3m a year) to the starting margin
fx = 5.3e6/rev26
S2 = [(n, (mg + fx) if 'plan lands' not in n else mg, mu, w) for n, mg, mu, w in S]
S2 = [(n, ((plan_m + ttm_m + fx)/2 if n.startswith('half') else mg), mu, w) for n, mg, mu, w in S2]
ev2 = sum(w*v(mg, mu) for _, mg, mu, w in S2)
for n, mg, mu, w in S2: print(f"  at spot shekel: {n:>32}: margin {mg:.1%} -> ${v(mg, mu):.2f}")
print(f"weighted value with the shekel at spot ${ev2:.2f} vs ${p} = {ev2/p-1:+.0%}")
