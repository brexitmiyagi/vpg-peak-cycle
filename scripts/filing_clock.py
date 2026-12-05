# Two clocks on the shelf: when the filing agent opened the S-3 job, and how long the WKSI status lasts.
import datetime as d
from inputs import I, SHARES, rows
f = rows('edgar_filenames.csv')
gaps = []
for r in f:
    if not r['primary_document'][3:11].isdigit():
        continue
    nd = d.datetime.strptime(r['primary_document'][3:11], '%Y%m%d').date()
    gaps.append((d.date.fromisoformat(r['filing_date'])-nd).days)
    print(f"{r['filing_date']} {r['form']:>8} {r['primary_document']:<28} name date {nd}, {(d.date.fromisoformat(r['filing_date'])-nd).days} days before filing")
print(f"name date is never after the filing date: {min(gaps) >= 0}; largest gap {max(gaps)} days")
p = I['price_2026_07_02_close']; q = I['price_used']
a, b = I['atm_max_gross']/p, I['atm_max_gross']/q
print(f"$200m at the Jul 2 close ${p}: {a:,.0f} shares; at ${q}: {b:,.0f}; extra {b-a:,.0f} shares = ${(b-a)*q/1e6:.1f}m at today's price")
thr = I['wksi_float_threshold']/I['non_affiliate_shares_2025_06_27']
print(f"WKSI needs ${I['wksi_float_threshold']/1e6:.0f}m of non-affiliate equity: ${thr:.2f} a share on the 10-K's 12.25m non-affiliate shares")
px = rows('vpg_daily_prices.csv')
last = [r for r in px if float(r['close']) >= thr][-1]
end = d.date.fromisoformat(last['date']) + d.timedelta(days=60)
print(f"last close at or above that: {last['date']} ${float(last['close']):.2f}; 60 days later: {end}")
n = I['atm_max_gross']/q
print(f"if the whole ATM sells at ${q}, non-affiliate shares rise to about {(I['non_affiliate_shares_2025_06_27']+n)/1e6:.2f}m and the threshold falls to ${I['wksi_float_threshold']/(I['non_affiliate_shares_2025_06_27']+n):.2f}")
