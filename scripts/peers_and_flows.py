# The KKR price for Spectris, run on VPG; short interest; insiders.
from inputs import I, SHARES, rows
ev = I['spectris_ev_gbp']; op = I['spectris_adj_op_profit_2024_gbp']; da = I['spectris_adj_da_2024_gbp']
m = ev/(op+da)
print(f"Spectris: EV GBP{ev/1e9:.1f}bn / 2024 adjusted operating profit {ev/op:.1f}x / adjusted EBITDA (op + D&A) {m:.1f}x")
ttm = I['adj_ebitda_q4_2025']+I['adj_ebitda_q1_2026']+I['adj_ebitda_q2_2026']+I['adj_ebitda_q3_2026']
net_cash = I['cash_2026_10_03'] - I['revolver_2026_10_03']
print(f"VPG at {m:.1f}x trailing adjusted EBITDA ${ttm/1e6:.1f}m: ${(ttm*m+net_cash)/SHARES:.2f} a share")
si = rows('short_interest.csv')
last = si[-1]; first = [r for r in si if r['settlement_date']=='2025-12-31'][0]
print(f"short interest {first['settlement_date']} {int(first['short_shares']):,} -> {last['settlement_date']} {int(last['short_shares']):,} "
      f"= {int(last['short_shares'])/I['common_shares_2026_11_24']:.1%} of common; peak {max(int(r['short_shares']) for r in si):,}")
f4 = rows('insider_form4.csv')
opn = [r for r in f4 if r['code'].startswith(('S ','P '))]
print(f"Form 4s since Jun 2025: {len(f4)}; open-market trades: {len(opn)} -> " + "; ".join(f"{r['owner']} {r['code']} {r['shares']} @ {r['price']} on {r['transaction_date']}" for r in opn))
