import pandas as pd, numpy as np, itertools, json
from scipy import stats

class _M:
 def __init__(s,X,y):
  s.params=np.linalg.lstsq(X,y,rcond=None)[0]; s.resid=y-X@s.params; s.nobs=len(y)
  ss=1-(s.resid**2).sum()/((y-y.mean())**2).sum(); s.rsquared=ss; s.rsquared_adj=1-(1-ss)*(len(y)-1)/(len(y)-X.shape[1])
  XtXi=np.linalg.inv(X.T@X); u=s.resid; meat=X.T@((u**2)[:,None]*X)
  for L in range(1,5):
   w=1-L/5; G=X[L:].T@((u[L:]*u[:-L])[:,None]*X[:-L]); meat+=w*(G+G.T)
  cov=XtXi@meat@XtXi; se=np.sqrt(np.diag(cov)); s.tvalues=s.params/se
  from scipy import stats as _st; s.pvalues=2*_st.t.sf(np.abs(s.tvalues),len(y)-X.shape[1])
class sm:
 @staticmethod
 def add_constant(df):
  import pandas as pd; return np.column_stack([np.ones(len(df)),df.values if hasattr(df,'values') else df])
 class OLS:
  def __init__(s,y,X): s.y=np.asarray(y,float); s.X=np.asarray(X,float)
  def fit(s,**k):
   m=_M(s.X,s.y)
   # wrap params as Series-like via pandas if X from df: handled in reg by labels
   return m

d=pd.read_csv('data/merged_daily.csv',index_col=0,parse_dates=True)
cols=['BTC','GOLD','NASDAQ','VIX']
d=d[cols].copy()
def build(freq_anchor):
    # resample W-FRI / W-WED last obs; monthly ME
    r=d.resample(freq_anchor).last()
    out=pd.DataFrame(index=r.index)
    for c in ['BTC','GOLD','NASDAQ']: out[c]=np.log(r[c]/r[c].shift(1))
    out['dVIX']=r['VIX'].diff(); out['dlogVIX']=np.log(r['VIX']/r['VIX'].shift(1))
    out['VIXlvl']=r['VIX']
    return out.dropna()
W=build('W-FRI'); Wd=build('W-WED'); M=build('M')
# daily: business days, returns where all present
dd=d.dropna()
D=pd.DataFrame(index=dd.index)
for c in ['BTC','GOLD','NASDAQ']: D[c]=np.log(dd[c]/dd[c].shift(1))
D['dVIX']=dd['VIX'].diff(); D['dlogVIX']=np.log(dd['VIX']/dd['VIX'].shift(1)); D=D.dropna()
W.to_csv('data/weekly.csv')
D.to_csv('data/daily.csv')
M.to_csv('data/monthly.csv')
d.to_csv('data/merged_daily.csv')
vars_=['BTC','GOLD','NASDAQ','dVIX','dlogVIX']
def corr_table(df,label):
    rows=[]
    for a,b in itertools.combinations(vars_,2):
        x=df[[a,b]].dropna(); r,p=stats.pearsonr(x[a],x[b]); rs,_=stats.spearmanr(x[a],x[b])
        rows.append(dict(sample=label,a=a,b=b,n=len(x),corr=r,p=p,spearman=rs))
    return rows
rows=corr_table(W,'weekly')+corr_table(D,'daily')+corr_table(M,'monthly')+corr_table(Wd,'weekly_wed')
regimes={'pre2020':('2015','2019-12-31'),'2020-21':('2020','2021-12-31'),'2022':('2022','2022-12-31'),'2023-24':('2023','2024-12-31'),'2025-26':('2025','2026-12-31')}
for k,(s,e) in regimes.items(): rows+=corr_table(W.loc[s:e],k)
# covid excl week ending 2020-03-13
rows+=corr_table(W.drop(index=pd.Timestamp('2020-03-13'),errors='ignore'),'weekly_no_covid')
res=pd.DataFrame(rows); res.to_csv('data/correlations.csv',index=False)
print(res[res['sample'].isin(['weekly','daily','monthly'])].round(3).to_string())
print("\nREGIMES BTC pairs"); print(res[res['a']=='BTC'].pivot_table(index='sample',columns='b',values='corr').round(3).to_string())
# betas univariate + joint NW
def reg(df,y,xs,label):
    X=sm.add_constant(df[xs]); m=sm.OLS(df[y],X).fit(cov_type='HAC',cov_kwds={'maxlags':4})
    print(f"\n{label} n={int(m.nobs)} R2={m.rsquared:.3f} adj={m.rsquared_adj:.3f}")
    print(pd.DataFrame({'coef':m.params,'t':m.tvalues,'p':m.pvalues},index=['const']+xs).round(4).to_string())
    return m
