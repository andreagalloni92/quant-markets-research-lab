# Bitcoin, crypto and bond yields — what the data actually say

*19 December 2026 · Sample 2015-01-01 → 2026-12-19*

**Question:** does Bitcoin trade like a long-duration asset that falls when
bond yields rise?

**Headline answer:** not against nominal yields. Over 624 weeks
(2015–2026), the correlation of BTC weekly log returns with the weekly
change in the US 10Y nominal yield is **+0.02** (p = 0.69) — statistically
zero, and the same holds for the 2Y and 30Y. Split the nominal yield into
its components and a weak signal appears with opposite signs that cancel:
real 10Y yield **−0.09** weekly (−0.20 monthly), breakeven inflation
**+0.17** weekly (+0.27 monthly, beta +2.37% BTC per +10bp). Together they
explain only ~3.5% of weekly variance: rates are a second-order driver of
BTC. Gold is roughly 4× more rate-sensitive; pre-2020 there was no
relationship at all; the ETF-era 2023–24 regime shows near-zero
correlations on every leg. Globally, monthly BTC returns vs 10Y yield
changes are insignificant for the US (−0.03), Bund (−0.08), Gilt (+0.01)
and JGB (−0.06); Italy's BTP is the nominal exception at **−0.18**
(n = 142, p = 0.03, ECB monthly data) — but no regime is individually
significant, it flips to +0.36 in 2025–26, it does not survive
multiple-comparison correction, and the BTP yield bundles euro rates
with the Italian sovereign spread.

**Market cap:** $949bn on 19 Dec 2026 (BTC $47,160 × 20.13m BTC supply),
**−61.8%** from the all-time peak of **$2,487bn on 6 Oct 2025**. The 2022
peak-to-trough market-cap drawdown was −76.2%; 2026 YTD is −46.4% in
market-cap terms. Weekly market-cap returns mirror price returns
(corr 0.99998), so the rates conclusion is unchanged in market-cap terms.
BTC dominance ≈53–54% (CoinGecko snapshot, 19 Dec 2026). Full numbers in
[`marketcap-stats.md`](marketcap-stats.md).

## Contents

| File | What it is |
|---|---|
| [`report.md`](report.md) | Full write-up: regimes, rolling correlations, global yields, Nasdaq/gold comparison, levels trap, event statistics, methods and caveats |
| [`marketcap-stats.md`](marketcap-stats.md) | Market-cap history, peak/drawdowns, levels trap in market-cap terms, dominance, supply method |
| [`literature-comparison.md`](literature-comparison.md) | These results vs published research (CoinDesk, Navixa, VaaSBlock, TON618, BIS, IMF, academic literature, …) |
| `analysis.py` | Recomputes all statistics and derived tables from `data/` (offline, no downloads) |
| `charts.py` | Regenerates all five charts from `data/` |
| `data/merged_daily.csv` | Primary input: daily BTC/ETH/DXY/gold/Nasdaq/VIX and US/global yields, 2015–2026 |
| `data/marketcap.csv` | Daily BTC price × circulating supply = market cap (supply source flagged per row) |
| `data/weekly.csv`, `data/monthly.csv` | Resampled levels with returns and yield changes (derived) |
| `data/correlations.csv`, `data/stats_summary.csv` | Correlation of returns vs yield changes by asset, yield, regime, frequency |
| `data/betas.csv` | BTC weekly beta per +10bp by yield and regime |
| `data/global_monthly.csv` | BTC monthly returns vs global 10Y yield changes (US, Bund, Gilt, JGB, BTP) |
| `data/btp_ecb_monthly.csv` | Italy BTP 10Y monthly-average yield, ECB series IRS.M.IT.L.L40.CI.0000.EUR.N.Z, Jan 2015–Nov 2026 |
| `data/rolling_corr.csv` | 52-week (and 26-week) rolling correlations |
| `charts/chart1_rolling_correlations.png` | Rolling 52-week correlations + levels context |
| `charts/chart2_regime_correlations.png` | Regime correlations and cross-asset rate sensitivity |
| `charts/chart3_scatter_decomposition.png` | Weekly scatter vs real yield and breakeven, with betas |
| `charts/chart4_global_and_years.png` | Global yields and calendar-year counter-evidence |
| `charts/chart5_market_cap.png` | Market cap level, drawdown from peak, circulating supply |
| `chart_rolling_correlations.py` | Standalone rolling 52-week correlations chart, IT+EN, from `data/weekly.csv` (offline) |
| `charts/chart_rolling_correlations_it.png`, `charts/chart_rolling_correlations_en.png` | Rolling 52w corr. BTC weekly log returns vs Δ nominal/real/breakeven 10Y (latest 18 Dec 2026: +0.05 / −0.13 / +0.40) |
| `chart_context_btc_yields.py` | Standalone levels-context chart, IT+EN, from `data/merged_daily.csv` (offline) |
| `charts/chart_context_btc_yields_it.png`, `charts/chart_context_btc_yields_en.png` | BTC price (log scale, USD) with nominal/real/breakeven 10Y yield levels |
| `chart_btc_log_breakeven.py` | Levels-vs-changes explainer chart from `data/weekly.csv` (offline) |
| `charts/chart_btc_log_breakeven.png` | Log BTC vs breakeven: levels correlation (+0.71, spurious) vs returns-vs-changes (+0.17); Covid-outlier sensitivity +0.13 |

## Reproduce

```bash
python3 analysis.py   # statistics + derived tables (writes back into data/)
python3 charts.py     # charts/*.png
python3 chart_rolling_correlations.py  # charts/chart_rolling_correlations_{it,en}.png
python3 chart_context_btc_yields.py    # charts/chart_context_btc_yields_{it,en}.png
```

Requires Python 3 with `pandas`, `numpy`, `scipy`, `matplotlib`. No network
access is needed or used: the scripts start from the CSVs in `data/`.

## Data sources and caveats (summary)

BTC/ETH/DXY/gold/Nasdaq/VIX/^TNX/^TYX daily from Yahoo Finance;
DGS2/DGS10/DFEDTARU/DFII10 and OECD monthly 10Y (DE/JP/UK) from FRED.
DGS30 is proxied by Yahoo ^TYX and breakeven inflation is computed as
DGS10 − DFII10 (the corresponding FRED downloads were refused at
collection time; definitions are economically identical). Italy's BTP
10Y monthly average comes from the ECB (`data/btp_ecb_monthly.csv`),
since the FRED/OECD Italy series was likewise refused. Circulating supply is
the blockchain.info `total-bitcoins` series to 9 Dec 2026, extended
10–19 Dec 2026 by the issuance schedule (450 BTC/day, flagged in
`data/marketcap.csv`). Full methods and caveats are in `report.md` and
`marketcap-stats.md`.

*Not financial advice. Correlations are descriptive, not causal.*
