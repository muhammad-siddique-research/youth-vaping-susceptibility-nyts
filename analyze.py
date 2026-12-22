"""Design-based NYTS analysis. Run from the directory containing this script."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import t
from extract import fetch
import hashlib
out=Path('results')
out.mkdir(exist_ok=True)
def run(y,x):
    x=x.reset_index(drop=True)
    assert len(x)=={2024:29861,2025:23630}[y]
    sex,g,ever,cur,soon,year,offer=[pd.to_numeric(x[k].str.decode('ascii'),errors='coerce').fillna(-1).to_numpy() for k in x.columns[:7]]
    if y==2025:
        assert (offer==4).sum()==15349 and (year==4).sum()==16155
    if y==2024:
        assert (offer==4).sum()==18812 and (year==4).sum()==19923
    w=x.WT_ANALYSIS.to_numpy()
    assert np.isfinite(w).all() and min(w)>0
    assert not x[['STRATUM_NUM','PSU_NUM']].isna().any().any()
    ids=pd.MultiIndex.from_frame(x[['STRATUM_NUM','PSU_NUM']])
    unit,labels=ids.factorize()
    strata=labels.get_level_values(0).to_numpy()
    groups=[np.where(strata==h)[0] for h in np.unique(strata)]
    df=len(labels)-len(groups)
    assert min(map(len,groups))>=2
    rows=[]
    def report(name,d,est,influence,null=0):
        assert abs(influence.sum())<1e-8
        totals=np.bincount(unit,weights=influence)
        se=np.sqrt(sum(len(k)*np.var(totals[k],ddof=1) for k in groups))
        z=t.ppf(.975,df)*se
        pv=2*t.sf(abs(est-null)/se,df) if name in ['H1','H2','H3'] else np.nan
        rows.append([name,int(d.sum()),est,se,est-z,est+z,pv,df])
    def ratio(name,d,v,null=0):
        wd=w*d;wd/=wd.sum()
        est=wd@v
        report(name,d,est,wd*(v-est),null)
        return est
    never=ever==2
    valid=lambda v:np.isin(v,[1,2,3,4])
    both=never&valid(year)&valid(offer)
    base=never&(year==4)
    d=base&valid(offer)
    less=offer!=4
    yes=np.isin(offer,[1,2])
    pair=d&valid(soon)
    print(y,'rows,never,valid both,firm,firm+offer,paired',len(x),never.sum(),both.sum(),base.sum(),d.sum(),pair.sum())
    print('Q32/33 or Q30/31 firm raw',sum(year==4),sum(offer==4))
    ratio('nonfirm',d,less)
    ratio('prob_no',d,offer==3)
    ratio('affirmative',d,yes)
    ratio('H1',d&less,offer==3,.5)
    ratio('HS_nonfirm',d&(g>=4)&(g<=7),less)
    ratio('MS_nonfirm',d&(g>=1)&(g<=3),less)
    ratio('lower_bound',base,less&valid(offer))
    ratio('upper_bound',base,less|~valid(offer))
    # Direct standardization, with variation in target cell shares included.
    adj=d&valid(cur)&np.isin(sex,[1,2])&np.isin(g,np.arange(1,8))
    def standard(name,target,v):
        mass=w*target;mass/=mass.sum()
        within=np.zeros(len(x));delta=np.zeros(len(x))
        for cell in np.unique((10*g+sex)[target]):
            c=target&(10*g+sex==cell)
            for sign,a in [(1,cur<=2),(-1,cur==4)]:
                sub=c&a
                assert sub.sum()>0
                h=w*sub;h/=h.sum()
                u=h@v
                delta[c]+=sign*u
                within+=sign*mass[c].sum()*h*(v-u)
        est=mass@delta
        report(name,target,est,within+mass*(delta-est))
    standard('H2',adj,less)
    standard('H2_yes',adj,yes)
    standard('H2_all_never',never&valid(offer)&valid(cur)&np.isin(sex,[1,2])&np.isin(g,np.arange(1,8)),less)
    forward=less&(soon==4); reverse=~less&(soon!=4)
    a=ratio('offer_only',pair,forward)
    b=ratio('soon_only',pair,reverse)
    assert np.isclose(a-b,ratio('H3',pair,less.astype(int)-(soon!=4)))
    ratio('H3_yes',pair,yes.astype(int)-(soon<=2))
    ratio('yes_offer_only',pair,yes&(soon>2))
    ratio('yes_soon_only',pair,(~yes)&(soon<=2))
    ratio('yes_switch',pair,yes!=(soon<=2))
    ratio('H3_prob_no',pair,(offer==3).astype(int)-(soon==3))
    ratio('both_nonfirm',pair,less&(soon!=4))
    ratio('both_firm',pair,~less&(soon==4))
    # Full table, no small raw counts released.
    table=[]
    for i in range(1,5):
        for j in range(1,5):
            m=both&(year==i)&(offer==j)
            table.append((i,j,m.sum(),w[m].sum()/w[both].sum()))
    tab=pd.DataFrame(table,columns=['next_year','offer','raw_n','weighted_share'])
    assert np.isclose(tab.weighted_share.sum(),1)
    tab.loc[tab.raw_n<10,['raw_n','weighted_share']]=np.nan
    tab.to_csv(out/f'table_{y}.csv',index=False)
    r=pd.DataFrame(rows,columns=['metric','n','estimate','se','low','high','p','df']).set_index('metric')
    ps=r.p.dropna().sort_values()
    r['holm']=(ps*np.arange(len(ps),0,-1)).cummax().clip(upper=1)
    assert np.isclose(r.loc['H3','estimate'],r.loc['H3_yes','estimate']+r.loc['H3_prob_no','estimate'])
    assert np.isclose(r.loc['nonfirm','estimate'],r.loc[['prob_no','affirmative'],'estimate'].sum())
    r.to_csv(out/f'estimates_{y}.csv')
    print(r[['n','estimate','low','high','holm']].round(5))
if __name__=='__main__':
    for y in [2024,2025]:
        data=fetch(y)
        expected=next(z.split()[0] for z in Path('hashes.txt').read_text().splitlines() if str(y)+'.zip' in z)
        if hashlib.sha256(Path(f'data/{y}.zip').read_bytes()).hexdigest()!=expected:
            raise ValueError('Archive changed. Review the new codebook and hashes before analysis.')
        run(y,data)
