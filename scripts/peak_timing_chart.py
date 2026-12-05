# Data for the peak-timing chart. For the 2014, 2018 and 2023 cycles, share price and GAAP trailing
# four-quarter operating income, both set to 100 in the month of the share price high, then averaged.
# Operating income counts from when it was reported (40 days after quarter end, 60 for Q4), as in peak_timing.py.
import os, csv, calendar, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
px = [(dt.date.fromisoformat(r['date']), float(r['close'])) for r in csv.DictReader(open(os.path.join(D, 'vpg_daily_yahoo_2010_2026.csv')))]
q = list(csv.DictReader(open(os.path.join(D, 'vpg_quarterly_xbrl.csv'))))
ttm = []
for i in range(3, len(q)):
    e = dt.date.fromisoformat(q[i]['quarter_end'])
    ttm.append((e + dt.timedelta(days=60 if e.month == 12 else 40), sum(float(q[j]['operating_income']) for j in range(i - 3, i + 1))))
def at(series, d):
    v = None
    for a, x in series:
        if a <= d: v = x
    return v
def addm(d, m):
    y = d.year + (d.month - 1 + m) // 12; mo = (d.month - 1 + m) % 12 + 1
    return dt.date(y, mo, min(d.day, calendar.monthrange(y, mo)[1]))
peaks = [dt.date(2014, 4, 3), dt.date(2018, 8, 21), dt.date(2023, 3, 1)]
with open(os.path.join(HERE, '..', 'results', 'peak_timing_chart.csv'), 'w') as f:
    f.write('months_from_price_peak,share_price,trailing_operating_income\n')
    for m in range(-24, 19):
        p = sum(100 * at(px, addm(k, m)) / at(px, k) for k in peaks) / 3
        o = sum(100 * at(ttm, addm(k, m)) / at(ttm, k) for k in peaks) / 3
        f.write(f'{m},{p:.1f},{o:.1f}\n')
        if m in (0, 9, 18): print(f'month {m:+d}: price {p:.1f}, operating income {o:.1f}')
