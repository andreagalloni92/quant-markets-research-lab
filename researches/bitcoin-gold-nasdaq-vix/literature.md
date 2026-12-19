# Literature review — BTC / gold / Nasdaq / VIX correlations

Compiled 2026-12-19 from web search. Only findings actually returned by the
sources below are reported; where a source gave no number, none is invented.
URLs are copied verbatim from search results.

## Definitions that frame the whole debate

- **Hedge** (Baur & Lucey 2010; Baur & McDermott 2010): uncorrelated (weak)
  or negatively correlated (strong) with another asset **on average**.
- **Safe haven**: uncorrelated (weak) or negatively correlated (strong)
  **only in times of market stress / extreme negative returns** (tested at
  the 1%, 2.5%, 5%, 10% quantiles of the stock-return distribution).
- **Diversifier**: positively but imperfectly correlated on average.
- Consequence for this study: a low/near-zero *unconditional* BTC–equity
  correlation is not safe-haven evidence; the test is conditional behaviour
  in the left tail of equities / spikes in VIX. Likewise a positive
  BTC–gold correlation is neither necessary nor sufficient for "digital
  gold" — what matters is whether BTC, like gold, decouples from equities
  in stress.

## Evidence table

| Source | Sample / method | Finding (numbers as reported) | URL |
|---|---|---|---|
| Baur & Lucey (2010), *Financial Review* 45(2), 217–229 | Daily gold vs US/UK/German stock & bond returns, Nov 1995–Nov 2005 (per secondary summary); GARCH(1,1) + quantile interaction dummies (1/2.5/5/10%) | Gold = hedge vs stocks on average and safe haven in extreme stock conditions (US, UK, Germany); **not** a safe haven or hedge for bonds (US/UK); safe-haven property **short-lived, ~15 trading days** after the shock | https://www.scribd.com/document/326620706/Gold-Safehavenorhedge-Fr |
| Baur & McDermott (2010), via ScienceDirect Topics summary | Definitional refinement | Strong (weak) safe haven = negatively correlated (uncorrelated) in falling markets only; distress measured below 1/2.5/5% return quantiles; gold safe haven for ~15 days after a crash | https://www.sciencedirect.com/topics/economics-econometrics-and-finance/safe-haven |
| Dyhrberg (2016a), *Finance Research Letters* 16, 85–92; (2016b) 16, 139–144 | Daily 19 Jul 2010–22 May 2015, 1,769 obs.; asymmetric/threshold GARCH after Baur & Lucey; FTSE, EUR/USD, GBP/USD, gold | BTC uncorrelated with FTSE stocks on average → hedge vs FTSE; hedge vs USD short-term; "some of the same hedging abilities as gold"; classified "in between gold and the US dollar". No single headline correlation reported in abstract | https://econpapers.repec.org/article/eeefinlet/v_3a16_3ay_3a2016_3ai_3ac_3ap_3a139-144.htm |
| Baur, Dimpfl & Kuck (2018), *Finance Research Letters* 25, 103–110 | Replication/extension of Dyhrberg, same sample + extended sample; GARCH/EGARCH/GJR-GARCH | Exact replication not possible; BTC exhibits **distinctively different return, volatility and correlation characteristics** vs gold and USD — direct challenge to Dyhrberg | https://www.researchgate.net/publication/320578856_Bitcoin_Gold_and_the_US_dollar_-_A_Replication_and_Extension |
| Baur, Hong & Lee (2018), *J. Int. Financial Markets, Institutions & Money* 54, 177–189 | Transaction/account data + correlations vs traditional assets, normal & turbulent periods (as summarised in later reviews) | BTC **uncorrelated with traditional asset classes in both normal and turbulent periods**; mainly held as speculative investment, not medium of exchange | https://www.mdpi.com/1911-8074/19/12/946 |
| Klein, Thu & Walther (2018), *Int. Review of Financial Analysis* 59, 105–116 | Jul 2011–Dec 2017; diagonal BEKK-GARCH time-varying conditional correlations; BTC/CRIX vs gold, silver, WTI, S&P 500, MSCI World | BTC **positively correlates with downward markets** — "exact opposite" of gold's flight-to-quality; correlations steeply rise from negative to positive while index falls (esp. from 2015); **no evidence of (stable) hedging capabilities**; only gold-like trait = asymmetric variance response | https://econpapers.repec.org/article/eeefinana/v_3a59_3ay_3a2018_3ai_3ac_3ap_3a105-116.htm |
| Corbet, Meegan, Larkin, Lucey & Yarovaya (2018), *Economics Letters* 165, 28–34 | BTC/Ripple/Litecoin vs gold, bonds, S&P 500, VIX, FX, GSCI; Diebold–Yilmaz generalised variance decomposition + Baruník–Křehlík frequency connectedness | Cryptos **rather isolated** from gold/stock/bond/VIX; total spillover index 49.58% (price levels) vs 38.04% (volatility), driven within crypto; highest pairwise spillover into BTC was FX→BTC at only **4.18%** | https://www.smallake.kr/wp-content/uploads/2017/12/SSRN-id3070288.pdf |
| Corbet, Lucey, Urquhart & Yarovaya (2018), *Int. Review of Financial Analysis* (systematic analysis) | Literature survey | Framing source for pre-2018 consensus: isolation/diversification, speculative character; cited as such by later work | https://arxiv.org/html/1811.08365v2 |
| Kyriazis (2020), *J. Risk Financial Manag.* 13, 88 — integrated overview | Review of BTC–gold literature to 2020 | Majority: BTC has "a long way to go" to match gold's safe-haven traits; **low or negative BTC–gold correlations** or asymmetric non-linear linkage; gold the better, more stable safe haven; BTC a hedge vs oil/stocks but less than gold | https://www.mdpi.com/1911-8074/13/5/88 |
| Jareño, González, Tolentino & Sierra (2020), *Resources Policy* 67, 101666 | 2010–2018 (subperiods 2010–14, 2015–18); quantile regression + NARDL; BTC vs gold, US stocks, rates, oil, ΔVIX, STLFSI | **VIX is the most relevant risk factor**, negative & significant in most periods/quantiles (ΔVIX up → BTC down), then STLFSI; US stock returns positive & significant, esp. high quantiles; sensitivity strongest in **lowest BTC quantile**; positive significant long/short-run BTC–gold connectedness (NARDL) | https://econpapers.repec.org/article/eeejrpoli/v_3a67_3ay_3a2020_3ai_3ac_3as0301420719309985.htm |
| Baur & Hoang / "Bitcoin gold correlation puzzle" (2023), *Resources Policy* (ScienceDirect abstract) | BTC–gold correlation across time, return frequencies, quantiles; sample incl. 2011–2021 monthly prices | **Near-zero BTC–gold correlation** on average, in subsamples, across frequencies/quantiles — "too low to be consistent with Bitcoin being similar to gold", despite recent positive trend and higher tail dependence | https://www.sciencedirect.com/science/article/abs/pii/S2214635021001052/ |
| IMF — Adrian, Iyer & Qureshi (11 Jan 2022), IMF Blog / GFSR note | Return correlations & spillovers, 2017–19 vs 2020–21 | BTC–S&P 500 correlation **0.01 (2017–19) → 0.36 (2020–21)**; BTC–MSCI EM **0.34 in 2020–21, 17×** prior; BTC vol explains ~**1/6 of S&P 500 volatility** and ~**1/10 of S&P 500 return variation** in pandemic; BTC–stock correlation higher than stock–gold/bond/currency | https://www.imf.org/en/blogs/articles/2022/01/11/crypto-prices-move-more-in-sync-with-stocks-posing-new-risks |
| Karau (2023), *J. Int. Money and Finance* 137, 102880 | High-frequency FOMC event study + structural/proxy VAR, pre/post-2020 | BTC did **not** respond immediately to US monetary announcements historically; **only from late 2020** does it fall after tightening "in a manner similar to other risky asset prices"; pre-2020 tightening persistently *raised* BTC (East-Asian capital-control demand); conclusion: primarily speculative/risk asset now | https://econpapers.repec.org/article/eeejimfin/v_3a137_3ay_3a2023_3ai_3ac_3as0261560623000815.htm |
| Kaiko Research (6 Nov 2023) | 60-day rolling correlations, 2022–2023 | BTC–Nasdaq 100 60d correlation **>70% (Sep 2022) → ~19%** (early Nov 2023); BTC–gold averaged **~12% in 2023**; BTC–USD negative correlation weakened from −40/−50% to −11%; Kaiko: −20% to +20% = "mostly uncorrelated" | https://www.kaiko.com/resources/solana-in-the-limelight |
| Fidelity Digital Assets, *2024 Look Ahead* (data to 5 Dec 2023) | Correlation narrative, 2022 vs 2023 | 2022: high BTC correlation to rates (inverse to real rates) and risk assets ("growth stocks on steroids"); 2023: **decoupling** from both; historically **relatively noncorrelated to gold** long-term, correlation rose in 2023 as both rallied; Fidelity expected eventual return to noncorrelated state (opinion, not measurement) | https://fidelitydigitalassets.com/sites/g/files/djuvja3256/files/acquiadam/1124759.1.0%20Fidelity%20Digital%20Assets%20-%202024%20Look%20Ahead-FINAL.pdf |
| Franklin Templeton Digital Assets (Apr 2025) | Rolling 90d Pearson, 1 Mar 2022–31 Mar 2025 (Santiment BTC, spot gold, Bloomberg Nasdaq) | BTC–gold 90d correlation **rarely exceeds 0.3**; BTC–Nasdaq reached **as high as 0.7** in prior 3 years; regression of BTC on long-gold over 3y: **p = 0.28, not significant** | https://franklintempletonprod.widen.net/content/zhjnavimbc/original/BTC-to-Gold-Correlation.pdf?u=sx1rfp&download=true |
| CoinDesk (28 Apr 2025) | 30-day moving correlation | BTC–gold **0.70** vs BTC–Nasdaq 100 **0.53** at that date — a short-window "digital gold tilt" episode; BTC ~$95k, gold +24% YTD, Nasdaq 100 −7% YTD | https://www.coindesk.com/markets/2025/04/28/bitcoin-turns-positive-year-to-date-as-it-veers-toward-digital-gold-narrative |
| CoinDesk (24 Jul 2025) | 90-day correlation of **implied volatilities** (Volmex BVIV / Deribit DVOL vs VIX), TradingView | BTC implied-vol vs VIX 90d correlation hit **record 0.88**, 0.75 at writing — note: this is vol–vol, **not** BTC price vs VIX (which is typically negative) | https://www.coindesk.com/markets/2025/07/24/btc-volatility-index-and-the-s-and-p-500-vix-boast-record-90-day-correlation |
| Heliyon (2023), quantile-on-quantile, COVID period | BTC/ETH vs VIX, EPU, GVZ during COVID-19 | BTC–VIX correlation **negative but weak** across most quantile combos; stronger negative at low BTC returns + high VIX; slope range −0.20 to +0.3; BTC/ETH not reliable hedges vs uncertainty in COVID | https://pmc.ncbi.nlm.nih.gov/articles/PMC10245170/ |
| Univ. of Macedonia thesis (data 2013–Apr 2025) | Weekly BTC vs VIX; rolling correlation/covariance, Granger, 6 subsamples | 2013–19: predominantly **weak positive** BTC–VIX correlation (some hedge-like traits); **from 2020: moderately negative** — BTC not consistently hedge/safe haven in uncertainty; BTC→VIX Granger only in last two subsamples | https://dspace.lib.uom.gr/handle/2159/34570 |
| Fidelity (2026 Midyear Crypto Outlook, transcript) | Practitioner, correlation ranges (window unspecified in transcript) | Closest BTC correlation is equities: **0.6–0.8** depending on measurement, explaining 40–50% of BTC movement; closest within equities = technology/software stocks; "more like equities, hands down, really little relation to a commodity yet"; digital gold = hoped-for, "you just don't see it in the data" | https://www.fidelity.com/learning-center/trading-investing/crypto/ccl-2026-midyear-crypto-outlook-vid |
| Fidelity / Timmer via press (late Nov 2026) | 50-day correlations vs S&P 500, daily data since Jan 2026 (FMRCo/Bloomberg/Haver), as of 29 Nov | BTC–S&P 500 50d ≈ **65%**, gold–S&P 500 ≈ **50%**; both positively correlated to stocks, "explains their poor behavior in recent weeks" — secondary reporting of an X post, treat as practitioner snapshot | https://www.digitaltoday.co.kr/en/view/134592/fidelity-flags-us-stock-correlation-behind-bitcoin-gold-weakness |
| VaaSBlock (2026), "Bitcoin Failed the Stress Test" | Qualitative; CoinGecko prices + US CPI (parent article), WGC 2025 gold demand $555bn | No correlation coefficient reported. Argument: BTC did **not** pass inflation-hedge/digital-gold test under favourable conditions (inflation + spot ETFs approved 10 Jan 2024 + institutional access); gold still more trusted in that environment | https://www.vaasblock.com/crypto/bitcoin-did-not-pass-the-stress-test/ |
| Mohanty (SSRN, 2015–2025) — working paper, not peer-reviewed | Daily returns; rolling Pearson, regime/structural-break, DCC, stress regressions | BTC–S&P 500: **−0.107 (2019) → 0.445 (2020) → 0.564 (2022)**; BTC–Nasdaq **0.595 in 2022**; avg BTC–S&P ≈ **−0.032 (2018–19) → 0.360 (2020–23) → 0.374 (2024–25)** | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7291598 |

