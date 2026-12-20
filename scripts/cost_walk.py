# Which of APS's costs grow faster than its rate base. A cost that outruns rate base is lag the formula doesn't fix
# (the formula catches up on capital; a historical test year still trails on everything else).
# APS income statements: 2025 10-K (2023-2025) and Q3 2026 10-Q (nine months 2025 and 2026).
import csv, os
from common import inputs, HERE
d = inputs()
r = {x['item']: x for x in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'aps_income_statement.csv')))}
f = lambda k, c: float(r[k][c])
print("APS, $m              2023     2024     2025   2y CAGR   9m25     9m26   9m change")
for k in ('operating_revenues', 'fuel_purchased_power', 'operations_maintenance', 'depreciation_amortization',
          'taxes_other_than_income', 'interest_charges', 'afudc_debt', 'afudc_equity', 'pension_nonservice_credits'):
    a, b, c, m5, m6 = (f(k, col) for col in ('2023', '2024', '2025', '9m_2025', '9m_2026'))
    print(f"  {k:26s} {a:7.1f}  {b:7.1f}  {c:7.1f}  {((c/a)**0.5-1)*100:+5.1f}%  {m5:7.1f}  {m6:7.1f}  {(m6/m5-1)*100:+5.1f}%")
gm = {c: f('operating_revenues', c) - f('fuel_purchased_power', c) for c in ('2023', '2024', '2025', '9m_2025', '9m_2026')}
print(f"  {'gross margin (rev - fuel)':26s} {gm['2023']:7.1f}  {gm['2024']:7.1f}  {gm['2025']:7.1f}  {((gm['2025']/gm['2023'])**0.5-1)*100:+5.1f}%  "
      f"{gm['9m_2025']:7.1f}  {gm['9m_2026']:7.1f}  {(gm['9m_2026']/gm['9m_2025']-1)*100:+5.1f}%")
print(f"\nACC rate base (unadjusted): ${d['acc_rate_base_2024_bn']}bn 2024 -> ${d['acc_rate_base_2025_bn']}bn 2025 "
      f"(+{(d['acc_rate_base_2025_bn']/d['acc_rate_base_2024_bn']-1)*100:.1f}%); deck 2025-2028 +5.7% a year")
deb24, deb25, deb26 = d['aps_debt_2024_m'], d['aps_debt_2025_m'], d['aps_debt_2026_09_m']
c25 = f('interest_charges', '2025') / ((deb24 + deb25) / 2) * 100
c26 = f('interest_charges', '9m_2026') * 4 / 3 / ((deb25 + deb26) / 2) * 100
print(f"\nAPS debt ${deb24:,.0f}m (2024) -> ${deb25:,.0f}m (2025) -> ${deb26:,.0f}m (Sep 2026)")
print(f"interest charges / average debt: 2025 {c25:.2f}%; 2026 annualized {c26:.2f}%; embedded cost in the request {d['aps_embedded_debt_request_pct']}%")
gap = (c26 - d['aps_embedded_debt_request_pct']) / 100 * (deb25 + deb26) / 2
print(f"  the gap on ~${(deb25+deb26)/2:,.0f}m of debt is ~${gap:.0f}m a year pretax, ~${gap*(1-0.2487):.0f}m after tax, "
      f"~${gap*(1-0.2487)/121.4:.2f} a share (interest charges include short-term and other interest, so this overstates the long-term gap)")
print(f"\nnine-month 2026 vs 2025: interest +${f('interest_charges','9m_2026')-f('interest_charges','9m_2025'):.0f}m, "
      f"depreciation +${f('depreciation_amortization','9m_2026')-f('depreciation_amortization','9m_2025'):.0f}m, "
      f"O&M {f('operations_maintenance','9m_2026')-f('operations_maintenance','9m_2025'):+.0f}m, "
      f"gross margin +${gm['9m_2026']-gm['9m_2025']:.0f}m")
