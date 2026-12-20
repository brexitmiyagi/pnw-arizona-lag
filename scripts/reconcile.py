# Reconciling my retail return gap to APS's own "approximately 200 basis points below its authorized ROE" (Bauer, 2025
# rate case, citing SFR Schedule A-2). Bauer's figure is on actual weather: he says APS earned well below authorized
# "despite ... higher sales due to warmer than average weather". My backtest takes weather out. Put it back and compare.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import backtest as B
T = B.T; R = B.R
print("year  gap, normal weather  weather (pretax $m)  weather in ROE points  gap, actual weather")
acts = []
for y, u, roe, allowed, gap, timing in B.ROWS:
    mixes = B.mix(y); rat = sum(sh * B.ratio[o] for o, sh in mixes); eq = float(R[y]['equity_layer']) / 100
    equity = (B.ye[y-1] + B.ye[y]) / 2 * rat * eq * 1000
    w = float(R[y]['weather_vs_normal_pretax_m']); wp = w * (1 - T) / equity * 100
    acts.append((y, gap - wp))
    print(f"{y}        {gap:+5.2f}               {w:+6.0f}               {wp:+5.2f}                {gap - wp:+5.2f}")
late = [g for y, g in acts if y >= 2020]
print(f"\naverage gap on actual weather, 2020-2025: {sum(late)/len(late):.2f} points; 2022-2025: {sum(g for y, g in acts if y >= 2022)/4:.2f} points")
print("APS's own figure: about 2.00 points below authorized")
