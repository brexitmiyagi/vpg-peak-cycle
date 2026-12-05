# How long the ATM takes to fill at normal volume.
from inputs import I, rows
px = rows('vpg_daily_prices.csv')
last = px[-64:-1]  # leave out today's partial session
adv = sum(float(r['volume']) for r in last)/len(last)
print(f"average daily volume, last 63 sessions to {last[-1]['date']}: {adv:,.0f}")
for p in [I['price_used'], I['price_atm_reference_2026_11_24']]:
    n = I['atm_max_gross']/p
    for part in (0.10, 0.20):
        print(f"at ${p:.2f}, {n:,.0f} shares at {part:.0%} of volume: {n/(adv*part):.0f} sessions")
