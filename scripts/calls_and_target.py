# Pre-registered calls with probabilities, and the price target, with the arithmetic behind each.
from common import inputs
d = inputs()
CALLS = [
 ("2027 EPS guidance midpoint between $5.55 and $5.70", 0.55,
  "5%-7% off the $4.70 2024 base gives $5.44-$5.76; interest is running ahead of rate base, so I lean to the lower-middle"),
 ("Long-term EPS growth target kept at 5%-7% (base year may move); not raised", 0.70,
  "top end already gives $6.16 for 2028 vs $6.21 consensus"),
 ("Rolled-forward financing plan includes at least $1.5bn of equity not yet priced", 0.45,
  "the 2026-2028 plan had $80m-$280m left; capex and sales guidance rose (8%-10% sales growth)"),
 ("APS 2026 interest charges at least $430m (2025: $379.5m)", 0.80,
  "nine months +14.9%; a high-probability call, included so the scorecard is complete"),
 ("UNS Gas update approved with at least a 20% cut (<= $4.86m of the $6.07m asked)", 0.45,
  "new majority; Marquez Peterson voted against all three formula rates; staff kept a 50bp band elsewhere"),
 ("PNW trails the 15-peer basket on total return from publication to 30 April 2027", 0.55,
  "two votes and a guidance reset with more downside than upside on the numbers above"),
]
for i, (c, p, why) in enumerate(CALLS, 1):
    print(f"{i}. {c}  [{p*100:.0f}%]\n   {why}")
print("\nScoring: each call is right or wrong; I will publish the Brier score, mean of (p - outcome)^2, across all six.")
pe = 15.9                                        # PNW's own multiple of Nasdaq 2028 consensus (peers.py)
m_lo, m_hi = 4.70 * 1.05 ** 4, 4.70 * 1.07 ** 4  # management's 5%-7% path off the original 2024 midpoint, 2028
lag_lo, lag_hi = 0.09, 0.17                      # debt-cost lag under the formula, per share (debt_repricing.py)
lo, hi = m_lo - lag_hi, m_hi - lag_lo; mid = (lo + hi) / 2
print(f"\nTarget: management's 2028 path ${m_lo:.2f}-${m_hi:.2f} less the debt-cost lag ${lag_lo:.2f}-${lag_hi:.2f} = ${lo:.2f}-${hi:.2f}, midpoint ${mid:.2f}")
print(f"  at PNW's {pe}x: ${mid*pe:.0f} (range ${lo*pe:.0f}-${hi*pe:.0f}); without the lag adjustment ${(m_lo+m_hi)/2*pe:.0f}")
ey = d['street_eps_2028'] / d['pnw_close_2026_12_18'] * 100 if 'street_eps_2028' in d else 6.19 / d['pnw_close_2026_12_18'] * 100
ey = 6.19 / d['pnw_close_2026_12_18'] * 100; spread = ey - d['ust10_2026_12_18']
print(f"10-year sensitivity, holding PNW's earnings-yield spread over the 10-year at {spread:.2f} points (an assumption):")
for ten in (4.48, 4.98, 5.48):
    m = 100 / (ten + spread); print(f"  10-year {ten:.2f}% -> {m:.1f}x -> ${mid*m:.0f}")
print(f"price ${d['pnw_close_2026_12_18']}; dividend yield {4*d['pnw_dps_quarterly_2026']/d['pnw_close_2026_12_18']*100:.1f}%")
print("Company 2026-2028 funding (September deck): capital ~$8.0bn = cash from operations net of dividends ~$3.8bn"
      " + APS debt $2.6-$2.9bn + PNW debt $0.30-$0.35bn + PNW equity $1.0-$1.2bn (midpoints sum to $7.97bn)")
