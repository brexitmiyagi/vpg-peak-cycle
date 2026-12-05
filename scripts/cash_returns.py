# Free cash flow, capex intensity and return on capital, now and at the last two peaks.
from inputs import I, rows, SHARES
ocf = {2017: 22729000, 2018: 35379000, 2019: 30932000, 2020: 35313000, 2021: 33537000, 2022: 33029000, 2023: 45893000, 2024: 19815000, 2025: 14382000}   # 10-K XBRL
capex = {2017: 10092000, 2018: 13239000, 2019: 10529000, 2020: 22949000, 2021: 17061000, 2022: 21288000, 2023: 15154000, 2024: 9163000, 2025: 8031000}
rev = {2017: 254350000, 2018: 299794000, 2019: 283958000, 2020: 269812000, 2021: 317919000, 2022: 362580000, 2023: 355048000, 2024: 306522000, 2025: 307202000}
tax = {2018: 10344000/33989000, 2022: 8535000/45088000}
h = {int(r['year']): r for r in rows('history_annual.csv')}
eq = {2018: 218415000, 2022: 306547000}
print("capex as % of revenue: " + ", ".join(f"{y} {capex[y]/rev[y]:.1%}" for y in sorted(capex)) + f"; 2017-2025 average {sum(capex[y]/rev[y] for y in capex)/len(capex):.1%}")
o = I['ocf_fy2025'] - I['ocf_9m_2025'] + I['ocf_9m_2026']; c = I['capex_fy2025'] - I['capex_9m_2025'] + I['capex_9m_2026']
q = rows('vpg_quarterly_xbrl.csv')[-4:]; rv = sum(float(r['revenue']) for r in q); oi = sum(float(r['operating_income']) for r in q)
mc = SHARES*I['price_used']
print(f"trailing four quarters: operating cash flow ${o/1e6:.1f}m, capex ${c/1e6:.1f}m ({c/rv:.1%} of revenue), free cash flow ${(o-c)/1e6:.1f}m = {(o-c)/mc:.2%} yield on ${mc/1e6:.0f}m market cap")
ic = I['equity_vpg_2026_10_03'] + I['revolver_2026_10_03'] - I['cash_2026_10_03']
print(f"return on invested capital, trailing: NOPAT ${oi*(1-0.304)/1e6:.1f}m on ${ic/1e6:.0f}m = {oi*(1-0.304)/ic:.1%} (30.4% tax)")
for y in (2018, 2022):
    icy = eq[y] + float(h[y]['long_term_debt']) - float(h[y]['cash'])
    nop = float(h[y]['operating_income'])*(1-tax[y])
    print(f"{y} peak: NOPAT ${nop/1e6:.1f}m on ${icy/1e6:.0f}m = {nop/icy:.1%}; FCF ${(ocf[y]-capex[y])/1e6:.1f}m; capex {capex[y]/rev[y]:.1%} of revenue")
