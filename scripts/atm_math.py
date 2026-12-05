# How many shares the $200m ATM needs at different prices, and what it does to the family's vote.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
from inputs import I, SHARES

votes_now = I['common_shares_2026_11_24'] + I['class_b_shares_2026_11_24'] * I['class_b_votes_per_share']
fam = I['zandman_controlled_class_b'] * I['class_b_votes_per_share'] + I['zandman_controlled_common']
print(f"shares today (common + class B): {SHARES:,.0f}")
print(f"family vote today: {fam/votes_now:.1%}")
for label, p in [('peak close 30 Jun', I['peak_close_2026_06_30']), ('Dec 3 close', I['price_used']),
                 ('24 Nov reference', I['price_atm_reference_2026_11_24'])]:
    n = I['atm_max_gross'] / p
    print(f"{label:>18} ${p:6.2f}: {n:,.0f} new shares, +{n/SHARES:.1%} share count, family vote {fam/(votes_now+n):.1%}")
print(f"market cap at Dec 3 close: ${SHARES*I['price_used']/1e6:,.1f}m; ATM is {I['atm_max_gross']/(SHARES*I['price_used']):.1%} of it")
