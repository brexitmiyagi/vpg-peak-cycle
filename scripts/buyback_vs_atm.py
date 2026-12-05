# What VPG paid for its own stock in 2022-2024 against the price it is now selling at.
from inputs import I
cash = I['buyback_cash_2022'] + I['buyback_cash_2023'] + I['buyback_cash_2024']
avg = cash / I['buyback_shares_2022_2024']
print(f"bought {I['buyback_shares_2022_2024']:,.0f} shares for ${cash/1e6:.2f}m, average ${avg:.2f}")
print(f"2023 average ${I['buyback_cash_2023']/188413:.2f}, 2024 average ${I['buyback_cash_2024']/244702:.2f}")
for p in [I['price_atm_reference_2026_11_24'], I['price_used']]:
    print(f"selling at ${p:.2f} is {p/avg-1:.0%} above the buyback average")
