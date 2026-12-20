# Where the share count comes from: the forward sales already signed (Q3 2026 10-Q, Note 13) and the deck's equity plan.
from engine import d, share_path, OLD_SHARES
avg, end = share_path()
lo, _ = share_path(extra_plan_m=80); hi, _ = share_path(extra_plan_m=280)
print(f"outstanding 28 Oct 2026: {d['pnw_shares_out_2026_10_28_m']:.1f}m")
print(f"signed forwards: Feb 2024 remainder {d['fwd_feb2024_remaining_m']:.2f}m, 2024 ATM {d['fwd_atm2024_m']:.2f}m, 2025 ATM {d['fwd_atm2025_m']:.2f}m, "
      f"2026 ATM {d['fwd_atm2026_m']:.2f}m, Oct 2026 forward ~{d['fwd_oct2026_usd_m']/d['pnw_close_2026_12_18']:.2f}m")
signed = d['fwd_feb2024_remaining_m'] + d['fwd_atm2024_m'] + d['fwd_atm2025_m'] + d['fwd_atm2026_m'] + d['fwd_oct2026_usd_m']/d['pnw_close_2026_12_18']
print(f"  total signed {signed:.1f}m shares; deck plan 2026-2028 ${d['pnw_equity_plan_2026_2028_low_m']:.0f}m-${d['pnw_equity_plan_2026_2028_high_m']:.0f}m with ~${d['pnw_equity_priced_m']:.0f}m priced")
print("year-end shares: " + ", ".join(f"{y}: {v:.1f}m" for y, v in end.items()))
print("average shares, sourced path (unpriced plan $80m-$280m; $400m a year after 2028 is my assumption):")
for y in range(2026, 2031):
    print(f"  {y}: {avg[y]:.1f}m ({lo[y]:.1f}-{hi[y]:.1f})  first draft used {OLD_SHARES[y]:.1f}m  difference {(OLD_SHARES[y]/avg[y]-1)*100:+.1f}%")
