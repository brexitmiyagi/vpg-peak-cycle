# VPG's 50-day and 200-day simple moving averages, January 2025 to December 4, 2026.
# Daily closes in data/vpg_daily_yahoo_2010_2026.csv. I checked them against Seeking Alpha's
# price history on 5 Dec 2026: same 4,005 closes since 2011, same total, so either source gives this.
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'vpg_daily_yahoo_2010_2026.csv'))))
d = [r['date'] for r in rows]; c = [float(r['close']) for r in rows]
out = []
for i in range(len(c)):
    if d[i] < '2025-01-02': continue
    out.append((d[i], c[i], round(sum(c[i-49:i+1]) / 50, 2), round(sum(c[i-199:i+1]) / 200, 2)))
with open(os.path.join(HERE, '..', 'results', 'moving_averages.csv'), 'w') as f:
    f.write('date,close,ma50,ma200\n')
    for r in out: f.write(','.join(map(str, r)) + '\n')
for a, b in zip(out, out[1:]):
    if a[2] >= a[3] and b[2] < b[3]: print('50-day crosses under 200-day:', b[0])
last_above = max(r[0] for r in out if r[1] >= r[3])
print('last close at or above the 200-day:', last_above)
x = out[-1]
print(f"{x[0]}: close {x[1]}, 50-day {x[2]}, 200-day {x[3]}, {x[1]/x[3]-1:+.1%} vs the 200-day")
