# How much of 2026's margin squeeze was the shekel, and what the move since October is worth.
# VPG's Israeli units sell in dollars and pay costs in shekels (10-K item 7A), so a stronger shekel cuts operating profit.
import datetime as d
from inputs import I, rows
px = [(d.date.fromisoformat(r['date']), float(r['usd_ils'])) for r in rows('usdils_daily.csv')]
eu = [(d.date.fromisoformat(r['date']), float(r['eur_usd'])) for r in rows('eurusd_daily.csv')]
Q = {'Q1 25': ('2025-01-01','2025-03-29'), 'Q2 25': ('2025-03-30','2025-06-28'), 'Q3 25': ('2025-06-29','2025-09-27'),
     'Q4 25': ('2025-09-28','2025-12-31'), 'Q1 26': ('2026-01-01','2026-04-04'), 'Q2 26': ('2026-04-05','2026-07-04'),
     'Q3 26': ('2026-07-05','2026-10-03'), 'Q4 26 to date': ('2026-10-04','2026-12-31')}
avg = {}
for q, (a, b) in Q.items():
    a, b = d.date.fromisoformat(a), d.date.fromisoformat(b)
    x = [v for t, v in px if a <= t <= b]; y = [v for t, v in eu if a <= t <= b]
    avg[q] = (sum(x)/len(x), sum(y)/len(y))
    print(f"{q:>14}: USD/ILS {avg[q][0]:.4f}  EUR/USD {avg[q][1]:.4f}")
hits = {'Q1 26': I['fx_hit_h1_2026']-I['fx_hit_q2_2026'], 'Q2 26': I['fx_hit_q2_2026'], 'Q3 26': I['fx_hit_q3_2026']}
tot_move = 0
for q, h in hits.items():
    prev = q.replace('26', '25'); mv = (avg[prev][0]/avg[q][0]-1)*100  # % the shekel gained on the dollar, year on year
    tot_move += mv
    print(f"{q}: shekel +{mv:.1f}% y/y, FX cost ${h/1e6:.1f}m of operating profit, ${h/mv/1e6:.2f}m per 1%")
k = sum(hits.values())/tot_move
print(f"2026 pooled: ${sum(hits.values())/1e6:.1f}m over {tot_move:.1f} points = ${k/1e6:.2f}m a quarter per 1% (rough: the euro and rupee move too)")
spot = px[-1]
mv = (1-avg['Q3 26'][0]/spot[1])*100  # same definition as above: % the shekel lost against the dollar
print(f"spot {spot[0]} USD/ILS {spot[1]:.4f}: shekel {mv:.1f}% weaker than the Q3 26 average")
for lab, kk in [('pooled', k), ('Q1-style low', min(h/((avg[q.replace('26','25')][0]/avg[q][0]-1)*100) for q, h in hits.items())),
                ('Q3-style high', max(h/((avg[q.replace('26','25')][0]/avg[q][0]-1)*100) for q, h in hits.items()))]:
    print(f"  {lab}: about ${kk*mv*4/1e6:.1f}m a year of operating profit at spot vs Q3 rates")
print(f"9M 2026 FX cost ${I['fx_hit_9m_2026']/1e6:.1f}m; EUR/USD spot {eu[-1][1]:.4f} vs Q3 26 avg {avg['Q3 26'][1]:.4f} ({(eu[-1][1]/avg['Q3 26'][1]-1)*100:.1f}%), which offsets some of it")
adj_op = I['adj_op_margin_q1_2026']*I['revenue_q1_2026'] + I['adj_op_income_q2_2026'] + I['adj_op_margin_q3_2026']*I['adj_revenue_q3_2026']
print(f"9M 2026 adjusted operating profit about ${adj_op/1e6:.1f}m vs FX cost ${I['fx_hit_9m_2026']/1e6:.1f}m")
print(f"shekel at its end-May low {min(v for t, v in px if t.year == 2026):.4f}; spot {spot[1]:.4f}; shekel down {(1-min(v for t, v in px if t.year == 2026)/spot[1])*100:.1f}% in dollar terms")
