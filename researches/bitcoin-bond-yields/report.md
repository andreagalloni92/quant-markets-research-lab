# Bitcoin, crypto and bond yields — what the data actually say

*19 December 2026 · Sample 2015-01-01 → 2026-12-19 · All numbers computed from the series in `data/` (scripts: `analysis.py`, `charts.py`)*

## Headline answer

**Bitcoin does not trade like a long-duration asset against nominal yields. It trades, weakly, against the decomposition of yields.** Over 624 weeks (2015–2026), the correlation of BTC weekly log returns with the weekly change in the US 10Y nominal yield is **+0.02** (p = 0.69) — statistically zero. The same is true for the 2Y (+0.01) and 30Y (+0.01). Split the nominal yield into its two parts and a real signal appears, with opposite signs that cancel in the nominal:

- **Real 10Y yield (DFII10): correlation −0.09 weekly** (p = 0.019), −0.20 monthly (p = 0.016). Beta: **−0.82% BTC per +10bp** rise in the real yield, R² = 0.009.
- **Breakeven inflation (10Y): correlation +0.17 weekly** (p < 0.001), +0.27 monthly (p = 0.001). Beta: **+2.37% BTC per +10bp** rise in breakevens, R² = 0.030.

A joint regression on both components (weekly, full sample) gives −0.59% per +10bp real (t = −1.7) and +2.22% per +10bp breakeven (t = +4.1), R² = 0.035. In words: BTC behaves a little like an inflation-expectations asset and a little like a real-rate-sensitive risk asset, and the two roughly offset when nominal yields move. Even together they explain only ~3.5% of weekly variance. **Rates are a second-order driver of BTC; idiosyncratic crypto variance dominates.**

## The relationship by regime (weekly correlation, BTC returns vs yield changes)

| Regime | Δ nominal 10Y | Δ real 10Y | Δ breakeven | n (weeks) |
|---|---|---|---|---|
| pre-2020 | +0.02 | 0.00 | +0.02 | 260 |
| 2020–21 easing | +0.05 | **−0.25** | **+0.36** | 105 |
| 2022 tightening | +0.12 | −0.09 | **+0.32** | 52 |
| 2023–24 | −0.04 | −0.08 | +0.04 | 104 |
| 2025–26 | +0.04 | −0.08 | **+0.29** | 103 |
| **full 2015–26** | **+0.02** | **−0.09** | **+0.17** | **624** |

Three facts stand out. First, **pre-2020 there was no relationship at all** — crypto was too small and idiosyncratic. Second, the decomposition signal was born in 2020–21 and was strongest exactly when inflation expectations were repricing (2020–21, 2022, 2025–26). Third, **2023–24 — the ETF era — shows near-zero correlations on every leg**: BTC rose on flows and halving-cycle dynamics while yields stayed high. Daily correlations tell the same story at lower amplitude (nominal +0.00, real −0.05, breakeven +0.08).

Betas per +10bp (weekly): breakeven beta was +4.54% in 2020–21 (R² = 0.13), +2.47% in 2022 (R² = 0.10), +0.47% in 2023–24 (n.s.), +4.17% in 2025–26 (R² = 0.08). Real-yield beta was −2.52% in 2020–21 (R² = 0.06) and between −0.4% and −0.6% thereafter, mostly insignificant regime by regime. The nominal 10Y beta is insignificant in **every** regime, including 2022 (+0.65% per +10bp, p = 0.38 — the sign is even "wrong").

## Rolling correlations: sign flips are the norm for nominal

The 52-week rolling correlation of BTC with Δ nominal 10Y averages **+0.03**, ranges from −0.38 (Mar 2018) to +0.32 (Jun 2021), and is negative only 37% of the time; latest reading **+0.05** (18 Dec 2026). The rolling correlation with Δ real yield averages −0.07 (latest −0.13); with Δ breakeven it averages **+0.15**, is positive in most windows since 2020, and currently stands at **+0.40** — near the top of its range. The violent 2020–21 swings in the chart are the March-2020 crash week entering and leaving the 52-week window; treat that segment as an outlier artifact, not a regime.

