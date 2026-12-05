# What the market priced at the June 30, 2026 peak versus today, on the same yardsticks the post uses.
from inputs import I, rows
P = {r['date']: float(r['close']) for r in rows('vpg_daily_yahoo_2010_2026.csv')}
peak_d = max((d for d in P if d >= '2026-01-01'), key=lambda d: P[d]); peak = P[peak_d]
now = I['price_used']; SH = I['diluted_shares_q3_2026']; e = I['street_eps_2028']
core, plan = 32.26, 6.07     # humanoid_option.py: core at peak-year multiples, management's humanoid plan
for lab, p in ((f"peak {peak_d}", peak), ("now (4 Dec 2026)", now)):
    extra = p - core - plan
    print(f"{lab}: ${p:.2f}; {p/e:.1f}x Street GAAP 2028 EPS ${e:.2f}; above core + humanoid plan ${extra:.2f}/share = ${extra*SH/1e6:,.0f}m")
print(f"fall from peak {now/peak-1:+.1%}; versus end-2025 close ${P['2025-12-31']:.2f}: {now/P['2025-12-31']-1:+.1%}")
low = min((d for d in P if d >= '2025-01-01'), key=lambda d: P[d])
print(f"versus the {low} low of ${P[low]:.2f}: {now/P[low]-1:+.0%}")
print(f"share of the above-plan premium gone since the peak: {1-(now-core-plan)/(peak-core-plan):.0%}")
