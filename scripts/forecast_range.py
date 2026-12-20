# Forecast range: the component model (components.py) run at the k values the 2022-2025 backtest supports.
from components import year, K as K25
from engine import share_path, STREET
sh, _ = share_path()
print(f"k fitted on 2025 alone: {K25:.2f}; backtest 2022-2025 range 0.91-2.05 across two basis assumptions, central ~1.2")
for k in (1.0, 1.2, 1.5):
    line = []
    for case in ('approved', 'capped', 'stopped'):
        line.append(f"{case} " + " ".join(f"{y}:${year(case, y, k=k, shares=sh)['eps']:.2f}" for y in (2026, 2027, 2028)))
    print(f"k {k:.1f}: " + " | ".join(line))
print("Street: " + " ".join(f"{y}:${STREET[y]:.2f}" for y in (2026, 2027, 2028)))
for k in (1.0, 1.2, 1.5):
    w = sum(wt * year(c, 2028, k=k, shares=sh)['eps'] for c, wt in (('approved', .25), ('capped', .5), ('stopped', .25)))
    print(f"  k {k:.1f}: scenario-weighted 2028 ${w:.2f}; 2027 ${year('approved', 2027, k=k, shares=sh)['eps']:.2f}")
print("\nThe 2026 column is the warning: k above 1.0 puts normal-weather 2026 far below the ~$4.67 that guidance implies,")
print("while the 2022-2024 backtest prefers k above 1.0. The model is not stable enough to publish an EPS call.")
lo = sum(wt * year(c, 2028, k=1.5, shares=sh)['eps'] for c, wt in (('approved', .25), ('capped', .5), ('stopped', .25)))
hi = year('approved', 2028, k=1.0, shares=sh)['eps']
print(f"2028 span used in the note: ${lo:.2f} ({(lo/STREET[2028]-1)*100:+.0f}%) to ${hi:.2f} ({(hi/STREET[2028]-1)*100:+.0f}%) vs Street ${STREET[2028]}")
