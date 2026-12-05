# VPG foil-resistor lead times then and now, on the same parts at the same distributor.
# History: DigiKey product pages archived by the Wayback Machine, 2020-2025 ("Manufacturer Standard Lead Time").
# Now: the same DigiKey pages read on 5 Dec 2026.
# Caveats: the archive only holds pages someone happened to save, so coverage is uneven; DigiKey shows the
# manufacturer's standard lead time, which is a quote, not a measured delivery time; one large family (Y40xx and
# most Y16xx) sat at exactly 19 weeks in every snapshot, which looks like a default value, so I show results
# with and without it.
import statistics as st
from inputs import rows
A = rows('digikey_archive_lead_times.csv')
N = {r['part']: int(r['lead_time_weeks']) for r in rows('digikey_live_lead_times_2026_12_05.csv') if r['lead_time_weeks']}
def half(ts): return ts[:4] + ('H1' if ts[4:6] < '07' else 'H2')
def static(p): return p.startswith('Y40') or (p.startswith('Y16') and not p.startswith('Y169') and not p.startswith('Y1622'))
print("archived DigiKey standard lead times for VPG foil resistors, weeks, by half-year")
groups = {}
for r in A:
    groups.setdefault(half(r['snapshot']), []).append((r['part'], int(r['lead_time_weeks'])))
for k in sorted(groups):
    allw = [w for p, w in groups[k]]; ex = [w for p, w in groups[k] if not static(p)]
    exs = f"median {st.median(ex):.0f}, max {max(ex)}, n={len(ex)}" if ex else "none"
    print(f"   {k}: all parts median {st.median(allw):.0f} (n={len(allw)}); excluding the 19-week family: {exs}")
# same part, peak-era snapshot vs today
print("\nsame part: highest archived reading in mid-2022 to mid-2023 vs DigiKey on 5 Dec 2026")
pairs = []
for p in sorted(N):
    hist = [(r['snapshot'][:8], int(r['lead_time_weeks'])) for r in A if r['part'] == p and '20220701' <= r['snapshot'][:8] <= '20230630']
    if not hist: continue
    d, w = max(hist, key=lambda x: x[1])
    pairs.append((p, d, w, N[p]))
    print(f"   {p}: {w} weeks ({d}) -> {N[p]} weeks now ({N[p]-w:+d})")
if pairs:
    then = [w for _, _, w, _ in pairs]; now = [n for *_, n in pairs]
    print(f"   {len(pairs)} parts: median {st.median(then):.0f} weeks then vs {st.median(now):.0f} now; longer now on {sum(n > w for _, _, w, n in pairs)}, same on {sum(n == w for _, _, w, n in pairs)}, shorter on {sum(n < w for _, _, w, n in pairs)}")
print("\nsame part: latest archived reading from 2024-2025 (the trough) vs today")
for p in sorted(N):
    hist = [(r['snapshot'][:8], int(r['lead_time_weeks'])) for r in A if r['part'] == p and r['snapshot'][:4] in ('2024', '2025')]
    if hist:
        d, w = max(hist)
        print(f"   {p}: {w} weeks ({d}) -> {N[p]} weeks now")
nl = [w for p, w in N.items() if not static(p)]
print(f"\ntoday, all {len(N)} parts read: median {st.median(N.values()):.0f} weeks, range {min(N.values())}-{max(N.values())}")
