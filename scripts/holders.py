# Who sold, who bought, and at roughly what price. Quarter-end holdings from 13F filings (CUSIP 92835K103),
# each quarter's change priced at that quarter's volume-weighted average (typical price x volume, Yahoo daily data).
# Holdings before 2025 are priced at the Q4 2024 average because their real cost is unknown.
from collections import defaultdict
from inputs import rows, I
d = rows('vpg_daily_2024_2026.csv')
q = defaultdict(lambda: [0.0, 0.0])
for r in d:
    y, m = int(r['date'][:4]), int(r['date'][5:7]); k = f"{y}-{[3,6,9,12][(m-1)//3]:02d}"
    tp = (float(r['high'])+float(r['low'])+float(r['close']))/3; v = float(r['volume'])
    q[k][0] += tp*v; q[k][1] += v
vwap = {k: a/b for k, (a, b) in q.items()}
print("quarterly volume-weighted price: " + ", ".join(f"{k} ${v:.2f}" for k, v in sorted(vwap.items()) if k >= '2024-12'))
H = defaultdict(dict)
for r in rows('holders_13f.csv'): H[r['holder']][r['quarter_end'][:7]] = int(r['shares'])
px = I['price_used']
for h, s in H.items():
    qs = sorted(s); pos = 0; cost = 0.0; proceeds = 0.0; sold = 0; line = []
    for k in qs:
        chg = s[k] - pos; p = vwap[k]
        if chg > 0: cost += chg*p
        elif chg < 0:
            avg = cost/pos; cost += chg*avg; proceeds += -chg*p; sold += -chg
        pos = s[k]; line.append(f"{k} {s[k]:,} ({chg:+,} @ ~${p:.0f})")
    print(h); print("   " + "; ".join(line))
    if pos: print(f"   holds {pos:,} at an estimated average cost of ${cost/pos:.2f}; at ${px:.2f} that is {px/(cost/pos)-1:+.0%}")
    if sold: print(f"   sold {sold:,} shares since 2025 at an estimated ${proceeds/sold:.2f} average")
