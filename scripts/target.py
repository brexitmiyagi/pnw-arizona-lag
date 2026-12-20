# Price target from my own 2028 EPS (forecast_roe.py) across what the new commission can do to the formula.
# Probabilities and the stopped-case multiple are my judgement, written down to be scored. Two routes to a stop: the new
# commission (A.R.S. 40-252) and RUCO's petition to the Arizona Supreme Court against retail formula rates.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import forecast_roe as F
from engine import d, rev_per, acc_end, basis, t_stat as T, share_path
price = d['pnw_close_2026_12_18']; sh = share_path()[0]
e_formula = F.res[('average', 'formula', 2028)][2]
e_stop = F.res[('average', 'stopped', 2028)][2]
# a tight cap: 2% of revenue a year against the first update's need (forecast.py: ~$145m)
need = (basis * acc_end(2026.5) - d['request_ocrb_bn']) * rev_per * 1000 + 16
cap2 = 0.02 * (d['aps_operating_revenue_2025_m'] + 370.4)
e_cap = e_formula - max(need - cap2, 0) * (1 - T) / sh[2028]
PE_PNW, PE_PEER = 15.9, 16.6                       # peers.py: PNW and 15-peer median, 2028 consensus
PE_MID = (PE_PNW + PE_PEER) / 2
# Formula survives: PNW's own multiple. market_paid.py shows formula wins earned PNW nothing against peers, even before the
# election put the formula in doubt, so I don't assume a re-rating. implied.py shows what a re-rating would do. Stopped: PNW's own multiple on lower EPS. That lands about 13% below today's price, close to the 12.9% PNW lost
# against peers in the 20 trading days after the October 2021 return cut (event_study.py).
S = [("formula runs as approved", 0.80, e_formula, PE_PNW),
     ("tight cap (2% of revenue)", 0.05, e_cap, PE_PNW),
     ("formula stopped or reversed", 0.15, e_stop, PE_PNW)]
ev = 0
for n, p, e, m in S:
    ev += p * e * m
    print(f"{n:28s} p={p:.0%}  2028 EPS ${e:.2f} x {m}x = ${e*m:.0f}")
print(f"first update needs ~${need:.0f}m; a 4% cap allows ~${2*cap2:.0f}m (does not bind), a 2% cap ~${cap2:.0f}m")
print(f"probability-weighted target ${ev:.0f} vs ${price}; price return {(ev/price-1)*100:+.1f}%, with the 3.7% yield {(ev/price-1)*100+3.7:+.1f}%")
print(f"formula-stopped value alone: ${e_stop*PE_PNW:.0f} ({(e_stop*PE_PNW/price-1)*100:+.0f}% vs price)")
buy = ev / (1 + 0.10 - 0.037); print(f"buy below ~${buy:.0f} (10% expected total return); trim above ~${e_formula*PE_PNW:.0f} (the price of the formula surviving, with nothing for the stop risk)")
