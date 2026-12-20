# How fragile is the two-factor fit? The test-year cost levels are proxies, so I rerun the fit over every reasonable
# choice of proxy year for each order, then drop one year at a time. The 2024 order's pension level is not a proxy:
# the 2022 rate case decision normalised pension and OPEB cost to calendar 2022 (Decision No. 79293 at 107, as cited in
# APS's 2025 rate case testimony), so the base case uses 2022 alone.
import csv, os, itertools, io, contextlib
from common import HERE
with contextlib.redirect_stdout(io.StringIO()):
    import backtest as B
T = B.T; R = B.R
C = {int(r['year']): r for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'aps_costs_2015_2025.csv')))}
def tot_rb(y): return (B.ye[y-1] + B.ye[y]) / 2 + (float(R[y-1]['ferc_ye_bn']) + float(R[y]['ferc_ye_bn'])) / 2
def iratio(y): return float(C[y]['aps_interest_charges_m']) / (tot_rb(y) * 1000)
def pen(y): return float(C[y]['aps_pension_credits_m'])
def avg(f, ys): return sum(f(y) for y in ys) / len(ys)
def fit(TY, years=range(2018, 2026)):
    out = []
    for y in years:
        mixes = B.mix(y); rb = tot_rb(y)
        int_d = sum(sh * (iratio(y) - TY[o][0]) * rb * 1000 for o, sh in mixes)
        pen_d = sum(sh * (TY[o][1] - pen(y)) for o, sh in mixes)
        dfr = float(C[y]['ops_deferral_m']) if C[y]['ops_deferral_m'] else 0.0
        _, u, roe, allowed, gap, timing = next(x for x in B.ROWS if x[0] == y)
        rat = sum(sh * B.ratio[o] for o, sh in mixes); eq = float(R[y]['equity_layer']) / 100
        equity = (B.ye[y-1] + B.ye[y]) / 2 * rat * eq * 1000
        pts = lambda m: m * (1 - T) / equity * 100
        out.append((y, gap, timing + pts(int_d) + pts(pen_d) - pts(dfr), timing))
    return out
def corr(a, b):
    ma, mb = sum(a)/len(a), sum(b)/len(b); c = sum((x-ma)*(y-mb) for x, y in zip(a, b))
    return c / (sum((x-ma)**2 for x in a) * sum((y-mb)**2 for y in b)) ** 0.5
def stats(rows):
    g = [r[1] for r in rows]; p = [r[2] for r in rows]
    return corr(p, g), sum(abs(a-b) for a, b in zip(p, g)) / len(g)
# proxy choices (years whose cost level stands in for each order's test year)
I17 = {'2018': [2018]}   # 2017 needs a 2016 FERC rate base I do not have
I21 = {'2018': [2018], '2019': [2019], '2018-19': [2018, 2019], '2019-20': [2019, 2020]}
I24 = {'2021': [2021], '2022': [2022], '2021-22': [2021, 2022], '2022-23': [2022, 2023]}
P21 = {'2018': [2018], '2019': [2019], '2018-19': [2018, 2019], '2019-20': [2019, 2020]}
P24 = {'2022 (order)': [2022], '2021-22': [2021, 2022]}
res = []
for (a, ia), (b, ib), (c, ic), (d, pb), (e, pc) in itertools.product(I17.items(), I21.items(), I24.items(), P21.items(), P24.items()):
    TY = {'2017': (avg(iratio, ia), pen(2018)), '2021': (avg(iratio, ib), avg(pen, pb)), '2024': (avg(iratio, ic), avg(pen, pc))}
    r, m = stats(fit(TY)); res.append((r, m, f"int17 {a}, int21 {b}, int24 {c}, pen21 {d}, pen24 {e}"))
res.sort()
cs = [x[0] for x in res]; ms = [x[1] for x in res]
print(f"{len(res)} proxy combinations: correlation min {min(cs):.2f}, median {sorted(cs)[len(cs)//2]:.2f}, max {max(cs):.2f}")
print(f"  mean absolute error min {min(ms):.2f}, median {sorted(ms)[len(ms)//2]:.2f}, max {max(ms):.2f} (timing alone 1.54)")
print(f"  share of combinations with correlation above 0.30: {sum(c > 0.30 for c in cs)/len(cs)*100:.0f}%; below 0.10: {sum(c < 0.10 for c in cs)/len(cs)*100:.0f}%")
print("  weakest: " + res[0][2] + f" -> {res[0][0]:.2f}")
print("  strongest: " + res[-1][2] + f" -> {res[-1][0]:.2f}")
base = {'2017': (iratio(2018), pen(2018)), '2021': (avg(iratio, [2018, 2019]), avg(pen, [2018, 2019])), '2024': (avg(iratio, [2021, 2022]), pen(2022))}
rows = fit(base); r, m = stats(rows)
print(f"\nbase case with the 2024 pension level set to 2022 as the order says: correlation {r:.2f}, mean miss {m:.2f}")
print("drop one year at a time (base case):")
for y in range(2018, 2026):
    rr = [x for x in rows if x[0] != y]; c2, m2 = stats(rr)
    print(f"  without {y}: correlation {c2:.2f}, mean miss {m2:.2f}")
late = [x for x in rows if x[0] >= 2022]; c3, m3 = stats(late)
print(f"2022-2025 only (one order, no deferrals): correlation {c3:.2f}, mean miss {m3:.2f}")
print("\nyear  actual  predicted (base case)")
for y, g, p, t in rows: print(f"{y}   {g:+5.2f}   {p:+5.2f}")
