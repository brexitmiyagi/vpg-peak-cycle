# Like for like: what the market paid two years ahead of VPG's last two peaks, for VPG and for the S&P 500.
# History uses the EPS that actually came (perfect foresight); today uses the Street's 2028.
from inputs import I, rows
h = {int(r['year']): float(r['year_end_close']) for r in rows('history_annual.csv')}
eps = {2018: 1.75, 2022: 2.63}   # VPG diluted GAAP EPS, 10-K XBRL
# S&P 500 operating EPS in index points. 2022 from S&P DJI directly; 2018 backed out of S&P DJI's
# market value / operating earnings totals so both use S&P's own numbers.
spx_eps = {2018: I['spx_close_2018_12_31']/(I['spx_mv_2018_bn']/I['spx_op_earnings_2018_bn']), 2022: I['spx_op_eps_2022']}
spx = {2016: I['spx_close_2016_12_30'], 2020: I['spx_close_2020_12_31']}
print(f"check: S&P trailing operating P/E end-2022 from totals {I['spx_mv_2022_bn']/I['spx_op_earnings_2022_bn']:.1f}x vs per share {I['spx_close_2022_12_30']/I['spx_op_eps_2022']:.1f}x")
out = []
for pk in (2018, 2022):
    v = h[pk-2]/eps[pk]; m = spx[pk-2]/spx_eps[pk]
    out.append(v/m)
    print(f"end-{pk-2}: VPG {h[pk-2]:.2f} / {pk} EPS {eps[pk]:.2f} = {v:.1f}x; S&P {spx[pk-2]:.2f} / {pk} operating EPS {spx_eps[pk]:.2f} = {m:.1f}x; VPG relative {v/m:.2f}")
m = I['spx_close_2026_12_04']/I['spx_op_eps_2028_consensus']
for lab, e in (('GAAP', I['street_eps_2028']), ('adjusted', I['street_adj_eps_2028'])):
    v = I['price_used']/e
    print(f"Dec 4 2026: VPG {I['price_used']:.2f} / Street {lab} 2028 EPS {e:.2f} = {v:.1f}x; S&P {I['spx_close_2026_12_04']:.2f} / 2028 consensus {I['spx_op_eps_2028_consensus']:.0f} = {m:.1f}x; VPG relative {v/m:.2f}")
rel = sum(out)/len(out)
print(f"VPG at its average past relative ({rel:.2f}) on today's S&P 2028 multiple: {rel*m:.1f}x, ${rel*m*I['street_adj_eps_2028']:.2f} on adjusted 2028 EPS (price today over EPS two years out, so no discounting)")
print("caveat: history divides by the EPS that actually came, which investors did not know; that flatters VPG's past cheapness. The S&P side has the same bias, so the relative figure is the fairer one.")
