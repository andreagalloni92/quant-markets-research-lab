"""Charts for the bitcoin-bond-yields research.

Starts from the CSV files shipped in data/ (no downloads) and writes
PNG charts to charts/. Run from this directory:  python3 charts.py
"""
from pathlib import Path

import pandas as pd, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy import stats
BASE=Path(__file__).resolve().parent
DATA=BASE/'data'
CHARTS=BASE/'charts'
CHARTS.mkdir(exist_ok=True)
plt.rcParams.update({'font.size':15,'axes.titlesize':19,'axes.labelsize':16,
 'xtick.labelsize':13,'ytick.labelsize':13,'legend.fontsize':13,'figure.facecolor':'white'})
PINK='#F91A6C'; INK='#15171A'; GREY='#6b7280'; BLUE='#2563eb'; GREEN='#0f7b3d'; RED='#c81e1e'
FOOT='Quant Markets Research · digest.quantmarketsresearch.com'
weekly=pd.read_csv(DATA/'weekly.csv',index_col=0,parse_dates=True)
monthly=pd.read_csv(DATA/'monthly.csv',index_col=0,parse_dates=True)
corr=pd.read_csv(DATA/'correlations.csv')
roll=pd.read_csv(DATA/'rolling_corr.csv',index_col=0,parse_dates=True)
df=pd.read_csv(DATA/'merged_daily.csv',index_col=0,parse_dates=True)

def finish(fig,path):
    fig.text(0.99,0.01,FOOT,ha='right',fontsize=11,color=GREY)
    fig.tight_layout(rect=[0,0.03,1,0.97]); fig.savefig(path,dpi=150); plt.close(fig); print(path)

# extra stats print
# multivariate weekly BTC ~ dDFII10 + dT10YIE
d=weekly[['BTC_ret','d_DFII10','d_T10YIE']].dropna()
X=np.column_stack([np.ones(len(d)),d['d_DFII10'],d['d_T10YIE']]); y=d['BTC_ret'].values
beta,res,_,_=np.linalg.lstsq(X,y,rcond=None)
yhat=X@beta; ss=1-((y-yhat)**2).sum()/((y-y.mean())**2).sum()
cov=np.linalg.inv(X.T@X)*((y-yhat)**2).sum()/(len(y)-3); se=np.sqrt(np.diag(cov))
print('MULTI full n',len(d),'beta real/10bp',round(beta[1]*10,2),'t',round(beta[1]/se[1],2),
      'beta BE/10bp',round(beta[2]*10,2),'t',round(beta[2]/se[2],2),'R2',round(ss,3))
for label,(a,b) in {'2020-21':('2020','2021-12-31'),'2022':('2022','2022-12-31'),
                    '2023-24':('2023','2024-12-31'),'2025-26':('2025','2026-12-19')}.items():
    dd=d.loc[a:b]; X=np.column_stack([np.ones(len(dd)),dd['d_DFII10'],dd['d_T10YIE']]); y=dd['BTC_ret'].values
    beta,_,_,_=np.linalg.lstsq(X,y,rcond=None); yhat=X@beta
    ss=1-((y-yhat)**2).sum()/((y-y.mean())**2).sum()
    print('MULTI',label,'n',len(dd),'real/10bp',round(beta[1]*10,2),'BE/10bp',round(beta[2]*10,2),'R2',round(ss,3))
# controls weekly corr BTC vs DXY ret, VIX change, Nasdaq ret
weekly['d_VIX']=weekly['VIX'].diff()
for c in ['DXY_ret','NASDAQ_ret','GOLD_ret','d_VIX']:
    dd=weekly[['BTC_ret',c]].dropna(); r,p=stats.pearsonr(dd['BTC_ret'],dd[c])
    print('BTC weekly corr',c,round(r,3),'n',len(dd),'p',round(p,4))
# ETH regime weekly vs real/BE
print(corr[(corr.freq=='weekly')&(corr.asset=='ETH')&(corr.yield_.isin(['DFII10','T10YIE','DGS10']))]
      .pivot(index='yield_',columns='regime',values='corr').round(3))
# rolling latest non-nan
print('rolling latest',roll.dropna().tail(2).round(3))
print('roll52 BE weekly corr full check')
weekly['roll52_BE']=weekly['BTC_ret'].rolling(52).corr(weekly['d_T10YIE'])
print(weekly['roll52_BE'].describe().round(3), 'latest',weekly['roll52_BE'].dropna().iloc[-1].round(3))

