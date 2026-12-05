# The round trip: market cap added and lost against humanoid revenue.
from inputs import I, SHARES, rows
px = rows('vpg_daily_prices.csv')
lo = min(px, key=lambda r: float(r['low']) if r['date']>'2026-07-01' else 1e9)
for label, p in [('31 Dec 2025', I['close_2025_12_31']), ('30 Jun 2026 peak close', I['peak_close_2026_06_30']),
                 (f"{lo['date']} low", float(lo['low'])), ('4 Dec 2026', I['price_used'])]:
    print(f"{label:>24}: ${p:7.2f}  market cap ${p*SHARES/1e6:,.0f}m")
add = (I['peak_close_2026_06_30']-I['close_2025_12_31'])*SHARES
print(f"value added Jan-Jun: ${add/1e9:.2f}bn against 2025 humanoid revenue of ${I['humanoid_revenue_2025']/1e6:.0f}m ({add/I['humanoid_revenue_2025']:.0f}x)")
print(f"peak to 4 Dec: {I['price_used']/I['peak_close_2026_06_30']-1:.0%}; low vs peak {float(lo['low'])/I['peak_close_2026_06_30']-1:.0%}")
