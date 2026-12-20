# Eight years, three orders: does the time between the plant in rates and the plant in service explain APS's retail shortfall?
# Lag is measured by dates, on the deck's unadjusted ACC rate base (one consistent series): rates rest on plant through a
# cut-off date; the share of mid-year rate base built after that date sits outside rates.
# Retail return: APS net income less weather (after tax), less transmission at 10.75% on ~52% equity, less AFUDC equity,
# over equity on the retail base (unadjusted average x that order's own adjusted/unadjusted ratio x its equity layer).
import csv, os
from common import inputs, HERE
d = inputs()
T = d['statutory_combined_tax'] / 100
eq_r = d['request_equity_ratio'] / 100
kd = (d['request_wacc'] - eq_r * d['requested_roe_2025_case']) / (1 - eq_r)
rev_per = (eq_r * 9.50 / (1 - T) + (1 - eq_r) * kd + 3.3) / 100
R = {int(r['year']): r for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'backtest_2018_2025.csv')))}
ye = {y: float(R[y]['acc_unadj_ye_bn']) for y in R}
def rb(t):                      # unadjusted ACC rate base at time t (2020.5 = mid-2020; year-end y is t = y + 1), linear
    y = int(t); f = t - y
    return ye[y - 1] * (1 - f) + ye[y] * f
ORDERS = {'2017': (2017.0, 6.8), '2021': (2020.5, 8.6), '2024': (2023.5, 10.36)}   # plant cut-off, adjusted base (decks)
ratio = {k: base / rb(cut) for k, (cut, base) in ORDERS.items()}
def mix(y):                     # (order, share of the year) in force
    o = R[y]['order']
    if o == '2017/2021': return [('2017', 11/12), ('2021', 1/12)]
    if o == '2021/2024': return [('2021', 67/366), ('2024', 299/366)]
    return [(o, 1.0)]
print("adjusted/unadjusted ratio by order: " + ", ".join(f"{k} {v:.3f}" for k, v in ratio.items()))
print("\nyear  outside rates  retail ROE  allowed  shortfall  timing says  timing explains")
rows = []
ROWS = rows
for y in range(2018, 2026):
    r = R[y]; mid = rb(y + 0.5)
    u = sum(sh * (1 - rb(ORDERS[o][0]) / mid) for o, sh in mix(y))
    rat = sum(sh * ratio[o] for o, sh in mix(y))
    eq = float(r['equity_layer']) / 100; allowed = float(r['allowed_roe'])
    avg_unadj = (ye[y - 1] + ye[y]) / 2
    ferc = (float(R[y - 1]['ferc_ye_bn']) + float(r['ferc_ye_bn'])) / 2 * 0.52 * 0.1075 * 1000
    ni = float(r['aps_ni_m']) - float(r['weather_vs_normal_pretax_m']) * (1 - T) - ferc - float(r['afudc_equity_m'])
    roe = ni / (avg_unadj * rat * eq * 1000) * 100
    timing = u * rev_per * (1 - T) / eq * 100
    rows.append((y, u, roe, allowed, allowed - roe, timing))
    print(f"{y}     {u*100:5.1f}%      {roe:5.2f}%    {allowed:5.2f}%   {allowed-roe:+5.2f}     {timing:4.2f}        {timing/(allowed-roe)*100 if allowed-roe>0.2 else float('nan'):5.0f}%")
gap = [x[4] for x in rows]; tim = [x[5] for x in rows]
n = len(rows); mg, mt = sum(gap) / n, sum(tim) / n
cov = sum((a - mt) * (b - mg) for a, b in zip(tim, gap)); vt = sum((a - mt) ** 2 for a in tim); vg = sum((b - mg) ** 2 for b in gap)
slope = cov / vt; corr = cov / (vt * vg) ** 0.5
print(f"\nacross {n} years: shortfall vs timing, correlation {corr:.2f}, slope {slope:.2f} (shortfall points per point of timing), intercept {mg - slope*mt:+.2f}")
print(f"average shortfall {mg:.2f} points, average timing prediction {mt:.2f} points -> timing explains {mt/mg*100:.0f}% on average")
