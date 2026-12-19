# Report — Bitcoin, gold, Nasdaq, VIX

# Bitcoin, Gold, the Nasdaq and the VIX: Correlations, Regimes and the "Digital Gold" Test

## Abstract

Correlations are estimated between weekly log returns of Bitcoin, gold and the Nasdaq and changes in the VIX over 624 weeks (January 2015–December 2026). Over the full sample, Bitcoin correlates at +0.21 with the Nasdaq, −0.19 with ΔVIX and +0.09 with gold. A joint regression explains 5.0% of weekly variance; conditioning on the other regressors, only the Nasdaq retains significance with Newey–West standard errors. Correlations are close to zero before 2020 and materially higher thereafter, peaking in 2022 (Nasdaq +0.41; ΔVIX −0.41). In down weeks for Bitcoin the Nasdaq correlation is +0.25, while in up weeks it is approximately zero. Under the criteria of Baur and Lucey (2010), Bitcoin satisfies neither the safe-haven nor, strictly, the equity-hedge definition. The weak gold correlation is incompatible with a literal reading of the "digital gold" hypothesis at weekly frequency.

## 1. Introduction and hypotheses

Three hypotheses recur in the literature and market debate. The first classifies Bitcoin as a risky asset akin to technology stocks. The second assimilates it to gold, on account of programmed supply and the absence of an issuer. The third treats it as a safe haven, an asset with zero or negative equity correlation in stress. The hypotheses are not equivalent and require distinct tests.

Baur and Lucey (2010) define a hedge as an asset uncorrelated or negatively correlated on average, and a safe haven as one uncorrelated or negatively correlated only in extreme quantiles of the reference market. A positive average correlation therefore excludes the first property, while the second must be evaluated conditional on tails. Dyhrberg (2016) placed Bitcoin between gold and the dollar; the replication by Baur, Dimpfl and Kuck (2018) did not confirm the result. Klein, Thu and Walther (2018) found positive correlation with falling markets, opposite to gold. Corbet et al. (2018) documented relative isolation of cryptocurrencies. The International Monetary Fund (Adrian et al., 2022) estimated the Bitcoin–S&P 500 correlation rising from 0.01 in 2017–19 to 0.36 in 2020–21; Karau (2023) identified a risky-asset response to monetary tightening only from late 2020. The present study extends the comparison to gold, the Nasdaq and the VIX over a sample including the 2025–26 cycle, and subjects the three hypotheses to joint, conditional and tail tests.

