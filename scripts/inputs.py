# Loads data/inputs.csv into a dict. Every number used in the post lives in that file with its source.
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')

def load():
    with open(os.path.join(DATA, 'inputs.csv')) as f:
        return {r['item']: float(r['value']) for r in csv.DictReader(f)}

def rows(name):
    with open(os.path.join(DATA, name)) as f:
        return list(csv.DictReader(f))

I = load()
SHARES = I['common_shares_2026_11_24'] + I['class_b_shares_2026_11_24']
NET_ATM = I['atm_max_gross'] * (1 - I['atm_max_commission'])
