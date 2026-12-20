# How fast APS's embedded cost of debt rises, and what a ~1.5-year formula lag on that rise costs.
# Inputs: the 10-K maturity ladder, the deck's 2026-2028 APS debt plan, 2026 coupons (5.10%-6.25%), and the test-year
# debt costs APS's CFO gave the commission (3.85% in the last case, 4.25% for 2024).
from common import inputs
d = inputs()
mat = sum(d[f'aps_maturities_{y}_m'] for y in (2026, 2027, 2028))
base = d['aps_ltd_total_2025_m']; emb = d['aps_test_year_debt_cost_2024ty'] / 100
print(f"test-year cost of debt: {d['aps_test_year_debt_cost_2022ty']}% (2022 test year) -> {d['aps_test_year_debt_cost_2024ty']}% (2024 test year)")
print(f"APS maturities 2026-2028 ${mat:,.0f}m; 2026-2030 ${mat + d['aps_maturities_2029_m'] + d['aps_maturities_2030_m']:,.0f}m")
for old, new in ((0.025, 0.051), (0.030, 0.055), (0.035, 0.0625)):
    for add in (d['aps_new_debt_plan_2026_2028_low_m'], d['aps_new_debt_plan_2026_2028_high_m']):
        cost28 = (base * emb - mat * old + (mat + add) * new) / (base + add)
        per_yr = (cost28 - emb) / 3.5                       # 2024 test year midpoint to 2028 midpoint, ~3.5 years
        lag_cost = per_yr * 1.5 * (base + add)                 # ~1.5 years of drift outside rates at any time
        print(f"  old {old*100:.1f}% -> new {new*100:.2f}%, +${add:,.0f}m debt: 2028 embedded {cost28*100:.2f}% "
              f"(+{(cost28-emb)*1e4:.0f}bp), ~{per_yr*1e4:.0f}bp a year; 1.5-year lag ~${lag_cost:.0f}m pretax, "
              f"~${lag_cost*(1-0.2487)/135.8:.2f} a share")
print("Coupons of the maturing notes are not disclosed individually; the 2.5%-3.5% range brackets APS's older notes (10-K range 2.20%-6.88%).")
