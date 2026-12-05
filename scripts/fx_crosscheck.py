# Does VPG's own currency disclosure agree with my 61-quarter margin regression?
# Regression (margin_regression.py): a 1% weaker shekel adds 0.164 points of operating margin.
# VPG 10-Q Q3 2026 MD&A gives the actual year-on-year currency effect on revenue and on costs.
# VPG 10-K Item 7A gives a model figure: a 10% adverse move in ALL currencies against the dollar, effect on net earnings.
import csv, os
from inputs import I, rows
HERE = os.path.dirname(os.path.abspath(__file__))
fx = rows('fx_daily_2009.csv')
def avg(a, b):
    v = [float(r['usd_ils']) for r in fx if a <= r['date'] <= b and r['usd_ils']]
    return sum(v)/len(v)
a26, a25 = avg('2026-01-01', '2026-09-30'), avg('2025-01-01', '2025-09-30')
move = (a25/a26 - 1)*100
op_effect = (I['fx_effect_rev_9m_2026'] - I['fx_effect_cost_9m_2026'])/1e6
reg = -0.164*move/100*I['revenue_9m_2026']/1e6
print(f"9M 2026 vs 9M 2025: shekel {move:.1f}% stronger on average (USD/ILS {a25:.4f} -> {a26:.4f})")
print(f"VPG's own figure, all currencies: revenue {I['fx_effect_rev_9m_2026']/1e6:+.1f}m, costs {I['fx_effect_cost_9m_2026']/1e6:+.1f}m, operating income {op_effect:+.1f}m")
print(f"my regression, shekel only: {reg:+.1f}m on 9M revenue of {I['revenue_9m_2026']/1e6:.1f}m")
print(f"ratio, VPG's figure to the regression: {op_effect/reg:.2f}")
per10 = op_effect/move*10
print(f"VPG's realised figure scaled to a 10% shekel move: {per10:+.1f}m of operating income over nine months, about {per10/0.75:+.1f}m a year")
print("10-K Item 7A, 10% adverse move in all currencies, effect on net earnings:")
for y in (2021, 2022, 2023, 2024, 2025):
    print(f"   {y}: ${I[f'tenk_fx_sens_{y}']/1e6:.1f}m")
annual = per10/0.75
print(f"   realised, annualised: {annual:+.1f}m of operating income per 10% shekel move, about {annual*0.75:+.1f}m of net earnings at a 25% tax rate, against the 10-K model's 2.9m for 10% in all currencies")
print("   caveat: the 10-Q figure includes every currency, and the 10-K model also counts remeasurement gains and losses on balance-sheet items")
