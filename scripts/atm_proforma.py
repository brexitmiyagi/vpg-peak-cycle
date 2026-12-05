# VPG's 2028 EPS and multiple if the $200m at-the-market sale fills, proceeds in bills after repaying the revolver.
from inputs import I
SH = I['diluted_shares_q3_2026']; TAX = 0.304
for px in (I['price_used'], 60.0, I['price_atm_reference_2026_11_24']):
    new = I['atm_max_gross']/px; net = I['atm_max_gross']*(1-I['atm_max_commission'])
    for lab, rate in (('T-bill 4.22%', I['tbill_3m_2026_12_02']), ('VPG cash yield 1.38%', 0.0138)):
        pre = (net - I['revolver_2026_10_03'])*rate + I['revolver_2026_10_03']*I['revolver_rate_2026_11_25']
        for b, e in (('adjusted', I['street_adj_eps_2028']), ('GAAP', I['street_eps_2028'])):
            ni = e*SH + pre*(1-TAX); pe_ = ni/(SH+new)
            if b == 'adjusted' or rate > 0.02:
                print(f"sold at ${px:.2f} ({new/1e6:.2f}m shares), {lab}: {b} 2028 EPS ${e:.2f} -> ${pe_:.2f} ({pe_/e-1:+.1%}); P/E at ${I['price_used']:.2f} {I['price_used']/pe_:.1f}x")
