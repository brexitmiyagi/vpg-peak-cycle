# Vishay Intertechnology (VSH) sold stock on June 29, 2026. VPG's shelf file is named July 2. Same controlling trust, same law firm.
import os, re
from inputs import I, HERE
DATA = os.path.join(HERE, '..', 'data', 'filings')
g = I['vsh_offer_shares']*I['vsh_offer_price']
print(f"VSH sold {I['vsh_offer_shares']:,.0f} shares at ${I['vsh_offer_price']:.2f}: ${g/1e6:.1f}m gross, ${I['vsh_net_proceeds']/1e6:.1f}m net")
print(f"offer price vs Dec 31 2025 close ${I['vsh_close_2025_12_31']}: {I['vsh_offer_price']/I['vsh_close_2025_12_31']:.2f}x; "
      f"vs Jun 29 close ${I['vsh_close_2026_06_29']}: {I['vsh_offer_price']/I['vsh_close_2026_06_29']-1:+.1%}; vs Jun 18 peak ${I['vsh_close_2026_06_18_peak']}: {I['vsh_offer_price']/I['vsh_close_2026_06_18_peak']-1:+.1%}")
print(f"VSH Dec 3 close ${I['vsh_close_2026_12_03']}: offer buyers {I['vsh_close_2026_12_03']/I['vsh_offer_price']-1:+.1%}, "
      f"${(I['vsh_offer_price']-I['vsh_close_2026_12_03'])*I['vsh_offer_shares']/1e6:.0f}m on paper")
votes = I['vsh_common_2026_04_06'] + 10*I['vsh_class_b_2026_04_06']
ruta = I['vsh_ruta_common'] + 10*I['vsh_ruta_class_b_controlled']
trust = 10*I['vsh_trust_class_b']
print(f"VSH vote: Ruta Zandman {ruta/votes:.1%} before the sale, {ruta/(votes+I['vsh_offer_shares']):.1%} after; family trust alone {trust/votes:.1%}")
def sents(name):
    t = re.sub(r'\s+', ' ', open(os.path.join(DATA, name)).read())
    return set(s.strip() for s in re.split(r'(?<=[.;])\s', t) if len(s) > 120)
vpg = sents('vpg_424b5_2026-11-25.txt') | sents('vpg_s3asr_2026-11-25.txt')
vsh = sents('vsh_424b5_2026-06-30.txt') | sents('vsh_s3asr_2026-06-29.txt')
oust = sents('ouster_424b5_2026-07-02.txt')
print(f"VPG shelf + prospectus: {len(vpg)} sentences over 120 characters; word-for-word in VSH's June shelf + prospectus: {len(vpg & vsh)} ({len(vpg & vsh)/len(vpg):.0%}); in Ouster's July prospectus: {len(vpg & oust)}")
for name in ('vsh_424b5_2026-06-30.txt', 'vpg_424b5_2026-11-25.txt'):
    t = re.sub(r'\s+', ' ', open(os.path.join(DATA, name)).read())
    m = re.search(r'the stock prices of many companies in [^.]* have recently increased substantially', t)
    print(f"{name}: '{m.group(0)}'")
    print(f"   counsel: {'Troutman Pepper Locke' if 'Troutman Pepper Locke' in t else 'other'}")
p, q = I['peak_close_2026_06_30'], I['price_used']
disc = I['vsh_offer_price']/I['vsh_close_2026_06_29']
print(f"VPG on VSH's terms (same {1-disc:.1%} discount to the Jun 30 close): ${p*disc:.2f}, {I['atm_max_gross']/(p*disc):,.0f} shares for $200m vs {I['atm_max_gross']/q:,.0f} at ${q}")
print(f"VPG Q2 2026 revenue ${I['vpg_q2_2026_revenue']/1e6:.1f}m vs guide low ${I['vpg_q2_2026_guide_low']/1e6:.0f}m; quarter ended Jul 4, reported Aug 5")
