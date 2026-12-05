# Peer multiples on the same basis (adjusted consensus, Nasdaq), the two Street bases for VPG,
# and what the bull targets have to believe.
import statistics
from inputs import I, rows
p = rows('peers.csv'); out = []
for r in p:
    c = float(r['close_2026_12_03']); a, b = float(r['eps_fy1']), float(r['eps_fy2'])
    out.append((r['ticker'], c/a, c/b, b/a-1))
    print(f"{r['ticker']:5s} {r['name']:24s} {c/a:5.1f}x {r['eps_fy1_label']}  {c/b:5.1f}x {r['eps_fy2_label']}  EPS growth {b/a-1:+.0%}")
peers = [o for o in out if o[0] != 'VPG']
m1 = statistics.median(o[1] for o in peers); m2 = statistics.median(o[2] for o in peers)
print(f"peer median: {m1:.1f}x year one, {m2:.1f}x year two")
eps28 = I['street_adj_eps_2028']
print(f"Street GAAP (SA): 2027 ${I['street_eps_2027']:.2f}, 2028 ${I['street_eps_2028']:.2f}; adjusted (Nasdaq): 2027 ${I['street_adj_eps_2027']:.2f}, 2028 ${eps28:.2f}")
for name, t in (("SA average", I['street_target_avg']), ("Nasdaq average", I['street_target_nasdaq_avg']), ("SA low", I['street_target_low'])):
    print(f"{name} target ${t:.2f} = {t/eps28:.1f}x adjusted 2028, {t/I['street_eps_2028']:.1f}x GAAP 2028")

# Peer multiples are price today over 2028 EPS, so they apply to 2028 EPS with no discounting.
print(f"VPG at the peer median {m2:.1f}x adjusted 2028 EPS: ${m2*eps28:.2f}")
si = 1282758; adv = 344325
print(f"short interest {si:,} / 63-day average volume {adv:,} = {si/adv:.1f} days to cover")
