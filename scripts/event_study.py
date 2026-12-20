# How PNW traded against 15 regulated peers (equal weight) around every major Arizona commission decision since 2017.
# Closes are Nasdaq split-adjusted prices, no dividends. Window: close the day before to close the day after.
# The baseline (standard deviation of every 2-day window, Jul 2017 to Dec 2026) came from the full daily series,
# which I pulled from Nasdaq's historical pages and did not store here; rerun it from the same source to check.
import csv, os
from common import HERE
rows = {r['date']: r for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'event_closes.csv')))}
peers = [t for t in next(iter(rows.values())) if t not in ('date', 'PNW')]
def rel(a, b):
    p = float(rows[b]['PNW']) / float(rows[a]['PNW']) - 1
    rs = [float(rows[b][t]) / float(rows[a][t]) - 1 for t in peers if rows[a][t] and rows[b][t]]
    m = sum(rs) / len(rs)
    return p * 100, m * 100, (p - m) * 100
EVENTS = [  # (vote date, day before, day after, ~20 trading days later, what happened)
 ('2017-08-15', '2017-08-14', '2017-08-16', '2017-09-12', '2016 rate case settlement approved, 10.0% ROE'),
 ('2021-10-06', '2021-10-05', '2021-10-07', '2021-11-02', 'ROE cut to 8.7% from 10.0% (4-1)'),
 ('2021-11-02', '2021-11-01', '2021-11-03', '2021-11-30', 'final order, $119m revenue cut'),
 ('2024-02-22', '2024-02-21', '2024-02-23', '2024-03-20', '2022 rate case approved, 9.55% ROE (4-1)'),
 ('2024-12-03', '2024-12-02', '2024-12-04', '2024-12-31', 'formula rate policy statement (3-2)'),
 ('2026-02-19', '2026-02-18', '2026-02-20', '2026-03-18', 'UNS Gas formula rate approved (4-1)'),
 ('2026-11-03', '2026-11-02', '2026-11-04', '2026-12-01', 'election (two Democrats win seats) and Q3 results'),
 ('2026-11-17', '2026-11-16', '2026-11-18', '2026-12-15', 'TEP formula rate approved'),
 ('2026-12-17', '2026-12-16', '2026-12-18', '2026-12-18', 'APS rate case and formula approved (3-2)'),
]
SD = 1.11   # standard deviation of PNW-minus-peers over all 2,378 overlapping 2-day windows, Jul 2017-Dec 2026
print(f"{'vote':10s}  PNW    peers  PNW-peers  (sigmas)  20 days later  event")
for d, a, b, c, what in EVENTS:
    p, m, x = rel(a, b)
    print(f"{d}  {p:+5.1f}  {m:+5.1f}  {x:+6.1f}    ({x/SD:+4.1f})   {rel(a, c)[2]:+6.1f}       {what}")
print("\nlonger runs, price only (PNW minus equal-weight peers):")
for a, b, what in (('2017-07-03', '2026-12-18', 'Jul 2017 to now'), ('2017-07-03', '2021-10-05', 'Jul 2017 to the day before the ROE cut'),
                   ('2021-10-05', '2026-12-18', 'day before the ROE cut to now'), ('2024-12-02', '2026-12-18', 'formula policy to now'),
                   ('2026-11-02', '2026-12-18', 'election to now')):
    p, m, x = rel(a, b)
    print(f"  {what:40s} PNW {p:+6.1f}%  peers {m:+6.1f}%  gap {x:+6.1f} points")

# Adding dividends to the formula-policy window (2 Dec 2024 to 18 Dec 2026, about 2.04 years).
# ASSUMPTION: dividends over the window ~ FY2025 dividend per share x 2.04 (FY2024 for ED, whose FY2025 tag is missing).
# Per-share dividends from each company's SEC XBRL filings (data/dividends_declared.csv).
dv = {r['ticker']: float(r['dps_2025'] or r['dps_2024']) for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'dividends_declared.csv')))}
a, b, yrs = '2024-12-02', '2026-12-18', 2.04
def tr(t): return (float(rows[b][t]) + dv[t] * yrs) / float(rows[a][t]) - 1
pt = tr('PNW') * 100; pe = sum(tr(t) for t in peers) / len(peers) * 100
print(f"\nformula policy to now with dividends (approx.): PNW {pt:+.1f}%  peers {pe:+.1f}%  gap {pt-pe:+.1f} points")
rank = sorted(['PNW'] + peers, key=tr, reverse=True)
print("  rank of 16 on approximate total return: " + str(rank.index('PNW') + 1))
print("  " + ", ".join(f"{t} {tr(t)*100:+.0f}%" for t in rank))
