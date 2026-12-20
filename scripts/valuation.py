# Scenario target. Start from management's 2028 path, take off the debt-cost lag (debt_repricing.py), then weight what the
# commission can do to the formula. Scenario EPS gaps come from my component model (components.py, 2028 column):
# approved $6.34, capped $6.21, stopped $5.59. I use only the gaps between them, applied to management's path, so the
# level stays management's and my model supplies the direction and size of each commission outcome.
# The probabilities are my judgement, written down so they can be checked against what happens.
from common import inputs
d = inputs()
price = d['pnw_close_2026_12_18']
m_lo, m_hi = 4.70 * 1.05 ** 4, 4.70 * 1.07 ** 4; m_mid = (m_lo + m_hi) / 2
lag_mid = 0.13                                     # midpoint of $0.09-$0.17
appr, capd, stop = 6.34, 6.21, 5.59                # components.py, 2028
pe_own, pe_peer = 15.9, 16.6                        # peers.py
S = [  # name, probability, EPS, multiple, why
    ("formula runs as approved", 0.60, m_mid - lag_mid, pe_own, "base case at today's multiple"),
    ("capped under A.R.S. 40-252", 0.30, m_mid - lag_mid - (appr - capd), pe_own, "Entergy Arkansas shows a revenue cap binding every year"),
    ("formula stopped or reversed", 0.10, m_mid - lag_mid - (appr - stop), 14.8, "back to rate cases, multiple at the 10-year +50bp level"),
]
print(f"management 2028 path ${m_lo:.2f}-${m_hi:.2f}, midpoint ${m_mid:.2f}; debt lag ${lag_mid:.2f}")
ev = 0
for n, p, e, m, w in S:
    v = e * m; ev += p * v
    print(f"  {n:30s} p={p:.0%}  EPS ${e:.2f} x {m}x = ${v:.0f}   ({w})")
print(f"probability-weighted target: ${ev:.0f} vs price ${price}; total return with a 3.7% yield {(ev/price - 1)*100 + 3.7:+.1f}%")
bull = (m_hi - 0.09) * pe_peer
print(f"upside case: formula uncapped and the discount to peers closes, (${m_hi:.2f} - $0.09) x {pe_peer}x = ${bull:.0f}")
print(f"downside case: formula stopped, ${S[2][2]:.2f} x 14.8x = ${S[2][2]*14.8:.0f}")
