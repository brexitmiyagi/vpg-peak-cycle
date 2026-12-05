# Is DigiKey's "Manufacturer Standard Lead Time" a live number or a stale default?
# For every part with two or more archived snapshots, count how often the value changes between consecutive
# snapshots, and how far apart in time those snapshots are. Then compare each part's last archived value with today.
import datetime as dt, statistics as st
from inputs import rows
A = rows('digikey_archive_lead_times.csv')
N = {r['part']: int(r['lead_time_weeks']) for r in rows('digikey_live_lead_times_2026_12_05.csv')}
by = {}
for r in A:
    by.setdefault(r['part'], []).append((r['snapshot'][:8], int(r['lead_time_weeks'])))
pairs = []
for p, v in by.items():
    v = sorted(set(v))
    for (d0, w0), (d1, w1) in zip(v, v[1:]):
        gap = (dt.date(int(d1[:4]), int(d1[4:6]), int(d1[6:])) - dt.date(int(d0[:4]), int(d0[4:6]), int(d0[6:]))).days
        pairs.append((p, gap, w0 != w1))
def summarise(lab, sel):
    if not sel: print(f"{lab}: none"); return
    ch = sum(c for _, _, c in sel)
    print(f"{lab}: {len(sel)} consecutive pairs, value changed in {ch} ({ch/len(sel):.0%}), median gap {st.median(g for _, g, _ in sel):.0f} days")
summarise("all pairs", pairs)
summarise("pairs under 90 days apart", [x for x in pairs if x[1] < 90])
summarise("pairs 90-365 days apart", [x for x in pairs if 90 <= x[1] <= 365])
summarise("pairs over a year apart", [x for x in pairs if x[1] > 365])
fam19 = [x for x in pairs if x[0].startswith('Y40') or (x[0].startswith('Y16') and not x[0].startswith(('Y169', 'Y1622')))]
summarise("the 19-week family", fam19)
last = []
for p in N:
    if p in by:
        d, w = max(by[p]); last.append((p, d, w, N[p]))
ch = sum(w != n for _, _, w, n in last)
print(f"last archived value vs 5 Dec 2026, same part: {len(last)} parts, different on {ch} ({ch/len(last):.0%})")
print(f"parts whose value never changed across any snapshot (2+ snapshots): {sum(1 for p, v in by.items() if len(set(v)) > 1 and len({w for _, w in v}) == 1)} of {sum(1 for v in by.values() if len(set(v)) > 1)}")
