# PNW against 15 regulated utilities on Nasdaq's 2028 consensus, 18 Dec 2026 closes. Estimate counts are thin (3-7).
import csv, os, statistics as st
from common import HERE
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'peers_2026_12_18.csv'))))
pe = {r['ticker']: (float(r['price_2026_12_18']) / float(r['eps_2028']), int(r['n_2028'])) for r in rows}
med = st.median(v[0] for t, v in pe.items() if t != 'PNW')
for t in sorted(pe, key=lambda t: pe[t][0]): print(f"  {t:5s} {pe[t][0]:5.1f}x  ({pe[t][1]} estimates)")
print(f"peer median {med:.1f}x; PNW {pe['PNW'][0]:.1f}x, {(pe['PNW'][0]/med-1)*100:.0f}% vs the median")
