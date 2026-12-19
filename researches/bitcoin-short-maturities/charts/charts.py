"""Charts (IT + EN) for the Bitcoin short-maturities (5-year) study.

Reads the CSVs produced by the analysis from ../data (or ./data as a
fallback, so the script also works if it is copied next to the data
folder). No downloads. PNGs are written next to this script.

Run:  python charts.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
DATA = next(
    p for p in (HERE.parent / "data", HERE / "data", Path("data"), Path("../data"))
    if (p / "merged_daily.csv").exists()
)

PINK, INK, RED = "#F91A6C", "#15171A", "#C1272D"
GRAY, TEAL = "#6b7280", "#0e7c86"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#9ca3af",
    "axes.linewidth": 0.9,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
})

MONTHS = {
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
           "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "it": ["gen", "feb", "mar", "apr", "mag", "giu",
           "lug", "ago", "set", "ott", "nov", "dic"],
}


def localize(s, lang):
    """English-formatted number string -> Italian (1.234,56) if needed."""
    if lang != "it":
        return s
    return s.replace(",", "\0").replace(".", ",").replace("\0", ".")


def signed(v, lang, dec=2):
    return localize(f"{v:+.{dec}f}", lang).replace("-", "−")


def plain(v, lang, dec=2):
    return localize(f"{v:.{dec}f}", lang).replace("-", "−")


def pct(v, lang, dec=2):
    return plain(v, lang, dec) + "%"


def integer(v, lang):
    return localize(f"{int(round(v)):,}", lang)


def usd(v, lang):
    return "$" + integer(v, lang)


def date_str(ts, lang):
    return f"{ts.day} {MONTHS[lang][ts.month - 1]} {ts.year}"


def axis_decimal(lang, dec=1):
    def fmt(v, _pos):
        return plain(v, lang, dec)
    return mticker.FuncFormatter(fmt)


def finish(fig, stats, footer, out_name):
    fig.text(0.075, 0.108, stats, fontsize=14.5, va="top", ha="left",
             bbox=dict(boxstyle="round,pad=0.55", fc="white",
                       ec="#9ca3af", alpha=1.0))
    fig.text(0.075, 0.015, footer, fontsize=11.5, color=GRAY, va="bottom")
    fig.savefig(HERE / out_name, dpi=200)
    plt.close(fig)
    print(out_name)


def header(fig, ax, title, legend_kwargs=None):
    ax.set_title(title, fontsize=22, fontweight="bold", loc="left", pad=46)
    kwargs = dict(loc="lower left", bbox_to_anchor=(0, 1.012), frameon=False,
                  fontsize=15, handlelength=1.7, columnspacing=1.4)
    if legend_kwargs:
        kwargs.update(legend_kwargs)
    ax.legend(**kwargs)


# ---------------------------------------------------------------- data
rolling = pd.read_csv(DATA / "rolling52.csv", index_col=0, parse_dates=True)
rolling = rolling[["NOM5", "REAL5", "BE5"]].dropna()

results = pd.read_csv(DATA / "results.csv")
regimes = ["pre-2020", "2020-21", "2022", "2023-24", "2025-26", "full"]
regime = (
    results[(results["freq"] == "weekly")
            & (results["series"].isin(["NOM5", "REAL5", "BE5"]))]
    .pivot(index="regime", columns="series", values="corr")
    .loc[regimes]
)
regime_n = (
    results[(results["freq"] == "weekly") & (results["series"] == "NOM5")]
    .set_index("regime")["n"].loc[regimes]
)

daily = pd.read_csv(DATA / "merged_daily.csv", index_col=0, parse_dates=True)
btc = daily["BTC"].dropna()
nom5 = daily["NOM5"].dropna()
real5 = daily["REAL5"].dropna()
be5 = daily["BE5"].dropna()
yield_date = min(nom5.index[-1], real5.index[-1], be5.index[-1])

TEXT = {
    "en": dict(
        roll_title="Rolling 52-week correlation: Bitcoin vs changes in US 5-year yields",
        nom="vs Δ 5Y nominal", real="vs Δ 5Y real", be="vs Δ 5Y breakeven",
        corr_y="correlation (BTC weekly log returns)",
        roll_stats=lambda last, mean: (
            f"Latest ({date_str(rolling.index[-1], 'en')}): nominal {signed(last['NOM5'], 'en')} · "
            f"real {signed(last['REAL5'], 'en')} · breakeven {signed(last['BE5'], 'en')}\n"
            f"Rolling mean: nominal {signed(mean['NOM5'], 'en')} (real and breakeven effects cancel) · "
            f"real {signed(mean['REAL5'], 'en')} · breakeven {signed(mean['BE5'], 'en')}"
        ),
        roll_footer=("Quant Markets Research · digest.quantmarketsresearch.com · "
                     "Weekly Friday-to-Friday; breakeven = nominal − real"),
        regime_title="Correlation by regime: Bitcoin vs changes in US 5-year yields",
        regime_labels=["pre-2020", "2020–21", "2022", "2023–24", "2025–26", "full sample"],
        weeks="weeks",
        regime_stats=lambda full: (
            f"Full sample: nominal {signed(full['NOM5'], 'en')} · real {signed(full['REAL5'], 'en')} · "
            f"breakeven {signed(full['BE5'], 'en')}  (n = {integer(regime_n['full'], 'en')} weeks)\n"
            "Absent pre-2020, strongest in 2020–22, weak in 2023–24, back in 2025–26."
        ),
        regime_footer=("Quant Markets Research · digest.quantmarketsresearch.com · "
                       "Weekly Friday-to-Friday log returns vs yield changes; breakeven = nominal − real"),
        ctx_title="Context: BTC price (log scale) and US 5-year yields (levels)",
        btc="BTC/USD (log scale)", nom_l="5Y nominal %",
        real_l="5Y real %", be_l="5Y breakeven %",
        btc_y="BTC/USD (log scale)", yield_y="yield (%)",
        ctx_stats=lambda: (
            f"Latest: BTC {usd(btc.iloc[-1], 'en')} ({date_str(btc.index[-1], 'en')})  |  "
            f"5Y nominal {pct(nom5.loc[yield_date], 'en')}  |  real {pct(real5.loc[yield_date], 'en')}  |  "
            f"breakeven {pct(be5.loc[yield_date], 'en')}  (yields as of {date_str(yield_date, 'en')})"
        ),
        ctx_footer=("Quant Markets Research · digest.quantmarketsresearch.com · "
                    "Sources: Yahoo Finance (BTC), US Treasury par / real par yield curves; "
                    "breakeven = nominal − real"),
    ),
    "it": dict(
        roll_title="Correlazione rolling a 52 settimane: Bitcoin vs rendimenti USA a 5 anni",
        nom="vs Δ 5 anni nominale", real="vs Δ 5 anni reale", be="vs Δ breakeven a 5 anni",
        corr_y="correlazione (rendimenti log settimanali BTC)",
        roll_stats=lambda last, mean: (
            f"Ultima lettura ({date_str(rolling.index[-1], 'it')}): nominale {signed(last['NOM5'], 'it')} · "
            f"reale {signed(last['REAL5'], 'it')} · breakeven {signed(last['BE5'], 'it')}\n"
            f"Media rolling: nominale {signed(mean['NOM5'], 'it')} (effetto reale e breakeven si cancellano) · "
            f"reale {signed(mean['REAL5'], 'it')} · breakeven {signed(mean['BE5'], 'it')}"
        ),
        roll_footer=("Quant Markets Research · digest.quantmarketsresearch.com · "
                     "Dati settimanali venerdì su venerdì; breakeven = nominale − reale"),
        regime_title="Correlazione per regime: Bitcoin vs rendimenti USA a 5 anni",
        regime_labels=["pre-2020", "2020–21", "2022", "2023–24", "2025–26", "intero campione"],
        weeks="settimane",
        regime_stats=lambda full: (
            f"Intero campione: nominale {signed(full['NOM5'], 'it')} · reale {signed(full['REAL5'], 'it')} · "
            f"breakeven {signed(full['BE5'], 'it')}  (n = {integer(regime_n['full'], 'it')} settimane)\n"
            "Assente prima del 2020, più forte nel 2020–22, debole nel 2023–24, di nuovo presente nel 2025–26."
        ),
        regime_footer=("Quant Markets Research · digest.quantmarketsresearch.com · "
                       "Rendimenti log settimanali venerdì su venerdì vs variazioni dei rendimenti; "
                       "breakeven = nominale − reale"),
        ctx_title="Contesto: prezzo BTC (scala log) e rendimenti USA a 5 anni (livelli)",
        btc="BTC/USD (scala log)", nom_l="nominale 5 anni %",
        real_l="reale 5 anni %", be_l="breakeven 5 anni %",
        btc_y="BTC/USD (scala logaritmica)", yield_y="rendimento (%)",
        ctx_stats=lambda: (
            f"Ultimo: BTC {usd(btc.iloc[-1], 'it')} ({date_str(btc.index[-1], 'it')})  |  "
            f"nominale 5 anni {pct(nom5.loc[yield_date], 'it')}  |  reale {pct(real5.loc[yield_date], 'it')}  |  "
            f"breakeven {pct(be5.loc[yield_date], 'it')}  (rendimenti al {date_str(yield_date, 'it')})"
        ),
        ctx_footer=("Quant Markets Research · digest.quantmarketsresearch.com · "
                    "Fonti: Yahoo Finance (BTC), curve par / real par del Tesoro USA; "
                    "breakeven = nominale − reale"),
    ),
}

SERIES = [("NOM5", INK, "nom"), ("REAL5", RED, "real"), ("BE5", PINK, "be")]

# ------------------------------------------------- 1. rolling correlation
for lang in ("it", "en"):
    t = TEXT[lang]
    fig, ax = plt.subplots(figsize=(16, 9))
    fig.subplots_adjust(left=0.075, right=0.985, top=0.845, bottom=0.215)
    for col, color, key in SERIES:
        ax.plot(rolling.index, rolling[col], color=color, lw=2.5, label=t[key])
        ax.scatter([rolling.index[-1]], [rolling[col].iloc[-1]],
                   color=color, s=55, zorder=6)
    ax.axhline(0, color=INK, lw=1.2)
    ax.set_ylim(-0.68, 0.68)
    ax.set_yticks([-0.6, -0.4, -0.2, 0, 0.2, 0.4, 0.6])
    ax.yaxis.set_major_formatter(axis_decimal(lang, 1))
    ax.set_ylabel(t["corr_y"], fontsize=16)
    ax.tick_params(labelsize=15)
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)
    header(fig, ax, t["roll_title"], {"ncol": 3})
    finish(fig, t["roll_stats"](rolling.iloc[-1], rolling.mean()),
           t["roll_footer"], f"chart_rolling_5y_{lang}.png")

# ------------------------------------------------- 2. correlation by regime
for lang in ("it", "en"):
    t = TEXT[lang]
    fig, ax = plt.subplots(figsize=(16, 9))
    fig.subplots_adjust(left=0.075, right=0.985, top=0.845, bottom=0.235)
    x = np.arange(len(regimes))
    width = 0.24
    # shade the full-sample group so it reads as a summary, not a regime
    ax.axvspan(x[-1] - 0.5, x[-1] + 0.5, color="#f3f4f6", zorder=0)
    for i, (col, color, key) in enumerate(SERIES):
        vals = regime[col].values
        bars = ax.bar(x + (i - 1) * width, vals, width=width * 0.92,
                      color=color, label=t[key], zorder=3)
        for bar, v in zip(bars, vals):
            va = "bottom" if v >= 0 else "top"
            y = v + (0.012 if v >= 0 else -0.012)
            ax.text(bar.get_x() + bar.get_width() / 2, y, signed(v, lang),
                    ha="center", va=va, fontsize=12.5, color=color,
                    fontweight="bold")
    ax.axhline(0, color=INK, lw=1.2)
    ax.set_ylim(-0.50, 0.54)
    ax.set_yticks([-0.4, -0.2, 0, 0.2, 0.4])
    ax.yaxis.set_major_formatter(axis_decimal(lang, 1))
    ax.set_ylabel(t["corr_y"], fontsize=16)
    ax.set_xticks(x)
    ax.set_xticklabels(
        [f"{lab}\n(n = {integer(n, lang)} {t['weeks']})"
         for lab, n in zip(t["regime_labels"], regime_n)],
        fontsize=14.5,
    )
    ax.tick_params(axis="y", labelsize=15)
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)
    header(fig, ax, t["regime_title"], {"ncol": 3})
    finish(fig, t["regime_stats"](regime.loc["full"]),
           t["regime_footer"], f"chart_regime_5y_{lang}.png")

# ------------------------------------------------- 3. context: BTC + levels
for lang in ("it", "en"):
    t = TEXT[lang]
    fig, ax = plt.subplots(figsize=(16, 9))
    fig.subplots_adjust(left=0.085, right=0.93, top=0.845, bottom=0.215)
    ax2 = ax.twinx()

    l1, = ax.plot(btc.index, btc.values, color=PINK, lw=2.2,
                  label=t["btc"], zorder=5)
    ax.set_yscale("log")
    ax.set_ylim(100, 400000)
    ticks = [300, 1000, 3000, 10000, 30000, 100000, 300000]
    ax.set_yticks(ticks)
    ax.set_yticklabels([usd(v, lang) for v in ticks], fontsize=14)
    ax.yaxis.set_minor_formatter(mticker.NullFormatter())
    ax.set_ylabel(t["btc_y"], fontsize=16)
    ax.grid(True, which="major", axis="y", alpha=0.25)
    ax.grid(True, which="major", axis="x", alpha=0.15)
    ax.tick_params(axis="x", labelsize=15)
    ax.set_axisbelow(True)

    l2, = ax2.plot(nom5.index, nom5.values, color=GRAY, lw=1.7,
                   label=t["nom_l"], zorder=3)
    l3, = ax2.plot(real5.index, real5.values, color=INK, lw=1.9,
                   label=t["real_l"], zorder=4)
    l4, = ax2.plot(be5.index, be5.values, color=TEAL, lw=1.9, ls="--",
                   label=t["be_l"], zorder=4)
    ax2.set_ylim(-2.4, 5.9)
    ax2.set_yticks([-2, -1, 0, 1, 2, 3, 4, 5])
    ax2.yaxis.set_major_formatter(axis_decimal(lang, 0))
    ax2.set_ylabel(t["yield_y"], fontsize=16)
    ax2.tick_params(axis="y", labelsize=15)

    ax.set_title(t["ctx_title"], fontsize=22, fontweight="bold",
                 loc="left", pad=46)
    ax.legend(handles=[l1, l2, l3, l4], loc="lower left",
              bbox_to_anchor=(0, 1.012), ncol=4, fontsize=15,
              frameon=False, handlelength=1.6, columnspacing=1.3)
    finish(fig, t["ctx_stats"](), t["ctx_footer"],
           f"chart_context_5y_{lang}.png")

print("rolling latest", rolling.index[-1].date(),
      rolling.iloc[-1].round(4).to_dict())
print("regime full", regime.loc["full"].round(4).to_dict())
print("yields", yield_date.date(),
      float(nom5.loc[yield_date]), float(real5.loc[yield_date]),
      float(be5.loc[yield_date]))
print("btc latest", btc.index[-1].date(), float(btc.iloc[-1]))
