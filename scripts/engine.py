# Shared pieces for the earnings model in components.py: rate base path, holding company cost, share count.
# Nothing here prints. Assumptions are marked ASSUMPTION.
from common import inputs
d = inputs()

t_stat = d['statutory_combined_tax'] / 100
eq_r = d['request_equity_ratio'] / 100
kd = (d['request_wacc'] - eq_r * d['requested_roe_2025_case']) / (1 - eq_r)
DEP = 3.3                                     # ASSUMPTION: depreciation on new plant, % a year
rev_per = (eq_r * 9.50 / (1 - t_stat) + (1 - eq_r) * kd + DEP) / 100   # revenue a year per $ of rate base

def lost(tax): return rev_per * (1 - tax)
def drag_pts(u, eq, k, tax=t_stat): return u * lost(tax) / eq * 100 * k

# rate base
g_acc = (d['acc_rate_base_2028_bn'] / d['acc_rate_base_2025_bn']) ** (1/3) - 1
def acc_end(y): return d['acc_rate_base_2025_bn'] * (1 + g_acc) ** (y - 2025)
def acc_mid(y): return acc_end(y - 0.5)
basis = d['request_ocrb_bn'] / d['acc_rate_base_2025_bn']
g_ferc = (d['ferc_rate_base_2028_bn'] / d['ferc_rate_base_2025_bn']) ** (1/3) - 1

# holding company
parent_debt = d['pnw_parent_st_debt_2025_m'] + d['pnw_parent_ltd_current_2025_m'] + d['pnw_parent_ltd_2025_m']
PDEBT_ADD = {2026: 150, 2027: 250, 2028: 325, 2029: 425, 2030: 525}       # ASSUMPTION: parent debt grows with the plan
PRATE = {2026: 0.049, 2027: 0.050, 2028: 0.051, 2029: 0.052, 2030: 0.052}  # ASSUMPTION: refinancing at 4.65%-5.5%
def holdco(y, add=None, rate=None):
    a = PDEBT_ADD[y] if add is None else add
    r = PRATE[y] if rate is None else rate
    return d['pnw_parent_opex_2025_m'] + (parent_debt + a) * r * (1 - t_stat)

# shares, from the contracted forward sales in the Q3 10-Q plus the deck's 2026-2028 equity plan
def share_path(extra_plan_m=180.0, post2028_m=400.0, price=None):
    """Average basic shares by year, millions.
    Contracted: Feb 2024 forwards (Dec 2026), 2024 ATM (Dec 2026), 2025 ATM (half Dec 2026, half Feb 2027),
    2026 ATM 8.45m shares settled evenly Jul 2027 to Sep 2028, the Oct 2026 $90m forward on 2 Oct 2028.
    ASSUMPTION: the unpriced rest of the deck's $1.0-1.2bn plan ($80m-$280m, midpoint $180m) is sold mid-2028 at
    today's price, and $400m a year after 2028 (no disclosed plan)."""
    px = d['pnw_close_2026_12_18'] if price is None else price
    s0 = d['pnw_shares_out_2026_10_28_m']
    end26 = s0 + d['fwd_feb2024_remaining_m'] + d['fwd_atm2024_m'] + d['fwd_atm2025_m'] / 2
    a26 = d['fwd_atm2026_m']
    feb27 = d['fwd_atm2025_m'] / 2
    end27 = end26 + feb27 + a26 / 2
    avg27 = end26 + feb27 * 11 / 12 + (a26 / 2) / 4            # half of the 2026 ATM ramps in over Jul-Dec
    oct28 = d['fwd_oct2026_usd_m'] / px
    extra = extra_plan_m / px
    end28 = end27 + a26 / 2 + oct28 + extra
    avg28 = end27 + (a26 / 2) * (4.5 + 3) / 12 + oct28 * 3 / 12 + extra / 2
    yr = post2028_m / px
    avg29 = end28 + yr / 2; end29 = end28 + yr
    avg30 = end29 + yr / 2
    return {2026: 121.4, 2027: avg27, 2028: avg28, 2029: avg29, 2030: avg30}, {2026: end26, 2027: end27, 2028: end28}
OLD_SHARES = {2026: 121.4, 2027: 133.0, 2028: 140.0, 2029: 144.0, 2030: 148.0}   # an earlier assumption, kept so share_count.py can show the difference

STREET = {y: d[f'street_eps_{y}'] for y in range(2026, 2031)}
