# pnw-arizona-lag

This is the data and code behind my Seeking Alpha piece on Pinnacle West (PNW), "Pinnacle West Grows Near The Top Of Its Peers And Trades Near The Bottom" (December 2026). I rate it HOLD with a $98 target. I'd buy under $92, or under $94 after a clean UNS Gas vote in March, and trim over $102. The piece makes six calls with probabilities and I'll grade every one of them in public, misses included.

The short version of the argument. On consensus PNW grows faster than every big regulated utility I looked at except Entergy, and only four of the 15 trade cheaper. I think most of that gap is the Arizona Corporation Commission: a 3-2 formula rate, two new commissioners in January, and three votes to undo it. Everything below is how I got to the numbers.

## How to run it

Python 3, nothing else to install. From any folder:

```
python scripts/scenarios.py
```

Every script reads data/ and prints to the screen. results/ is my own run on 20 December 2026, prices as of the 18 December close.

## The scripts the piece uses

- growth_like_for_like.py is the opening. Same 2026-28 and 2027-28 windows for all 16 companies, with the number of estimates behind each year. PNW 10.8% a year against 14.7% for Entergy, 2028 P/E 15.9x against 17.8x, about one turn under the peer line (R^2 0.08, so a rough guide only). It also shows PNW off a weather-normal 2026 (~16%), PNW only and labelled.
- consensus_cross_check.py runs the same test on Seeking Alpha's consensus. The two feeds disagree a bit (PNW 11.2% and third on 2027-28 on Seeking Alpha, 10.8% and fifth on Nasdaq), so the piece only says what holds on both.
- growth_vs_multiple.py is the older 2026-29 version of the same chart. 2029 estimates are thin, which is why the piece uses 2026-28.
- election_night.py prints the raw election-night day. PNW -2.01%, the 15 peers +1.86% on average, 13 of 15 up.
- surprise_robust.py is the event study the piece leans on. One-day windows against all 15 peers and against the western four (IDA, POR, XEL, AVA), plus how long each move lasted. Election night -3.87 points (-4.85 western), the primary -1.27 (-1.37), Q3 results the day before +2.83. Political discount 2.8 to 6.8 points, which puts PNW without it at $101 to $105.
- forecast_roe.py is my 2027 and 2028 EPS. Average rate base times equity ratio times an earned return that falls short of 9.50% by 0.16 to 0.27 points for every point of rate base outside rates, the range APS actually showed in 2022-2025. 2027 $5.49-$5.97, 2028 $6.07-$6.39 with the formula, $5.38 midpoint if it stops.
- scenarios.py is the target. Intact 16.4x, $102. Weakened along TEP's design, $97. Reversed 15.4x off the 2021 split, $83. Weighted 60/25/15 that's $98. It prints the reversal chance the price implies (13%) and what happens when I move my reversal weight from 5% to 25% ($96 to $100).
- multiple_2021.py splits PNW's fall after the 2021 return cut into earnings and multiple, which is where the 15.4x comes from.
- order_sensitivity.py shows how much cost the written order would need to carry for 2027 to land on consensus. Under about $100 million a year and 2027 beats the $5.61.
- pension_drivers.py breaks down the 2025 fall in benefit credits. Most of it is the 2014 retiree-medical credit ($37.8 million a year) that was fully amortized in January 2025.
- bill.py turns APS's first formula update (~$145 million) into $3 to $4 a month on a typical 1,000 kWh home, later updates into $2 to $3, and backs the ~$148 typical bill out of APS's rate case FAQ.
- event_tree.py is what each vote or ruling should do to the stock if the market moves its odds the way I would. UNS Gas approved +1.3%, cut deeply -2.5%, a 40-252 case on APS about -5%.
- fundamentals.py is dividend cover ($3.70 a year since the October raise, 64% of my 2027 EPS, toward 70% in a reversal), my simple cash-flow-to-debt ratio (17.1% in 2025) and what each $1 billion of growth capex does to 2028 EPS (~2%).
- calls_and_target.py prints the six calls with my probabilities and the scoring rule.
- tracker.py reads data/tracker.csv and prints the reversal chance the price implies after each event. I add a row every time something happens.

