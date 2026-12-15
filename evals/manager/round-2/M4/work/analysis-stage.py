FX=18406
def r(x): return x/1e9
# user-months in first 12 months (Feb 2027-Jan 2028): Apr-Sep 10 users, Oct-Nov 30, Dec-Jan 60
um12 = 6*10 + 2*30 + 2*60
um_stage1 = 6*10
scan_all=48*10_250_000; scan_pilot=8*10_250_000
cases={'Odoo':dict(price={'low':37.40,'likely':37.40,'high':37.40}, host={'low':150,'likely':300,'high':500}, impl={'low':70e3,'likely':100e3,'high':150e3}),
       'SAP B1+Produmex':dict(price={'low':95*1.3,'likely':150*1.3,'high':250*1.3}, host={'low':0,'likely':0,'high':0}, impl={'low':60e3,'likely':100e3,'high':150e3}),
       'D365':dict(price={'low':210,'likely':210,'high':210}, host={'low':0,'likely':0,'high':0}, impl={'low':150e3,'likely':300e3,'high':500e3})}
print("user-months first 12 months:", um12, "stage1:", um_stage1)
for o,c in cases.items():
    for s in ['low','likely','high']:
        st1 = (0.6*c['impl'][s] + um_stage1*c['price'][s] + 6*c['host'][s])*FX + scan_pilot
        y1 = (c['impl'][s] + um12*c['price'][s] + 10*c['host'][s])*FX + scan_all
        print(f"{o:16} {s:6} stage1 Rp{r(st1):.2f} M | first-12-months (ramped) Rp{r(y1):.2f} M")
# HashMicro stage1: 60% impl + 6 months sub + pilot scanners
for s,(sub,impl) in {'low':(5e6,150e6),'likely':(10e6,300e6),'high':(25e6,500e6)}.items():
    st1=0.6*impl+6*sub+scan_pilot; y1=impl+10*sub+scan_all
    print(f"HashMicro        {s:6} stage1 Rp{r(st1):.2f} M | first-12-months Rp{r(y1):.2f} M")
