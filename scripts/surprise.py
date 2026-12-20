# Decision days are expected, so they say little. This measures PNW against 15 peers around the events the market
# could not know in advance: the July primary (Myers, who backed formulas, lost), the judge's recommended orders for TEP
# (20 Oct) and APS (27 Nov, after Thanksgiving), and election night. Close the day before to close the day after.
# The scale is the standard deviation of every 2-day PNW-minus-peers move from 10 Jul to 18 Dec 2026 (inputs.csv).
import csv, os
from common import inputs, HERE
d = inputs()
rows = {}
for f in ('surprise_closes.csv', 'event_closes.csv'):
    for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', f))): rows[r['date']] = r
peers = [t for t in rows['2026-07-21'] if t not in ('date', 'PNW')]
def rel(a, b):
    p = float(rows[b]['PNW']) / float(rows[a]['PNW']) - 1
    m = sum(float(rows[b][t]) / float(rows[a][t]) - 1 for t in peers) / len(peers)
    return p * 100, m * 100, (p - m) * 100
SD = d['sd_2day_rel_2026h2']
EV = [('2026-07-21', '2026-07-23', 'political', 'primary: Myers loses'),
      ('2026-10-19', '2026-10-21', 'regulatory', 'judge recommends TEP formula'),
      ('2026-11-02', '2026-11-04', 'political', 'election: two Democrats win (also Q3 results)'),
      ('2026-11-25', '2026-11-30', 'regulatory', 'judge recommends APS formula'),
      ('2026-12-16', '2026-12-18', 'expected', 'APS vote (expected, for comparison)')]
tot = {'political': 0, 'regulatory': 0}
print(f"event                                           PNW    peers  PNW-peers  sigmas   (2-day SD {SD})")
for a, b, kind, n in EV:
    p, m, x = rel(a, b)
    if kind in tot: tot[kind] += x
    print(f"  {n:44s} {p:+5.2f}  {m:+5.2f}   {x:+5.2f}    {x/SD:+4.1f}")
print(f"political surprises together: {tot['political']:+.2f} points; regulatory recommendations together: {tot['regulatory']:+.2f}")
px = d['pnw_close_2026_12_18']
v = px / (1 + tot['political'] / 100)
print(f"if the political surprises are the market pricing formula risk, PNW without that risk is ~${v:.2f}, "
      f"{v/6.25:.1f}x my 2028 EPS of $6.25")
