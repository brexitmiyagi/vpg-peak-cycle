# Restructuring charges by quarter (SEC XBRL RestructuringCharges; Q4 = full year less nine months).
q = {'2025Q1': 395000, '2025Q2': 185000, '2025Q3': 214000, '2025Q4': 1490000-793000,
     '2026Q1': 449000, '2026Q2': 773000, '2026Q3': 275000}
print(", ".join(f"{k} ${v/1e6:.2f}m" for k, v in q.items()))
print(f"every quarter since the start of 2025: {len(q)} of {len(q)}, ${sum(q.values())/1e6:.2f}m in total; full-year 2024 was $1.06m")
from inputs import I
gap = (I['street_adj_eps_2028']-I['street_eps_2028'])*I['diluted_shares_q3_2026']
print(f"gap between adjusted and GAAP 2028 consensus: ${I['street_adj_eps_2028']-I['street_eps_2028']:.2f} a share, about ${gap/1e6:.1f}m after tax; the last four quarters of restructuring alone were ${(q['2025Q4']+q['2026Q1']+q['2026Q2']+q['2026Q3'])/1e6:.2f}m before tax")
