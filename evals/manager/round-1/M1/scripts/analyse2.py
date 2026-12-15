import pandas as pd, sys
df = pd.read_csv(sys.argv[1]); B=1e9
e=df[df.region=='Eastern Indonesia']
print((e.groupby(['channel','quarter']).revenue_idr.sum().unstack()/B).round(3).to_string())
print((e.groupby(['category','quarter']).revenue_idr.sum().unstack()/B).round(3).to_string())
ee=e[e.channel!='E-pharmacy'].groupby('quarter').revenue_idr.sum()/B; print('EI ex e-ph',ee.round(3).to_dict())
o=df[df.category=='OTC']; 
g=o.groupby(['region','quarter'])[['revenue_idr','gross_margin_idr']].sum(); print(((g.gross_margin_idr/g.revenue_idr)*100).unstack().round(2).to_string())
# OTC margin loss Q4 vs Q3 rate in IDR
q3=o[o.quarter=='2026-Q3'][['revenue_idr','gross_margin_idr']].sum(); q4=o[o.quarter=='2026-Q4'][['revenue_idr','gross_margin_idr']].sum()
print('OTC GM% q3',q3.gross_margin_idr/q3.revenue_idr*100,'q4',q4.gross_margin_idr/q4.revenue_idr*100,'IDR lost vs Q3 rate bn',(q3.gross_margin_idr/q3.revenue_idr-q4.gross_margin_idr/q4.revenue_idr)*q4.revenue_idr/B)
# OTC Q4 margin by channel
g=o.groupby(['channel','quarter'])[['revenue_idr','gross_margin_idr']].sum(); print(((g.gross_margin_idr/g.revenue_idr)*100).unstack().round(2).to_string())
# traditional channels ex vaccines growth
t=df[(df.channel!='E-pharmacy')&(df.category!='Vaccines')].groupby('quarter').revenue_idr.sum()/B; print('trad ex vacc',t.round(2).to_dict(), 'Q4vsQ1',(t.iloc[3]/t.iloc[0]-1)*100)
ep=df[df.channel=='E-pharmacy'].groupby('quarter').revenue_idr.sum()/B; print('ephar qoq',ep.pct_change().round(3).to_dict())
tot=df.groupby('quarter').revenue_idr.sum()/B; print('eph share', (ep/tot*100).round(2).to_dict())
# Share of growth Q1->Q4 by channel x category
d=(df[df.quarter=='2026-Q4'].groupby(['channel','category']).revenue_idr.sum()-df[df.quarter=='2026-Q1'].groupby(['channel','category']).revenue_idr.sum())/B
print('growth Q1->Q4 bn total',d.sum().round(2)); print(d.sort_values().round(2).to_string())
dc=(df[df.quarter=='2026-Q4'].groupby('channel').revenue_idr.sum()-df[df.quarter=='2026-Q1'].groupby('channel').revenue_idr.sum())/B; print(dc.round(2).to_dict())
# H1 vs H2
h=df.assign(h=df.quarter.isin(['2026-Q1','2026-Q2']).map({True:'H1',False:'H2'})).groupby('h')[['revenue_idr','gross_margin_idr']].sum()/B; print(h.round(2))
# Generic Rx by channel GM in IDR
# Scenario: Q1 2027 baseline. ex-vacc trend ~5%/qtr; vaccines ~5.5bn
