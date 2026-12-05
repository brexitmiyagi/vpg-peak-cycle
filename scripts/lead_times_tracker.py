# Monthly lead-time tracker for the 48 VPG foil-resistor parts in data/tracker_parts.csv.
# Each month I read the same DigiKey pages and save data/digikey_live_lead_times_YYYY_MM_DD.csv (part,lead_time_weeks,source).
# This script lines every reading up against the 5 Dec 2026 baseline and prints the median and the count longer/shorter.
import glob, os, statistics as st
from inputs import rows
HERE = os.path.dirname(os.path.abspath(__file__))
files = sorted(glob.glob(os.path.join(HERE, '..', 'data', 'digikey_live_lead_times_*.csv')))
base = {r['part']: int(r['lead_time_weeks']) for r in rows(os.path.basename(files[0])) if r['lead_time_weeks']}
print(f"baseline {os.path.basename(files[0])[24:34]}: {len(base)} parts, median {st.median(base.values()):.0f} weeks")
for f in files[1:]:
    cur = {r['part']: int(r['lead_time_weeks']) for r in rows(os.path.basename(f)) if r['lead_time_weeks']}
    both = [p for p in cur if p in base]
    d = [cur[p]-base[p] for p in both]
    print(f"{os.path.basename(f)[24:34]}: {len(both)} parts, median {st.median(cur[p] for p in both):.0f} weeks; longer {sum(x>0 for x in d)}, same {sum(x==0 for x in d)}, shorter {sum(x<0 for x in d)}")
if len(files) == 1:
    print("no follow-up readings yet; the first is due in early January 2027")