for x in ['GOLD','NASDAQ','dVIX','dlogVIX']: reg(W,'BTC',[x],f'BTC~{x}')
reg(W,'BTC',['NASDAQ','GOLD','dVIX'],'JOINT')
reg(W,'BTC',['NASDAQ','GOLD'],'BTC~NDX+GOLD')
reg(W,'BTC',['NASDAQ','dVIX'],'BTC~NDX+dVIX')
for k,(s,e) in regimes.items(): reg(W.loc[s:e],'BTC',['NASDAQ','GOLD','dVIX'],f'JOINT {k}')
# partial correlations
def partial(df,x,y,zs):
    rx=sm.OLS(df[x],sm.add_constant(df[zs])).fit().resid; ry=sm.OLS(df[y],sm.add_constant(df[zs])).fit().resid
    return stats.pearsonr(rx,ry)
for x,zs in [('NASDAQ',['GOLD','dVIX']),('GOLD',['NASDAQ','dVIX']),('dVIX',['NASDAQ','GOLD'])]:
    print('partial BTC',x,partial(W,'BTC',x,zs))
# rolling
roll=pd.DataFrame({f'{a}_{b}':W[a].rolling(52).corr(W[b]) for a,b in [('BTC','NASDAQ'),('BTC','GOLD'),('BTC','dVIX'),('GOLD','NASDAQ'),('NASDAQ','dVIX'),('GOLD','dVIX')]})
roll.to_csv('data/rolling52.csv')
print('\nROLL latest'); print(roll.tail(1).round(3).to_string()); print(roll.describe().loc[['mean','min','max']].round(3).to_string())
# conditional
print('\nVIX spike weeks dVIX>5:',len(W[W.dVIX>5]),'BTC mean',W[W.dVIX>5].BTC.mean(),'median',W[W.dVIX>5].BTC.median(),'gold mean',W[W.dVIX>5].GOLD.mean(),'ndx',W[W.dVIX>5].NASDAQ.mean())
print('VIX fall <-3:',len(W[W.dVIX<-3]),W[W.dVIX<-3][['BTC','GOLD','NASDAQ']].mean().to_dict())
print('BTC down weeks corr gold/ndx/dvix', W[W.BTC<0][vars_].corr().loc['BTC'].round(3).to_dict(), len(W[W.BTC<0]))
print('BTC up weeks', W[W.BTC>0][vars_].corr().loc['BTC'].round(3).to_dict(), len(W[W.BTC>0]))
# tail: worst decile Nasdaq weeks
q=W.NASDAQ.quantile(.1); tail=W[W.NASDAQ<=q]
print('NDX worst decile n',len(tail),'BTC mean/med',tail.BTC.mean(),tail.BTC.median(),'gold mean',tail.GOLD.mean(),'corr BTC-NDX in tail',tail.BTC.corr(tail.NASDAQ),'BTC-gold',tail.BTC.corr(tail.GOLD))
q9=W.NASDAQ.quantile(.9); top=W[W.NASDAQ>=q9]; print('NDX best decile BTC mean',top.BTC.mean(),'gold',top.GOLD.mean())
# Baur-Lucey: corr BTC vs NDX in extreme NDX quantiles daily
for qq in [.01,.05,.1]:
    thr=D.NASDAQ.quantile(qq); sub=D[D.NASDAQ<=thr]; print(f'daily NDX q{qq} n={len(sub)} corr BTC {sub.BTC.corr(sub.NASDAQ):.3f} gold {sub.GOLD.corr(sub.NASDAQ):.3f} BTC mean {sub.BTC.mean():.4f} gold mean {sub.GOLD.mean():.4f}')
# levels trap
lv=d.resample('W-FRI').last(); lv['lnBTC']=np.log(lv.BTC); lv['lnGOLD']=np.log(lv.GOLD); lv['lnNDX']=np.log(lv.NASDAQ)
for a,b in [('lnBTC','lnGOLD'),('lnBTC','lnNDX'),('lnBTC','VIX')]:
    print('LEVELS',a,b,round(lv[a].corr(lv[b]),3), {k:round(lv.loc[s:e,a].corr(lv.loc[s:e,b]),3) for k,(s,e) in regimes.items()})
# vol annualized weekly
print('ann vol %', (W[['BTC','GOLD','NASDAQ']].std()*np.sqrt(52)*100).round(1).to_dict())
print('weekly n',len(W),W.index.min(),W.index.max())
