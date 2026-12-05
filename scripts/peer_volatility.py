# Does the market pay less for cyclical margins? Operating-margin swings 2015-2025 against today's 2028 P/E.
import statistics as st, numpy as np
from inputs import rows
m = {}
for r in rows('peers_annual_xbrl.csv'):
    y = int(r['year'])
    if 2015 <= y <= 2025: m.setdefault(r['ticker'], {})[y] = float(r['operating_income'])/float(r['revenue'])
pe = {}
for r in rows('peers.csv'): pe[r['ticker']] = float(r['close_2026_12_03'])/float(r['eps_fy2'])
res = {}
for t, v in m.items():
    s = [v[y] for y in sorted(v)]
    dd = max(s[i]-s[j] for i in range(len(s)) for j in range(i, len(s)))
    cv = st.pstdev(s)/st.mean(s); res[t] = cv
    print(f"{t:5s} 2015-25 operating margin: mean {st.mean(s):.1%}, high {max(s):.1%}, low {min(s):.1%}, worst peak-to-trough {dd*100:.1f} pts ({dd/max(s):.0%} of the high), variation {cv:.2f}; 2028 P/E {pe[t]:.1f}x")
p = [t for t in res if t != 'VPG']
b1, b0 = np.polyfit([res[t] for t in p], [pe[t] for t in p], 1)
print(f"peers only: 2028 P/E = {b0:.1f} {b1:+.1f} x variation (n={len(p)}); at VPG's {res['VPG']:.2f}: {b0+b1*res['VPG']:.1f}x vs actual {pe['VPG']:.1f}x")
print("note: ESCO before 2023 uses EBIT (no operating income tag); Sensata 2023-24 include goodwill impairments")
