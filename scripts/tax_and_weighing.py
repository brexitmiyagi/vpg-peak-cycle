# Two checks on the Q4 set-up.
# 1) Is a 48% tax rate likely to persist? VPG's annual tax against pre-tax income, 2011-2025 (SEC XBRL),
#    and quarterly effective rates since 2019. 2015 is left out of the fit: $13.5m of tax on $0.5m of profit,
#    a valuation-allowance year.
# 2) Why Weighing revenue fell 11% in Q3 while its book-to-bill was 1.06 (Q3 press release and 10-Q tables).
import numpy as np
from inputs import rows
ann = {2011: (15.1, 4.3), 2012: (10.5, -1.2), 2013: (5.4, 1.1), 2014: (6.9, 2.9), 2016: (9.6, 3.2), 2017: (20.6, 6.2), 2018: (34.0, 10.3),
       2019: (26.4, 4.1), 2020: (18.3, 7.5), 2021: (25.9, 5.5), 2022: (45.1, 8.5), 2023: (38.4, 12.4), 2024: (17.6, 7.7), 2025: (8.8, 3.5)}  # $m pre-tax, tax
P = np.array([v[0] for v in ann.values()]); T = np.array([v[1] for v in ann.values()])
b, a = np.polyfit(P, T, 1)
print(f"annual tax = ${a:.2f}m + {b:.1%} of pre-tax income (R2 {np.corrcoef(P, T)[0,1]**2:.2f}); profit-weighted rate {T.sum()/P.sum():.1%}")
for p in (8, 20, 30, 40): print(f"   at ${p}m pre-tax the fit implies {(a+b*p)/p:.0%}")
# quarterly (Q1-Q3 only; Q4 is not reported as a quarter in XBRL), $m pre-tax and tax, since 2019
q = [('2019Q1', 11.44, 3.12), ('2019Q2', 7.58, 2.00), ('2019Q3', 6.41, 1.88), ('2020Q1', 4.87, 1.57), ('2020Q2', 2.43, 0.68), ('2020Q3', 7.77, 2.11),
     ('2021Q1', 6.71, 1.76), ('2021Q2', 4.33, 0.26), ('2021Q3', 7.11, 1.66), ('2022Q1', 8.43, 1.74), ('2022Q2', 13.47, 2.59), ('2022Q3', 12.47, 2.32),
     ('2023Q1', 9.20, 2.22), ('2023Q2', 11.73, 3.38), ('2023Q3', 8.78, 2.42), ('2024Q1', 8.15, 2.32), ('2024Q2', 6.96, 2.32), ('2024Q3', 0.55, 1.87),
     ('2025Q2', 0.90, 0.59), ('2025Q3', 9.89, 1.96), ('2026Q3', 2.84, 2.05)]
big = [t/p for _, p, t in q if p >= 6]; small = [(k, t/p) for k, p, t in q if p < 6]
print(f"{len(big)} quarters with pre-tax >= $6m: rates {min(big):.0%}-{max(big):.0%}; small-profit quarters: " + ", ".join(f"{k} {r:.0%}" for k, r in small))
print("10-Q Note 5: Q3 2026 rate 72.4% (GAAP), driven by geographic mix, valuation allowances and currency effects on non-US tax provisions")
W = {r['quarter']: r for r in rows('segment_backlog.csv') if r['segment'] == 'Weighing Solutions'}
for k in ('2025Q3', '2026Q1', '2026Q2', '2026Q3'):
    rev, btb = float(W[k]['revenue']), float(W[k]['book_to_bill'])
    print(f"Weighing {k}: revenue ${rev/1e6:.1f}m (GAAP), book-to-bill {btb:.2f}, implied orders ${rev*btb/1e6:.1f}m, backlog ${float(W[k]['backlog'])/1e6:.1f}m")
print("Q3 press release: adjusted Weighing revenue $26.9m (GAAP $24.6m after $2.3m tariff refunds), down 11.3% from $30.3m in Q2; adjusted bookings $28.6m, flat on Q2")
print("so Q2 revenue ran above orders (book-to-bill 0.94, backlog drawn down) and Q3 fell back toward the order rate; orders are flat on Q2 and about 17% above Q3 2025's ~$24.5m")
