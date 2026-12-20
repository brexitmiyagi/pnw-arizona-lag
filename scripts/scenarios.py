# Three outcomes for APS's formula, priced from my own EPS (forecast_roe.py) and multiples anchored to observed moves.
# Intact: the multiple PNW would carry without the political risk (surprise.py: ~16.4x). Weakened: TEP's design, no
# plant after the test year in later updates, which lengthens the lag from 2029; I take the lost 2029 earnings off at
# the same multiple. Reversed: my stopped-case EPS at the multiple implied by the 2021 return cut (multiple_2021.py).
# Weights are my judgement, written down to be scored.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import forecast_roe as F
    import surprise as SP
    import multiple_2021 as M
from engine import d, acc_end, basis, share_path
price = d['pnw_close_2026_12_18']; sh = share_path()[0]
e_int = F.res[('average', 'formula', 2028)][2]; e_rev = F.res[('average', 'stopped', 2028)][2]
pe_int = SP.v / e_int
pe_rev = 15.9 * (1 + M.mult)
slope = F.S['average']
def u29(covered_end): return 1 - basis * acc_end(covered_end) / F.adj_avg(2029)
d_u = u29(2028.0) - u29(2028.5)                       # no six months of added plant in the update behind 2029 rates
lost = F.adj_avg(2029) * F.EQ * slope * d_u * 100 / 100 * 1000
e_weak_cut = lost / sh[2029]
v_int = e_int * pe_int   # weakened: the 2029 loss as a share of 2029 EPS, taking 2029 EPS as 2028 x 1.04
v_weak = v_int * (1 - e_weak_cut / (e_int * 1.04)); v_rev = e_rev * pe_rev
W = {'intact': 0.60, 'weakened': 0.25, 'reversed': 0.15}
ev = W['intact'] * v_int + W['weakened'] * v_weak + W['reversed'] * v_rev
print(f"intact:   2028 EPS ${e_int:.2f} x {pe_int:.1f}x = ${v_int:.2f}  (weight {W['intact']:.0%})")
print(f"weakened: no added plant in later updates, {d_u*100:.1f} more points of rate base outside rates in 2029, "
      f"~${lost:.0f}m or ${e_weak_cut:.2f} a share -> ${v_weak:.2f}  (weight {W['weakened']:.0%})")
print(f"reversed: 2028 EPS ${e_rev:.2f} x {pe_rev:.1f}x = ${v_rev:.2f} ({(v_rev/price-1)*100:+.0f}% vs price)  (weight {W['reversed']:.0%})")
print(f"target ${ev:.2f} vs ${price}: price {(ev/price-1)*100:+.1f}%, total with 3.7% yield {(ev/price-1)*100+3.7:+.1f}%")
pr = (W['intact'] + W['reversed']) * v_int + W['weakened'] * v_weak - price
p_imp = pr / (v_int - v_rev)
print(f"holding the weakened weight at 25%, the price implies a {p_imp*100:.0f}% chance of reversal (mine {W['reversed']:.0%})")
print("intact value if PNW only holds today's multiple / re-rates to the 16.6x peer median: "
      f"${e_int*15.9:.0f} / ${e_int*16.6:.0f}")
print("intact value range from surprise_robust.py: about $101 to $105; I use the 16.4x central reading")
print(f"levels: buy below ~${ev/1.063:.0f} (10% expected total return); trim above ~${v_int:.0f} (price assumes no political risk)")
for wr in (0.05, 0.10, 0.15, 0.20, 0.25):
    t = (1 - 0.25 - wr) * v_int + 0.25 * v_weak + wr * v_rev
    print(f"  reversal weight {wr:.0%} -> ${t:.0f}")