The study belongs to a series on the macro-financial determinants of Bitcoin: [10-year bond yields](https://digest.quantmarketsresearch.com/bitcoin-bond-yields-real-rates-breakeven-inflation/), [shorter maturities](https://digest.quantmarketsresearch.com/bitcoin-short-maturity-yields-5-year-breakeven/) and [volatility](https://digest.quantmarketsresearch.com/what-is-volatility/).

## 2. Data and method

Daily prices for Bitcoin, gold, the Nasdaq and the VIX are from Yahoo Finance. The primary frequency is weekly, Friday to Friday, in continuity with previous studies in the series: Bitcoin trades continuously, while gold, the Nasdaq and the VIX follow the traditional market calendar; the Friday-to-Friday interval aligns calendar windows. Returns are logarithmic. For the VIX, an implied-volatility index rather than an asset price, the point change (ΔVIX) is used, with the log change as a control.

The sample comprises 624 weekly observations. Annualised volatility estimated from weekly returns is 65.7% for Bitcoin, 20.1% for the Nasdaq and 16.3% for gold: correlations should be interpreted against this scale heterogeneity. Pearson and Spearman correlations, univariate and joint OLS regressions with Newey–West standard errors (4 lags), partial correlations, 52-week rolling correlations and conditional correlations by regime, return sign and Nasdaq tail are estimated. Robustness: daily and monthly frequencies, Wednesday-to-Wednesday anchoring, exclusion of the week ending 13 March 2020.

As in previous studies, the estimand is co-variation of returns, not levels. The correlation between log Bitcoin and log Nasdaq is +0.94 over the full sample and −0.46 in 2025–26; with log gold it is +0.79 and −0.45 respectively. Magnitudes and instability of this order reflect common trends and trend reversals, not a usable weekly relationship.

## 3. Main results

| Pair | Weekly corr. | Daily corr. | Monthly corr. |
|---|---:|---:|---:|
| Bitcoin–Nasdaq | +0.21 | +0.27 | +0.36 |
| Bitcoin–ΔVIX | −0.19 | −0.26 | −0.24 |
| Bitcoin–gold | +0.09 | +0.10 | +0.09 |
| Gold–Nasdaq | +0.15 | +0.08 | +0.08 |
| Gold–ΔVIX | −0.09 | −0.03 | −0.01 |
| Nasdaq–ΔVIX | −0.74 | −0.77 | −0.67 |

The Nasdaq–ΔVIX correlation of −0.74 confirms internal data coherence: the VIX is built from S&P 500 options and moves opposite to equities. Bitcoin sits on the same risk-appetite axis, at roughly one quarter of the equity intensity in correlation terms. The univariate Nasdaq beta is 0.69: a +1% Nasdaq week is associated on average with a +0.69% Bitcoin week. The ΔVIX beta is −0.47% per VIX point. The gold beta is 0.35 but loses significance with Newey–West errors (p = 0.12), despite a conventional correlation p-value of 0.030: volatility clustering makes ordinary p-values optimistic.

In the joint regression Bitcoin ~ Nasdaq + gold + ΔVIX, R² is 0.050. Coefficients are 0.49 for the Nasdaq (p = 0.027), 0.24 for gold (p = 0.24) and −0.18% per VIX point (p = 0.32). Partial correlations confirm: Nasdaq +0.10 (p = 0.011), gold +0.06 (p = 0.14), ΔVIX −0.05 (p = 0.22). The interpretation is mechanical before it is economic: the Nasdaq and ΔVIX share most of the relevant variance (corr. −0.74), so conditioning on one renders the other redundant. The equity channel and the implied-volatility channel are not two independent factors but two measurements of the same risk-appetite factor. The central fact remains: 95% of weekly Bitcoin variance is explained by none of the three.

## 4. Regimes and temporal instability

| Regime | Nasdaq | Gold | ΔVIX |
|---|---:|---:|---:|
| pre-2020 | +0.06 | −0.02 | −0.05 |
| 2020–21 | +0.28 | +0.24 | −0.31 |
| 2022 | +0.41 | +0.13 | −0.41 |
| 2023–24 | +0.18 | +0.06 | −0.21 |
| 2025–26 | +0.36 | +0.15 | −0.25 |
| 2015–26 | +0.21 | +0.09 | −0.19 |

Before 2020 the three correlations are indistinguishable from zero, consistent with Corbet et al. (2018) and the IMF estimate for 2017–19. The break occurs in 2020–21 and peaks in 2022, a year of monetary tightening and joint equity and crypto declines. In 2023–24 correlations attenuate without vanishing; in 2025–26 they rise again. Joint-regression R² by regime is 0.004 before 2020, 0.122 in 2020–21, 0.202 in 2022, 0.049 in 2023–24 and 0.139 in 2025–26. In 2025–26 the Nasdaq coefficient is 0.89 (p < 0.001): in that subsample Bitcoin behaves, in conditional mean, almost like a unit-beta Nasdaq stock, albeit with more than triple the volatility.

52-week rolling correlations show instability in continuous form. The latest reading is +0.34 for the Nasdaq, +0.17 for gold and −0.24 for ΔVIX. Historical ranges are wide: Nasdaq −0.27 to +0.61, gold −0.47 to +0.53, ΔVIX −0.50 to +0.20. An eleven-year average correlation is therefore a descriptive sample statistic, not a structural parameter. Short-window practitioner estimates should be read in this light: Kaiko reported Bitcoin–Nasdaq 100 correlation above 70% in September 2022 and about 19% in November 2023; CoinDesk reported a 30-day Bitcoin–gold correlation of 0.70 in May 2025. Both are compatible with the rolling windows estimated here and neither describes average behaviour.

## 5. Asymmetry and tails

The sharpest conditional result concerns the sign of the Bitcoin return. In the 287 down weeks, correlation with the Nasdaq is +0.25 and with ΔVIX −0.23. In the 337 up weeks, the same correlations are −0.00 and +0.04 respectively. The link to the risk axis is thus concentrated in negative phases: Bitcoin participates systematically in equity declines, while advances are largely idiosyncratic. This asymmetry is unfavourable for diversification, because correlation is highest precisely in the states where diversification would be required.

In the 40 weeks with ΔVIX above +5 points, mean returns are −4.2% for Bitcoin, −5.0% for the Nasdaq and −0.3% for gold. In the worst Nasdaq decile (63 observations), Bitcoin averages −4.6% (median −2.4%) and gold −0.6%. In daily tails, in the worst Nasdaq percentile (31 days) mean returns are −6.6% for Bitcoin and −0.5% for gold; in the worst 5%, −2.9% against approximately zero. Under Baur and Lucey's (2010) criteria, Bitcoin is not an equity safe haven at any threshold examined; gold, despite no negative average correlation in this sample, shows tail returns close to zero, consistent with a weak hedging function. The comparison confirms Klein, Thu and Walther (2018) and contradicts extending gold's empirical properties to Bitcoin.

A secondary result is worth recording: within the worst Nasdaq decile, the Bitcoin–gold correlation rises to +0.37. In equity-stress weeks Bitcoin and gold tend to move together, but both predominantly in negative or null direction: co-variation is not protection.

## 6. Comparison with the literature

Results converge with the most replicated part of the literature. First, pre-2020 isolation followed by integration into the equity risk factor is documented by the IMF (0.01 → 0.36), by Karau (2023) through the monetary channel, and by Kaiko and Fidelity Digital Assets practitioner estimates; the estimates obtained here (+0.06 pre-2020, +0.41 in 2022, +0.36 in 2025–26, weekly) are consistent in sign, timing and order of magnitude, allowing for index and window differences. Second, weak average Bitcoin–gold correlation is the prevailing result: Franklin Templeton (2025) reports 90-day values rarely above 0.3 in 2022–25; Kaiko estimated an average around 12% in 2023; recent academic literature describes it as close to zero. The weekly estimate here, +0.09 full sample and +0.15 in 2025–26, is consistent. Third, the negative relation between Bitcoin returns and VIX changes is consistent with Jareño et al. (2020), who identified the VIX as the most relevant factor, negative in most quantiles.

Two distinctions are necessary. The correlation between Bitcoin implied volatility and the VIX, reported by CoinDesk at 0.88 over 90 days in July 2025, is a volatility–volatility correlation and is not comparable with the return–ΔVIX correlation estimated here: conflating the two inverts interpretation. In addition, price-level correlations sometimes cited in public debate are excluded for the reasons given in section 2.

## 7. Robustness and limitations

Signs are stable across frequencies: daily and monthly produce larger absolute correlations for the Nasdaq and ΔVIX, as expected if macro co-variation accumulates with horizon while idiosyncratic noise attenuates. Wednesday-to-Wednesday anchoring strengthens estimates (Nasdaq +0.30, ΔVIX −0.28, gold +0.11), excluding dependence on the closing day. Excluding the Covid-crash week reduces correlations (Nasdaq +0.19, ΔVIX −0.15, gold +0.05) without changing sign or ordering: a single week contributes appreciably, consistently with the concentration of the link in tails.

Limitations are those of the design. Correlations are descriptive and do not identify causality; a common liquidity or risk-appetite factor may generate the entire observed structure. Regimes are defined ex post and annual subsamples contain 52 observations, with wide confidence intervals. Gold is represented by a commercial spot/futures price, the Nasdaq by the composite index rather than the Nasdaq 100: point comparisons with estimates based on different indices require caution. Finally, the estimated relation is linear; conditional analyses indicate non-linearity that threshold or quantile models could characterise more completely.

## 8. Conclusions

Over eleven years of weekly data, Bitcoin correlates positively with the Nasdaq (+0.21), negatively with VIX changes (−0.19) and weakly with gold (+0.09). The link is absent before 2020, maximal in 2022, and concentrated in down weeks. In the joint regression only the equity channel retains significance, and the three factors together explain 5% of weekly variance. Bitcoin does not satisfy the empirical criteria for an equity safe haven; the "digital gold" hypothesis, understood as behavioural similarity to gold at weekly frequency, finds no support. The classification most consistent with the data is a risky asset with high idiosyncratic volatility, whose equity-factor exposure has grown since 2020 and manifests mainly in negative phases.

## Sources

**Data**

- [Yahoo Finance: Bitcoin in dollars](https://finance.yahoo.com/quote/BTC-USD/)
- [Yahoo Finance: gold](https://finance.yahoo.com/quote/GC=F/)
- [Yahoo Finance: Nasdaq Composite](https://finance.yahoo.com/quote/%5EIXIC/)
- [Yahoo Finance: VIX](https://finance.yahoo.com/quote/%5EVIX/)

**Academic and institutional research**

- [Baur and Lucey (2010), gold as hedge and safe haven](https://www.sciencedirect.com/science/article/abs/pii/S1544612310000797)
- [Dyhrberg (2016), Bitcoin between gold and the dollar](https://econpapers.repec.org/article/eeefinlet/v_3a16_3ay_3a2016_3ai_3ac_3ap_3a139-144.htm)
- [Baur, Dimpfl and Kuck (2018), replication and extension](https://www.researchgate.net/publication/320578856_Bitcoin_Gold_and_the_US_dollar_-_A_Replication_and_Extension)
- [Klein, Thu and Walther (2018), Bitcoin is not the new gold](https://econpapers.repec.org/article/eeefinana/v_3a59_3ay_3a2018_3ai_3ac_3ap_3a105-116.htm)
- [Corbet et al. (2018), cryptocurrency isolation](https://www.smallake.kr/wp-content/uploads/2017/12/SSRN-id3070288.pdf)
- [Jareño et al. (2020), VIX and Bitcoin returns](https://econpapers.repec.org/article/eeejrpoli/v_3a67_3ay_3a2020_3ai_3ac_3as0301420719309985.htm)
- [International Monetary Fund (2022), crypto-equity synchronisation](https://www.imf.org/en/blogs/articles/2022/01/11/crypto-prices-move-more-in-sync-with-stocks-posing-new-risks)
- [Karau (2023), monetary policy and Bitcoin](https://econpapers.repec.org/article/eeejimfin/v_3a137_3ay_3a2023_3ai_3ac_3as0261560623000815.htm)

**Market analysis**

- [Kaiko (2023), Bitcoin rolling correlations](https://www.kaiko.com/resources/solana-in-the-limelight)
- [Fidelity Digital Assets, 2024 Look Ahead](https://fidelitydigitalassets.com/sites/g/files/djuvja3256/files/acquiadam/1124759.1.0%20Fidelity%20Digital%20Assets%20-%202024%20Look%20Ahead-FINAL.pdf)
- [Franklin Templeton (2025), Bitcoin-gold correlation](https://franklintempletonprod.widen.net/content/zhjnavimbc/original/BTC-to-Gold-Correlation.pdf?u=sx1rfp&download=true)
- [CoinDesk (2025), 30-day Bitcoin-gold correlation](https://www.coindesk.com/markets/2025/04/28/bitcoin-turns-positive-year-to-date-as-it-veers-toward-digital-gold-narrative)

**Related studies and replicable data**

- [Bitcoin and bond yields: the 10-year rate is the wrong number to watch](https://digest.quantmarketsresearch.com/bitcoin-bond-yields-real-rates-breakeven-inflation/)
- [Bitcoin and shorter-maturity yields: the 5-year speaks louder than the 10-year](https://digest.quantmarketsresearch.com/bitcoin-short-maturity-yields-5-year-breakeven/)
- [What is volatility](https://digest.quantmarketsresearch.com/what-is-volatility/)
- [Public repository with data and code for this research](https://github.com/andreagalloni92/quant-markets-research-lab/tree/main/researches/bitcoin-gold-nasdaq-vix)

Data, code and charts are available in the [public repository](https://github.com/andreagalloni92/quant-markets-research-lab/tree/main/researches/bitcoin-gold-nasdaq-vix). [Subscribe](https://digest.quantmarketsresearch.com/#/portal/signup) to receive an email as soon as a new quantitative research is released.
