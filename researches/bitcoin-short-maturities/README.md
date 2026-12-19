# Bitcoin and shorter-maturity yields

Follow-up to [bitcoin-bond-yields](../bitcoin-bond-yields/) — article: [Bitcoin and bond yields: why the 10-year rate is the wrong number to watch](https://digest.quantmarketsresearch.com/bitcoin-bond-yields-real-rates-breakeven-inflation/) / [IT](https://digest.quantmarketsresearch.com/it/bitcoin-rendimenti-obbligazionari-tassi-reali-inflazione/).

Question: does Bitcoin respond more to shorter maturities (2Y/5Y) than the 10Y? Answer: nominal zero everywhere; 5Y decomposition stronger than 10Y (breakeven corr. +0.20 vs +0.17, real −0.13 vs −0.09 weekly, 2015–2026). See `report.md`; article drafts `article_it.md` / `article_en.md` (not yet published).

## Reproduce (from included CSVs, no downloads)
```
python3 analysis.py        # correlations, betas, Newey-West, regimes, robustness -> data/results.csv
python3 charts/charts.py   # rolling / regime / context charts IT+EN -> charts/
```
Data: BTC Yahoo Finance; yields US Treasury Daily Par Yield Curve / Par Real Yield Curve archive CSVs (in `data/`), validated vs FRED DGS10/DFII10/DGS2 (mean abs. diff ~0bp). Breakevens = nominal − real. No 2Y real constant-maturity series exists.
