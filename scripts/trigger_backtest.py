# Do my Sell triggers have a record? For each time a trigger fired, what did VPG do over the next 3, 6 and 12 months,
# outright and against small caps (IWM)? Prices are Yahoo adjusted closes (dividends and splits).
# Trigger 1: Vishay Intertechnology's total book-to-bill drops below 1.0 after a quarter at or above 1.0.
#   Date = the day Vishay filed that quarter's 10-Q (EDGAR), so the signal was public.
# Trigger 2: Applied Materials + Lam + KLA combined revenue growth turns negative year on year.
#   Date = quarter end + 50 days, roughly when the last of the three has reported (approximation).
import datetime as dt
from inputs import rows
def load(name):
    return {r['date']: float(r['adjclose']) for r in rows(name)}
VPG, IWM = load('vpg_daily_yahoo_2010_2026.csv'), load('iwm_daily_yahoo.csv')
days = sorted(VPG)
def px(P, d):
    k = [x for x in days if x >= d]
    return (k[0], P[k[0]]) if k else (None, None)
def fwd(d0, months):
    d1 = (dt.date.fromisoformat(d0) + dt.timedelta(days=round(months*30.44))).isoformat()
    a, v0 = px(VPG, d0); b, v1 = px(VPG, d1)
    if b is None or b <= a: return None
    i0, i1 = IWM[a], IWM[b]
    return v1/v0-1, (v1/v0) - (i1/i0)
def back(d0, months):
    d1 = (dt.date.fromisoformat(d0) - dt.timedelta(days=round(months*30.44))).isoformat()
    a, v0 = px(VPG, d1); b, v1 = px(VPG, d0)
    return v1/v0-1, (v1/v0) - (IWM[b]/IWM[a])
def show(label, d0):
    pb = back(d0, 6)
    out = [label, d0, f"prior 6m: VPG {pb[0]:+.0%}, vs IWM {pb[1]:+.0%}"]
    for m in (3, 6, 12):
        r = fwd(d0, m)
        out.append(f"{m}m: VPG {r[0]:+.0%}, vs IWM {r[1]:+.0%}" if r else f"{m}m: n/a")
    print("   " + " | ".join(out))
    return [fwd(d0, m) for m in (3, 6, 12)]

print("Trigger 1: Vishay book-to-bill below 1.0")
B = [r for r in rows('vsh_book_to_bill.csv') if r['series'] == 'total']
B.sort(key=lambda r: r['quarter'])
filed = {'2015Q2': '2015-08-04', '2018Q3': '2018-10-30', '2020Q2': '2020-08-04', '2022Q3': '2022-11-02', '2025Q3': '2025-11-05'}   # VSH 10-Q filing dates, EDGAR
res1 = []
for prev, cur in zip(B, B[1:]):
    if float(prev['book_to_bill']) >= 1.0 and float(cur['book_to_bill']) < 1.0:
        d0 = filed.get(cur['quarter'])
        if d0: res1.append(show(f"{cur['quarter']} ({prev['book_to_bill']} -> {cur['book_to_bill']})", d0))
        else: print(f"   {cur['quarter']}: no filing date on file")

print("\nTrigger 2: AMAT + LRCX + KLAC revenue growth turns negative year on year")
W = rows('wfe_quarterly.csv')
tot = {(int(r['year']), int(r['quarter'])): float(r['big3_total']) for r in W}
keys = sorted(tot)
yoy = {k: tot[k]/tot[(k[0]-1, k[1])]-1 for k in keys if (k[0]-1, k[1]) in tot}
ks = sorted(yoy)
res2 = []
for a, b in zip(ks, ks[1:]):
    if yoy[a] >= 0 and yoy[b] < 0:
        qe = dt.date(b[0], 3*b[1], 28) + dt.timedelta(days=53)
        res2.append(show(f"{b[0]}Q{b[1]} (y/y {yoy[a]:+.0%} -> {yoy[b]:+.0%})", qe.isoformat()))

def avg(res, i, j):
    v = [r[i][j] for r in res if r[i]]
    return sum(v)/len(v) if v else float('nan'), len(v)
for name, res in (("Vishay book-to-bill", res1), ("equipment revenue", res2)):
    for i, m in enumerate((3, 6, 12)):
        a, n = avg(res, i, 0); b, _ = avg(res, i, 1)
        print(f"{name}: average {m}m VPG {a:+.0%}, vs IWM {b:+.0%} (n={n})")
print("\nbase rate: all 12-month windows starting on any trading day since 2011, VPG vs IWM")
import statistics as st
rel = []
for d0 in days[::21]:
    if d0 < '2011-01-01': continue
    r = fwd(d0, 12)
    if r: rel.append(r[1])
print(f"   median {st.median(rel):+.0%}, share negative {sum(x < 0 for x in rel)/len(rel):.0%}, n={len(rel)}")

# Robustness: same events, benchmarked against small caps (IWM) and semiconductors (SOXX), at 3, 6, 9 and 12 months.
SOXX = load('soxx_daily_yahoo.csv')
def rel(d0, months, BM):
    d1 = (dt.date.fromisoformat(d0) + dt.timedelta(days=round(months*30.44))).isoformat()
    a, v0 = px(VPG, d0); b, v1 = px(VPG, d1)
    if b is None or b <= a: return None
    return v1/v0 - BM[b]/BM[a]
events = {'Vishay book-to-bill below 1.0': list(filed.values()),
          'equipment revenue turns negative': []}
for a_, b_ in zip(ks, ks[1:]):
    if yoy[a_] >= 0 and yoy[b_] < 0:
        events['equipment revenue turns negative'].append((dt.date(b_[0], 3*b_[1], 28) + dt.timedelta(days=53)).isoformat())
print("\nrobustness: average VPG return minus benchmark (number of events behind it)")
for name, ds in events.items():
    for bm_name, BM in (('IWM', IWM), ('SOXX', SOXX)):
        cells = []
        for m in (3, 6, 9, 12):
            v = [rel(d, m, BM) for d in ds]; v = [x for x in v if x is not None]
            neg = sum(x < 0 for x in v)
            cells.append(f"{m}m {sum(v)/len(v):+.0%} ({neg}/{len(v)} below)")
        print(f"   {name} vs {bm_name}: " + ", ".join(cells))
print("the equipment trigger was on my Sell list (v11) before this test was run; its dates are approximate (quarter end + ~50 days)")
