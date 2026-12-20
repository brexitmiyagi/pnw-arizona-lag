# Two checks on the backtest. (1) Did costs fall relative to rate base when APS earned its allowed return (2018-2021),
# and rise when it didn't (2022-2025)? (2) Does TEP, same commission, show the same gap? Book returns, weather not removed.
import csv, os
from common import HERE
C = {int(r['year']): r for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'cost_history.csv')))}
print("year  interest/avg rate base  O&M/avg rate base   (PNW consolidated, rate base = ACC unadjusted + FERC)")
ratio = {}
for y in range(2018, 2026):
    rb = (float(C[y-1]['acc_unadj_ye_bn']) + float(C[y-1]['ferc_ye_bn']) + float(C[y]['acc_unadj_ye_bn']) + float(C[y]['ferc_ye_bn'])) / 2 * 1000
    i, o = float(C[y]['pnw_interest_net_m']) / rb * 100, float(C[y]['pnw_om_m']) / rb * 100
    ratio[y] = (i, rb)
    print(f"{y}        {i:4.2f}%                {o:5.2f}%")
extra = (ratio[2025][0] - ratio[2021][0]) / 100 * ratio[2025][1]
print(f"\n2025 interest at the 2021 ratio would be ${ratio[2021][0]/100*ratio[2025][1]:.0f}m vs $422m actual: ${extra:.0f}m pretax, "
      f"~${extra*(1-0.2487):.0f}m after tax, ~${extra*(1-0.2487)/119.9:.2f} a share")
T = {int(r['year']): r for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'tep.csv')))}
print("\nTEP book ROE vs allowed (same commission, rate cases in 2020 and 2023):")
for y in range(2021, 2026):
    roe = float(T[y]['ni_m']) / ((float(T[y-1]['equity_ye_m']) + float(T[y]['equity_ye_m'])) / 2) * 100
    print(f"  {y}: earned {roe:.2f}% vs allowed {float(T[y]['allowed_roe']):.2f}%  gap {float(T[y]['allowed_roe'])-roe:+.2f}")
print("APS book gap on the same basis (2022-2025, from the 10-Ks): +0.97, +1.18, +1.28, +1.77")
