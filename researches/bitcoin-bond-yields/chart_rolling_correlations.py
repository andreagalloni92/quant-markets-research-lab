import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
w = pd.read_csv(os.path.join(BASE, "data/weekly.csv"), index_col=0, parse_dates=True)
roll = pd.DataFrame({
    "nom": w["BTC_ret"].rolling(52).corr(w["d_DGS10"]),
    "real": w["BTC_ret"].rolling(52).corr(w["d_DFII10"]),
    "be": w["BTC_ret"].rolling(52).corr(w["d_T10YIE"]),
}).dropna()

PINK, INK, RED = "#F91A6C", "#15171A", "#C1272D"

def num(v, lang):
    s = f"{v:+.2f}"
    return s.replace(".", ",") if lang == "it" else s

TEXT = {
    "it": dict(
        title="Correlazione rolling a 52 settimane: Bitcoin vs variazioni dei rendimenti",
        nom="vs Δ decennale nominale", real="vs Δ decennale reale", be="vs Δ breakeven decennale",
        y="correlazione (rendimenti log settimanali BTC)",
        note=("Nominale ≈ 0 in media ({m}): effetto tasso reale e breakeven si cancellano.\n"
              "La correlazione col breakeven è quella positiva e persistente."),
        latest="Ultima lettura ({d}): nominale {n} · reale {r} · breakeven {b}",
        footer="Quant Markets Research · digest.quantmarketsresearch.com · Dati settimanali venerdì su venerdì; breakeven = nominale − reale",
    ),
    "en": dict(
        title="Rolling 52-week correlation: Bitcoin vs yield changes",
        nom="vs Δ 10Y nominal", real="vs Δ 10Y real", be="vs Δ 10Y breakeven",
        y="correlation (BTC weekly log returns)",
        note=("Nominal ≈ 0 on average ({m}): real-yield and breakeven effects cancel.\n"
              "The breakeven correlation is the positive, persistent one."),
        latest="Latest ({d}): nominal {n} · real {r} · breakeven {b}",
        footer="Quant Markets Research · digest.quantmarketsresearch.com · Weekly Friday-to-Friday; breakeven = nominal − real",
    ),
}

for lang in ("it", "en"):
    t = TEXT[lang]
    fig, ax = plt.subplots(figsize=(16, 9), dpi=150)
    fig.subplots_adjust(left=0.08, right=0.98, top=0.82, bottom=0.15)
    ax.plot(roll.index, roll["nom"], color=INK, lw=2.4, label=t["nom"])
    ax.plot(roll.index, roll["real"], color=RED, lw=2.4, label=t["real"])
    ax.plot(roll.index, roll["be"], color=PINK, lw=2.6, label=t["be"])
    ax.axhline(0, color=INK, lw=1.2)
    ax.set_ylim(-0.62, 0.62)
    ax.set_yticks([-0.6, -0.4, -0.2, 0, 0.2, 0.4, 0.6])
    ax.set_ylabel(t["y"], fontsize=15)
    ax.tick_params(labelsize=14)
    ax.grid(axis="y", alpha=0.25)
    ax.set_title(t["title"], fontsize=21, fontweight="bold", loc="left", pad=42)
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.01), ncol=3, frameon=False, fontsize=14)
    note = t["note"].format(m=num(roll["nom"].mean(), lang))
    ax.text(0.01, 0.03, note, transform=ax.transAxes, fontsize=14, va="bottom",
            bbox=dict(boxstyle="round,pad=0.5", fc="white", ec=INK, alpha=0.95))
    last = roll.iloc[-1]
    d = roll.index[-1]
    dstr = d.strftime("%d %b %Y")
    if lang == "it":
        dstr = dstr.replace("Dec", "dic")
    latest = t["latest"].format(d=dstr, n=num(last["nom"], lang),
                                 r=num(last["real"], lang), b=num(last["be"], lang))
    fig.text(0.08, 0.075, latest, fontsize=14)
    fig.text(0.08, 0.03, t["footer"], fontsize=11, color="#6b7280")
    fig.savefig(os.path.join(BASE, "charts", f"chart_rolling_correlations_{lang}.png"))
    plt.close(fig)
    print(lang, latest)
