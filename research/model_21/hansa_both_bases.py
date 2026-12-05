# Chapter 21 fix round D: Hansa case on both headroom bases. Run from the repository root: python3 -I research/model_21/hansa_both_bases.py
# Executes the model code block of docs/21_economics.md, then compares own cost with pay-per-use rent at b = 1 and b < 1.
import sys, io, contextlib, re
doc=open('docs/21_economics.md').read()
src=re.search(r'```python\n(.*?)```',doc,re.S).group(1)
g={}
with contextlib.redirect_stdout(io.StringIO()): exec(src,g)
own_hour, HW, RENT, FX, B = g['own_hour'], g['HW'], g['RENT'], g['FX'], g['B']
import math
tps=56121.3; mt=tps*3.6e-3
claims=4e6; tokens=claims*200000; servers=2
cap=servers*tps*8760*3600
u=tokens/cap
print("cap bn",cap/1e9,"u",u)
for label,kwh in (("DE excl",0.1283),("DE incl",0.1869)):
    g['KWH']=kwh
    h=own_hour("B200"); own=servers*h*8760
    rent_h=8*RENT["B200"][0]/FX   # per server hour
    rent1=servers*rent_h*8760*u   # b=1: pay only hours with load at saturation: a=u
    astar=h/rent_h
    print(label,"own/h",h,"own/yr",own,"per claim",own/claims)
    for b in (1.0,0.8,0.75,0.7):
        rent=rent1/b
        print(f"  b={b}: rent/yr {rent:,.0f} per claim {rent/claims:.4f} gap(own-rent) {own-rent:,.0f} a*={astar:.4f} u*={b*astar:.4f} a=u/b={u/b:.4f}")
    print("  b* (own=rent) =",rent1/own)
# Table 21.3 pay per use at b=0.75
for n,hw,t in g['ANCHORS']:
    m=t*3.6e-3; od=8*RENT[hw][0]/FX/m
    print(n, round(od,4), round(od/0.75,4))
