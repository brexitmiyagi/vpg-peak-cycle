# Split the price into the core business at VPG's own peak multiples and what is left for humanoids.
from inputs import I
SH = I['diluted_shares_q3_2026']; e = I['street_eps_2028']; px = I['price_used']   # GAAP, the same basis as the peak-year P/Es
# Core: the Street's GAAP 2028 EPS at the multiple VPG got at the end of its last two peak years (14.7x, 17.3x),
# a year-end-2028 value, discounted two years at 10%. Then the same with the ATM fully sold (atm_proforma.py, $2.40).
core = (14.7+17.3)/2*e/1.1**2
for lab, c in (('core at peak-year multiples', core), ('same, ATM fully sold at the current price', (14.7+17.3)/2*2.25/1.1**2), ('same, ATM half sold', (14.7+17.3)/2*(e+2.25)/2/1.1**2)):
    opt = (px-c)*SH
    print(f"{lab}: ${c:.2f}; left for humanoids ${px-c:.2f} a share, ${opt/1e6:.0f}m")
opt = (px-core)*SH*1.1**2   # value needed at end-2028
print("2028 humanoid revenue needed to be worth that at end-2028:")
for marg in (0.20, 0.30):
    for pe in (25, 35):
        rev = opt/pe/(1-0.304)/marg
        print(f"  {marg:.0%} operating margin, {pe}x: ${rev/1e6:.0f}m ({rev/(I['humanoid_revenue_2025']*1.5**3):.1f}x management's ${I['humanoid_revenue_2025']*1.5**3/1e6:.1f}m); at $150-250 of content a robot, {rev/250/1e3:.0f}k-{rev/150/1e3:.0f}k robots")
print(f"world humanoid shipments 2026: {I['world_humanoid_units_2026_low']:,.0f}-{I['world_humanoid_units_2026_high']:,.0f} (Counterpoint, Smart Analytics Global)")
# Target: the core plus management's own humanoid plan valued generously (30% operating margin, 35x, discounted two years).
plan = I['humanoid_revenue_2025']*1.5**3
pv = plan*0.30*(1-0.304)*35/1.1**2/SH
print(f"management's humanoid plan (${plan/1e6:.1f}m in 2028) at 30% margin and 35x: ${pv:.2f} a share")
print(f"target = core ${core:.2f} + plan ${pv:.2f} = ${core+pv:.2f}; vs ${px:.2f} = {(core+pv)/px-1:+.0%}; the price still carries ${px-core-pv:.2f} a share (${(px-core-pv)*SH/1e6:.0f}m) above management's own humanoid plan")
