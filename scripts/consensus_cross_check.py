# Same growth and multiple test as growth_like_for_like.py, run on Seeking Alpha's consensus instead of Nasdaq's.
# The two feeds disagree a little, so the note only says what holds on both: PNW is second on 2026-28 growth behind
# Entergy, top five on 2027-28, and about a turn under the peer line.
import csv, os
from common import HERE
px = {r['ticker']: float(r['price_2026_12_18']) for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'peers_2026_12_18.csv')))}
def load(name):
    return {r['ticker']: [float(r['eps2026']), float(r['eps2027']), float(r['eps2028'])]
            for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', name)))}
def fit(pts):
    n = len(pts); mx = sum(x for x, y in pts) / n; my = sum(y for x, y in pts) / n
    b = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, y in pts); a = my - b * mx
    r2 = 1 - sum((y - a - b * x) ** 2 for x, y in pts) / sum((y - my) ** 2 for x, y in pts)
    return a, b, r2
for label, name in (("Nasdaq", "consensus_2026_12_20.csv"), ("Seeking Alpha", "consensus_sa_2026_12_20.csv")):
    C = load(name)
    rows = [(t, ((e[2] / e[0]) ** 0.5 - 1) * 100, (e[2] / e[1] - 1) * 100, px[t] / e[2]) for t, e in C.items()]
    by1 = sorted(rows, key=lambda x: -x[1]); by2 = sorted(rows, key=lambda x: -x[2])
    p = next(x for x in rows if x[0] == 'PNW')
    a, b, r2 = fit([(x[1], x[3]) for x in rows if x[0] not in ('PNW', 'POR')])
    cheaper = [x[0] for x in rows if x[3] < p[3]]
    print(f"{label}: PNW 2026-28 {p[1]:.1f}% (rank {[x[0] for x in by1].index('PNW')+1}, leader {by1[0][0]} {by1[0][1]:.1f}%, "
          f"next after PNW {by1[2][0]} {by1[2][1]:.1f}%); 2027-28 {p[2]:.2f}% (rank {[x[0] for x in by2].index('PNW')+1}); "
          f"2028 P/E {p[3]:.1f}x; cheaper: {', '.join(cheaper)}; peer line ex POR {a:.1f} + {b:.2f}g, R^2 {r2:.2f}, "
          f"PNW gap {p[3]-(a+b*p[1]):+.1f} turns")
