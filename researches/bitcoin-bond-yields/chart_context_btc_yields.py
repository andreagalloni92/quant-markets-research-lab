import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os

BASE = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(f"{BASE}/data/merged_daily.csv", index_col=0, parse_dates=True)
df["BE"] = df["DGS10"] - df["DFII10"]
btc = df["BTC"].dropna()
nom = df["DGS10"].dropna()
real = df["DFII10"].dropna()
be = df["BE"].dropna()
nom_at_be = nom.loc[be.index[-1]]  # align stats to last date with all three yields

PINK, INK, GRAY, TEAL = "#F91A6C", "#15171A", "#6b7280", "#0e7c86"

def fmt_usd(v, lang):
    if v >= 1000:
        s = f"{int(v):,}"
        if lang == "it":
            s = s.replace(",", ".")
        return f"${s}"
    return f"${int(v)}"

TEXT = {
    "it": dict(
        title="Contesto: prezzo BTC (scala log) e rendimenti USA a 10 anni (livelli)",
        btc="BTC/USD (scala log)", nom="decennale nominale %", real="decennale reale %",
        be="breakeven decennale %", y1="BTC/USD (scala logaritmica)", y2="rendimento (%)",
        stats=lambda: (f"Ultimo: BTC ${btc.iloc[-1]:,.0f}".replace(",", ".") +
                       f" ({btc.index[-1]:%d %b %Y})  |  nominale {nom_at_be:.2f}%".replace(".", ",") +
                       f"  |  reale {real.iloc[-1]:.2f}%".replace(".", ",") +
                       f"  |  breakeven {be.iloc[-1]:.2f}%".replace(".", ",") +
                       f"  (rendimenti al {be.index[-1]:%d %b %Y})"),
        footer="Quant Markets Research · digest.quantmarketsresearch.com · Fonti: Yahoo Finance (BTC), FRED DGS10/DFII10; breakeven = nominale − reale",
    ),
    "en": dict(
        title="Context: BTC price (log scale) and US 10-year yields (levels)",
        btc="BTC/USD (log scale)", nom="10Y nominal %", real="10Y real %",
        be="10Y breakeven %", y1="BTC/USD (log scale)", y2="yield (%)",
        stats=lambda: (f"Latest: BTC ${btc.iloc[-1]:,.0f} ({btc.index[-1]:%d %b %Y})  |  "
                       f"nominal {nom_at_be:.2f}%  |  real {real.iloc[-1]:.2f}%  |  "
                       f"breakeven {be.iloc[-1]:.2f}%  (yields as of {be.index[-1]:%d %b %Y})"),
        footer="Quant Markets Research · digest.quantmarketsresearch.com · Sources: Yahoo Finance (BTC), FRED DGS10/DFII10; breakeven = nominal − real",
    ),
}

for lang in ("it", "en"):
    t = TEXT[lang]
    fig, ax = plt.subplots(figsize=(16, 9), dpi=150)
    fig.subplots_adjust(left=0.09, right=0.925, top=0.86, bottom=0.14)
    ax2 = ax.twinx()

    l1, = ax.plot(btc.index, btc.values, color=PINK, lw=2.2, label=t["btc"], zorder=5)
    ax.set_yscale("log")
    ax.set_ylim(100, 400000)
    ticks = [300, 1000, 3000, 10000, 30000, 100000, 300000]
    ax.set_yticks(ticks)
    ax.set_yticklabels([fmt_usd(v, lang) for v in ticks], fontsize=14)
    ax.yaxis.set_minor_formatter(mticker.NullFormatter())
    ax.set_ylabel(t["y1"], fontsize=16)
    ax.grid(True, which="major", axis="y", alpha=0.25)
    ax.grid(True, which="major", axis="x", alpha=0.15)
    ax.tick_params(axis="x", labelsize=14)

    l2, = ax2.plot(nom.index, nom.values, color=GRAY, lw=1.6, label=t["nom"], zorder=3)
    l3, = ax2.plot(real.index, real.values, color=INK, lw=1.8, label=t["real"], zorder=4)
    l4, = ax2.plot(be.index, be.values, color=TEAL, lw=1.8, ls="--", label=t["be"], zorder=4)
    ax2.set_ylim(-1.6, 5.8)
    ax2.set_ylabel(t["y2"], fontsize=16)
    ax2.tick_params(axis="y", labelsize=14)

    ax.set_title(t["title"], fontsize=21, fontweight="bold", loc="left", pad=42)
    ax.legend(handles=[l1, l2, l3, l4], loc="lower left", bbox_to_anchor=(0, 1.01),
              ncol=4, fontsize=14.5, frameon=False, handlelength=1.6, columnspacing=1.2)

    fig.text(0.09, 0.055, t["stats"](), fontsize=14,
             bbox=dict(boxstyle="round,pad=0.45", fc="white", ec="#9ca3af", alpha=0.95))
    fig.text(0.09, 0.015, t["footer"], fontsize=11.5, color="#6b7280")

    out = os.path.join(BASE, "charts", f"chart_context_btc_yields_{lang}.png")
    fig.savefig(out)
    plt.close(fig)
    print(out)

print("BTC last", btc.index[-1], btc.iloc[-1])
print("nom/real/be last", nom.index[-1], nom_at_be, real.iloc[-1], be.iloc[-1])