## Synthesis for the study design

1. **Pre-2020 isolation is the baseline, not the current regime.**
   Corbet et al. (2018), Baur–Hong–Lee (2018) and IMF's 0.01 (2017–19)
   agree BTC was near-uncorrelated with equities/gold/VIX. Klein et al.
   already warned the *conditional* sign in downturns was positive.
2. **Post-2020 regime break is the most replicated finding.** IMF
   (0.01→0.36), Karau (FOMC response only from late 2020, like other risky
   assets), Jareño (VIX the dominant, negative factor), and practitioner
   series (Kaiko >0.70 in Sep 2022; Franklin Templeton Nasdaq up to 0.7
   2022–25) all point the same way. Any pooled full-sample correlation
   mixes two regimes and understates current equity beta.
3. **BTC–gold is weak on average, episodic in windows.** Near-zero in
   long samples (correlation-puzzle paper; Kyriazis review; Franklin
   Templeton rarely >0.3 on 90d, p=0.28), but 30d windows can print
   0.70 (CoinDesk, Apr 2025). Short-window spikes are not a regime.
4. **BTC–VIX sign depends on what is correlated.** BTC *returns* vs
   ΔVIX: negative, strongest in tails (Jareño; Heliyon). BTC *implied
   vol* vs VIX: strongly positive, record 0.88 on 90d (CoinDesk Jul
   2025). Conflating the two inverts the conclusion.
5. **Safe-haven test ≠ correlation level.** Per Baur & Lucey, the test is
   BTC behaviour conditional on extreme equity quantiles / VIX spikes,
   and gold itself only passed for ~15 days post-shock. Klein et al. is
   the template negative result: correlation rising into drawdowns.

## Caveats / gaps found

- **VaaSBlock**: no correlation study found — only qualitative
  stress-test commentary (above). Do not cite it for numbers.
- **Kaiko 2024–26 primary numbers**: only the Nov 2023 primary piece was
  retrieved; later Kaiko figures circulating via aggregator sites
  (e.g. CoinStats) were **excluded** as unverifiable secondary tables.
- **Price-level correlations are spurious**: e.g. a 2025 study reporting
  BTC–Nasdaq price-level correlation 0.9329 (2014–2024) reflects shared
  trends, not return co-movement — excluded from the table.
- Rolling-window practitioner numbers (30/50/60/90d) are not comparable
  across sources without matching window, return frequency, timezone/
  close alignment (BTC trades 24/7, equities do not) and gold series
  (spot vs futures vs GLD).
- Several 2026 practitioner snapshots are secondary reporting of social
  posts; flagged as such in the table.
