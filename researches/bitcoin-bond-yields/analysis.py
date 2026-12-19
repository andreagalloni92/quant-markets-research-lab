"""Bitcoin / crypto vs bond yields — reproducible analysis.

Starts from the CSV files shipped in ``data/`` (no downloads):
``data/merged_daily.csv`` is the primary input; ``data/marketcap.csv``
(price x circulating supply) is used for the market-cap section and
``data/btp_ecb_monthly.csv`` (ECB Italy 10Y monthly average) for the
global-yields section.
Derived tables (weekly, monthly, correlations, betas, global_monthly,
rolling_corr) are recomputed and written back to ``data/``.

Run from this directory:  python3 analysis.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"

df = pd.read_csv(DATA / "merged_daily.csv", index_col=0, parse_dates=True)
print(df.shape)
print(df[["BTC", "ETH", "DGS2", "DGS10", "DGS30", "DFII10", "T10YIE"]].tail(3))

REGIMES = {
    "pre-2020": ("2015-01-01", "2019-12-31"),
    "2020-21 easing": ("2020-01-01", "2021-12-31"),
    "2022 tightening": ("2022-01-01", "2022-12-31"),
    "2023-24": ("2023-01-01", "2024-12-31"),
    "2025-26": ("2025-01-01", "2026-12-19"),
    "full 2015-26": ("2015-01-01", "2026-12-19"),
}


def corr(x, y):
    d = pd.concat([x, y], axis=1).dropna()
    if len(d) < 10:
        return np.nan, len(d), np.nan
    r, p = stats.pearsonr(d.iloc[:, 0], d.iloc[:, 1])
    return r, len(d), p


def reg(x, y):  # y on x
    d = pd.concat([x, y], axis=1).dropna()
    if len(d) < 20:
        return [np.nan] * 5 + [len(d)]
    sl, ic, r, p, se = stats.linregress(d.iloc[:, 0], d.iloc[:, 1])
    return [sl, ic, r**2, p, se, len(d)]


def add_returns(frame):
    for c in ["BTC", "ETH", "NASDAQ", "GOLD", "DXY"]:
        frame[c + "_ret"] = np.log(frame[c]).diff() * 100
    for c in ["DGS2", "DGS10", "DGS30", "DFII10", "T10YIE"]:
        frame["d_" + c] = frame[c].diff() * 100  # bp
    return frame


# daily: returns on yield-trading-day closes (weekend BTC moves in Monday)
daily = df[df["DGS10"].notna()].copy()
daily = add_returns(daily)

weekly = add_returns(df.resample("W-FRI").last())

monthly = df.resample("M").last()
monthly = add_returns(monthly)
for c in ["IRLTLT01DEM156N", "IRLTLT01JPM156N", "IRLTLT01GBM156N"]:
    if c in monthly:
        monthly["d_" + c] = monthly[c].diff() * 100
# Italy BTP 10Y monthly average (ECB), shipped as data/btp_ecb_monthly.csv;
# period YYYY-MM sits on the YYYY-MM month-end row, as for the OECD series
btp = pd.read_csv(DATA / "btp_ecb_monthly.csv")
btp_me = pd.Series(
    btp["btp_10y"].values,
    index=pd.PeriodIndex(btp["period"].astype(str), freq="M")
    .to_timestamp("M").normalize(), name="BTP")
monthly["BTP"] = btp_me.reindex(monthly.index)
monthly["d_BTP"] = monthly["BTP"].diff() * 100

rows = []
for freq, frame in [("daily", daily), ("weekly", weekly), ("monthly", monthly)]:
    for asset in ["BTC", "ETH", "NASDAQ", "GOLD"]:
        for y in ["DGS2", "DGS10", "DGS30", "DFII10", "T10YIE"]:
            for reg_name, (a, b) in REGIMES.items():
                sub = frame.loc[a:b]
                r, n, p = corr(sub["d_" + y], sub[asset + "_ret"])
                rows.append(dict(freq=freq, asset=asset, yield_=y,
                                 regime=reg_name, corr=r, n=n, p=p))
stats_df = pd.DataFrame(rows)
stats_df.to_csv(DATA / "correlations.csv", index=False)
stats_df.to_csv(DATA / "stats_summary.csv", index=False)
pd.set_option("display.width", 200)
print("\n=== BTC weekly corr by regime ===")
print(stats_df[(stats_df.freq == "weekly") & (stats_df.asset == "BTC")]
      .pivot(index="yield_", columns="regime", values="corr").round(3))
print("\n=== BTC daily/monthly full ===")
print(stats_df[(stats_df.asset == "BTC") & (stats_df.regime == "full 2015-26")]
      .pivot(index="yield_", columns="freq", values="corr").round(3))

print("\n=== BTC weekly beta per +10bp (pp), R2, p ===")
beta_rows = []
for y in ["DGS2", "DGS10", "DGS30", "DFII10", "T10YIE"]:
    for reg_name, (a, b) in REGIMES.items():
        sub = weekly.loc[a:b]
        sl, ic, r2, p, se, n = reg(sub["d_" + y], sub["BTC_ret"])
        beta_rows.append(dict(yield_=y, regime=reg_name,
                              beta_per_10bp=sl * 10, r2=r2, p=p, n=n))
        print(y, reg_name, f"beta10={sl*10:.2f}% R2={r2:.3f} p={p:.4f} n={n}")
pd.DataFrame(beta_rows).to_csv(DATA / "betas.csv", index=False)

# global monthly
print("\n=== BTC monthly vs global 10Y changes ===")
gmap = {"IRLTLT01DEM156N": "Bund", "IRLTLT01JPM156N": "JGB",
        "IRLTLT01GBM156N": "Gilt", "DGS10": "UST10", "BTP": "BTP"}
grow = []
for c, label in gmap.items():
    if "d_" + c in monthly:
        for reg_name, (a, b) in REGIMES.items():
            sub = monthly.loc[a:b]
            r, n, p = corr(sub["d_" + c], sub["BTC_ret"])
            grow.append(dict(country=label, regime=reg_name, corr=r, n=n, p=p))
gdf = pd.DataFrame(grow)
gdf.to_csv(DATA / "global_monthly.csv", index=False)
print(gdf.pivot(index="country", columns="regime", values="corr").round(3))
zcols = []
for c in gmap:
    if "d_" + c in monthly:
        monthly["z_" + c] = ((monthly["d_" + c] - monthly["d_" + c].mean())
                             / monthly["d_" + c].std())
        zcols.append("z_" + c)
monthly["global_factor"] = monthly[zcols].mean(axis=1)
for reg_name, (a, b) in REGIMES.items():
    sub = monthly.loc[a:b]
    r, n, p = corr(sub["global_factor"], sub["BTC_ret"])
    print("global factor", reg_name, round(r, 3), "n", n, "p", round(p, 4))

# levels (spurious-correlation warning)
print("\n=== levels corr (spurious warning) ===")
for c in ["DGS10", "DFII10", "DGS2"]:
    r, n, p = corr(df[c], np.log(df["BTC"]))
    print("logBTC vs", c, round(r, 3), n)
    for reg_name, (a, b) in list(REGIMES.items())[:-1]:
        sub = df.loc[a:b]
        r, n, p = corr(sub[c], np.log(sub["BTC"]))
        print(" ", reg_name, round(r, 3), n)

# rolling correlations
roll = pd.DataFrame(index=weekly.index)
roll["roll52_DGS10"] = weekly["BTC_ret"].rolling(52).corr(weekly["d_DGS10"])
roll["roll52_DFII10"] = weekly["BTC_ret"].rolling(52).corr(weekly["d_DFII10"])
roll["roll26_DGS10"] = weekly["BTC_ret"].rolling(26).corr(weekly["d_DGS10"])
roll.to_csv(DATA / "rolling_corr.csv")
print(roll.describe().round(3))

weekly.to_csv(DATA / "weekly.csv")
monthly.to_csv(DATA / "monthly.csv")

# ---------- market capitalisation (data/marketcap.csv) ----------
mc_path = DATA / "marketcap.csv"
if mc_path.exists():
    mc = pd.read_csv(mc_path, index_col=0, parse_dates=True)
    cap = mc["market_cap_usd"].dropna()
    print("\n=== BTC market cap ===")
    print("current", cap.index[-1].date(), f"${cap.iloc[-1]/1e12:.3f}tn",
          "price", mc["btc_price_usd"].iloc[-1],
          "supply", mc["circulating_supply_btc"].iloc[-1])
    print("peak", cap.idxmax().date(), f"${cap.max()/1e12:.3f}tn")
    for label, (a, b) in {"2022": ("2022-01-01", "2022-12-31"),
                          "2026 YTD": ("2026-01-01", "2026-12-19")}.items():
        sub = cap.loc[a:b]
        # drawdown from the pre-window / in-window running peak
        peak_before = cap.loc[:b].cummax().loc[a:b]
        dd = (sub / peak_before - 1) * 100
        print(label, "start $tn", round(sub.iloc[0] / 1e12, 3),
              "end $tn", round(sub.iloc[-1] / 1e12, 3),
              "change %", round((sub.iloc[-1] / sub.iloc[0] - 1) * 100, 1),
              "max drawdown vs prior peak %", round(dd.min(), 1),
              "on", dd.idxmin().date())
    print("drawdown from all-time peak %",
          round((cap.iloc[-1] / cap.max() - 1) * 100, 1))
    # levels trap: log market cap vs yield levels
    joined = mc.join(df[["DGS10", "DFII10", "T10YIE"]], how="inner")
    for c in ["DGS10", "DFII10", "T10YIE"]:
        r, n, p = corr(joined[c], np.log(joined["market_cap_usd"]))
        print("log market cap vs", c, "level corr", round(r, 3), "n", n)
    # weekly market-cap returns vs yield decomposition (mirrors price)
    mc_w = cap.resample("W-FRI").last()
    mc_ret = np.log(mc_w).diff() * 100
    wk = weekly.join(mc_ret.rename("mcap_ret"), how="inner")
    for c in ["d_DGS10", "d_DFII10", "d_T10YIE"]:
        r, n, p = corr(wk[c], wk["mcap_ret"])
        r2, _, _ = corr(wk[c], wk["BTC_ret"])
        print("weekly mcap ret vs", c, "corr", round(r, 3), "n", n,
              "p", round(p, 4), "| price corr", round(r2, 3))

print("DONE")
