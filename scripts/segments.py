# Where the money is made, from the 10-Q segment note (segment operating income is before corporate costs, restructuring and share-based pay).
from inputs import I, rows, SHARES
s = rows('segments_q3_2026.csv')
for seg in ('Sensors', 'Weighing Solutions', 'Measurement Systems'):
    for per in ('Q3', '9M'):
        a = [r for r in s if r['segment'] == seg and r['period'] == f'{per} 2026'][0]; b = [r for r in s if r['segment'] == seg and r['period'] == f'{per} 2025'][0]
        ra, rb, oa, ob = float(a['revenue']), float(b['revenue']), float(a['segment_operating_income']), float(b['segment_operating_income'])
        print(f"{seg:>20} {per}: revenue {ra/rb-1:+.1%}, segment op income {oa/ob-1:+.1%}, margin {oa/ra:.1%} vs {ob/rb:.1%}, gross margin {a['gross_margin_pct']}% vs {b['gross_margin_pct']}%, capex ${float(a['capex'])/1e6:.1f}m vs ${float(b['capex'])/1e6:.1f}m"
              + (f", bookings ${float(a['bookings'])/1e6:.1f}m, book-to-bill {a['book_to_bill']}" if a['bookings'] else ''))
# same-basis multiple: GAAP operating income plus D&A, as in history_multiples.py
q = rows('vpg_quarterly_xbrl.csv')[-4:]
oi = sum(float(r['operating_income']) for r in q)
da = 15921000 - 11878000 + 12482000   # FY2025 D&A less 9M 2025 plus 9M 2026, from the 10-K and 10-Q
ev = SHARES*I['price_used'] + I['revolver_2026_10_03'] - I['cash_2026_10_03']
print(f"trailing GAAP EBITDA ${(oi+da)/1e6:.1f}m (operating income ${oi/1e6:.1f}m + D&A ${da/1e6:.1f}m); EV ${ev/1e6:.0f}m -> {ev/(oi+da):.1f}x, same basis as the 8.5x 2011-2025 median")
