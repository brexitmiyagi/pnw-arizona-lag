# APS earnings by piece: ACC retail, FERC transmission, AFUDC on construction. This separates the formula lag
# from the parts of APS that the formula doesn't touch, and takes 2025's weather out before calibrating.
import math
from engine import d, t_stat, eq_r, rev_per, lost, acc_end, acc_mid, basis, g_acc, holdco, share_path, STREET

T = t_stat
w25 = d['aps_weather_2025_vs_normal_pretax_m'] * (1 - T)
ferc_eq = d['ferc_equity_layer'] / 100
ferc_roe = d['ferc_allowed_roe'] / 100              # ASSUMPTION: transmission earns its allowed return; any FERC lag lands in k
g_ferc = (d['ferc_rate_base_2028_bn'] / d['ferc_rate_base_2025_test_bn']) ** (1/3) - 1
def ferc_avg(y): return d['ferc_rate_base_2025_test_bn'] * (1 + g_ferc) ** (y - 0.5 - 2025)
cw24, cw25 = d['aps_cwip_2024_m'] / 1000, d['aps_cwip_2025_m'] / 1000
afudc_rate = d['aps_afudc_equity_2025_m'] / 1000 / ((cw24 + cw25) / 2)
def cwip_avg(y):                                     # ASSUMPTION: CWIP rises from $1.65bn (2025) to $2.95bn (2028 deck midpoint), flat after
    path = {2025: cw25, 2028: 2.95}
    end = lambda yy: cw25 + (2.95 - cw25) * min(max(yy - 2025, 0), 3) / 3
    return (end(y - 1) + end(y)) / 2
def adj_mid(y): return basis * acc_mid(y)            # adjusted (net of deferred taxes and other credits) ACC rate base

def acc_drag(u, eq): return u * lost(T) / eq * 100   # ROE points lost per unit of rate base outside rates, before offsets

# 2025 calibration on the adjusted basis, weather removed
covered25 = d['acc_rate_base_approved_2024_order_bn']           # adjusted, plant to mid-2023
avg25 = basis * (d['acc_rate_base_2024_bn'] + d['acc_rate_base_2025_bn']) / 2
u25 = 1 - covered25 / avg25
eq25 = d['acc_equity_layer_2024_order'] / 100
acc_equity25 = avg25 * eq25 * 1000
ferc_avg25 = (d['ferc_rate_base_2024_bn'] + d['ferc_rate_base_2025_test_bn']) / 2
ferc_ni25 = ferc_avg25 * ferc_eq * ferc_roe * 1000
afudc25 = d['aps_afudc_equity_2025_m']
acc_ni25 = d['aps_ni_common_2025'] - w25 - ferc_ni25 - afudc25
acc_roe25 = acc_ni25 / acc_equity25 * 100
K = (d['allowed_roe_2025'] - acc_roe25) / acc_drag(u25, eq25)

def covered(case, y):
    if y == 2026: return d['acc_rate_base_approved_2024_order_bn']
    if y == 2027: return d['request_ocrb_bn']
    if case == 'stopped': return d['request_ocrb_bn'] if y < 2030 else basis * acc_end(2028)
    if case == 'asked':
        prev = d['request_ocrb_bn'] if y == 2027 else basis * acc_end(y - 1)
        return prev * 8 / 12 + basis * acc_end(y) * 4 / 12
    full = basis * acc_mid(y - 1)
    if case == 'capped':
        cap_m = d['aps_operating_revenue_2025_m'] * 0.10 / 5
        return min(full, d['request_ocrb_bn'] + cap_m * (y - 2027) / 1000 / rev_per)
    return full

