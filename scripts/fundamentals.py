# Dividend cover, one credit ratio, and what TSMC-style growth capex does per $1 billion. None of this changes the target;
# it answers the questions a utility holder asks next.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import scenarios as S
from engine import d, share_path
sh = share_path()[0]
dps = d['pnw_dps_quarterly_2026'] * 4
g = d['pnw_dps_quarterly_2026'] / d['pnw_dps_quarterly_prior'] - 1
dps28 = dps * (1 + g)
print(f"dividend ${dps:.2f} a year (last raise {g*100:.1f}%); payout on my 2027 EPS $5.76: {dps/5.76*100:.0f}%")
print(f"2028 dividend at the same raise ~${dps28:.2f}: payout {dps28/S.e_int*100:.0f}% if the formula holds, {dps28/S.e_rev*100:.0f}% if reversed")
debt = d['pnw_ltd_noncurrent_2025_m'] + d['pnw_ltd_current_2025_m'] + d['pnw_st_borrowings_2025_m']
cfo = d['pnw_cfo_2025_m']
lost = (S.e_int - S.e_rev) * sh[2028]
print(f"2025 cash from operations ${cfo:,.0f}m / total debt ${debt:,.0f}m = {cfo/debt*100:.1f}% (my simple version, not an agency's adjusted metric)")
print(f"a reversal's ~${lost:.0f}m of lost 2028 net income is ~{lost/debt*100:.1f} points of that ratio on 2025 debt")
# per $1bn of growth capex, funded at the requested 52.35% equity, earning the 9.50% allowed return in full
eq = 0.5235; px = d['pnw_close_2026_12_18']
new_sh = 1000 * eq / px
ni = 1000 * eq * 0.095
base_ni = S.e_int * sh[2028]
eps_new = (base_ni + ni) / (sh[2028] + new_sh)
print(f"per $1bn of new rate base: ${1000*eq:.0f}m of equity = {new_sh:.1f}m shares at ${px}; ${ni:.0f}m of net income at 9.50%")
print(f"  2028 EPS ${S.e_int:.2f} -> ${eps_new:.2f} ({(eps_new/S.e_int-1)*100:+.1f}%) if it earns the full return; "
      f"upfront customer cash, as TSMC's contract provides, reduces the equity needed")
