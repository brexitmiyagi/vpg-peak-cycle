# vpg-peak-cycle

Data and code behind my Seeking Alpha piece on Vishay Precision Group (VPG), December 2026. I rate it a SELL with a fair value of about $37 (range $31 to $42). Everything here is what I actually ran. If something's wrong, open an issue and I'll fix it in public.

## How to run

Python 3 with numpy and statsmodels (pip install numpy statsmodels). From any folder:

    python3 scripts/backlog.py

Every script finds its own inputs through `scripts/inputs.py`, which reads `data/inputs.csv`. Output goes to the terminal, and the copies in `results/` are from my run on 5 December 2026. Prices are the 4 December close ($51.36).

## Which script backs which part of the article

The order book
- backlog.py: Sensors backlog from the 10-Q segment tables. 7.2 months of revenue at Q3 2026, about 6 in mid-2022, nine quarters of book-to-bill under 1.0 after that, Sensors revenue down 36%.
- wfe_link.py: Applied Materials, Lam and KLA combined revenue against VPG's. The correlation is highest with a three-quarter lag.
- vsh_cycle.py: Vishay Intertechnology's book-to-bill from its 10-Qs, company-wide from 2015 and Resistors from 2019. The 0.69 and 0.63 lows, and 1.45 for Resistors in Q3 2026.

Lead times
- lead_times_history.py: about 150 DigiKey pages for VPG foil resistors saved by the Internet Archive (2020 to 2025) next to the same pages on 5 Dec 2026. Median 27 weeks at the last peak, 30 now, on 34 matched parts.
- lead_time_staleness.py: how often DigiKey's quoted lead time actually changes. Zero changes in 23 pairs of snapshots under 90 days apart, so I treat it as slow-moving.
- mouser_on_order.py: Mouser quotes and open orders on five CSM current-sense resistors on 5 Dec 2026. Quotes of 34 to 37 weeks, orders due up to 37 weeks out.
- lead_times_tracker.py: the part list I'll re-check every month.

What the price pays for
- peak_cycle.py: operating margin and year-end P/E at the 2018 and 2022 peaks (17.3x and 14.7x), and the ~11.6% margin the Street's 2028 GAAP EPS needs.
- forward_multiples.py: VPG and the S&P 500 two years before each peak (0.74 and 0.63 of the market) against 1.43 now.
- cash_returns.py: free cash flow yield (0.2%) and return on invested capital (about 1%) over the last four quarters, against 16.7% in 2018 and 12.7% in 2022.
- drawdown.py: $149.91 on June 30 to $51.36, down 65.7%.
- moving_averages.py: 50-day and 200-day averages. The 50-day crossed under the 200-day on 2 Oct 2026, the last close at or above the 200-day was 9 Oct, and the stock is 30.6% under it.

My numbers
- quarterly_estimates.py: Q4 2026 to Q4 2027 on the adjusted basis next to Seeking Alpha consensus, what a 10% shekel move does to 2027 EPS ($0.34 at 25% tax), plus my 2028 GAAP EPS at 19%, 25% and 32% tax. Writes results/my_2027_eps.txt and results/my_2028_eps.txt.
- sensitivity_2027.py: 2027 EPS for Sensors book-to-bill from 0.85 to 1.25 and the shekel 10% either way.
- tax_and_weighing.py: VPG's tax rate in the 15 quarters since 2019 with at least $6m of pre-tax profit (19% to 33%).
- scenarios.py: bear, base and bull at 22.2x 2028 EPS discounted two years at 10%, the 30/45/25 weighting ($36.74), the $31 to $42 range and the 75% bull odds the price needs.
- history_multiples.py, valuation.py, segments.py, bottom_up_2027.py, restructuring.py, humanoid_math.py, humanoid_option.py: the history and segment work the model sits on.

The shekel
- fx_crosscheck.py: the 10-Q's own currency hit to operating income in the first nine months ($8.0m) against my regression ($6.6m) and the 10-K's sensitivity model ($2.9m of net earnings per 10%).
- margin_regression.py: the 61-quarter regression of margins on the shekel and revenue.
- fx_shekel.py: quarterly average shekel and euro rates behind the currency work.

