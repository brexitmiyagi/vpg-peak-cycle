# Running tally of what the $200m at-the-market program could have sold since it went live on November 25.
# Agents usually sell a slice of daily volume; I show 5%, 10% and 20%. These are ceilings for planning,
# not estimates of actual sales, which only the 10-Q/10-K or an 8-K will show. Rerun with fresh daily data.
from inputs import rows, I
d = [r for r in rows('vpg_daily_2024_2026.csv') if r['date'] >= '2026-11-25']
cum = {0.05: [0, 0.0], 0.10: [0, 0.0], 0.20: [0, 0.0]}
print("date        close   volume   cumulative shares / $ at 10%")
for r in d:
    v = float(r['volume']); tp = (float(r['high'])+float(r['low'])+float(r['close']))/3
    for p in cum: cum[p][0] += v*p; cum[p][1] += v*p*tp
    print(f"{r['date']}  {float(r['close']):6.2f}  {int(v):8,}  {cum[0.10][0]:10,.0f} / ${cum[0.10][1]/1e6:5.1f}m")
tot = sum(float(r['volume']) for r in d)
print(f"{len(d)} sessions, {tot:,.0f} shares traded")
for p, (s, usd) in cum.items():
    print(f"at {p:.0%} of volume: {s:,.0f} shares, ${usd/1e6:.1f}m gross ({usd/I['atm_max_gross']:.0%} of the program), {s/(I['common_shares_2026_11_24']+I['class_b_shares_2026_11_24']):.1%} more shares")
lo = min(float(r['low']) for r in d); hi = max(float(r['high']) for r in d)
print(f"range since launch: ${lo:.2f} to ${hi:.2f}; close {d[-1]['date']} ${float(d[-1]['close']):.2f}")
