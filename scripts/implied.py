# What stop probability does today's price imply? Solve price = p_stop x V_stop + p_cap x V_cap + (1 - p_stop - p_cap) x V_formula
# for p_stop, with V from target.py. Then show how sensitive that is to the formula-case value, and how my own target moves
# with the stop weight. I rerun this after each event (court ruling, UNS Gas vote, February call).
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import target as TG
from engine import d
price = d['pnw_close_2026_12_18']
(n1, p1, e1, m1), (n2, p2, e2, m2), (n3, p3, e3, m3) = TG.S
Vf, Vc, Vs = e1 * m1, e2 * m2, e3 * m3
def implied(vf, vc, vs, pcap=p2): return (vf * (1 - pcap) + pcap * vc - price) / (vf - vs)
print(f"stopped case ${Vs:.2f} ({TG.PE_PNW}x); price ${price}")
for pe in (TG.PE_PNW, TG.PE_MID, TG.PE_PEER):
    vf, vc = e1 * pe, e2 * pe
    print(f"  formula case at {pe:.2f}x = ${vf:.2f}: implied stop probability {max(implied(vf, vc, Vs),0)*100:.0f}%")
print(f"my weight {p3:.0%}")
print("my target by stop weight (cap 5%, formula at PNW's own multiple):")
for ps in (0.05, 0.10, 0.15, 0.20, 0.25):
    t = (1 - ps - p2) * Vf + p2 * Vc + ps * Vs
    print(f"  {ps:.0%} -> ${t:.0f} ({(t/price-1)*100+3.7:+.1f}% total return with the 3.7% yield)")
from engine import share_path
sh = share_path()[0]
print(f"2028 net income lost if stopped: ${(e1-e3)*sh[2028]:.0f}m")
print(f"sales sensitivity (company): +1% residential/small C&I ~$25m NI = ${25/sh[2027]:.2f}/share in 2027; +1% large C&I ~$7m = ${7/sh[2027]:.2f}")
