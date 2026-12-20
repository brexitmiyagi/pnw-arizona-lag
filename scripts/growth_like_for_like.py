# Like-for-like growth. Every company on the same windows: 2026-2028 consensus (4 to 13 estimates per year) and
# 2027-2028 (forecasts for both years assume normal weather, so no company's 2026 weather distorts it). PNW is also shown
# off a weather-normal 2026, clearly labelled, because its 2026 consensus carries about $0.45 of above-normal weather.
import csv, os
from common import inputs, HERE
d = inputs()
px = {r['ticker']: float(r['price_2026_12_18']) for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'peers_2026_12_18.csv')))}
C = {r['ticker']: r for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'consensus_2026_12_20.csv')))}
def fit(pts):
    n = len(pts); mx = sum(x for x, y in pts) / n; my = sum(y for x, y in pts) / n
    b = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, y in pts); a = my - b * mx
    ss = sum((y - a - b * x) ** 2 for x, y in pts); r2 = 1 - ss / sum((y - my) ** 2 for x, y in pts)
    return a, b, r2, (ss / (n - 2)) ** 0.5
rows = []
for t, r in C.items():
    e26, e27, e28 = float(r['eps2026']), float(r['eps2027']), float(r['eps2028'])
    rows.append((t, ((e28 / e26) ** 0.5 - 1) * 100, (e28 / e27 - 1) * 100, px[t] / e28, r['n2026'], r['n2027'], r['n2028']))
print("ticker  growth 26-28  growth 27-28  2028 P/E   estimates 26/27/28")
for t, g1, g2, pe, a, b, c in sorted(rows, key=lambda x: -x[1]):
    print(f"  {t:5s}   {g1:5.1f}%        {g2:5.1f}%       {pe:5.1f}x     {a}/{b}/{c}")
w = d['weather_2026_pretax_m'] * (1 - d['statutory_combined_tax'] / 100) / 121.4
e26n = float(C['PNW']['eps2026']) - w
gpn = ((float(C['PNW']['eps2028']) / e26n) ** 0.5 - 1) * 100
print(f"PNW off a weather-normal 2026 (${e26n:.2f}): {gpn:.1f}% a year 2026-28 (labelled adjustment, PNW only)")
for label, k in (("2026-28", 1), ("2027-28", 2)):
    pts = [(x[k], x[3]) for x in rows if x[0] not in ('PNW', 'POR')]
    a, b, r2, se = fit(pts)
    p = next(x for x in rows if x[0] == 'PNW')
    print(f"{label}, peers ex POR: P/E = {a:.1f} + {b:.2f} x growth, R^2 {r2:.2f}; PNW predicted {a+b*p[k]:.1f}x vs {p[3]:.1f}x, "
          f"gap {p[3]-(a+b*p[k]):+.1f} turns ({(p[3]-(a+b*p[k]))/se:+.1f} SD), about ${(a+b*p[k]-p[3])*float(C['PNW']['eps2028']):.0f} a share")
