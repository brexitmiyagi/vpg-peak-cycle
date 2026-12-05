# Year-end EV / EBITDA since 2011. EBITDA here is GAAP operating income plus D&A, so it is rougher than the adjusted number.
import statistics
from inputs import rows, I, SHARES
m = []
for r in rows('history_annual.csv'):
    ev = float(r['year_end_close'])*float(r['diluted_shares']) + float(r['long_term_debt']) - float(r['cash'])
    eb = float(r['operating_income']) + float(r['dep_and_amort'])
    m.append(ev/eb); print(r['year'], f"EV ${ev/1e6:,.0f}m  EBITDA ${eb/1e6:.1f}m  {ev/eb:.1f}x")
print(f"median 2011-2025 {statistics.median(m):.1f}x, high {max(m):.1f}x, low {min(m):.1f}x")
ev_now = SHARES*I['price_used'] + I['revolver_2026_10_03'] - I['cash_2026_10_03']
ttm = I['adj_ebitda_q4_2025']+I['adj_ebitda_q1_2026']+I['adj_ebitda_q2_2026']+I['adj_ebitda_q3_2026']
print(f"today: EV ${ev_now/1e6:,.0f}m on trailing adjusted EBITDA ${ttm/1e6:.1f}m = {ev_now/ttm:.1f}x")