Why beats won't save the stock
- peak_timing.py: price peak against the report date of peak trailing operating income in the 2014, 2018 and 2023 cycles. 5.3 to 8.6 months.
- peak_timing_peers.py: the same test on VSH, LFUS, CTS, BELFB, ROG, KN, TTMI and VICR. Price first in 12 of 20 company-cycles, median lead seven months.
- peak_timing_chart.py: the data for the peak-timing chart.

Shorting it
- trigger_backtest.py: my two sell signals (equipment revenue turning negative YoY, Vishay book-to-bill under 1.0) against small caps (IWM) and chip stocks (SOXX).
- trigger_dating.py: consensus revenue for AMAT, LRCX and KLAC, to see how far off the equipment signal is.
- trade_risk.py: the chance a stop at $68 gets hit within a year at 66% to 95% volatility.
- peer_volatility.py, pair_trade.py, hedge_test.py: the volatility and pairing work behind that section.

The share sale
- atm_proforma.py: what selling the full $200m at today's price does to 2028 EPS (GAAP about -9%).
- atm_math.py, atm_tally.py, buyback_vs_atm.py, cash_vs_business.py, overhang.py, filing_clock.py, sister_sale.py, holders.py: the ATM, cash, filing dates and holder work.

Other checks I ran along the way: ai_paradox.py, basket_test.py, mania.py, peers_and_flows.py, peers_and_street.py, street_vs_mine.py.

## Sources

- VPG Q3 2026 10-Q: https://www.sec.gov/Archives/edgar/data/1487952/000143774926034772/vpg20260805_10q.htm
- VPG 2025 10-K: https://www.sec.gov/Archives/edgar/data/1487952/000143774926005982/vpg20251231_10k.htm
- VPG Q3 2026 results release: https://www.sec.gov/Archives/edgar/data/1487952/000143774926034760/ex_999892.htm
- ATM 8-K, prospectus supplement and base prospectus: https://www.sec.gov/Archives/edgar/data/1487952/000143774926038325/vpg20261125_8k.htm , https://www.sec.gov/Archives/edgar/data/1487952/000143774926038321/vpg20261119_424b5.htm , https://www.sec.gov/Archives/edgar/data/1487952/000143774926038302/vpg20260702_s3asr.htm
- Vishay Intertechnology Q3 2026 release and 10-Q: https://www.sec.gov/Archives/edgar/data/103730/000010373026000079/exhibit99-1.htm , https://www.sec.gov/Archives/edgar/data/103730/000010373026000080/form10q.htm
- SEC XBRL company facts for VPG, AMAT, LRCX, KLAC and the peers: https://data.sec.gov/api/xbrl/companyfacts/
- SEMI equipment forecast, 14 July 2026: https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-sales-forecast-to-reach-a-record-229-billion-dollars-in-2028-semi-reports
- FINRA short interest: https://www.finra.org/finra-data/browse-catalog/equity-short-interest/data
- Seeking Alpha consensus and price history for VPG, read 4 and 5 Dec 2026. The daily closes in data/vpg_daily_yahoo_2010_2026.csv match Seeking Alpha's history exactly (4,005 closes since 2011). IWM, SOXX and the peer prices are Yahoo adjusted closes.
- DigiKey product pages via the Internet Archive, and Mouser listings on 5 Dec 2026. Each archived page has its link in data/digikey_archive_lead_times.csv.
- Every hand-entered number is in data/inputs.csv with where it came from.

## Things to be careful with

- The DigiKey lead time barely moves, so it shows where VPG set its lead times over the past year, not what a buyer hears this week. Mouser is one series on one day.
- The signal tests have four and five events. Small samples.
- The peak-timing study is three VPG cycles and 20 peer cycles, with the peer set chosen by me before the run.
- 2027 and 2028 are my estimates. The tax rate is the biggest swing; I use 25% and show 19% and 32%.
- VPG doesn't say how much of Sensors goes to chip equipment. The equipment link is a correlation, not a disclosed share.
- I asked VPG IR how much of the 2022-24 drop was cancellations. No answer yet.

## Corrections

None so far.
