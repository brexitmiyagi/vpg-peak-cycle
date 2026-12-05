# A 2027 P&L built segment by segment, tied to the order book, with the shekel at spot and the cost program phased in.
# Every assumption is a named number at the top so it can be changed.
import datetime as d, numpy as np
from inputs import I, rows
SH = I['diluted_shares_q3_2026']
TAX = 0.304            # VPG's median effective tax rate 2017-2025 (10-K XBRL: tax / pre-tax income)
OPEX_GROWTH = 0.04     # wage and inflation growth on the trailing cost base
SAVINGS_2027 = 6.0e6   # next slice of the $20m three-year cost program (about $6m was targeted for 2026)
GM_FX = 0.124          # gross-margin points per 1.0 log change in USD/ILS, margin_regression.py
OM_FX = 0.164          # operating-margin equivalent; the gap is the opex share of the FX effect
GM_VOL = 0.118         # gross-margin points per 1.0 log change in revenue (absorption), margin_regression.py
VARIABLE = 0.05        # selling costs that rise with revenue: 5 cents of opex per extra dollar of sales (my assumption)
seg = {r['segment']+'|'+r['period']: r for r in rows('segments_q3_2026.csv')}
q4 = (I['q4_2026_guide_low']+I['q4_2026_guide_high'])/2
mix = {'Sensors': I['q3_2026_mix_sensors'], 'Weighing Solutions': I['q3_2026_mix_weighing'], 'Measurement Systems': I['q3_2026_mix_ms']}
tot = sum(mix.values())
rev26 = {s: float(seg[s+'|9M 2026']['revenue']) + q4*mix[s]/tot for s in mix}
gm = {s: float(seg[s+'|9M 2026']['gross_margin_pct'])/100 for s in mix}
R26 = sum(rev26.values())
print("2026E revenue by segment: " + ", ".join(f"{s} ${v/1e6:.1f}m" for s, v in rev26.items()) + f"; total ${R26/1e6:.1f}m")
print(f"segment-mix gross margin 2026E {sum(rev26[s]*gm[s] for s in mix)/R26:.2%} (reported 9M consolidated {I['gp_9m_2026']/I['revenue_9m_2026']:.2%})")
sb = I['sensors_btb_q1_2026']*I['sensors_rev_q1_2026'] + I['sensors_bookings_q3_2026']/(1+I['sensors_bookings_growth_q3_seq']) + I['sensors_bookings_q3_2026']
sr = float(seg['Sensors|9M 2026']['revenue'])
print(f"Sensors 9M 2026 bookings about ${sb/1e6:.1f}m vs revenue ${sr/1e6:.1f}m (book-to-bill {sb/sr:.2f}); annualised bookings ${sb/0.75/1e6:.1f}m = {sb/0.75/rev26['Sensors']-1:+.0%} over 2026E Sensors revenue")
# trailing cost base: last four quarters of gross profit less operating income
q = rows('vpg_quarterly_xbrl.csv')[-4:]
gp_ttm = sum(float(r['gross_profit']) for r in q); oi_ttm = sum(float(r['operating_income']) for r in q)
opex_ttm = gp_ttm - oi_ttm
fx = [(d.date.fromisoformat(r['date']), float(r['usd_ils'])) for r in rows('fx_daily_2009.csv')]
fx9 = np.mean([v for t, v in fx if d.date(2026, 1, 1) <= t <= d.date(2026, 10, 3)]); spot = fx[-1][1]
lfx = np.log(spot/fx9)
print(f"trailing opex ${opex_ttm/1e6:.1f}m; USD/ILS 9M 2026 average {fx9:.4f}, spot {spot:.4f} ({lfx:+.1%} log)")
def model(g_sens, g_wei, g_ms, verbose=False):
    g = {'Sensors': g_sens, 'Weighing Solutions': g_wei, 'Measurement Systems': g_ms}
    r27 = {s: rev26[s]*(1+g[s]) for s in mix}; R = sum(r27.values())
    gm_mix = sum(r27[s]*gm[s] for s in mix)/R
    gm27 = gm_mix + GM_FX*lfx + GM_VOL*np.log(R/R26)
    opex = opex_ttm*(1+OPEX_GROWTH) - SAVINGS_2027 - (OM_FX-GM_FX)*lfx*R + VARIABLE*(R-R26)
    oi = gm27*R - opex; ni = oi*(1-TAX); eps = ni/SH
    if verbose:
        print(f"  revenue ${R/1e6:.1f}m ({R/R26-1:+.1%}); gross margin {gm27:.1%} (mix {gm_mix:.1%}, FX {GM_FX*lfx*100:+.2f}, absorption {GM_VOL*np.log(R/R26)*100:+.2f}); opex ${opex/1e6:.1f}m; operating margin {oi/R:.1%}; EPS ${eps:.2f}")
    return R, oi/R, eps
cases = {'orders cool (Sensors +12%)': (0.12, 0.02, 0.05), 'base (Sensors +25%)': (0.25, 0.03, 0.06), 'order book converts (Sensors +34%)': (0.34, 0.04, 0.08)}
for k, v in cases.items():
    print(k); model(*v, verbose=True)
print(f"Street 2027: revenue ${I['street_rev_2027']/1e6:.1f}m, EPS ${I['street_eps_2027']:.2f} GAAP (SA) / ${I['street_adj_eps_2027']:.2f} adjusted (Nasdaq)")
# sensitivity: 2028 operating margin x P/E -> value today (2028 EPS at Street revenue, 30.4% tax, end-2027 value discounted a year at 10%)
print("value per share today: rows = 2028 operating margin, columns = P/E on 2028 EPS")
pes = [12, 14, 17, 20, 25, 30]
print('        ' + ''.join(f'{p:>8}x' for p in pes))
for om in (0.08, 0.10, 0.12, 0.14, 0.16):
    e = om*I['street_rev_2028']*(1-TAX)/SH
    print(f"{om:>6.0%}  " + ''.join(f"{e*p/1.1:>9.2f}" for p in pes) + f"   (EPS ${e:.2f})")
plan = (0.185+0.205)/2*I['street_rev_2028'] - 17e6   # plan EBITDA less roughly $17m of D&A
pe = plan*(1-TAX)/SH
print(f"full plan in 2028 (19.5% EBITDA, ~$17m D&A): operating margin {plan/I['street_rev_2028']:.1%}, EPS ${pe:.2f}; Nasdaq average target ${I['street_target_nasdaq_avg']:.0f} = {I['street_target_nasdaq_avg']/pe:.1f}x that, SA average ${I['street_target_avg']:.2f} = {I['street_target_avg']/pe:.1f}x")

# consensus bases: SA's 2026 GAAP figure against actual GAAP so far; Nasdaq's against adjusted
print(f"SA 2026 ${I['street_eps_2026']:.2f}: 9M GAAP EPS was -$0.11, so it implies about ${I['street_eps_2026']+0.11:.2f} in Q4 (SA's Q4 line shows $0.11); GAAP basis")
print(f"Nasdaq 2026 ${I['street_adj_eps_2026']:.2f}: 9M adjusted EPS was $0.25, so it implies about ${I['street_adj_eps_2026']-0.25:.2f} in Q4 (Nasdaq's Q4 line shows $0.16); adjusted basis")
