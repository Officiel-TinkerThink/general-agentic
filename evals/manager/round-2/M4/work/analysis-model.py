FX=18406
W=12; YEARS=5
scan = 48*10_250_000  # 4 per warehouse
users={'low':48,'likely':60,'high':96}
def usd(x): return x*FX
opts={}
# D365 SCM
opts['D365 SCM']={s:dict(sub=usd(210*12*users[s]), impl=usd({'low':150e3,'likely':300e3,'high':500e3}[s])) for s in users}
# SAP B1 + Produmex (WMS add-on allowance +30% on B1 licence)
b1={'low':95,'likely':150,'high':250}
opts['SAP B1 + Produmex']={s:dict(sub=usd(b1[s]*1.3*12*users[s]), impl=usd({'low':60e3,'likely':100e3,'high':150e3}[s])) for s in users}
# Odoo Enterprise Custom + Odoo.sh
host={'low':150,'likely':300,'high':500}
opts['Odoo Enterprise']={s:dict(sub=usd(37.40*12*users[s]+host[s]*12), impl=usd({'low':70e3,'likely':100e3,'high':150e3}[s])) for s in users}
# HashMicro
opts['HashMicro']={s:dict(sub={'low':60e6,'likely':120e6,'high':300e6}[s], impl={'low':150e6,'likely':300e6,'high':500e6}[s]) for s in users}
def m(x): return f"Rp{x/1e9:,.2f} M"
print(f"Scanners (48 x Rp10.25 juta): {m(scan)}")
out=[]
for o,d in opts.items():
    print(f"\n{o}")
    for s in ['low','likely','high']:
        sub,impl=d[s]['sub'],d[s]['impl']
        y1=sub+impl+scan; t5=sub*YEARS+impl+scan
        print(f"  {s:6} users={users[s]:3} annual sub {m(sub)} | impl {m(impl)} | year-1 {m(y1)} | 5-yr {m(t5)} | 5-yr per wh/yr {m(t5/W/YEARS)}")
# break-even: per Rp10 miliar stock, 1pp write-off = Rp100 juta
print("\nBreak-even write-off cut needed per warehouse per year (likely case), as % of stock if stock per warehouse = Rp10 miliar:")
for o,d in opts.items():
    t5=d['likely']['sub']*YEARS+d['likely']['impl']+scan
    per=t5/W/YEARS
    print(f"  {o}: Rp{per/1e6:,.0f} juta per wh/yr -> {per/10e9*100:.2f} pp of Rp10 miliar stock")