def year(case, y, k=K, shares=None):
    allowed = 9.55 if y == 2026 else 9.50
    eq = eq25 if y == 2026 else eq_r
    u = 1 - covered(case, y) / adj_mid(y)
    acc_roe = allowed - acc_drag(u, eq) * k
    acc_ni = adj_mid(y) * eq * acc_roe / 100 * 1000
    ferc_ni = ferc_avg(y) * ferc_eq * ferc_roe * 1000
    afudc = cwip_avg(y) * afudc_rate * 1000
    sh = (shares or share_path()[0])[y]
    ni = acc_ni + ferc_ni + afudc
    return dict(u=u, acc_roe=acc_roe, acc_ni=acc_ni, ferc_ni=ferc_ni, afudc=afudc, aps_ni=ni, hold=holdco(y), shares=sh,
                eps=(ni - holdco(y)) / sh)

if __name__ == '__main__':
    print("2025, piece by piece (weather taken out)")
    print(f"  APS net income ${d['aps_ni_common_2025']:.1f}m less 2025 weather ${w25:.1f}m after tax (deck: ${d['aps_weather_2025_vs_normal_pretax_m']:.0f}m pretax vs normal)")
    print(f"  FERC: average rate base ${ferc_avg25:.2f}bn x {ferc_eq*100:.2f}% equity x {ferc_roe*100:.2f}% = ${ferc_ni25:.1f}m")
    print(f"  AFUDC equity ${afudc25:.1f}m on average CWIP ${(cw24+cw25)/2:.2f}bn ({afudc_rate*100:.2f}%)")
    print(f"  ACC retail: ${acc_ni25:.1f}m on ${acc_equity25:,.0f}m of equity (adjusted base ${avg25:.2f}bn x {eq25*100:.2f}%) = {acc_roe25:.2f}% vs 9.55%")
    print(f"  equity check: ACC ${acc_equity25/1000:.2f}bn + FERC ${ferc_avg25*ferc_eq:.2f}bn + CWIP ~${(cw24+cw25)/2*0.52:.2f}bn = "
          f"${acc_equity25/1000+ferc_avg25*ferc_eq+(cw24+cw25)/2*0.52:.2f}bn vs APS average book equity ${(d['aps_equity_2024']+d['aps_equity_2025'])/2000:.2f}bn")
    print(f"  rates in 2025 rest on ${covered25}bn (plant to mid-2023) vs ${avg25:.2f}bn average: {u25*100:.1f}% outside rates")
    print(f"  pure timing arithmetic says {acc_drag(u25, eq25):.2f} points; actual {9.55-acc_roe25:.2f} -> k = {K:.2f}")
    print(f"  (k near 1 means the timing alone explains the 2025 retail shortfall, with no room for offsets)")
    sh, _ = share_path()
    y26 = year('approved', 2026, shares=sh)
    print(f"\nout-of-sample 2026 (normal weather): EPS ${y26['eps']:.2f}; ACC retail ROE {y26['acc_roe']:.2f}%")
    print(f"  against guidance $5.05-$5.25 less ~$0.48 of weather = ~$4.67, and the original weather-normalized "
          f"guidance of ${d['pnw_2026_original_guidance_low']:.2f}-${d['pnw_2026_original_guidance_high']:.2f}")
    print("\nACC retail earned ROE by design, steady state at the deck's growth (k as fitted):")
    for case in ('approved', 'asked'):
        print(f"  {case:8s} " + "  ".join(f"{y}: {year(case, y, shares=sh)['acc_roe']:.2f}%" for y in range(2027, 2031)))
    print("\nEPS by case (sourced share count):")
    for case in ('approved', 'capped', 'stopped', 'asked'):
        print(f"  {case:8s} " + "  ".join(f"{y} ${year(case, y, shares=sh)['eps']:.2f}" for y in range(2026, 2031)))
    print("  Street   " + "  ".join(f"{y} ${STREET[y]:.2f}" for y in range(2026, 2031)))
    y28 = year('approved', 2028, shares=sh)
    print(f"\n2028 approved, pieces: ACC ${y28['acc_ni']:.0f}m ({y28['acc_roe']:.2f}%), FERC ${y28['ferc_ni']:.0f}m, AFUDC ${y28['afudc']:.0f}m, "
          f"holdco -${y28['hold']:.0f}m, shares {y28['shares']:.1f}m")
