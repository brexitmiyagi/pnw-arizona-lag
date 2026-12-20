# My own 2027 and 2028 EPS, built as a bridge from 2026, against consensus ($5.61 and $6.21).
# 2026 base: the original weather-normalised guidance midpoint ($4.55-$4.75, February 2026).
# 2027: new base rates from 1 January 2027 add $370.4m of net annual revenue (8-K, 18 Dec 2026), less cost growth.
# 2028: the first annual formula update, which I assume is in rates for all of 2028, adds revenue on the plant built
# between the rate case cut-off (Dec 2025) and the update's cut-off (test year 2026 plus six months, so mid-2027).
# Every ASSUMPTION is marked; the low/high columns move the assumptions together.
from common import inputs
from engine import d, t_stat as T, rev_per, acc_end, basis, holdco, share_path, STREET
from components import ferc_avg, ferc_eq, ferc_roe, cwip_avg, afudc_rate
import csv, os
from common import HERE
r = {x['item']: x for x in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'aps_income_statement.csv')))}
def nine(k): return float(r[k]['9m_2026']) / float(r[k]['9m_2025'])
c25 = {k: float(r[k]['2025']) for k in ('interest_charges', 'depreciation_amortization', 'operations_maintenance', 'taxes_other_than_income')}
c26 = {k: c25[k] * nine(k) for k in c25}            # 2026 full year at the nine-month growth rate (ASSUMPTION)
sh = share_path()[0]
base26 = (d['pnw_2026_original_guidance_low'] + d['pnw_2026_original_guidance_high']) / 2
ni26 = base26 * sh[2026]
def other(y):   # FERC, AFUDC, holding company, as in components.py
    return ferc_avg(y) * ferc_eq * ferc_roe * 1000 + cwip_avg(y) * afudc_rate * 1000 - holdco(y)
# ASSUMPTIONS, low / central / high for EPS (so costs run high in the low case)
G = {'low': dict(margin=0.01, interest=0.12, dep=0.07, om=0.03, tax=0.05),
     'central': dict(margin=0.025, interest=0.10, dep=0.06, om=0.02, tax=0.04),
     'high': dict(margin=0.04, interest=0.08, dep=0.05, om=0.01, tax=0.03)}
RETAIL_MARGIN_M = 3000   # ASSUMPTION: retail non-fuel margin that grows with sales; APS 2025 revenue less fuel was $3,406m
RATE_2027 = 370.4        # 8-K, 18 Dec 2026
covered_case = d['request_ocrb_bn']                      # plant through Dec 2025 (requested level; approved not disclosed)
covered_upd = basis * acc_end(2026.5)                    # plant through mid-2027
debt_reset = (0.045 - d['aps_embedded_debt_request_pct'] / 100) * 0.4765 * covered_upd * 1000   # ASSUMPTION: 4.5% embedded at end-2026
formula_rev = (covered_upd - covered_case) * rev_per * 1000 + debt_reset
print(f"2026 base: ${base26:.2f} x {sh[2026]:.1f}m shares = ${ni26:.0f}m")
print(f"2026 costs (2025 x nine-month growth): " + ", ".join(f"{k} ${v:.0f}m" for k, v in c26.items()))
print(f"first formula update: covered rate base ${covered_case:.2f}bn -> ${covered_upd:.2f}bn, x {rev_per*100:.1f}% revenue per $ "
      f"+ debt cost reset ${debt_reset:.0f}m = ${formula_rev:.0f}m a year")
cap4 = 0.04 * (d['aps_operating_revenue_2025_m'] + RATE_2027)
print(f"a 4% revenue cap on ~${d['aps_operating_revenue_2025_m']+RATE_2027:,.0f}m would allow ${cap4:.0f}m; a 2% cap ${cap4/2:.0f}m")
out = {}
for case, g in G.items():
    def costs(prev): return {k: prev[k] * (1 + g[{'interest_charges': 'interest', 'depreciation_amortization': 'dep',
                                                  'operations_maintenance': 'om', 'taxes_other_than_income': 'tax'}[k]]) for k in prev}
    c27 = costs(c26); c28 = costs(c27)
    dc27 = sum(c27.values()) - sum(c26.values()); dc28 = sum(c28.values()) - sum(c27.values())
    m27 = RETAIL_MARGIN_M * g['margin']; m28 = (RETAIL_MARGIN_M + m27) * g['margin']
    ni27 = ni26 + (RATE_2027 + m27 - dc27) * (1 - T) + other(2027) - other(2026)
    ni28 = ni27 + (formula_rev + m28 - dc28) * (1 - T) + other(2028) - other(2027)
    ni28s = ni27 + (m28 - dc28) * (1 - T) + other(2028) - other(2027)      # formula stopped: no update
    out[case] = (ni27 / sh[2027], ni28 / sh[2028], ni28s / sh[2028])
    print(f"\n{case}: margin growth {g['margin']*100:.1f}%, costs +${dc27:.0f}m (2027) +${dc28:.0f}m (2028) pretax")
    print(f"  2027 EPS ${ni27/sh[2027]:.2f} ({sh[2027]:.1f}m shares)   2028 EPS ${ni28/sh[2028]:.2f} with the formula, "
          f"${ni28s/sh[2028]:.2f} if it is stopped ({sh[2028]:.1f}m shares)")
print(f"\nconsensus 2027 ${STREET[2027]:.2f}, 2028 ${STREET[2028]:.2f}")
print(f"management's 5%-7% path off $4.70: 2027 ${4.70*1.05**3:.2f}-${4.70*1.07**3:.2f}, 2028 ${4.70*1.05**4:.2f}-${4.70*1.07**4:.2f}")
