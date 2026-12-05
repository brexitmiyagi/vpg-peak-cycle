# How past order surges in passive components ended, from Vishay Intertechnology's 10-Q metric tables
# (company book-to-bill from 2015; Resistors segment from 2019). Latest filing wins for each quarter.
from inputs import rows
S = {}
for r in rows('vsh_book_to_bill.csv'): S.setdefault(r['series'], {})[r['quarter']] = float(r['book_to_bill'])
for s, d in S.items():
    print(s + ": " + " ".join(f"{k}:{v:.2f}" for k, v in sorted(d.items())))
t = S['total']
for pk in ('2017Q1', '2018Q1', '2021Q1'):
    later = [(k, v) for k, v in sorted(t.items()) if k > pk][:12]
    lo = min(later, key=lambda x: x[1]); first = next((k for k, v in later if v < 1.0), None)
    print(f"Vishay total book-to-bill {t[pk]:.2f} in {pk}: first quarter below 1.0 was {first}; low {lo[1]:.2f} in {lo[0]}")
r = S['resistors']
print(f"Resistors segment now {r['2026Q3']:.2f} (2026Q3), highest since {max((k for k in r if k < '2026Q3' and r[k] >= r['2026Q3']), default='the series began in 2019')}; 2021Q1 peak {r['2021Q1']:.2f} fell to {min(v for k, v in r.items() if '2021Q2' <= k <= '2024Q4'):.2f}")
