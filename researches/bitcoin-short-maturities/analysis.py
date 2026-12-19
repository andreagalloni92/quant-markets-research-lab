import pandas as pd, numpy as np, os
from scipy import stats
BASE=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.join(BASE,'data')
# Starts from included CSVs (no downloads). merged_daily.csv: BTC (Yahoo) + Treasury par yields.
df=pd.read_csv(f'{DATA}/merged_daily.csv',index_col=0,parse_dates=True)
print('latest'); print(df.dropna(subset=['NOM5']).tail(3).round(3).to_string())
Y=['NOM2','NOM5','REAL5','BE5','NOM10','REAL10','BE10','FWD5Y5Y_BE']
def frame(rule):
    f=df.resample(rule).last()
    f['BTC_ret']=np.log(f.BTC).diff()*100
    for c in Y: f['d_'+c]=f[c].diff()*100
    return f
weekly=frame('W-FRI'); wed=frame('W-WED'); monthly=frame('M')
daily=df.copy(); daily['BTC_ret']=np.log(daily.BTC).diff()*100
for c in Y: daily['d_'+c]=daily[c].diff()*100
weekly.to_csv(f'{DATA}/weekly.csv'); wed.to_csv(f'{DATA}/weekly_wed.csv'); monthly.to_csv(f'{DATA}/monthly.csv')

def ols_nw(X,y,lag=4):
    X=np.column_stack([np.ones(len(y)),X]); XtX_inv=np.linalg.inv(X.T@X)
    beta=XtX_inv@(X.T@y); resid=y-X@beta
    # Newey-West meat
    S=np.zeros((X.shape[1],X.shape[1]))
    for t in range(len(y)):
        S+=resid[t]**2*np.outer(X[t],X[t])
    for l in range(1,lag+1):
        w=1-l/(lag+1)
        for t in range(l,len(y)):
            S+=w*resid[t]*resid[t-l]*(np.outer(X[t],X[t-l])+np.outer(X[t-l],X[t]))
    cov=XtX_inv@S@XtX_inv; se=np.sqrt(np.diag(cov))
    yhat=X@beta; r2=1-((y-yhat)**2).sum()/((y-y.mean())**2).sum()
    p=2*(1-stats.t.cdf(np.abs(beta/se),len(y)-X.shape[1]))
    return beta,se,p,r2

def stat(f,c):
    s=f[['BTC_ret','d_'+c]].dropna(); x=s['d_'+c].values; y=s.BTC_ret.values
    r,p=stats.pearsonr(x,y); beta,se,pnw,r2=ols_nw(x.reshape(-1,1),y)
    return dict(n=len(s),corr=r,p=p,beta10=beta[1]*10,p_nw=pnw[1],r2=r2)

regimes={'pre-2020':('2015-01-01','2019-12-31'),'2020-21':('2020-01-01','2021-12-31'),'2022':('2022-01-01','2022-12-31'),'2023-24':('2023-01-01','2024-12-31'),'2025-26':('2025-01-01','2026-12-31'),'full':('2015-01-01','2026-12-31')}
rows=[]
for freq,f in [('weekly',weekly),('wed',wed),('daily',daily),('monthly',monthly)]:
    for rn,(a,b) in regimes.items():
        if freq!='weekly' and rn!='full': continue
        for c in Y: rows.append(dict(freq=freq,regime=rn,series=c,**stat(f.loc[a:b],c)))
res=pd.DataFrame(rows); res.to_csv(f'{DATA}/results.csv',index=False)
pd.set_option('display.width',200)
print('\nWEEKLY full'); print(res[(res.freq=='weekly')&(res.regime=='full')].round(4).to_string(index=False))
print('\nWEEKLY corr by regime'); print(res[res.freq=='weekly'].pivot(index='series',columns='regime',values='corr').round(3).to_string())
print('\nWEEKLY beta10 by regime'); print(res[res.freq=='weekly'].pivot(index='series',columns='regime',values='beta10').round(2).to_string())
print('\nOTHER FREQ full'); print(res[res.freq!='weekly'].round(4).to_string(index=False))
# joint regressions 5Y and 10Y and horse race
for name,cols in [('5Y joint',['REAL5','BE5']),('10Y joint',['REAL10','BE10']),('BE5+BE10',['BE5','BE10']),('REAL5+BE5+BE10',['REAL5','BE5','BE10']),('all',['REAL5','BE5','REAL10','BE10'])]:
    s=weekly[['BTC_ret']+['d_'+c for c in cols]].dropna()
    beta,se,p,r2=ols_nw(s[['d_'+c for c in cols]].values,s.BTC_ret.values)
    print(name,'n',len(s),'beta10',np.round(beta[1:]*10,3),'pNW',np.round(p[1:],4),'R2',round(r2,4))
# Covid exclusion
w2=weekly.drop(index=[pd.Timestamp('2020-03-13')],errors='ignore')
print('\nexcl Covid week 2020-03-13')
for c in Y: print(c,{k:round(v,4) if isinstance(v,float) else v for k,v in stat(w2,c).items()})
# Smales conditional: BE level <2 vs >=2 (lagged level), 5Y vs 10Y
for c in ['BE5','BE10']:
    f=weekly.copy(); f['lvl']=f[c].shift(1)
    for lab,sub in [('<2',f[f.lvl<2]),('>=2',f[f.lvl>=2])]:
        print('Smales cond',c,lab,{k:round(v,4) if isinstance(v,float) else v for k,v in stat(sub,c).items()})
# rolling
roll=pd.DataFrame(index=weekly.index)
for c in ['NOM5','REAL5','BE5','NOM10','REAL10','BE10','NOM2']:
    roll[c]=weekly.BTC_ret.rolling(52).corr(weekly['d_'+c])
roll.to_csv(f'{DATA}/rolling52.csv')
print('\nrolling latest'); print(roll.dropna().tail(1).round(3).to_string()); print('rolling means'); print(roll.mean().round(3).to_string())
# spread 5-10 BE diff
weekly['d_BE_spread_5_10']=weekly.d_BE5-weekly.d_BE10
print('BE5-BE10 change corr',stat(weekly.rename(columns={'d_BE_spread_5_10':'d_X'}),'X'))
print('corr dBE5 dBE10',weekly.d_BE5.corr(weekly.d_BE10),'corr dREAL5 dREAL10',weekly.d_REAL5.corr(weekly.d_REAL10),'corr dNOM2 dNOM5 dNOM10')
print(weekly[['d_NOM2','d_NOM5','d_NOM10']].corr().round(3).to_string())
