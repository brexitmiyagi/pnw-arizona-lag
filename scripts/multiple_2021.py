# How much of PNW's 12.9% fall against peers after the October 2021 return cut was lower earnings, and how much a lower
# multiple? The cut took the allowed return from 10.0% to 8.7% on the order's $8.6bn rate base at a 54.7% equity layer.
from common import inputs
rb, eq, cut, ni_2021 = 8.6, 0.547, 0.013, 619.0     # 2021 order (decks); PNW 2021 net income to common, $m (SEC XBRL)
hit = rb * eq * cut * 1000
eps = hit / ni_2021
rel = 0.129                                          # event_study.py, 5 Oct to 2 Nov 2021, PNW minus peers
mult = (1 - rel) / (1 - eps) - 1
print(f"earnings hit ${hit:.1f}m after tax = {eps*100:.1f}% of 2021 net income; price fell {rel*100:.1f}% vs peers")
print(f"implied multiple change {mult*100:+.1f}% -> a reversal multiple of {15.9*(1+mult):.1f}x on today's 15.9x")
