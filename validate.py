"""Independent weighted ratio and survey SE check via delete-one-PSU replicates."""
from analyze import fetch,np,pd
for y in (2024,2025):
    d=fetch(y)
    obs=pd.read_csv(f'results/estimates_{y}.csv',index_col=0)
    e,c,s,n,o=(['Q6','Q30','Q31','Q32','Q33'] if y==2024 else ['Q5','Q28','Q29','Q30','Q31'])
    valid=[b'1',b'2',b'3',b'4']
    keep=d[e].eq(b'2') & d[n].eq(b'4') & d[o].isin(valid)
    pair=keep & d[s].isin(valid)
    w=d.WT_ANALYSIS
    other=d[o].ne(b'4')
    numerator=w*pair*(d[s].eq(b'4').astype(int)-d[o].eq(b'4').astype(int))
    den=w*pair
    h=numerator.sum()/den.sum()
    assert np.isclose(h,obs.loc['H3','estimate'])
    assert np.isclose(w[keep & other].sum()/w[keep].sum(),obs.loc['nonfirm','estimate'])
    assert np.isclose(w[keep & d[o].eq(b'3')].sum()/w[keep & other].sum(),obs.loc['H1','estimate'])
    var=0
    for _,a in pd.DataFrame({'num':numerator,'den':den,'h':d.STRATUM_NUM,'u':d.PSU_NUM}).groupby('h'):
        z=a.groupby('u')[['num','den']].sum()
        m=len(z)
        re=(z.sum()-z*m)/(m-1)
        est=(numerator.sum()+re.num)/(den.sum()+re.den)
        var+=(m-1)*est.var(ddof=0)
    print(y,'paired SE, Taylor and stratified jackknife',obs.loc['H3','se'],var**.5)
    assert abs(var**.5/obs.loc['H3','se']-1)<.1
    cell=d.loc[keep & d[c].isin(valid) & d.Q2.isin([b'1',b'2']) & d.Q3.isin([str(i).encode() for i in range(1,8)])].copy()
    cell['event']=cell[o].ne(b'4')*cell.WT_ANALYSIS
    def rate(cond):
        a=cell.loc[cond].groupby(['Q2','Q3'])[['event','WT_ANALYSIS']].sum()
        return a.event/a.WT_ANALYSIS
    shares=cell.groupby(['Q2','Q3']).WT_ANALYSIS.sum()/cell.WT_ANALYSIS.sum()
    diff=rate(cell[c].isin([b'1',b'2']))-rate(cell[c].eq(b'4'))
    assert np.isclose((shares*diff).sum(),obs.loc['H2','estimate'])
    print(y,'independent H1, H2, H3 and prevalence checks passed')
