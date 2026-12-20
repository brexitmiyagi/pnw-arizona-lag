# Election night in absolute terms: PNW against the sector, 3 to 4 November 2026.
import csv, os
from common import HERE
R = {r['date']: r for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'surprise_daily.csv')))}
peers = [t for t in R['2026-11-03'] if t not in ('date', 'PNW', 'AVA')]
ch = lambda t: (float(R['2026-11-04'][t]) / float(R['2026-11-03'][t]) - 1) * 100
up = sum(ch(t) > 0 for t in peers)
print(f"PNW {ch('PNW'):+.2f}%; 15 peers average {sum(ch(t) for t in peers)/len(peers):+.2f}%; {up} of {len(peers)} peers rose")
