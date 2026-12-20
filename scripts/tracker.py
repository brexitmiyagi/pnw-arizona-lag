# The formula survival tracker. After each event, add a row to data/tracker.csv (date, event, PNW close) and rerun.
# It prints the reversal probability each price implies, holding my scenario values from scenarios.py fixed (and the
# weakened weight at 25%), so the move reflects the market, not a change in my model.
import csv, os, io, contextlib
from common import HERE
with contextlib.redirect_stdout(io.StringIO()):
    import scenarios as S
print(f"values held fixed: intact ${S.v_int:.2f}, weakened ${S.v_weak:.2f}, reversed ${S.v_rev:.2f}; my reversal weight {S.W['reversed']:.0%}")
print("date        PNW     implied reversal probability   event")
for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'tracker.csv'))):
    px = float(r['pnw_price'])
    p = (0.75 * S.v_int + 0.25 * S.v_weak - px) / (S.v_int - S.v_rev)
    print(f"{r['date']}  ${px:6.2f}   {min(max(p, 0), 1)*100:4.0f}%                        {r['event']}")