# Chart 1 rolling correlations 2 panels
fig,axes=plt.subplots(2,1,figsize=(14,10),sharex=True)
ax=axes[0]
ax.plot(roll.index,roll['roll52_DGS10'],color=INK,lw=2.2,label='vs Δ nominal 10Y')
ax.plot(roll.index,roll['roll52_DFII10'],color=RED,lw=2.2,label='vs Δ real 10Y')
ax.plot(weekly.index,weekly['roll52_BE'],color=PINK,lw=2.2,label='vs Δ breakeven 10Y')
ax.axhline(0,color=GREY,lw=1)
for yr in [2020,2022,2023,2025]: ax.axvline(pd.Timestamp(f'{yr}-01-01'),color='#d9dce1',lw=1)
ax.set_title('BTC weekly returns vs yield changes — rolling 52-week correlation',loc='left',fontweight='bold')
ax.set_ylabel('correlation'); ax.legend(frameon=False,ncol=3,loc='upper left'); ax.grid(axis='y',alpha=.25)
ax.text(0.01,0.06,'Nominal ≈ 0 on average (mean +0.03): real-yield and breakeven effects cancel.\nBreakeven correlation is the persistent positive one.',
        transform=ax.transAxes,fontsize=13,bbox=dict(boxstyle='square,pad=0.5',fc='white',ec=GREY))
ax=axes[1]
ax2=ax.twinx()
ax.plot(df.index,np.log(df['BTC']),color=PINK,lw=2,label='log BTC')
ax2.plot(df.index,df['DFII10'],color=INK,lw=1.8,label='real 10Y %')
ax2.plot(df.index,df['DGS10'],color=GREY,lw=1.4,label='nominal 10Y %')
ax.set_title('Context: log BTC price and US 10Y yields (levels)',loc='left',fontweight='bold')
ax.set_ylabel('log BTC (USD)'); ax2.set_ylabel('yield %'); ax.grid(axis='y',alpha=.25)
h1,l1=ax.get_legend_handles_labels(); h2,l2=ax2.get_legend_handles_labels()
ax.legend(h1+h2,l1+l2,frameon=False,ncol=3,loc='upper left')
finish(fig,CHARTS/'chart1_rolling_correlations.png')

# Chart 2 regime bars decomposition
regimes=['pre-2020','2020-21 easing','2022 tightening','2023-24','2025-26','full 2015-26']
labels=['pre-2020','2020–21\neasing','2022\ntightening','2023–24','2025–26','full\n2015–26']
fig,axes=plt.subplots(2,1,figsize=(14,10))
ax=axes[0]; x=np.arange(len(regimes)); w=0.26
for i,(y,c,lab) in enumerate([('DGS10',INK,'Δ nominal 10Y'),('DFII10',RED,'Δ real 10Y'),('T10YIE',PINK,'Δ breakeven')]):
    vals=[corr[(corr.freq=='weekly')&(corr.asset=='BTC')&(corr.yield_==y)&(corr.regime==r)]['corr'].iloc[0] for r in regimes]
    bars=ax.bar(x+(i-1)*w,vals,w,color=c,label=lab)
    for b,v in zip(bars,vals): ax.text(b.get_x()+b.get_width()/2,v+(0.015 if v>=0 else -0.045),f'{v:+.2f}',ha='center',fontsize=11)
ax.axhline(0,color=GREY); ax.set_xticks(x); ax.set_xticklabels(labels)
ax.set_title('BTC weekly correlation with yield changes, by regime',loc='left',fontweight='bold')
ax.set_ylabel('correlation'); ax.legend(frameon=False,ncol=3); ax.grid(axis='y',alpha=.25); ax.set_ylim(-0.42,0.5)
ax=axes[1]
assets=['BTC','ETH','NASDAQ','GOLD']; x=np.arange(len(assets)); w=0.36
for i,(y,c,lab) in enumerate([('DGS10',INK,'Δ nominal 10Y'),('DFII10',RED,'Δ real 10Y')]):
    vals=[corr[(corr.freq=='weekly')&(corr.asset==a)&(corr.yield_==y)&(corr.regime=='full 2015-26')]['corr'].iloc[0] for a in assets]
    bars=ax.bar(x+(i-0.5)*w,vals,w,color=c,label=lab)
    for b,v in zip(bars,vals): ax.text(b.get_x()+b.get_width()/2,v+(0.012 if v>=0 else -0.04),f'{v:+.2f}',ha='center',fontsize=12)