## Older work still in here

I kept these because they show how I got to the final version, and a couple of them were wrong in ways worth seeing.

- backtest.py, two_factor.py and robustness.py test whether timing alone explains when APS earns short of its allowed return (it doesn't, correlation 0.04) and what happens when costs that move between rate cases are added (0.41, still only eight years).
- reconcile.py puts weather back into my retail gap so it compares with APS's own "approximately 200 basis points".
- surprise.py is the first two-day version of the event study. surprise_robust.py replaced it.
- market_paid.py is where I first concluded the market never paid for the formula. The one-day test in surprise_robust.py says otherwise, so treat this one as superseded.
- target.py and valuation.py are earlier targets. scenarios.py replaced both.
- forecast.py, components.py, engine.py and forecast_range.py are the revenue-bridge model. Too wide to use for anything but a range.
- implied.py, debt_repricing.py, costs_and_tep.py, cost_walk.py, share_count.py, peers.py and event_study.py are supporting context.
- common.py just loads data/inputs.csv.

## Things to be careful with

- I have not read the ACC's final order on APS.
- The 2016 rate base is estimated (7% growth back from the 2017 figure). 2021 weather is derived from the company's year-over-year EPS bridge.
- Weather normals change with each year's rolling average.
- Interest in costs_and_tep.py is consolidated, so it includes holding company debt. two_factor.py uses APS interest only.
- The test-year cost levels in two_factor.py are proxies (averages of the years around each test year). The 2019 and 2020 deferral amounts are not stated in the 10-Ks and are left at zero.
- My retail gap is weather-adjusted; APS's own figure is not. reconcile.py puts weather back, but I can't see which years APS's schedule covers, so the match may be partly luck.
- The scenario weights in scenarios.py are my judgement. So is the 15% reversal weight, which is a guess about two people who have never voted on a formula. The July primary window may include other news. The 2-day standard deviation is from a Nasdaq daily series I did not store (inputs.csv says how to rebuild it).
- The scenario probabilities in target.py are my judgement. If the formula does earn PNW the peer multiple, the formula case is worth ~$104 (implied.py).
- bill.py assumes an annual update spreads across customer classes like the overall change, and backs the typical bill out of APS's FAQ.
- forecast_roe.py uses the requested 52.35% equity ratio; the approved ratio is not in the 8-K.
- The two-factor fit has eight observations and is not statistically significant (it would need a correlation of about 0.71).
- The Entergy comparison in the note comes from Entergy's 10-K and is not modelled here.
- debt_repricing.py assumes the maturing notes carry 2.5%-3.5% coupons. The 10-K gives only a range.
- Whether the annual formula resets the cost of debt and pension costs each year depends on the order, which I have not read.
- The 10-year sensitivity holds PNW's earnings yield spread over Treasuries at 1.30 points. That is an assumption.
- APS's 10-K reports its notes only as a range (2.20%-6.88%), so there is no bond-by-bond interest schedule here.
- TEP's figures are book returns with weather left in.
- Transmission earning its allowed return is an assumption.

- Nasdaq and Seeking Alpha consensus disagree a little. consensus_cross_check.py shows both.
- The election-night move sits the day after Q3 results, and the race calls came out over the following days, so some of that move may be other things.
- bill.py's ~$148 bill is my estimate. APS's FAQ only gives the proposed increase (about $20 a month at 1,000 kWh).

## Sources

- PNW 2025 10-K: https://www.sec.gov/Archives/edgar/data/764622/000076462226000011/pnw-20251231.htm
- PNW Q3 2026 10-Q: https://www.sec.gov/Archives/edgar/data/764622/000076462226000050/pnw-20260930.htm
- ACC decision 8-K (18 Dec 2026): https://www.sec.gov/Archives/edgar/data/764622/000076462226000059/pnw-20261217.htm
- November 2026 investor deck: https://www.sec.gov/Archives/edgar/data/764622/000076462226000055/novemberinvestordeck.htm
- Q4 2025 earnings deck: https://s22.q4cdn.com/464697698/files/doc_financials/2025/q4/Q4_2025_Earnings_Final_Deck.pdf
- Q4 2024 earnings deck: https://s22.q4cdn.com/464697698/files/doc_financials/2024/q4/Q4_2024_Earnings_Final.pdf
- Q4 2023 earnings deck: https://s22.q4cdn.com/464697698/files/doc_financials/2023/q4/q4_2023_earnings_final.pdf
- February 2023 investor deck: https://s22.q4cdn.com/464697698/files/doc_presentations/2023/2023-February-Investor-Deck.pdf
- Q4 2020 earnings slides: https://s22.q4cdn.com/464697698/files/doc_financials/2020/q4/4Q-2020-Earnings-Slides.pdf
- Q4 2019 presentation: https://s22.q4cdn.com/464697698/files/doc_financials/quarterly/2019/q4/4th-Quarter-2019-Presentation.pdf
- December 2019 investor meetings deck: https://s22.q4cdn.com/464697698/files/doc_presentations/2019/Investor-Meetings-December-3-4-2019.pdf
- March 2022 investor deck: https://s22.q4cdn.com/464697698/files/doc_presentations/2022/2022-March-Investor-Deck.pdf
- Q4 2021 earnings deck (8-K exhibit): https://www.sec.gov/Archives/edgar/data/764622/000076462222000013/final4q2021earningsdeckd.htm
- TEP 2025 10-K: https://www.sec.gov/Archives/edgar/data/100122/000010012226000006/tep-20251231.htm
- TEP 2023 10-K (2023 rate order, 9.55%): https://www.sec.gov/Archives/edgar/data/100122/000010012224000002/tep-20231231.htm
- TEP 2020 10-K (2020 rate order, 9.15%, effective 1 Jan 2021): filed February 2021, tep-20201231.htm on EDGAR
- Q4 2022 earnings deck (Seeking Alpha copy): https://static.seekingalpha.com/uploads/sa_presentations/506/91506/original.pdf
- PNW 2017, 2020 and 2022 10-Ks (APS income statements, 2017 settlement deferrals), on EDGAR
- Entergy 2025 10-K, rate and regulatory matters note: https://www.sec.gov/Archives/edgar/data/7323/000006598426000174/R11.htm
- PNW 2018 10-K (TEAM): https://www.sec.gov/Archives/edgar/data/7286/000076462219000019/pnw2018123110-k.htm
- PNW Q2 2026 10-Q (benefit cost components, first half)
- APS 2025 rate case direct testimony (Bauer, Blankenship), docket E-01345A-25-0105
- TEP 8-K on its rate order and formula (17 Nov 2026): https://www.sec.gov/Archives/edgar/data/100122/000010012226000028/tep-20261117.htm
- APS rate case FAQ (typical bill): https://www.aps.com/en/Utility/Regulatory-and-Legal/Rate-case
- UniSource ARAM bill insert: https://docs.uesaz.com/wp-content/uploads/UniSource-ARAM-Rates-Insert_Sept.pdf
- UNS Gas 2026 ARAM update filing: https://docs.uesaz.com/wp-content/uploads/2026-UNS-Gas-ARAM-Update-Filing.pdf
- Seeking Alpha PNW estimates: https://seekingalpha.com/symbol/PNW/earnings/estimates (and the same page for each peer, 20 Dec 2026, data/consensus_sa_2026_12_20.csv)
- Dividend raise to $0.925 a quarter, 21 Oct 2026: https://www.morningstar.com/news/business-wire/20261021643729/pinnacle-west-declares-quarterly-dividend
- APS credit ratings as of 30 Sep 2026: https://s22.q4cdn.com/464697698/files/doc_financials/2026/q3/Credit-Rating-Summary.pdf
- Peer prices and consensus: Nasdaq, 18-19 Dec 2026 (data/peers_2026_12_18.csv); dividends from each company's SEC XBRL filings (data/dividends_declared.csv)

## Corrections

None so far.
