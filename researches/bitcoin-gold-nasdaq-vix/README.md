# Bitcoin, gold, Nasdaq and VIX

Weekly correlations 2015–2026 (624 weeks): Bitcoin–Nasdaq +0.21, Bitcoin–ΔVIX −0.19, Bitcoin–gold +0.09. Joint R² 0.050; only Nasdaq survives Newey–West conditioning. Zero pre-2020, peak 2022, concentrated in down weeks; fails Baur–Lucey safe-haven criteria.

Reproduce (offline, from included CSVs):
```bash
python3 analysis.py
cd charts && python3 charts.py
```
Data: Yahoo Finance daily prices (BTC, gold, Nasdaq Composite, VIX) in `data/merged_daily.csv`. Code and data only; no download scripts.