## Global yields: no country matters much

Monthly BTC returns vs monthly changes in 10Y yields (2015–2026, n = 142 months): US −0.03, Bund −0.08, Gilt +0.01, JGB −0.06 — all insignificant. Italy is the nominal exception: the BTP 10Y correlation is **−0.18 (p = 0.03)**, the strongest of the five countries tested. Read it with care, though. No individual regime is significant (pre-2020 −0.12, p = 0.37; 2020–21 −0.29, p = 0.17; 2022 −0.32, p = 0.32; 2023–24 −0.01, p = 0.97), and the sign flips to **+0.36 in 2025–26** (p = 0.097) — BTC rose *with* BTP yields in the most recent regime. With five countries tested, one p ≈ 0.03 is roughly what chance alone produces (a Bonferroni threshold would be p < 0.01). Two further caveats: the BTP series is a monthly average, so its timing against month-end BTC returns is approximate (biasing the correlation toward zero, as for the other global series); and the BTP yield bundles euro-area rates with the Italian sovereign spread, so it is not a pure rates variable — spread widening is itself a risk-off signal, and part of the −0.18 may be risk sentiment rather than rates. In 2022 alone the Bund and BTP correlations were both −0.32 (n = 12, not significant) while the US was −0.07. A global yield factor (mean z-score of monthly US/DE/UK/JP/IT yield changes) correlates −0.09 with BTC over the full sample (p = 0.30; −0.05 without Italy), −0.21 in 2022, and +0.46 in 2025–26 (p = 0.026, n = 23 — small sample, and the sign is positive, i.e. BTC rose *with* global yields). The BTP result is the most interesting global number in the sample, but it is weak, regime-unstable and not robust to multiple-comparison correction; there is still no solid evidence that non-US yields drive BTC beyond whatever they share with the US real/breakeven decomposition and with risk sentiment.

## Compared with Nasdaq and gold

Weekly, full sample, correlation with Δ nominal / Δ real 10Y: **gold −0.30 / −0.38** (beta −0.59% per +10bp nominal, R² = 0.09), **Nasdaq +0.06 / −0.14**, **BTC +0.02 / −0.09**, **ETH +0.01 / −0.13**. Gold is by far the most rate-sensitive asset here — roughly 4× BTC's real-yield correlation. BTC and Nasdaq have similar, weak rate betas; in 2022 the weekly correlation with Δ nominal 10Y was +0.12 for BTC versus −0.22 for Nasdaq and −0.21 for gold — the year everyone remembers as "rates killed crypto" shows, at weekly frequency, no such co-movement. The 2022 damage was a level/trend phenomenon (see below), not a week-to-week beta.

ETH behaves like a slightly amplified BTC: weekly correlations +0.01 nominal, −0.13 real, **+0.23 breakeven** (vs BTC +0.17); regime pattern identical (breakeven +0.38 in 2020–21, +0.28 in 2022, +0.07 pre-2020). Nothing in the data suggests a distinct rates channel for ETH versus BTC. (Yahoo ETH history starts Nov 2017.)

For context, BTC's weekly correlation with Nasdaq returns is +0.21, with ΔVIX −0.19, with DXY returns −0.11, with gold returns +0.09 — all stronger than any nominal-yield correlation. BTC is primarily a risk-appetite asset, secondarily an inflation-expectations asset, and only residually a rates asset.

## Levels vs changes: the spurious-correlation trap

Correlations of **log BTC price level** with yield **levels** look impressive and mean almost nothing: +0.53 vs nominal 10Y and +0.37 vs real 10Y over the full sample — but −0.85 / −0.92 in 2022, +0.45 / +0.52 in 2023–24, −0.41 / −0.50 in 2025–26. Both series trend; the sign flips with the window. Anyone quoting "BTC vs yields correlation" from levels can produce any answer they like by choosing dates. All headline numbers in this report use returns vs changes.

## Event statistics

