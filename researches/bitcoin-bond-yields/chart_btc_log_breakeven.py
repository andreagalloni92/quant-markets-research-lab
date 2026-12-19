import pandas as pd, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from scipy import stats

import os
BASE=os.path.dirname(os.path.abspath(__file__))
w=pd.read_csv(f'{BASE}/data/weekly.csv',index_col=0,parse_dates=True)
w['BE']=w['DGS10']-w['DFII10']          # breakeven decennale, %
w['logBTC']=np.log(w['BTC'])
w['ret']=w['logBTC'].diff()*100         # rendimento log settimanale, %
w['dBE']=w['BE'].diff()*100             # variazione breakeven, pb
d=w.dropna(subset=['ret','dBE']).copy()
dl=w.dropna(subset=['logBTC','BE']).copy()

def corr(x,y):
    r,p=stats.pearsonr(x,y); return r,p
r_ch,p_ch=corr(d['dBE'],d['ret'])
reg=stats.linregress(d['dBE'],d['ret'])
r_lv,p_lv=corr(dl['BE'],dl['logBTC'])
regimes=[('pre-2020',None,'2019-12-31'),('2020–21','2020-01-01','2021-12-31'),
         ('2022','2022-01-01','2022-12-31'),('2023–24','2023-01-01','2024-12-31'),
         ('2025–26','2025-01-01',None)]
lv={}
for name,a,b in regimes:
    x=dl.loc[a:b]; lv[name]=corr(x['BE'],x['logBTC'])[0]
roll_ch=d['ret'].rolling(52).corr(d['dBE'])
roll_lv=dl['logBTC'].rolling(52).corr(dl['BE'])
ex=d.drop(pd.Timestamp('2020-03-13'))
r_ex,_=corr(ex['dBE'],ex['ret']); beta_ex=stats.linregress(ex['dBE'],ex['ret']).slope*10

def it(x,dec=2,sign=True):
    s=f"{x:+.{dec}f}" if sign else f"{x:.{dec}f}"
    return s.replace('.',',').replace('-','−')

INK='#15171A'; PINK='#F91A6C'; BLUE='#2563EB'; GREY='#6B7280'
plt.rcParams.update({'font.family':'DejaVu Sans','axes.titlesize':17,'axes.labelsize':14,
                     'xtick.labelsize':12,'ytick.labelsize':12,'legend.fontsize':12})
fig,axes=plt.subplots(3,1,figsize=(14,18))
fig.subplots_adjust(left=0.085,right=0.925,top=0.925,bottom=0.055,hspace=0.42)
fig.suptitle('Bitcoin (log) e breakeven decennale: livelli vs variazioni',fontsize=21,fontweight='bold',color=INK,y=0.985)
fig.text(0.5,0.958,'Dati settimanali venerdì su venerdì, gennaio 2015 – dicembre 2026 · breakeven = decennale nominale − decennale reale',
         ha='center',fontsize=13,color=GREY)

# (a) livelli
ax=axes[0]
spans=[('2015-01-01','2020-01-01','#F3F4F6','pre-2020'),('2020-01-01','2022-01-01','#DCFCE7','2020–21'),
       ('2022-01-01','2023-01-01','#FEE2E2','2022'),('2023-01-01','2025-01-01','#DBEAFE','2023–24'),
       ('2025-01-01','2027-01-01','#FEF3C7','2025–26')]
for a,b,c,lab in spans:
    ax.axvspan(pd.Timestamp(a),pd.Timestamp(b),color=c,zorder=0)
    mid=pd.Timestamp(a)+(pd.Timestamp(b)-pd.Timestamp(a))/2
    ax.text(mid,0.965,lab,transform=ax.get_xaxis_transform(),ha='center',va='top',fontsize=11.5,color='#374151',bbox=dict(boxstyle='round,pad=0.25',facecolor='white',edgecolor='none',alpha=0.75))
l1,=ax.plot(dl.index,dl['logBTC'],color=INK,lw=2.2,label='log prezzo BTC (scala di sinistra)')
ax.set_ylabel('log prezzo BTC',color=INK); ax.set_ylim(5.0,12.1)
ax2=ax.twinx()
l2,=ax2.plot(dl.index,dl['BE'],color=BLUE,lw=2.0,label='breakeven decennale % (scala di destra)')
ax2.set_ylabel('breakeven decennale (%)',color=BLUE); ax2.set_ylim(0,3.4); ax2.tick_params(labelsize=12)
ax.set_title('(a) Livelli: log BTC e breakeven nel tempo, per regime',loc='left',fontweight='bold')
ax.legend(handles=[l1,l2],loc='upper left',bbox_to_anchor=(0.01,0.90),framealpha=0.95)
ax.grid(alpha=0.25)
txt=(f"Correlazione livelli, totale: {it(r_lv)}  (n={len(dl)})\n"
     f"per regime: pre-2020 {it(lv['pre-2020'])} · 2020–21 {it(lv['2020–21'])} · 2022 {it(lv['2022'])}\n"
     f"2023–24 {it(lv['2023–24'])} · 2025–26 {it(lv['2025–26'])}\n"
     "Forte nel totale, instabile: è la trappola dei livelli.")
