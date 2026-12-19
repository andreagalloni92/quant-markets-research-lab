# Quant Markets Research — Lab

Open research notebook of [Quant Markets Research](https://digest.quantmarketsresearch.com):
reproducible, data-first studies on markets — each one shipped with the code
and the data needed to check every number in it.

This is a personal research project. The studies here are descriptive
statistics, not trading signals.

**Subscribe free** to receive an email as soon as a new quantitative research
is released: [English](https://digest.quantmarketsresearch.com/#/portal/signup)
· [Italiano](https://digest.quantmarketsresearch.com/it/#/portal/signup).

## Research index

| Research | Date | Question | Headline result |
|---|---|---|---|
| [Bitcoin, crypto and bond yields](researches/bitcoin-bond-yields/) | 19 Dec 2026 | Does Bitcoin trade like a long-duration asset against bond yields? | No vs nominal yields (weekly corr. +0.02, 2015–2026); weakly vs the decomposition — real 10Y −0.09, breakeven inflation +0.17. BTP monthly corr. −0.18 is the strongest global reading but regime-unstable. Market cap $0.95tn on 19 Dec 2026, −61.8% from the $2.49tn Oct-2025 peak. |
| [Bitcoin and shorter-maturity yields](researches/bitcoin-short-maturities/) | 19 Dec 2026 | Does Bitcoin respond more to shorter maturities (2Y/5Y) than to the 10Y? | Nominal zero at every maturity (2Y +0.01, 5Y +0.01, 10Y +0.02 weekly). The 5Y decomposition is stronger than the 10Y on both legs — real 5Y −0.13, breakeven 5Y +0.20 — and in a horse-race regression the 10Y breakeven signal largely disappears once the 5Y is included. The far-forward 5y5y leg is weakest (+0.09): the action is in near-term inflation expectations. |
| [Bitcoin, gold, Nasdaq and VIX](researches/bitcoin-gold-nasdaq-vix/) | 19 Dec 2026 | Is Bitcoin digital gold, a risky asset, or a safe haven? | Weekly corr. Nasdaq +0.21, ΔVIX −0.19, gold +0.09 (624 weeks); joint R² 0.050, only Nasdaq survives conditioning; zero pre-2020, peak 2022; link concentrated in down weeks; fails Baur–Lucey safe-haven test. |

The two studies form a series: the first establishes that the nominal 10Y is
the wrong number to watch and that the real/breakeven decomposition carries
opposite signs; the second asks where on the curve that decomposition speaks
loudest, and finds the 5-year.

## Articles

Each research is published as a full article on
[digest.quantmarketsresearch.com](https://digest.quantmarketsresearch.com),
in English and Italian:

1. **Bitcoin and bond yields: why the 10-year rate is the wrong number to watch**
   — [EN](https://digest.quantmarketsresearch.com/bitcoin-bond-yields-real-rates-breakeven-inflation/)
   · [IT](https://digest.quantmarketsresearch.com/it/bitcoin-rendimenti-obbligazionari-tassi-reali-inflazione/)
   · code and data in [`researches/bitcoin-bond-yields/`](researches/bitcoin-bond-yields/)
2. **Bitcoin and shorter-maturity yields: the 5-year speaks louder than the 10-year**
   — [EN](https://digest.quantmarketsresearch.com/bitcoin-short-maturity-yields-5-year-breakeven/)
   · [IT](https://digest.quantmarketsresearch.com/it/bitcoin-rendimenti-scadenza-breve-quinquennale-breakeven/)
   · code and data in [`researches/bitcoin-short-maturities/`](researches/bitcoin-short-maturities/)

## Repository convention

One directory per research, under `researches/<slug>/`:

```
researches/<slug>/
  README.md                  # question, headline result, how to reproduce
  report.md                  # full write-up
  literature-comparison.md   # results vs published research (when applicable)
  article_en.md / article_it.md  # article text (when applicable)
  analysis.py                # recomputes every statistic from data/
  charts.py                  # regenerates every chart from data/
  data/                      # CSV inputs and derived tables
  charts/                    # PNG charts (EN and IT where published bilingually)
```

Rules of the lab:

- **Code + data, no download scripts.** Every research ships the exact CSVs
  its numbers come from. Scripts start from those files and run offline;
  data sources are documented, not re-fetched.
- **Every number is reproducible.** If a figure appears in a report or an
  article, running the scripts in that directory must regenerate it.
- **Counter-evidence included.** Each study reports the observations that
  argue against its own headline, not only the supporting ones — including
  outlier sensitivity, regime instability, and honest (Newey–West) p-values
  where volatility clustering makes naive significance optimistic.
- **Levels vs changes discipline.** Correlations use returns vs changes,
  never levels vs levels; level correlations are shown only to document the
  spurious-correlation trap.

## How to reproduce a research

```bash
# Bitcoin vs 10Y bond yields
cd researches/bitcoin-bond-yields
python3 analysis.py                    # statistics + derived tables in data/
python3 charts.py                      # charts/*.png
python3 chart_rolling_correlations.py  # standalone rolling chart, IT+EN
python3 chart_context_btc_yields.py    # standalone levels-context chart, IT+EN
python3 chart_btc_log_breakeven.py     # levels-vs-changes explainer chart

# Bitcoin vs shorter-maturity yields (2Y/5Y)
cd ../bitcoin-short-maturities
python3 analysis.py        # correlations, betas, Newey–West, regimes, robustness
python3 charts/charts.py   # rolling / regime / context charts, IT+EN
```

Requirements: Python 3 with `pandas`, `numpy`, `scipy`, `matplotlib`.
No network access is needed or used: every script starts from the CSVs
included in its research directory.

## Data sources

- **Yahoo Finance** — daily closes: BTC-USD, ETH-USD, DXY (DX-Y.NYB), gold
  (GC=F), Nasdaq Composite (^IXIC), VIX (^VIX), ^TNX, ^TYX.
- **FRED** (Federal Reserve Bank of St. Louis) — DGS2, DGS10, DFEDTARU,
  DFII10 (10Y TIPS real yield), OECD monthly 10Y yields
  (IRLTLT01DEM156N, IRLTLT01JPM156N, IRLTLT01GBM156N). Breakeven inflation
  is computed as nominal − real (its definition); the 30Y yield is proxied
  by Yahoo ^TYX where the FRED series was unavailable (see each report's
  caveats).
- **US Treasury** — Daily Par Yield Curve Rates (nominal 2/5/10Y) and Daily
  Treasury Par Real Yield Curve Rates (real 5/10Y), official archive CSVs,
  used in the shorter-maturities study and validated against FRED
  (mean absolute difference ≈ 0bp). No constant-maturity 2Y real TIPS series
  exists, so the 2Y enters as nominal only.
- **ECB** (European Central Bank) — Italy 10Y monthly-average convergence
  yield (IRS.M.IT.L.L40.CI.0000.EUR.N.Z).
- **blockchain.info** charts API (`total-bitcoins`) — Bitcoin circulating
  (mined) supply, for market-cap computation.
- **CoinGecko** — total crypto market cap / dominance snapshot (current
  values only, dated in the relevant report).

Third-party data remain the property of their providers; the CSVs here are
included for reproducibility of the published statistics.

## How to cite

> Quant Markets Research, *Bitcoin and bond yields: why the 10-year rate is
> the wrong number to watch*, December 2026.
> https://digest.quantmarketsresearch.com — code and data in
> `researches/bitcoin-bond-yields/` of this repository.

> Quant Markets Research, *Bitcoin and shorter-maturity yields: the 5-year
> speaks louder than the 10-year*, December 2026.
> https://digest.quantmarketsresearch.com — code and data in
> `researches/bitcoin-short-maturities/` of this repository.

Please link back to the original article/repository when quoting figures,
and note the sample period and data sources stated in each report.

## Disclaimer

Nothing in this repository is financial advice, an offer, or a
recommendation to buy or sell any asset. Correlations are descriptive,
sample-dependent, and not causal. Past co-movement does not predict future
returns. Do your own research and consider your own risk tolerance before
making any investment decision.

---

*Quant Markets Research is a free newsletter. Subscribe to receive an email
as soon as a new quantitative research is released:
[English](https://digest.quantmarketsresearch.com/#/portal/signup) ·
[Italiano](https://digest.quantmarketsresearch.com/it/#/portal/signup).*
