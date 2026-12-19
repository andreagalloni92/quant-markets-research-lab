# Bitcoin market capitalisation — statistics

*19 December 2026 · Sample 2015-01-01 → 2026-12-19 (4,371 daily observations) ·
Series: `data/marketcap.csv` · Chart: `chart5_market_cap.png`*

## Headline numbers

| | Date | BTC price | Circulating supply | Market cap |
|---|---|---|---|---|
| **Current** | 19 Dec 2026 | $47,160 | 20,127,550 BTC (est., see method) | **$949.2bn ($0.949tn)** |
| **All-time peak** | 6 Oct 2025 | $124,753 | 19,931,125 BTC | **$2,486.5bn ($2.49tn)** |
| 2021-cycle peak | 8 Nov 2021 | $67,567 | 18,867,756 BTC | $1,274.8bn |
| 2022 trough | 21 Nov 2022 | $15,787 | 19,213,763 BTC | $303.3bn |
| 2026 trough (so far) | 5 Dec 2026 | $43,018 | 20,121,700 BTC (est.) | $865.6bn |
| Sample start | 1 Jan 2015 | $314 | 13,675,650 BTC | $4.3bn |

- **Current drawdown from peak: −61.8%**, i.e. **$1,537bn** of market value
  erased since 6 Oct 2025. The market-cap peak and the price peak fall on the
  same day — supply moves too slowly to shift the date.
- Milestones: first $100bn 20 Oct 2017; first $500bn 28 Dec 2020; first $1tn
  19 Feb 2021; first $1.5tn 7 Nov 2024; first $2tn 8 Dec 2024. **$2.5tn was
  never reached** (peak $2.49tn).
- At $949bn, Bitcoin's market cap is back below $1tn and roughly where it was
  in late 2021 / early 2022 in dollar terms, despite ~1.26m more BTC in
  circulation than at the Nov-2021 peak.

## Drawdowns: 2022 vs 2026 (market-cap terms)

| Window | Start | End | Calendar change | Peak-to-trough | Max drawdown vs prior all-time peak |
|---|---|---|---|---|---|
| 2022 | $902.1bn (1 Jan, $47,687) | $318.5bn (31 Dec, $16,548) | **−64.7%** (price −65.3%) | $1,274.8bn (8 Nov 2021) → $303.3bn (21 Nov 2022) = **−76.2%**, −$972bn | −76.2% |
| 2026 YTD | $1,772.0bn (1 Jan, $88,732) | $949.2bn (19 Dec, $47,160) | **−46.4%** (price −46.9%) | $1,936.3bn (14 Jan 2026) → $865.6bn (5 Dec 2026) = **−55.3%**, −$1,071bn | −65.2% (5 Dec, vs Oct-2025 peak) |

Supply growth cushions the market-cap fall relative to price by only
~0.6pp in 2022 (supply +1.75% that year) and ~0.4pp in 2026 YTD (supply
+0.79%). In dollar terms the 2026 peak-to-trough loss (−$1,071bn) already
exceeds the entire 2021–22 peak-to-trough loss (−$972bn), even though the
percentage drawdown is smaller — the base is roughly twice as large.

## Market cap vs yields: the levels trap, again

Correlation of **log market cap** with yield **levels** (daily, yield-trading
days). Log-price correlations in brackets — they are virtually identical,
because log supply is a smooth trend that adds almost no variance at these
frequencies:

| Regime | Nominal 10Y | Real 10Y (DFII10) | Breakeven 10Y |
|---|---|---|---|
| pre-2020 | +0.44 [+0.44] | +0.30 [+0.30] | +0.51 [+0.51] |
| 2020–21 | +0.68 [+0.69] | −0.60 [−0.60] | +0.94 [+0.94] |
| 2022 | −0.84 [−0.85] | −0.91 [−0.92] | +0.69 [+0.69] |
| 2023–24 | +0.45 [+0.45] | +0.52 [+0.52] | −0.03 [−0.03] |
| 2025–26 | −0.40 [−0.41] | −0.49 [−0.50] | +0.48 [+0.48] |
| **full 2015–26** | **+0.53 [+0.53]** | **+0.37 [+0.37]** | **+0.71 [+0.71]** |

(Raw, non-log market-cap level vs full-sample yield levels: nominal +0.66,
real +0.55, breakeven +0.63 — even more flattering and even less meaningful,
since the raw level is dominated by the 2024–25 episode.)

