FX=18400  # Rp per USD, working rate (JISDOR Rp18,423 on 11 Dec 2026)
def odoo(case):
    users={'low':56,'likely':72,'high':102}[case]
    price_rp={'low':203000,'likely':255000,'high':255000}[case]  # promo / list / list
    lic_usd=users*price_rp*12/FX
    tmpl={'low':600,'likely':1000,'high':1600}[case]; site={'low':40,'likely':60,'high':100}[case]
    hours=tmpl+11*site; rate_rp=610000
    impl=hours*rate_rp/FX
    hosting={'low':3000,'likely':6000,'high':10000}[case]
    support=0.15*impl if case!='high' else 0.20*impl
    return dict(users=users,lic=lic_usd,hours=hours,impl=impl,hosting=hosting,support=support)
def d365(case):
    full={'low':20,'likely':24,'high':30}[case]; dev={'low':36,'likely':48,'high':72}[case]
    lic=(full*210+dev*85)*12
    tmpl={'low':2500,'likely':4000,'high':6000}[case]; site={'low':120,'likely':160,'high':240}[case]
    hours=tmpl+11*site; rate={'low':50,'likely':70,'high':100}[case]
    impl=hours*rate
    support=0.15*impl if case!='high' else 0.20*impl
    return dict(full=full,dev=dev,lic=lic,hours=hours,rate=rate,impl=impl,hosting=0,support=support)
hw={'low':72000,'likely':120000,'high':180000}
team={'low':40000,'likely':70000,'high':120000}
for name,f in [('Odoo',odoo),('D365',d365)]:
    print('==',name)
    for c in ['low','likely','high']:
        r=f(c); one=r['impl']+hw[c]+team[c]; annual=r['lic']+r['hosting']+r['support']
        tco=one+5*annual
        print(c, {k:(round(v) if isinstance(v,float) else v) for k,v in r.items()}, 'one-off',round(one),'annual',round(annual),'5yr',round(tco),'Rp bn',round(tco*FX/1e9,2))
