import pandas as pd, sys
df = pd.read_csv(sys.argv[1])
print(df.shape, df.isna().sum().sum(), df.duplicated(['quarter','region','channel','category']).sum())
print(df.groupby('quarter').size())
B=1e9
def tab(keys):
    g=df.groupby(keys+['quarter'])[['revenue_idr','units','gross_margin_idr']].sum()
    r=g['revenue_idr'].unstack('quarter')/B
    m=(g['gross_margin_idr']/g['revenue_idr']).unstack('quarter')*100
    return r,m
q=df.groupby('quarter')[['revenue_idr','units','gross_margin_idr']].sum()
q['rev_bn']=q.revenue_idr/B; q['gm_bn']=q.gross_margin_idr/B; q['gm_pct']=q.gross_margin_idr/q.revenue_idr*100
q['qoq_rev']=q.revenue_idr.pct_change()*100; q['qoq_gm']=q.gross_margin_idr.pct_change()*100
q['price_per_unit']=q.revenue_idr/q.units
print(q.round(2).to_string())
tot=df[['revenue_idr','gross_margin_idr','units']].sum()
print('FY rev bn',tot.revenue_idr/B,'GM bn',tot.gross_margin_idr/B,'GM%',tot.gross_margin_idr/tot.revenue_idr*100)
for k in [['category'],['channel'],['region']]:
    r,m=tab(k)
    r['FY']=r.sum(1); r['Q4vsQ1%']=(r['2026-Q4']/r['2026-Q1']-1)*100; r['share%']=r['FY']/r['FY'].sum()*100
    print('\nREV bn by',k); print(r.round(2).to_string())
    print('GM% by',k); print(m.round(2).to_string())
    g=df.groupby(k)[['revenue_idr','gross_margin_idr']].sum(); print('FY GM%',(g.gross_margin_idr/g.revenue_idr*100).round(2).to_dict())
    gm=df.groupby(k+['quarter']).gross_margin_idr.sum().unstack()/B
    print('GM bn'); print(gm.round(2).to_string())
r,m=tab(['channel','category'])
r['Q4vsQ1%']=(r['2026-Q4']/r['2026-Q1']-1)*100
print('\nchannel x category'); print(r.round(2).to_string()); print(m.round(2).to_string())
# price per unit by category
p=(df.groupby(['category','quarter']).revenue_idr.sum()/df.groupby(['category','quarter']).units.sum()).unstack()
print('\nIDR per unit'); print(p.round(0).to_string())
# mix effect: Q4 vs Q1 margin decomposition (category)
def decomp(a,b,key):
    A=df[df.quarter==a].groupby(key)[['revenue_idr','gross_margin_idr']].sum(); Bq=df[df.quarter==b].groupby(key)[['revenue_idr','gross_margin_idr']].sum()
    sa=A.revenue_idr/A.revenue_idr.sum(); sb=Bq.revenue_idr/Bq.revenue_idr.sum(); ma=A.gross_margin_idr/A.revenue_idr; mb=Bq.gross_margin_idr/Bq.revenue_idr
    mix=((sb-sa)*ma).sum()*100; rate=(sb*(mb-ma)).sum()*100
    print(f'{a}->{b} by {key}: total {(mb*sb).sum()*100-(ma*sa).sum()*100:.3f}pp mix {mix:.3f} rate {rate:.3f}')
    print(pd.DataFrame({'share_a':sa*100,'share_b':sb*100,'gm_a':ma*100,'gm_b':mb*100}).round(2).to_string())
decomp('2026-Q1','2026-Q4','category'); decomp('2026-Q3','2026-Q4','category'); decomp('2026-Q1','2026-Q4',['channel','category'])
# vaccines spike
v=df[df.category=='Vaccines'].groupby('quarter').revenue_idr.sum()/B; print('\nvacc',v.round(2).to_dict())
ex=df[df.category!='Vaccines'].groupby('quarter')[['revenue_idr','gross_margin_idr']].sum(); ex['bn']=ex.revenue_idr/B; ex['gm%']=ex.gross_margin_idr/ex.revenue_idr*100; ex['qoq']=ex.revenue_idr.pct_change()*100
print('ex-vaccines'); print(ex.round(2).to_string())