ax.axhline(0,color=GREY); ax.set_xticks(x); ax.set_xticklabels(['Bitcoin','Ethereum','Nasdaq','Gold'])
ax.set_title('Rate sensitivity compared (weekly, full sample): gold >> crypto ≈ Nasdaq',loc='left',fontweight='bold')
ax.set_ylabel('correlation'); ax.legend(frameon=False); ax.grid(axis='y',alpha=.25); ax.set_ylim(-0.48,0.22)
finish(fig,CHARTS/'chart2_regime_correlations.png')

# Chart 3 scatter weekly BTC vs real and breakeven
fig,axes=plt.subplots(2,1,figsize=(14,10))
for ax,col,color,title in [(axes[0],'d_DFII10',RED,'Δ real 10Y yield (bp/week)'),
                           (axes[1],'d_T10YIE',PINK,'Δ breakeven inflation (bp/week)')]:
    d=weekly[[col,'BTC_ret']].dropna()
    ax.scatter(d[col],d['BTC_ret'],s=16,color=color,alpha=.45,edgecolors='none')
    sl,ic,r,p,se=stats.linregress(d[col],d['BTC_ret'])
    xs=np.array([d[col].quantile(.01),d[col].quantile(.99)])
    ax.plot(xs,ic+sl*xs,color=INK,lw=2.5)
    ax.axhline(0,color=GREY,lw=1); ax.axvline(0,color=GREY,lw=1)
    ax.set_xlabel(title); ax.set_ylabel('BTC weekly log return %'); ax.grid(alpha=.25); ax.set_ylim(-40,48)
    ax.set_title(f'BTC vs {title.split(" (")[0]} — beta {sl*10:+.2f}% per +10bp, R²={r**2:.3f}',
                 loc='left',fontweight='bold')
finish(fig,CHARTS/'chart3_scatter_decomposition.png')

# Chart 4 global monthly + yearly counter-evidence
g=pd.read_csv(DATA/'global_monthly.csv')
fig,axes=plt.subplots(2,1,figsize=(14,10))
ax=axes[0]
countries=['UST10','Bund','Gilt','JGB']; x=np.arange(len(countries)); w=0.36
for i,(reg,c,lab) in enumerate([('full 2015-26',INK,'full sample'),('2022 tightening',RED,'2022')]):
    vals=[g[(g.country==ct)&(g.regime==reg)]['corr'].iloc[0] for ct in countries]
    bars=ax.bar(x+(i-0.5)*w,vals,w,color=c,label=lab)
    for b,v in zip(bars,vals): ax.text(b.get_x()+b.get_width()/2,v+(0.012 if v>=0 else -0.045),f'{v:+.2f}',ha='center',fontsize=12)
ax.axhline(0,color=GREY); ax.set_xticks(x); ax.set_xticklabels(['US 10Y','Bund 10Y','Gilt 10Y','JGB 10Y'])
ax.set_title('BTC monthly returns vs global 10Y yield changes (Italy: FRED unavailable)',loc='left',fontweight='bold')
ax.set_ylabel('correlation'); ax.legend(frameon=False); ax.grid(axis='y',alpha=.25); ax.set_ylim(-0.45,0.25)
ax=axes[1]
years=list(range(2016,2027)); btc=[]; dy=[]
for yr in years:
    sub=df.loc[str(yr)]; b=sub['BTC'].dropna(); y=sub['DGS10'].dropna()
    btc.append((b.iloc[-1]/b.iloc[0]-1)*100); dy.append((y.iloc[-1]-y.iloc[0])*100)
colors=[GREEN if v>=0 else RED for v in btc]
bars=ax.bar([str(y) for y in years],btc,color=colors)
for b,v,dv in zip(bars,btc,dy):
    ax.text(b.get_x()+b.get_width()/2,v+(30 if v>=0 else -70),f'{v:+.0f}%\nΔ10Y {dv:+.0f}bp',ha='center',fontsize=11)
