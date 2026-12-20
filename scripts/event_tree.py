# What each catalyst should do to the stock if the market moves the outcome weights the way I would. The weight shifts
# are my judgement; the values per outcome come from scenarios.py and are held fixed.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import scenarios as S
from engine import d
px = d['pnw_close_2026_12_18']
V = {'intact': S.v_int, 'weakened': S.v_weak, 'reversed': S.v_rev}
def value(w): return sum(w[k] * V[k] for k in V)
base = value(S.W)
E = [("UNS Gas update approved near the amount asked (by 31 Mar)", {'intact': .70, 'weakened': .20, 'reversed': .10}),
     ("UNS Gas update cut deeply or denied",                        {'intact': .40, 'weakened': .35, 'reversed': .25}),
     ("Supreme Court declines RUCO's petition",                     {'intact': .63, 'weakened': .25, 'reversed': .12}),
     ("Supreme Court enjoins retail formula rates",                 {'intact': .35, 'weakened': .30, 'reversed': .35}),
     ("Commission opens a 40-252 proceeding on APS's mechanism",   {'intact': .30, 'weakened': .30, 'reversed': .40})]
print(f"base: weights {S.W}, value ${base:.2f}")
for n, w in E:
    v = value(w)
    print(f"  {n:58s} -> ${v:6.2f}  {(v/base-1)*100:+5.1f}%")
# position size at which the reversal case costs half a percent of a portfolio
loss = 1 - S.v_rev / px
print(f"reversal case loses {loss*100:.0f}%; a position of {0.5/loss:.1f}% of a portfolio caps that loss at 0.5% of the portfolio")
