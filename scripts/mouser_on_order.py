# A live check on quoted lead times: Mouser lists the dates its open purchase orders with VPG are due to arrive.
# Those dates come from actual orders, not a static field. If the latest scheduled arrival sits about as far out
# as the quoted factory lead time, the quote is consistent with what Mouser is actually waiting for.
import datetime as dt, re, statistics as st
from inputs import rows
R = rows('lead_times_mouser_2026_12_05.csv')
read = dt.date(2026, 12, 5)
allw = []
for r in R:
    dates = [dt.date.fromisoformat(d) for d in re.findall(r'\d{4}-\d{2}-\d{2}', r['on_order_note'])]
    weeks = [(d-read).days/7 for d in dates]; allw += weeks
    print(f"{r['part']}: quoted {r['factory_lead_time_weeks']} weeks, stock {r['stock']}; on order due in " + ", ".join(f"{w:.0f}" for w in weeks) + " weeks")
print(f"\n{len(allw)} scheduled arrivals: median {st.median(allw):.0f} weeks out, latest {max(allw):.0f} weeks; quoted lead times {min(int(r['factory_lead_time_weeks']) for r in R)}-{max(int(r['factory_lead_time_weeks']) for r in R)} weeks")
print("one day's read of five parts in one series (CSM); open orders could have been placed at any time, so this is a consistency check, not a measured lead time")