ax.axhline(0,color=GREY); ax.set_ylabel('BTC calendar-year return %')
ax.set_title('Counter-evidence by year: BTC often rose with rising yields (2016, 2021, 2023, 2024)',loc='left',fontweight='bold')
ax.grid(axis='y',alpha=.25); ax.set_ylim(-260,1500)
finish(fig,CHARTS/'chart4_global_and_years.png')
# Chart 5 market capitalisation: level, drawdown, supply
mc=pd.read_csv(DATA/'marketcap.csv',index_col=0,parse_dates=True)
cap=mc['market_cap_usd']/1e12  # $tn
dd=(mc['market_cap_usd']/mc['market_cap_usd'].cummax()-1)*100
supply_m=mc['circulating_supply_btc']/1e6
supply_growth=mc['circulating_supply_btc'].pct_change(365)*100
peak_date=cap.idxmax(); trough22=cap.loc['2022'].idxmin()
fig,axes=plt.subplots(3,1,figsize=(14,14),sharex=True)
ax=axes[0]
ax.plot(cap.index,cap,color=PINK,lw=2.4)
ax.fill_between(cap.index,cap,color=PINK,alpha=.10)
ax.scatter([peak_date,cap.index[-1]],[cap.max(),cap.iloc[-1]],color=INK,zorder=5,s=45)
ax.annotate(f'peak \${cap.max():.2f}tn\n{peak_date.date()}',xy=(peak_date,cap.max()),
            xytext=(-215,-58),textcoords='offset points',fontsize=13,
            arrowprops=dict(arrowstyle='-',color=GREY))
ax.annotate(f'19 Dec 2026\n\${cap.iloc[-1]:.3f}tn',xy=(cap.index[-1],cap.iloc[-1]),
            xytext=(-150,-52),textcoords='offset points',fontsize=13,
            arrowprops=dict(arrowstyle='-',color=GREY))
ax.set_title('Bitcoin market capitalisation (price x circulating supply)',loc='left',fontweight='bold')
ax.set_ylabel('\$ trillion'); ax.grid(axis='y',alpha=.25); ax.set_ylim(0,2.75)
ax.text(0.01,0.96,'2021 peak \$1.27tn (8 Nov 2021)  ·  2022 trough \$0.30tn (21 Nov 2022)\nFirst \$1tn: 19 Feb 2021  ·  first \$2tn: 8 Dec 2024  ·  never reached \$2.5tn',
        transform=ax.transAxes,va='top',fontsize=13,
        bbox=dict(boxstyle='square,pad=0.5',fc='white',ec=GREY))
ax=axes[1]
ax.plot(dd.index,dd,color=RED,lw=2.2)
ax.fill_between(dd.index,dd,color=RED,alpha=.10)
ax.axhline(0,color=GREY,lw=1)
for d,lab,off in [(trough22,'2022 trough -76.2%\nvs Nov-2021 peak',(-185,32)),
                  (dd.loc['2026'].idxmin(),'Dec 2026 trough -65.2%',(-230,28))]:
    ax.scatter([d],[dd.loc[d]],color=INK,zorder=5,s=40)
    ax.annotate(lab,xy=(d,dd.loc[d]),xytext=off,textcoords='offset points',fontsize=13,
                arrowprops=dict(arrowstyle='-',color=GREY))
ax.set_title('Drawdown from prior all-time market-cap peak',loc='left',fontweight='bold')
ax.set_ylabel('% below peak'); ax.grid(axis='y',alpha=.25); ax.set_ylim(-88,8)
ax.text(0.01,0.06,'Current drawdown -61.8% from Oct-2025 peak.\n2022 calendar -64.7%; 2026 YTD -46.4%.\nSupply growth cushions price by <1pp.',
        transform=ax.transAxes,va='bottom',fontsize=13,
        bbox=dict(boxstyle='square,pad=0.5',fc='white',ec=GREY))
ax=axes[2]
ax.plot(supply_m.index,supply_m,color=INK,lw=2.4,label='circulating supply (m BTC)')
ax.set_ylabel('million BTC'); ax.grid(axis='y',alpha=.25); ax.set_ylim(12.5,21.2)
ax2=ax.twinx()
ax2.plot(supply_growth.index,supply_growth,color=BLUE,lw=2,label='supply growth, % y/y')
ax2.set_ylabel('% y/y'); ax2.set_ylim(0,11.5)
ax.set_title('Circulating supply (13.68m to 20.13m BTC) and issuance growth',
             loc='left',fontweight='bold')
h1,l1=ax.get_legend_handles_labels(); h2,l2=ax2.get_legend_handles_labels()
ax.legend(h1+h2,l1+l2,frameon=False,loc='upper left',bbox_to_anchor=(0.30,1.0))
ax.text(0.99,0.06,'Issuance now <1%/yr. Weekly market-cap returns\nmirror price (corr 0.99998; supply ~+0.06pp/week).',
        transform=ax.transAxes,ha='right',va='bottom',fontsize=13,
        bbox=dict(boxstyle='square,pad=0.5',fc='white',ec=GREY))
finish(fig,CHARTS/'chart5_market_cap.png')
print('charts done')
