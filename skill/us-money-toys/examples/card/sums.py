# Credit card minimum payment sums (monthly compounding approximation of APR/12)
APR=0.2236  # Fed G.19, Q3 2026, accounts assessed interest
def minpay(bal, pct=0.01, floor=25.0, cents=True):
    r=APR/12; m=0; tot=0; intt=0; first=None; hist=[]
    while bal>0.005:
        i=round(bal*r,2); due=max(round(bal*pct+i,2), floor); due=min(due, bal+i)
        if first is None: first=(due,i,due-i)
        bal=bal+i-due; tot+=due; intt+=i; m+=1; hist.append(bal)
    return m,tot,intt,first,hist
def fixed(bal,pay):
    r=APR/12; m=0;intt=0
    while bal>0.005:
        i=round(bal*r,2); p=min(pay,bal+i); bal=bal+i-p; intt+=i; m+=1
    return m,intt
for B in (1240,3000,5000):
    m,tot,i,f,h=minpay(B)
    print(B,'min: months',m,'=%.1f yrs'%(m/12),'paid %.0f interest %.0f'%(tot,i),'first',f)
    for P in (f[0], 100,150,200):
        mm,ii=fixed(B,P); print('   fixed %.2f'%P, mm,'months %.1f y'%(mm/12),'interest %.0f'%ii)
# 36-month payment
import math
r=APR/12
for B in (1240,3000,5000):
    p=B*r/(1-(1+r)**-36); print(B,'36mo payment %.2f'%p,'interest %.0f'%(p*36-B))