Months when the 10Y rose more than 50bp (only 4 since 2015): BTC mean −2.4%, median +1.5%, up in 2 of 4; Nasdaq mean −5.2%. Months with +25–50bp rises (17): BTC mean **+4.9%**, median +5.3%, up 71% of the time. Months with −25–50bp falls (17): BTC mean +4.0%. Quiet months (|Δ10Y| < 10bp, 52): BTC mean +5.0%. There is no monotone dose-response to nominal yield moves at monthly frequency.

Fed-cycle windows (BTC total return; 10Y start → end): hiking 2015–18 **+933%** (2.15% → 2.69%); zero-rate 2020–22 +404% (1.10% → 1.83%); hiking 2022–23 **−34%** (1.72% → 3.97%); hold-high 2023–24 **+99%** (4.05% → 3.91%); cutting 2024–26 **−18%** (3.84% → 4.98% — note long yields *rose* while the Fed cut). Calendar years make the counter-evidence concrete: BTC +122% in 2016 (Δ10Y +21bp), +58% in 2021 (+59bp), **+154% in 2023 (+9bp, real +19bp)**, **+112% in 2024 (+63bp, real +50bp)** — versus −65% in 2022 (+225bp, real +255bp) and −47% in 2026 year-to-date (+79bp, real +92bp, BTC $88,732 → $47,160). The honest summary: extreme, fast real-yield rises (2022, 2026) coincide with BTC bear markets; ordinary yield rises do not prevent BTC bull markets, and cuts do not guarantee one.

## Methods and caveats

- **Data**: BTC/ETH/DXY/gold/Nasdaq/VIX/^TNX/^TYX daily from Yahoo Finance; DGS2/DGS10/DFEDTARU from FRED (local archive, to 10 Dec 2026; DGS10 extended to 18 Dec with ^TNX); DFII10 and OECD monthly 10Y (DE/JP/UK, to Nov 2026) from FRED; **Italy BTP 10Y monthly average from the ECB** (IRS convergence-yield series IRS.M.IT.L.L40.CI.0000.EUR.N.Z, 143 observations, Jan 2015–Nov 2026; Aug–Oct 2026 values match reference points exactly, Nov 4.497 vs rounded 4.50). **DGS30 proxied by Yahoo ^TYX** (FRED 403); **breakeven computed as DGS10 − DFII10** (FRED T10YIE 403 — economically identical definition). Latest values: BTC $47,160 (19 Dec), ETH $1,561, 10Y 4.98%, real 10Y 2.86% (17 Dec), breakeven ≈ 2.11%.
- **Alignment**: weekly = Friday-to-Friday; daily returns computed on yield-trading-day closes so BTC weekend moves are included in Monday's return. Monthly global yields are monthly averages (OECD for DE/JP/UK, ECB for Italy) aligned to month-end — timing is approximate, which biases monthly global correlations toward zero.
- **Statistics**: Pearson correlations, OLS betas; p-values assume i.i.d. observations and overstate significance under volatility clustering. Regime samples (especially 2022, n = 52 weeks / 12 months) are small. No controls for liquidity, flows, or halving cycle — correlations are descriptive, not causal.
- **Charts**: `charts/chart1_rolling_correlations.png`, `charts/chart2_regime_correlations.png`, `charts/chart3_scatter_decomposition.png`, `charts/chart4_global_and_years.png`, `charts/chart5_market_cap.png` (market cap; see `marketcap-stats.md`). Data: `data/merged_daily.csv`, `data/weekly.csv`, `data/monthly.csv`, `data/correlations.csv`, `data/betas.csv`, `data/global_monthly.csv`, `data/btp_ecb_monthly.csv`, `data/rolling_corr.csv`, `data/stats_summary.csv`, `data/marketcap.csv`.

## Bottom line

If you must watch one rates variable for crypto, watch **breakeven inflation**, not the nominal 10Y: it is the only leg with a persistent, significant, economically meaningful beta (+2.4% BTC per +10bp weekly, currently rolling correlation +0.40). Real yields matter at the extremes and in trend, not week to week. Nominal-yield headlines — "yields up, crypto down" — are not supported by 11 years of data.
