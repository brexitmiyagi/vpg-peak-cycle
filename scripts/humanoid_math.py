# Management's own humanoid line against the value the market put on it.
from inputs import I, SHARES
rev26 = I['revenue_9m_2026'] + (I['q4_2026_guide_low'] + I['q4_2026_guide_high'])/2
g = (I['plan_growth_low'] + I['plan_growth_high'])/2
h = I['humanoid_revenue_2025']; tot = {2025: 307.2e6, 2026: rev26}
for y in (2027, 2028): tot[y] = tot[y-1]*(1+g)
for y in range(2025, 2029):
    hy = h*(1+I['humanoid_growth_mgmt'])**(y-2025)
    print(f"{y}: humanoid ${hy/1e6:.1f}m of total ${tot[y]/1e6:.1f}m = {hy/tot[y]:.1%}")
h28 = h*(1+I['humanoid_growth_mgmt'])**3
add = (I['peak_close_2026_06_30']-I['close_2025_12_31'])*SHARES
print(f"value added Jan-Jun ${add/1e9:.2f}bn = {add/h28:.0f}x management's own 2028 humanoid revenue")
# robots implied, IF the 400-500 and 150-250 content figures on the May call are dollars per robot (the transcript gives no unit)
for c in (450, 200):
    print(f"at ${c} a robot, ${h28/1e6:.1f}m needs {h28/c:,.0f} robots in 2028")
print(f"world shipments 2026: {I['world_humanoid_units_2026_low']:,.0f}-{I['world_humanoid_units_2026_high']:,.0f}; 2030 forecast {I['world_humanoid_units_2030_sag']:,.0f} (SAG)")