ax.text(0.985,0.04,txt,transform=ax.transAxes,ha='right',va='bottom',fontsize=12.5,
        bbox=dict(boxstyle='round,pad=0.45',facecolor='white',edgecolor=GREY,alpha=0.96))

# (b) rolling
ax=axes[1]
ax.axhline(0,color=INK,lw=1)
ax.plot(roll_ch.index,roll_ch,color=PINK,lw=2.4,label='rendimenti log BTC vs variazioni breakeven (52 settimane)')
ax.plot(roll_lv.index,roll_lv,color=GREY,lw=2.0,ls='--',label='livello log BTC vs livello breakeven (52 settimane)')
ax.set_ylim(-0.9,1.05); ax.set_ylabel('correlazione')
ax.set_title('(b) Correlazione mobile a 52 settimane: variazioni contro livelli',loc='left',fontweight='bold')
ax.legend(loc='upper left',framealpha=0.95); ax.grid(alpha=0.25)
txt=(f"Ultima lettura: variazioni {it(roll_ch.iloc[-1])} · livelli {it(roll_lv.iloc[-1])}\n"
     f"Intervallo variazioni: {it(roll_ch.min())} / {it(roll_ch.max())} · media {it(roll_ch.mean())}\n"
     f"Intervallo livelli: {it(roll_lv.min())} / {it(roll_lv.max())} · media {it(roll_lv.mean())}")
ax.text(0.985,0.04,txt,transform=ax.transAxes,ha='right',va='bottom',fontsize=12.5,
        bbox=dict(boxstyle='round,pad=0.45',facecolor='white',edgecolor=GREY,alpha=0.96))

# (c) scatter
ax=axes[2]
ax.axhline(0,color=INK,lw=1); ax.axvline(0,color=INK,lw=1)
ax.scatter(d['dBE'],d['ret'],s=26,color=BLUE,alpha=0.5,edgecolors='none',label=f'settimane (n={len(d)})')
xs=np.array([-45,30]); ax.plot(xs,reg.intercept+reg.slope*xs,color=PINK,lw=2.6,label='retta di regressione')
ax.annotate('13 mar 2020\ncrash Covid',xy=(-41,-49.4),xytext=(-34,-38),fontsize=12,
            arrowprops=dict(arrowstyle='->',color=INK))
ax.set_xlim(-46,31); ax.set_ylim(-55,46)
ax.set_xlabel('variazione settimanale del breakeven decennale (punti base)')
ax.set_ylabel('rendimento log settimanale BTC (%)')
ax.set_title('(c) La domanda giusta: quando il breakeven si muove, BTC si muove con lui?',loc='left',fontweight='bold')
ax.legend(loc='upper right',framealpha=0.95); ax.grid(alpha=0.25)
txt=(f"Correlazione: {it(r_ch)}  (p<0,001)\n"
     f"Beta: {it(reg.slope*10)}% BTC ogni +10 pb di breakeven\n"
     f"R² = {it(reg.rvalue**2,3,sign=False)}  →  circa il 3% della varianza settimanale\n"
     f"Senza la settimana del crash: corr. {it(r_ex)}, beta {it(beta_ex)}%")
ax.text(0.015,0.97,txt,transform=ax.transAxes,ha='left',va='top',fontsize=12.5,
        bbox=dict(boxstyle='round,pad=0.45',facecolor='white',edgecolor=GREY,alpha=0.96))

for ax in axes[:2]:
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    ax.set_xlim(pd.Timestamp('2015-01-01'),pd.Timestamp('2026-12-31'))
fig.text(0.5,0.012,'Quant Markets Research · digest.quantmarketsresearch.com',ha='center',fontsize=12,color=GREY)
out=f'{BASE}/charts/chart_btc_log_breakeven.png'
fig.savefig(out,dpi=160,facecolor='white')
print(out)
print(f"changes r={r_ch:.4f} p={p_ch:.3g} beta10={reg.slope*10:.3f} R2={reg.rvalue**2:.4f} n={len(d)}")
print(f"levels r={r_lv:.4f} n={len(dl)} regimes={ {k:round(v,3) for k,v in lv.items()} }")
print(f"roll_ch last={roll_ch.iloc[-1]:.3f} mean={roll_ch.mean():.3f} range={roll_ch.min():.3f}/{roll_ch.max():.3f}")
print(f"roll_lv last={roll_lv.iloc[-1]:.3f} mean={roll_lv.mean():.3f} range={roll_lv.min():.3f}/{roll_lv.max():.3f}")
