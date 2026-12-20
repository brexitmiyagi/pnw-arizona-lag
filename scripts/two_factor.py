# Timing plus cost drift: does adding the costs that move between test years explain APS's retail gap in all eight years?
# Cost drift = the cost in year y less the same cost in the test year behind the rates in force, as a share of rate base for
# interest (it scales with the base), in dollars for pension credits. Deferrals that protected 2019-2021 earnings are
# subtracted where the 10-K states them. Converted to ROE points on the retail equity used in backtest.py.
import csv, os
from common import inputs, HERE
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import backtest as B
d = inputs(); T = B.T
C = {int(r['year']): r for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'aps_costs_2015_2025.csv')))}
R = B.R
def tot_rb(y):   # average ACC unadjusted + FERC rate base, $bn
    return (B.ye[y-1] + B.ye[y]) / 2 + (float(R[y-1]['ferc_ye_bn']) + float(R[y]['ferc_ye_bn'])) / 2
def iratio(y): return float(C[y]['aps_interest_charges_m']) / (tot_rb(y) * 1000)
def pen(y): v = C[y]['aps_pension_credits_m']; return float(v) if v else None
# test-year proxies: 2017 order (TY 2015): 2018 interest ratio and pension credit (first year both exist), which sets 2018's drift to zero;
# 2021 order (TY to Jun 2019): average of 2018 and 2019; 2024 order (TY Jul 2021-Jun 2022): interest averages 2021 and 2022, pension is 2022 (set by the order)
TY = {'2017': (iratio(2018), pen(2018)),
      '2021': ((iratio(2018) + iratio(2019)) / 2, (pen(2018) + pen(2019)) / 2),
      '2024': ((iratio(2021) + iratio(2022)) / 2, pen(2022))}   # pension: the 2022 rate case normalised benefits to calendar 2022
print("test-year proxies: " + ", ".join(f"{k}: interest {v[0]*100:.2f}% of rate base, pension credit ${v[1]:.0f}m" for k, v in TY.items()))
print("APS interest charges / average ACC+FERC rate base: " + ", ".join(f"{y} {iratio(y)*100:.2f}%" for y in range(2018, 2026)))
print("APS pension and retiree non-service credits, $m: " + ", ".join(f"{y} {pen(y):.0f}" for y in range(2018, 2026)))
print("\nyear  actual gap  timing  interest drift  pension drift  deferral  predicted  (points of retail ROE)")
rows = []
for y in range(2018, 2026):
    mixes = B.mix(y)
    rb = tot_rb(y)
    int_d = sum(sh * (iratio(y) - TY[o][0]) * rb * 1000 for o, sh in mixes)          # $m pretax, + hurts
    pen_d = sum(sh * (TY[o][1] - pen(y)) for o, sh in mixes)                          # lower credit than test year hurts
    dfr = float(C[y]['ops_deferral_m']) if C[y]['ops_deferral_m'] else 0.0
    _, u, roe, allowed, gap, timing = next(x for x in B.ROWS if x[0] == y)
    rat = sum(sh * B.ratio[o] for o, sh in mixes); eq = float(R[y]['equity_layer']) / 100
    equity = (B.ye[y-1] + B.ye[y]) / 2 * rat * eq * 1000
    pts = lambda m: m * (1 - T) / equity * 100
    pred = timing + pts(int_d) + pts(pen_d) - pts(dfr)
    rows.append((y, gap, pred, timing))
    print(f"{y}    {gap:+5.2f}    {timing:4.2f}     {pts(int_d):+5.2f}          {pts(pen_d):+5.2f}        {-pts(dfr):+5.2f}     {pred:+5.2f}")
def corr(a, b):
    ma, mb = sum(a)/len(a), sum(b)/len(b)
    c = sum((x-ma)*(y-mb) for x, y in zip(a, b)); return c / (sum((x-ma)**2 for x in a) * sum((y-mb)**2 for y in b)) ** 0.5
g = [r[1] for r in rows]; p = [r[2] for r in rows]; t = [r[3] for r in rows]
print(f"\ncorrelation with the actual gap: timing alone {corr(t, g):.2f}; timing + cost drift {corr(p, g):.2f}")
print(f"mean absolute error: timing alone {sum(abs(a-b) for a, b in zip(t, g))/len(g):.2f} pts; with cost drift {sum(abs(a-b) for a, b in zip(p, g))/len(g):.2f} pts")
print("Deferrals for 2019 and 2020 are not stated as levels in the 10-Ks and are left at zero, which overstates the 2019-2020 prediction.")
