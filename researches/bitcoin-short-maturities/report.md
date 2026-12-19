# Bitcoin and shorter-maturity yields: the 5-year speaks louder than the 10-year

Follow-up to [Bitcoin and bond yields: why the 10-year rate is the wrong number to watch](https://digest.quantmarketsresearch.com/bitcoin-bond-yields-real-rates-breakeven-inflation/) and the [previous research](https://github.com/andreagalloni92/quant-markets-research-lab/tree/main/researches/bitcoin-bond-yields). Same question, shorter maturities: does Bitcoin respond more to the front/intermediate part of the curve? Smales (2024) found the inflation-expectations link only for short-term expectations — this study tests that on our 2015–2026 sample.

## Headline (weekly, Fri–Fri, 624 weeks, BTC log returns)

| Series | Corr. | p | Newey–West p | Beta per +10bp | R² |
|---|---|---|---|---|---|
| Δ nominal 2Y | +0.01 | 0.87 | 0.88 | +0.06% | 0.000 |
| Δ nominal 5Y | +0.01 | 0.72 | 0.72 | +0.11% | 0.000 |
| Δ real 5Y | −0.13 | 0.001 | 0.027 | −1.03% | 0.017 |
| Δ breakeven 5Y | **+0.20** | <0.001 | 0.001 | +2.10% | 0.039 |
| Δ nominal 10Y | +0.02 | 0.69 | 0.69 | +0.13% | 0.000 |
| Δ real 10Y | −0.09 | 0.019 | 0.095 | −0.82% | 0.009 |
| Δ breakeven 10Y | +0.17 | <0.001 | 0.003 | +2.37% | 0.030 |
| Δ 5y5y fwd breakeven (approx.) | +0.09 | 0.022 | 0.052 | +1.25% | 0.008 |

Nominal zero at every maturity. Decomposition stronger at 5Y than 10Y on both legs. Joint regression: 5Y real −0.57% / breakeven +1.84% per +10bp, R² 0.044 vs 10Y R² 0.035. Horse race BE5+BE10: BE5 +2.42% (NW p=0.029), BE10 −0.45% (p=0.71) — the 10Y breakeven signal is largely the 5Y component inside it (ΔBE5–ΔBE10 corr. 0.91). The far-forward (5y5y) leg is weakest: the action is in near-term inflation expectations, consistent with Smales' short-tenor finding.

## Regimes (weekly corr.)

| Regime | NOM5 | REAL5 | BE5 | BE10 |
|---|---|---|---|---|
| pre-2020 | +0.04 | +0.01 | +0.05 | +0.02 |
| 2020–21 | +0.02 | −0.36 | +0.39 | +0.36 |
| 2022 | +0.17 | −0.11 | +0.37 | +0.32 |
| 2023–24 | −0.08 | −0.14 | +0.05 | +0.04 |
| 2025–26 | +0.04 | −0.11 | +0.25 | +0.29 |
| full | +0.01 | −0.13 | +0.20 | +0.17 |

Same biography as 10Y: absent pre-2020, born 2020–21, dormant 2023–24, back 2025–26. Rolling 52w latest (18 Dec 2026): NOM5 +0.01, REAL5 −0.17, BE5 +0.29 (BE10 +0.40 — currently the 10Y window reads stronger; rolling means BE5 +0.18 > BE10 +0.15).

## Robustness / counter-evidence

- **Monthly stronger**: BE5 +0.32 (R² 0.10), REAL5 −0.25; BE10 +0.27. Daily weaker same signs: BE5 +0.06, REAL5 −0.04, nominals ~0.00.
- **Wed–Wed**: BE5 +0.19, REAL5 −0.16, nominals slightly negative — not a Friday artifact.
- **Covid week excluded** (13 Mar 2020): BE5 +0.20→+0.14, beta +2.10%→+1.56%; REAL5 −0.13→−0.08. Signal survives, one week inflates it — same honesty check as 10Y.
- **Newey–West (lag 4)**: 5Y legs stay significant (real p=0.027, BE p=0.001); 10Y real loses significance (p=0.095). The honest p-values strengthen the 5Y-over-10Y conclusion.
- **Smales sub-2% condition NOT replicated**: BE5 corr. +0.19 when lagged BE5 <2% (n=291) and +0.20 when ≥2% (n=333). Short-tenor yes, below-target-only no — in this sample/controls-free design. His controls may absorb risk appetite; our raw corr. likely bundles some.
- Still small: joint 5Y R² 4.4% of weekly variance. Compass, not oracle. Correlations describe, not cause.

## Data & limits

BTC Yahoo Finance (previous study dataset). Yields: US Treasury Daily Par Yield Curve Rates (nominal 2/5/10Y) and Daily Treasury Par Real Yield Curve Rates (real 5/10Y), official archive CSVs 2015–2026, downloaded 19 Dec 2026 after FRED fredgraph timed out on DGS5/DFII5/T5YIE/T5YIFR. Validation vs FRED series in previous dataset: Treasury 10Y nominal/real and 2Y vs DGS10/DFII10/DGS2 mean abs. diff ≈0.0bp, Δ corr. 1.000 — same underlying H.15/par curve. Breakevens computed nominal−real. 5y5y forward approximated 2·BE10−BE5 from par yields (not T5YIFR; labelled approx.). No constant-maturity 2Y real TIPS exists (shortest real par tenor 5Y), so 2Y decomposition impossible — 2Y nominal only. Latest 18 Dec 2026: 2Y 4.81%, 5Y nominal 4.82%, real 2.69%, BE5 2.13%; 10Y 4.98/2.84/2.14 (Treasury) vs FRED 17 Dec 4.97/2.86/2.11.

Method identical to previous study: Fri–Fri weekly log returns vs yield changes (bp), never levels vs levels; regimes as before.

## Files
data/merged_daily.csv, weekly.csv, weekly_wed.csv, monthly.csv, results.csv, rolling52.csv, treasury archive CSVs; analysis.py; charts/ IT+EN rolling/regime/context; article_it.md, article_en.md.
