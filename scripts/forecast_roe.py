# My 2027 and 2028 EPS from rate base, not from revenue. Retail earnings = average adjusted rate base x equity ratio x
# earned return, where the earned return is the allowed 9.50% less a shortfall that scales with the share of rate base
# outside rates. The scale comes from 2022-2025 (shortfall per point outside, backtest.py): low, average and high year.
# FERC, AFUDC and the holding company come from components.py, shares from share_count.py.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import backtest as B
from engine import d, acc_end, basis, holdco, share_path, STREET
from components import ferc_avg, ferc_eq, ferc_roe, cwip_avg, afudc_rate
sh = share_path()[0]
slopes = {y: gap / (u * 100) for y, u, roe, allowed, gap, timing in B.ROWS if y >= 2022}
S = {'low shortfall': min(slopes.values()), 'average': sum(slopes.values()) / 4, 'high shortfall': max(slopes.values())}
print("shortfall per point of rate base outside rates, 2022-2025: " + ", ".join(f"{y} {v:.2f}" for y, v in slopes.items()))
EQ = 0.5235      # ASSUMPTION: requested equity ratio; the approved ratio is not in the 8-K
ALLOWED = 9.50   # 8-K
def adj_avg(y): return basis * acc_end(y - 0.5)
covered = {('formula', 2027): d['request_ocrb_bn'], ('formula', 2028): basis * acc_end(2026.5),
           ('stopped', 2027): d['request_ocrb_bn'], ('stopped', 2028): d['request_ocrb_bn']}
def other(y): return ferc_avg(y) * ferc_eq * ferc_roe * 1000 + cwip_avg(y) * afudc_rate * 1000 - holdco(y)
res = {}
for name, s in S.items():
    for case in ('formula', 'stopped'):
        for y in (2027, 2028):
            u = 1 - covered[(case, y)] / adj_avg(y)
            roe = ALLOWED - s * u * 100
            ni = adj_avg(y) * EQ * roe / 100 * 1000 + other(y)
            res[(name, case, y)] = (u, roe, ni / sh[y])
for y in (2027, 2028):
    print(f"\n{y}: average adjusted rate base ${adj_avg(y):.2f}bn; consensus ${STREET[y]:.2f}")
    for case in (('formula',) if y == 2027 else ('formula', 'stopped')):
        u = res[('average', case, y)][0]
        print(f"  {case}: {u*100:.1f}% outside rates -> " + "  ".join(
            f"{n}: {res[(n, case, y)][1]:.2f}% earned, EPS ${res[(n, case, y)][2]:.2f}" for n in S))
lo27, hi27 = res[('high shortfall', 'formula', 2027)][2], res[('low shortfall', 'formula', 2027)][2]
lo28, hi28 = res[('high shortfall', 'formula', 2028)][2], res[('low shortfall', 'formula', 2028)][2]
print(f"\nmy range: 2027 ${lo27:.2f}-${hi27:.2f} (mid ${res[('average','formula',2027)][2]:.2f}) vs consensus ${STREET[2027]:.2f}; "
      f"2028 ${lo28:.2f}-${hi28:.2f} (mid ${res[('average','formula',2028)][2]:.2f}) vs ${STREET[2028]:.2f}")
