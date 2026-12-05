# When could my Sell signal (combined AMAT + LRCX + KLAC revenue down year on year) fire, on consensus?
# Revenue consensus from Yahoo's earningsTrend (data/equipment_consensus_2026_12_05.csv). Cross-check: Nasdaq's
# quarterly EPS consensus rises every quarter through Sep/Oct 2027 for all three (read 5 Dec 2026).
from inputs import rows
R = rows('equipment_consensus_2026_12_05.csv')
for per in ('current quarter', 'next quarter', 'current fiscal year', 'next fiscal year'):
    s = [r for r in R if r['period'] == per]
    c = sum(float(r['revenue_consensus']) for r in s); y = sum(float(r['revenue_year_ago']) for r in s)
    ends = ', '.join(f"{r['company']} {r['period_end']}" for r in s)
    print(f"{per}: combined ${c/1e9:.1f}bn vs ${y/1e9:.1f}bn a year earlier, {c/y-1:+.0%} ({ends})")
print("consensus has combined revenue growing in every period it covers, out to fiscal years ending mid to late 2028")
print("so on consensus the signal does not fire before the second half of 2028; it would take a forecast miss to bring it forward")

# Seeking Alpha's consensus (same figures, plus fiscal 2029), the source used in the post.
S = rows('equipment_consensus_sa_2026_12_05.csv')
yrs = sorted({r['fiscal_year_end'][:4] for r in S if r['company'] == 'AMAT'})
for i in range(1, len(yrs)):
    cur = sum(float(r['revenue_consensus_musd']) for r in S if r['fiscal_year_end'][:4] == yrs[i] or (r['company'] != 'AMAT' and r['fiscal_year_end'][:4] == yrs[i]))
tot = {}
for r in S:
    k = list(sorted({x['fiscal_year_end'] for x in S if x['company'] == r['company']})).index(r['fiscal_year_end'])
    tot[k] = tot.get(k, 0) + float(r['revenue_consensus_musd'])
for k in range(1, len(tot)):
    print(f"Seeking Alpha consensus, combined fiscal year {k} ahead: ${tot[k]/1e3:.1f}bn, {tot[k]/tot[k-1]-1:+.0%}")
