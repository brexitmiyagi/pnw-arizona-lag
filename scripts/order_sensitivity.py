# If the order's costs I can't see are smaller than the $118m gap, my 2027 number rises. Start from the revenue bridge
# (forecast.py, central case ~$6.45) and take off unseen pretax costs.
from engine import d, t_stat as T, share_path
sh = share_path()[0][2027]
bridge = 6.45
for x in (0, 50, 75, 100, 118, 144):
    print(f"unseen pretax costs ${x:>3}m -> 2027 EPS ${bridge - x*(1-T)/sh:.2f}  (consensus ${d['street_eps_2027']:.2f})")
