# What APS's first formula update looks like on a home bill, the number a reversal debate will turn on.
# The typical bill comes from APS's own FAQ: about $20 a month on a 1,000 kWh home for the 14.69% it asked for, which
# implies a bill of about $136 before this case. ASSUMPTION: an update spreads across classes like the overall change.
from common import inputs
from engine import rev_per, acc_end, basis
d = inputs()
base_bill = d['aps_typical_res_bill_increase_proposed_usd'] / (d['aps_proposed_increase_pct'] / 100)
bill27 = base_bill * (1 + d['aps_approved_net_retail_change_pct'] / 100)
rev27 = d['aps_operating_revenue_2025_m'] + 370.4
first = (basis * acc_end(2026.5) - d['request_ocrb_bn']) * rev_per * 1000 + 16
later = basis * (acc_end(2027.5) - acc_end(2026.5)) * rev_per * 1000
print(f"typical 1,000 kWh bill before the case ~${base_bill:.0f}; after the ~9% change ~${bill27:.0f}")
for n, r in (("first update (1.5 years of plant)", first), ("later updates (1 year of plant)", later)):
    pct = r / rev27
    print(f"{n}: ${r:.0f}m = {pct*100:.1f}% of revenue -> about ${bill27*pct:.2f} a month")
print(f"for scale: UNS Gas's first annual update is about ${d['uns_gas_aram_res_usd_month']:.2f} a month on a typical home")