This is the same spurious-correlation trap documented for price levels in
`report.md`, unchanged by moving to market cap: both series trend, the sign
flips by window (−0.91 vs real yields in 2022, +0.52 in 2023–24), and any
conclusion can be manufactured by choosing dates. The eye-catching +0.71
full-sample correlation with breakeven levels mostly says "both were low in
2015–19 and higher later", not that breakevens drive market value.

## Weekly market-cap returns vs yield decomposition

Weekly log market-cap returns (Friday-to-Friday, n = 624) against weekly
yield changes — the market-cap mirror of the headline price results:

| Weekly Δ | Market-cap corr | Price corr | Beta per +10bp | R² | p |
|---|---|---|---|---|---|
| Nominal 10Y | +0.015 | +0.016 | +0.12% | 0.000 | 0.70 |
| Real 10Y | **−0.094** | −0.094 | −0.83% | 0.009 | 0.019 |
| Breakeven 10Y | **+0.173** | +0.174 | +2.37% | 0.030 | <0.001 |
| Nominal 2Y | +0.007 | +0.007 | +0.06% | 0.000 | 0.86 |
| Nominal 30Y | +0.009 | +0.009 | +0.07% | 0.000 | 0.83 |

By regime the pattern is likewise unchanged (breakeven: +0.02 pre-2020,
+0.36 in 2020–21, +0.32 in 2022, +0.04 in 2023–24, +0.29 in 2025–26; real:
0.00, −0.25, −0.09, −0.08, −0.08). Weekly market-cap and price returns
correlate at **0.99998**; supply issuance adds on average ~0.06pp per week
(mean absolute difference 0.062pp, max 0.21pp in the high-issuance early
years). **Nothing about the rates conclusion changes in market-cap terms** —
the decomposition signal (breakeven +, real −, nominal ≈ 0) is a price
phenomenon, and supply is now growing at <1%/yr (0.80%/yr over the last
year; 3.28%/yr annualised since 2015, 1.50%/yr since 2020).

## Dominance

Current snapshot only — a free historical total-crypto-market-cap series was
not fetchable programmatically (CoinGecko's historical market-chart endpoint
returned HTTP 401 without an API key), so no dominance history is computed
here rather than fabricating one.

- CoinGecko global snapshot, 19 Dec 2026 17:47 UTC: total crypto market cap
  **$1.754tn**, **BTC dominance 53.4%**, ETH dominance 10.7%.
- CoinGecko's implied BTC market cap at that timestamp is $937bn (its BTC
  price print was lower than the $47,160 daily close used here); dividing
  our $949.2bn by CoinGecko's $1.754tn total gives 54.1%. Quote dominance as
  **≈53–54%** depending on the price print, not as a precise figure.

## Method and caveats

- **Market cap = daily BTC close (`data/merged_daily.csv`, Yahoo Finance)
  × circulating supply.** Supply is the actual mined-supply series from the
  blockchain.info charts API (`total-bitcoins`, daily last observation),
  1 Jan 2015 → 9 Dec 2026. That API's series ends 9 Dec 2026, so
  10–19 Dec 2026 supply is an **issuance-schedule extension**: last actual
  20,123,050 BTC + 450 BTC/day (144 blocks × 3.125 BTC post-2024-halving
  subsidy), giving 20,127,550 BTC on 19 Dec. The `supply_source` column in
  `data/marketcap.csv` flags every extended row. Cross-checks: block height
  980,824 on 19 Dec implies scheduled supply of 20,127,578 BTC (28 BTC
  above our estimate, the same small offset blockchain.info shows vs the
  schedule); CoinGecko reports circulating supply of 20,124,391 BTC
  (methodology difference of 0.016%, immaterial — it would move the current
  market cap by ~$0.15bn). The extension affects the current market cap by
  at most ~$0.2bn either way.
- "Circulating" here means mined supply; it includes lost/inaccessible coins
  (early mined BTC, lost keys), as do all standard market-cap figures. True
  float is lower by an unknown amount, so market cap overstates realisable
  value — it is a size gauge, not a liquidation value.
- Daily closes are Yahoo daily bars; intraday peaks/troughs are not captured,
  so peak market cap is a close-to-close figure.
- Yield series, alignment and statistical caveats are as in `report.md`
  (breakeven = DGS10 − DFII10; 30Y proxied by ^TYX; p-values assume i.i.d.
  observations). Level correlations are shown only to document the trap;
  all inference uses returns vs changes.
