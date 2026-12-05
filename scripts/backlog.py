# Sensors backlog against revenue and capex, from the segment tables in VPG's 10-Qs (latest filing wins).
from inputs import rows, I
S = [r for r in rows('segment_backlog.csv') if r['segment'] == 'Sensors']
print("quarter  revenue  backlog  months of revenue  book-to-bill")
for r in S:
    rev, bl = float(r['revenue']), float(r['backlog'])
    print(f"{r['quarter']}  ${rev/1e6:5.1f}m  ${bl/1e6:5.1f}m  {bl/(rev/3):4.1f}  {float(r['book_to_bill']):.2f}")
q = {r['quarter']: r for r in S}
pk, tr = q['2022Q2'], q['2024Q4']
print(f"last cycle: backlog ${float(pk['backlog'])/1e6:.1f}m in 2022Q2 -> ${float(tr['backlog'])/1e6:.1f}m in 2024Q4 ({float(tr['backlog'])/float(pk['backlog'])-1:+.0%}); revenue ${float(pk['revenue'])/1e6:.1f}m -> ${float(tr['revenue'])/1e6:.1f}m ({float(tr['revenue'])/float(pk['revenue'])-1:+.0%})")
below = [r['quarter'] for r in S if '2022Q3' <= r['quarter'] <= '2024Q3' and float(r['book_to_bill']) < 1]
print(f"quarters with book-to-bill below 1 from 2022Q3 to 2024Q3: {len(below)} ({', '.join(below)})")
now = q['2026Q3']
print(f"now: backlog ${float(now['backlog'])/1e6:.1f}m = {float(now['backlog'])/(float(now['revenue'])/3):.1f} months of revenue, vs {float(pk['backlog'])/(float(pk['revenue'])/3):.1f} at the 2022Q2 high")
print(f"Sensors capex first nine months: ${I.get('sensors_capex_9m_2026', 8.0e6)/1e6:.1f}m vs ${I.get('sensors_capex_9m_2025', 3.4e6)/1e6:.1f}m (10-Q segment note)")
print("10-Q: backlog holds orders released for shipment in the next twelve months, and customers 'may cancel or reschedule ... in many instances without the payment of any penalty'")
