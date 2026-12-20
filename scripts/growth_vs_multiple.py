# Does the market pay PNW for its growth? Regress each utility's multiple of 2028 consensus EPS on its consensus EPS
# growth, and see where PNW sits. Consensus from Nasdaq (data/consensus_2026_12_20.csv); prices 18 Dec 2026.
# PNW's 2026 consensus includes weather well above normal (the deck put 2026 weather at ~$73m pretax), which flatters
# its 2026 base and understates its growth, so I also show PNW's growth off a weather-normal 2026.
import csv, os
from common import inputs, HERE
d = inputs()
px = {r['ticker']: float(r['price_2026_12_18']) for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'peers_2026_12_18.csv')))}
C = {r['ticker']: r for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'consensus_2026_12_20.csv')))}
rows = []
for t, r in C.items():
    e26, e28, e29 = float(r['eps2026']), float(r['eps2028']), float(r['eps2029'])
    g = ((e29 / e26) ** (1 / 3) - 1) * 100
    pe = px[t] / e28
    rows.append((t, g, pe))
peers = [x for x in rows if x[0] != 'PNW']
n = len(peers); mg = sum(x[1] for x in peers) / n; mp = sum(x[2] for x in peers) / n
b = sum((x[1] - mg) * (x[2] - mp) for x in peers) / sum((x[1] - mg) ** 2 for x in peers); a = mp - b * mg
ss = sum((x[2] - a - b * x[1]) ** 2 for x in peers); se = (ss / (n - 2)) ** 0.5
r2 = 1 - ss / sum((x[2] - mp) ** 2 for x in peers)
print("ticker  EPS growth 2026-29 (consensus, a year)   2028 P/E   P/E the line predicts   residual")
for t, g, pe in sorted(rows, key=lambda x: -x[1]):
    print(f"  {t:5s}      {g:5.1f}%                          {pe:5.1f}x       {a+b*g:5.1f}x              {pe-(a+b*g):+5.1f}")
print(f"peers only: P/E = {a:.1f} + {b:.2f} x growth, R^2 {r2:.2f}, residual SD {se:.2f}")
w = d['weather_2026_pretax_m'] * (1 - d['statutory_combined_tax'] / 100) / 121.4
e26n = float(C['PNW']['eps2026']) - w
gn = ((float(C['PNW']['eps2029']) / e26n) ** (1 / 3) - 1) * 100
pe = px['PNW'] / float(C['PNW']['eps2028'])
print(f"PNW off a weather-normal 2026 (${e26n:.2f}, removing ~${w:.2f} of weather): growth {gn:.1f}% a year; "
      f"the line predicts {a+b*gn:.1f}x vs {pe:.1f}x actual, residual {pe-(a+b*gn):+.1f} ({(pe-(a+b*gn))/se:+.1f} SD)")

ex = [x for x in peers if x[0] != 'POR']
n2 = len(ex); mg2 = sum(x[1] for x in ex) / n2; mp2 = sum(x[2] for x in ex) / n2
b2 = sum((x[1] - mg2) * (x[2] - mp2) for x in ex) / sum((x[1] - mg2) ** 2 for x in ex); a2 = mp2 - b2 * mg2
ss2 = sum((x[2] - a2 - b2 * x[1]) ** 2 for x in ex); se2 = (ss2 / (n2 - 2)) ** 0.5
r22 = 1 - ss2 / sum((x[2] - mp2) ** 2 for x in ex)
print(f"without POR (a -4.5 outlier): P/E = {a2:.1f} + {b2:.2f} x growth, R^2 {r22:.2f}, residual SD {se2:.2f}; "
      f"PNW weather-normal predicted {a2+b2*gn:.1f}x, residual {pe-(a2+b2*gn):+.1f} ({(pe-(a2+b2*gn))/se2:+.1f} SD)")
etr = next(x for x in rows if x[0] == 'ETR')
print(f"PNW vs ETR: growth {gn:.1f}% (weather-normal) vs {etr[1]:.1f}%; multiple {pe:.1f}x vs {etr[2]:.1f}x; "
      f"PNW at ETR's multiple would be ${float(C['PNW']['eps2028'])*etr[2]:.0f}")
