# Bitcoin and shorter-maturity yields: the 5-year speaks louder than the 10-year

*Draft for review — not published.*

In [our previous study](https://digest.quantmarketsresearch.com/bitcoin-bond-yields-real-rates-breakeven-inflation/) we found something that surprised us: Bitcoin does not watch the nominal 10-year, it watches its "two pieces", the real yield and inflation expectations, with opposite signs. Honestly, we expected a small number... But not that small, and above all we did not expect that splitting the yield would reveal a real signal.

This time we asked the next question: what about shorter maturities? The 5-year, the 2-year? In the literature, Smales (2024) had found the inflation-expectations link only at short tenors. He could prove us wrong or back us up. The concept is always the same: better to be surprised or refuted by the results than to torture the numbers until they tell the truth...

Short answer: **the 5-year speaks louder than the 10-year**, on both pieces. And the nominal yield stays at zero at every maturity.

## Our Results in Summary:

- **Nominal, no relationship. At any maturity.** 2Y corr. +0.01, 5Y +0.01, 10Y +0.02. Zero, zero, zero.
- **5Y real yield, stronger link.** Corr. −0.13 weekly vs −0.09 for the 10Y: about −1.03% per +10bp.
- **5Y inflation expectations, the strongest signal of all.** Corr. +0.20, beta +2.10% per +10bp, R² = 0.039.
- **Together they explain little, but more than the 10Y.** 4.4% of weekly variance vs 3.5%; the rest is market mood, flows, sector news.
- **Far expectations matter less.** 5y5y forward breakeven: corr. +0.09. The action is in near expectations, not distant ones.

## Terms first, with today's numbers

The nominal 5-year yields about 4.8%, the real about 2.7%, the difference — the 5-year **breakeven inflation** — about 2.1%: the arithmetic checks out, it is arithmetic before it is theory, exactly as for the 10-year. The 2-year yields 4.8%, but note: **there is no constant-maturity 2Y real yield**, real TIPS start at five years. So the 2-year can only be watched whole, unsplit. A data limit, stated upfront.

The tools are the same as in the previous study: **correlation** from −1 to +1, **beta**, **basis points**, **R²**, **p-value**. NOTE: p-value: significant is not important.

## Data and method

Same method, same honesty. Bitcoin weekly log returns, Friday to Friday, against yield changes: **returns against changes**, never levels against levels. 624 weeks, January 2015–December 2026.

Yields come from the official US Treasury par yield curves (nominal 2/5/10Y; real 5/10Y), validated against the FRED series of the previous study: mean difference about zero basis points, identical changes. Breakevens computed by us, nominal minus real: that is their definition. The 5y5y forward is an approximation from par yields, declared as such.

Caveats: correlations describe, they do not prove causes; p-values overstate significance when volatility clusters — this time we also computed the "honest" Newey–West p-values: the 5-year stays significant on both pieces, the 10Y real yield does not.

## The result: zero everywhere, stronger signal at five years

Nominal: corr. +0.01 at 2Y, +0.01 at 5Y, +0.02 at 10Y. The "yields up, Bitcoin down" story finds no foothold at any point of the curve.

Splitting the 5-year, the picture strengthens versus the 10-year. Real: corr. −0.13 weekly (p = 0.001; honest p 0.027), corr. −0.25 monthly, beta −1.03% per +10bp. Breakeven: corr. +0.20 weekly (p < 0.001; honest p 0.001), corr. +0.32 monthly, beta +2.10% per +10bp, R² = 0.039. An honesty check, the same as last time: removing the single Covid crash week, the one ending 13 March 2020, the correlation falls to +0.14 and the beta to +1.56%. The signal remains, but that one week strengthens it — anyone replicating the data would see it immediately.

Together in the same regression: −0.57% per +10bp real, +1.84% per +10bp breakeven, overall R² 0.044. And when 5Y and 10Y breakevens compete in the same regression, the 5-year wins: +2.42% and significant, 10-year −0.45% and nothing. Much of the 10Y signal was the 5-year piece inside it.

The intuition is the same as in the previous study, with one addition: the inflation expectations that matter for Bitcoin are those of the next few years, not the next decade. The far forward, corr. +0.09, is the weakest of the family. It makes sense: Bitcoin lives on market mood and near financial conditions, not on forecasts for 2035.

## Regimes: the same biography

Before 2020, nothing: 5Y breakeven corr. +0.05. In 2020–21 the signal is born, stronger than at 10Y: breakeven +0.39, real −0.36. In 2022 breakeven +0.37. In 2023–24 it sleeps: +0.05, the ETF and halving era. In 2025–26 it returns: +0.25, although in this last period the 10-year, +0.29, reads a bit stronger — and in today's 52-week rolling window the 10Y breakeven is at +0.40 vs +0.29 for the 5Y. First counter-proof: anyone claiming "the 5-year always wins" would be refuted by recent data. It wins on average over eleven years, not in every window.

Daily data: identical pattern, weaker. Monthly: stronger. Redoing everything Wednesday to Wednesday, signs hold. Not a Friday artifact.

## And Smales? Half right, half not

Smales found the link only for short-term expectations **and** only with expectations below 2%. The first half we confirm: five years beats ten, and the far forward is weak. The second half, no: in our data the 5Y breakeven correlates +0.19 when expectations are below 2% and +0.20 when above. Either conditions changed after 2022, or his statistical controls absorb the risk-appetite component our raw correlation attributes to expectations. To be clear: part of that +0.20 could be market mood in disguise.

## Conclusion: watch the 5-year spread

If you must watch one number, watch the nominal−real spread at five years, not the 10-year and not even the 10Y breakeven. But know it is a compass, not an oracle: it explains about 4% of weekly moves, sleeps for years at a time, and matters when it moves on expectations.

Data, code and charts are in our [public repository](https://github.com/andreagalloni92/quant-markets-research-lab/tree/main/researches/bitcoin-short-maturities), together with the [previous 10-year study](https://github.com/andreagalloni92/quant-markets-research-lab/tree/main/researches/bitcoin-bond-yields). Try to refute us: that is how research improves. Subscribe to receive an email as soon as we publish a new quantitative research.
