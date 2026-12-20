# Hardening surprise.py: one-day windows, a western peer set (IDA, POR, XEL, AVA), and how long each move lasted.
# Q3 results came out the morning of 3 November, so 2->3 Nov is earnings and 3->4 Nov is election night.
import csv, os
from common import inputs, HERE
d = inputs()
R = {r['date']: r for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'surprise_daily.csv')))}
ALL = ['AEE','CMS','DTE','WEC','XEL','LNT','ETR','EVRG','IDA','POR','OGE','AEP','DUK','SO','ED']; WEST = ['IDA','POR','XEL','AVA']
def rel(a, b, peers):
    p = float(R[b]['PNW']) / float(R[a]['PNW']) - 1
    return (p - sum(float(R[b][t]) / float(R[a][t]) - 1 for t in peers) / len(peers)) * 100
s1a, s1w = d['sd_1day_rel_all_2026h2'], d['sd_1day_rel_west_2026h2']
W = [('2026-07-21','2026-07-22','primary, day 1'), ('2026-07-22','2026-07-23','primary, day 2'),
     ('2026-07-21','2026-07-28','primary, one week'), ('2026-07-21','2026-08-04','primary, two weeks'),
     ('2026-10-19','2026-10-20','TEP recommendation, day 1'), ('2026-10-20','2026-10-21','TEP recommendation, day 2'),
     ('2026-11-02','2026-11-03','Q3 results day'), ('2026-11-03','2026-11-04','election night'),
     ('2026-11-03','2026-11-10','election, one week'), ('2026-11-02','2026-11-10','results + election, one week'),
     ('2026-11-25','2026-11-27','APS recommendation, day 1'), ('2026-11-27','2026-11-30','APS recommendation, day 2')]
print(f"window                          all 15 peers (sigma)    western 4 (sigma)   [1-day SD {s1a} / {s1w}]")
for a, b, n in W:
    x, y = rel(a, b, ALL), rel(a, b, WEST)
    one = n.endswith('day 1') or n.endswith('day 2') or n in ('Q3 results day', 'election night')
    print(f"  {n:30s} {x:+5.2f} ({x/s1a:+4.1f})" if one else f"  {n:30s} {x:+5.2f}       ", end='')
    print(f"        {y:+5.2f} ({y/s1w:+4.1f})" if one else f"        {y:+5.2f}")
px = d['pnw_close_2026_12_18']
# Same peer set at both ends. Low: the moves that lasted (primary over two weeks, results and election together over a
# week). High: the short windows (primary over two days, election night alone).
for name, peers in (('all 15 peers', ALL), ('western 4', WEST)):
    lo = -(rel('2026-07-21', '2026-08-04', peers) + rel('2026-11-02', '2026-11-10', peers))
    hi = -(rel('2026-07-21', '2026-07-23', peers) + rel('2026-11-03', '2026-11-04', peers))
    print(f"{name}: political discount {lo:.1f} to {hi:.1f} points -> PNW without it ${px*(1+lo/100):.0f} to ${px*(1+hi/100):.0f} "
          f"({px*(1+lo/100)/6.25:.1f}x to {px*(1+hi/100)/6.25:.1f}x my 2028 EPS of $6.25)")
