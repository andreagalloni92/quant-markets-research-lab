# Quant Markets Research — Lab

Open research notebook of [Quant Markets Research](https://digest.quantmarketsresearch.com):
reproducible, data-first studies on markets — each one shipped with the code
and the data needed to check every number in it.

This is a personal research project. The studies here are descriptive
statistics, not trading signals.

## Research index

| Research | Date | Question | Headline result |
|---|---|---|---|
| [Bitcoin, crypto and bond yields](researches/bitcoin-bond-yields/) | 19 Dec 2026 | Does Bitcoin trade like a long-duration asset against bond yields? | No vs nominal yields (weekly corr +0.02, 2015–2026); weakly vs the decomposition — real 10Y −0.09, breakeven inflation +0.17. BTP monthly corr −0.18 is the strongest global reading but regime-unstable. Market cap $0.95tn on 19 Dec 2026, −61.8% from the $2.49tn Oct-2025 peak. |

## Repository convention

One directory per research, under `researches/<slug>/`:

```
researches/<slug>/
  README.md                  # question, headline result, how to reproduce
  report.md                  # full write-up
  literature-comparison.md   # results vs published research (when applicable)
  analysis.py                # recomputes every statistic from data/
  charts.py                  # regenerates every chart from data/
  data/                      # CSV inputs and derived tables
  charts/                    # PNG charts
```

Rules of the lab:

- **Code + data, no download scripts.** Every research ships the exact CSVs
  its numbers come from. `analysis.py` and `charts.py` start from those
  files and run offline; data sources are documented, not re-fetched.
- **Every number is reproducible.** If a figure appears in a report, running
  the scripts in that directory must regenerate it.
- **Counter-evidence included.** Each study reports the observations that
  argue against its own headline, not only the supporting ones.
- **Levels vs changes discipline.** Correlations use returns vs changes;
  level correlations are shown only to document the spurious-correlation trap.

## How to reproduce a research

```bash
cd researches/bitcoin-bond-yields
python3 analysis.py   # recomputes statistics and derived tables in data/
python3 charts.py     # regenerates charts/*.png
```

Requirements: Python 3 with `pandas`, `numpy`, `scipy`, `matplotlib`.

## How to cite

> Quant Markets Research, *Bitcoin, crypto and bond yields — what the data
> actually say*, 19 December 2026. https://digest.quantmarketsresearch.com —
> code and data in `researches/bitcoin-bond-yields/` of this repository.

Please link back to the original article/repository when quoting figures,
and note the sample period and data sources stated in each report.

## Data sources

- **Yahoo Finance** — daily closes: BTC-USD, ETH-USD, DXY (DX-Y.NYB), gold
  (GC=F), Nasdaq Composite (^IXIC), VIX (^VIX), ^TNX, ^TYX.
- **FRED** (Federal Reserve Bank of St. Louis) — DGS2, DGS10, DFEDTARU,
  DFII10 (10Y TIPS real yield), OECD monthly 10Y yields
  (IRLTLT01DEM156N, IRLTLT01JPM156N, IRLTLT01GBM156N). Breakeven inflation
  is computed as DGS10 − DFII10; the 30Y yield is proxied by Yahoo ^TYX
  where the FRED series was unavailable (see each report's caveats).
- **ECB** (European Central Bank) — Italy 10Y monthly-average convergence
  yield (IRS.M.IT.L.L40.CI.0000.EUR.N.Z).
- **blockchain.info** charts API (`total-bitcoins`) — Bitcoin circulating
  (mined) supply, for market-cap computation.
- **CoinGecko** — total crypto market cap / dominance snapshot (current
  values only, dated in the relevant report).

Third-party data remain the property of their providers; the CSVs here are
included for reproducibility of the published statistics.

## Disclaimer

Nothing in this repository is financial advice, an offer, or a
recommendation to buy or sell any asset. Correlations are descriptive,
sample-dependent, and not causal. Past co-movement does not predict future
returns. Do your own research and consider your own risk tolerance before
making any investment decision.
