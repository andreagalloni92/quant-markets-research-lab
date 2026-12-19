import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':13,'axes.titlesize':15,'figure.dpi':150})
base='../'
W=pd.read_csv(base+'data/weekly.csv',index_col=0,parse_dates=True)
R=pd.read_csv(base+'data/rolling52.csv',index_col=0,parse_dates=True)
C=pd.read_csv(base+'data/correlations.csv')
D=pd.read_csv(base+'data/merged_daily.csv',index_col=0,parse_dates=True)
L={'it':dict(roll='Correlazione mobile 52 settimane con Bitcoin',reg='Correlazione settimanale di Bitcoin per regime',sc='Bitcoin contro Nasdaq e ΔVIX (settimanale)',ctx='Livelli: Bitcoin, oro, Nasdaq (log) e VIX',gold='Oro',foot='Quant Markets Research · Fonti: Yahoo Finance'),
'en':dict(roll='52-week rolling correlation with Bitcoin',reg='Weekly Bitcoin correlation by regime',sc='Bitcoin vs Nasdaq and ΔVIX (weekly)',ctx='Levels: Bitcoin, gold, Nasdaq (log) and VIX',gold='Gold',foot='Quant Markets Research · Sources: Yahoo Finance')}
for lang,t in L.items():
 # rolling
 fig,ax=plt.subplots(figsize=(12,5.5))
 for col,c,lab in [('BTC_NASDAQ','#15171A','Nasdaq'),('BTC_GOLD','#B8860B',t['gold']),('BTC_dVIX','#F91A6C','ΔVIX')]:
  ax.plot(R.index,R[col],color=c,lw=2,label=f"BTC–{lab} ({R[col].iloc[-1]:+.2f})")
 ax.axhline(0,color='gray',lw=1); ax.set_ylim(-.65,.7); ax.legend(ncol=3,loc='upper left'); ax.grid(alpha=.3); ax.set_title(t['roll']); fig.text(.01,.01,t['foot'],fontsize=9,color='gray'); fig.tight_layout(rect=[0,.04,1,1]); fig.savefig(f"{base}charts/chart_rolling_{lang}.png"); plt.close()
 # regime bars
 regs=['pre2020','2020-21','2022','2023-24','2025-26','weekly']; labels=['pre-2020','2020–21','2022','2023–24','2025–26','2015–26']
 fig,ax=plt.subplots(figsize=(12,5.5)); x=np.arange(len(regs)); w=.25
 for i,(b,c,lab) in enumerate([('NASDAQ','#15171A','Nasdaq'),('GOLD','#B8860B',t['gold']),('dVIX','#F91A6C','ΔVIX')]):
  vals=[C[(C['sample']==r)&(C.a=='BTC')&(C.b==b)]['corr'].iloc[0] for r in regs]
  bars=ax.bar(x+(i-1)*w,vals,w,color=c,label=lab)
  for bar,v in zip(bars,vals): ax.text(bar.get_x()+bar.get_width()/2,v+(.015 if v>=0 else -.035),f"{v:+.2f}",ha='center',fontsize=10)
 ax.axhline(0,color='gray'); ax.set_xticks(x,labels); ax.set_ylim(-.55,.55); ax.legend(ncol=3); ax.grid(axis='y',alpha=.3); ax.set_title(t['reg']); fig.text(.01,.01,t['foot'],fontsize=9,color='gray'); fig.tight_layout(rect=[0,.04,1,1]); fig.savefig(f"{base}charts/chart_regime_{lang}.png"); plt.close()
 # scatter 2 panels
 fig,axs=plt.subplots(1,2,figsize=(12,5.5),sharey=True)
 for ax,col,lab in [(axs[0],'NASDAQ','Nasdaq %'),(axs[1],'dVIX','ΔVIX (pts)')]:
  ax.scatter(W[col]* (100 if col=='NASDAQ' else 1),W.BTC*100,s=14,alpha=.5,color='#15171A')
  z=np.polyfit(W[col]*(100 if col=='NASDAQ' else 1),W.BTC*100,1); xs=np.linspace(ax.get_xlim()[0],ax.get_xlim()[1],10); ax.plot(xs,np.polyval(z,xs),color='#F91A6C',lw=2)
  ax.axhline(0,color='gray',lw=.8); ax.axvline(0,color='gray',lw=.8); ax.set_xlabel(lab); ax.grid(alpha=.3)
 axs[0].set_ylabel('BTC %'); fig.suptitle(t['sc'],fontsize=15); fig.text(.01,.01,t['foot'],fontsize=9,color='gray'); fig.tight_layout(rect=[0,.04,1,.94]); fig.savefig(f"{base}charts/chart_scatter_{lang}.png"); plt.close()
 # context normalized log rebased + VIX panel
 fig,axs=plt.subplots(2,1,figsize=(12,7),sharex=True,gridspec_kw={'height_ratios':[2,1]})
 for col,c,lab in [('BTC','#F91A6C','Bitcoin'),('GOLD','#B8860B',t['gold']),('NASDAQ','#15171A','Nasdaq')]:
  s=D[col].dropna(); axs[0].plot(s.index,s/s.iloc[0]*100,color=c,lw=1.8,label=lab)
 axs[0].set_yscale('log'); axs[0].legend(ncol=3); axs[0].grid(alpha=.3,which='both'); axs[0].set_title(t['ctx'])
 axs[1].plot(D.index,D.VIX,color='#555555',lw=1.4); axs[1].set_ylabel('VIX'); axs[1].grid(alpha=.3)
 fig.text(.01,.01,t['foot'],fontsize=9,color='gray'); fig.tight_layout(rect=[0,.03,1,1]); fig.savefig(f"{base}charts/chart_context_{lang}.png"); plt.close()
print('done')
