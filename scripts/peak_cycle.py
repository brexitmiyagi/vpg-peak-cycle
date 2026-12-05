# VPG's last two margin peaks, what the market paid for them, and what came next.
import json, datetime as d
from inputs import I, rows
h = {int(r['year']): r for r in rows('history_annual.csv')}
eps = {2017: 1.07, 2018: 1.75, 2019: 1.63, 2020: 0.79, 2021: 1.48, 2022: 2.63, 2023: 1.88, 2024: 0.74, 2025: 0.40}  # diluted GAAP EPS, 10-K XBRL
rev = {2017: 254350000, 2018: 299794000, 2019: 283958000, 2020: 269812000, 2021: 317919000, 2022: 362580000, 2023: 355048000, 2024: 306522000, 2025: 307202000}
for pk in (2018, 2022):
    om = lambda y: float(h[y]['operating_income'])/rev[y]
    px = lambda y: float(h[y]['year_end_close'])
    print(f"peak {pk}: operating margin {om(pk):.1%}; year-end P/E {px(pk)/eps[pk]:.1f}x; a year earlier the stock was {px(pk-1)/eps[pk]:.1f}x the peak EPS")
    print(f"   next two years: margin {om(pk+1):.1%}, {om(pk+2):.1%}; stock {px(pk):.2f} -> {px(pk+1):.2f} -> {px(pk+2):.2f} ({px(pk+2)/px(pk)-1:+.0%})")
SH, TAX = I['diluted_shares_q3_2026'], 0.30
for lab, e in (('Street GAAP (SA)', I['street_eps_2028']), ('Street adjusted (Nasdaq)', I['street_adj_eps_2028'])):
    om = e*SH/(1-TAX)/I['street_rev_2028']
    print(f"2028 {lab} EPS ${e:.2f} on ${I['street_rev_2028']/1e6:.1f}m revenue implies about {om:.1%} operating margin at a 30% tax rate; price ${I['price_used']} = {I['price_used']/e:.1f}x")
for m in (14.1, 14.7, 17.3):
    print(f"   at {m}x: GAAP ${I['street_eps_2028']*m:.2f}, adjusted ${I['street_adj_eps_2028']*m:.2f}; discounted a year at 10%: ${I['street_eps_2028']*m/1.1:.2f} / ${I['street_adj_eps_2028']*m/1.1:.2f}")
