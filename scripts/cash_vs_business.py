# The ATM money parked in bills against what the whole business earned in the last four quarters.
from inputs import I, SHARES, NET_ATM

ttm_adj = I['adj_net_earnings_q4_2025'] + I['adj_net_earnings_9m_2026']
ttm_eps = I['adj_eps_q4_2025'] + I['adj_eps_9m_2026']
ttm_gaap = I['gaap_net_q4_2025'] + I['gaap_net_9m_2026']
p = I['price_used']
print(f"trailing adjusted net earnings ${ttm_adj/1e6:.1f}m, adjusted EPS ${ttm_eps:.2f}, GAAP net ${ttm_gaap/1e6:.1f}m")
print(f"adjusted earnings yield at ${p}: {ttm_eps/p:.2%}  vs 3-month bill {I['tbill_3m_2026_12_02']:.2%}  vs revolver {I['revolver_rate_2026_11_25']:.1%}")
print(f"adjusted P/E: {p/ttm_eps:.0f}x")
# VPG's own realised yield on cash: 9 months of interest income annualised over average cash of ~$80m
realised = I['interest_income_9m_2026'] / (275/365) / I['cash_2026_10_03']
new_sh = I['atm_max_gross'] / p
TAX = 0.25  # my assumption, VPG's own rate swings from 39% to 48%
for label, r in [('3-month bill', I['tbill_3m_2026_12_02']), ("VPG's own realised rate", realised)]:
    pre = I['revolver_2026_10_03'] * I['revolver_rate_2026_11_25'] + (NET_ATM - I['revolver_2026_10_03']) * r
    post = pre * (1 - TAX)
    eps = (ttm_adj + post) / (SHARES + new_sh)
    print(f"{label} {r:.2%}: ATM cash adds ${post/1e6:.1f}m after tax, {post/ttm_adj:.0%} of trailing adjusted earnings; "
          f"pro forma adjusted EPS ${eps:.2f} vs ${ttm_adj/SHARES:.2f} on the same basis")
# VPG carries a full valuation allowance on U.S. deferred tax assets ($15.6m at end-2025), so U.S. interest income would carry little cash tax for a while
pre = I['revolver_2026_10_03']*I['revolver_rate_2026_11_25'] + (NET_ATM - I['revolver_2026_10_03'])*I['tbill_3m_2026_12_02']
print(f"pre-tax at bill rates: ${pre/1e6:.1f}m = {pre/ttm_adj:.0%} of trailing adjusted earnings")
