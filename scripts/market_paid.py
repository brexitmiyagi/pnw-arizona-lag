# Did the market ever pay PNW for the formula? Sum PNW's moves against 15 peers around each formula decision, before and
# after the election that put the formula in doubt. If formula wins earned nothing before the election, when no one
# threatened them, the market wasn't valuing the formula itself, and the formula case deserves PNW's own multiple.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import event_study as E
F = [('2024-12-02', '2024-12-04', '2024-12-31', 'formula policy statement'),
     ('2026-02-18', '2026-02-20', '2026-03-18', 'UNS Gas formula approved'),
     ('2026-11-16', '2026-11-18', '2026-12-15', 'TEP formula approved'),
     ('2026-12-16', '2026-12-18', '2026-12-18', 'APS formula approved')]
t2 = t20 = 0
print("formula decision               2-day vs peers   ~20-day vs peers")
for a, b, c, n in F:
    x2 = E.rel(a, b)[2]; x20 = E.rel(a, c)[2]; t2 += x2; t20 += x20
    print(f"  {n:28s}   {x2:+5.1f}            {x20:+5.1f}")
print(f"  total                          {t2:+5.1f}            {t20:+5.1f}")
pre2 = sum(E.rel(a, b)[2] for a, b, c, n in F[:2])
print(f"before the election (policy + UNS Gas), when nothing threatened the formula: {pre2:+.1f} points over the 2-day windows")
print(f"election and Q3 results: {E.rel('2026-11-02','2026-11-04')[2]:+.1f} (2-day), {E.rel('2026-11-02','2026-12-01')[2]:+.1f} (~20-day)")
