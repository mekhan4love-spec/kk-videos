P=320000; r=.0721/12; n=360
pay=P*r/(1-(1+r)**-n); print('payment',pay)
b=P; ti=tp=0; rows=[]
for m in range(1,361):
    i=b*r; p=pay-i; b-=p; ti+=i; tp+=p
    if m==1: print('first: int',i,'prin',p)
    if m==60: print('5y paid',pay*60,'prin',tp,'pct',tp/P,'int',ti,'bal',b)
    if m==120: print('10y prin',tp, tp/P)
    if b<=P/2 and 'half' not in globals(): half=m; print('half principal at month',m, m/12)
    if p>i and 'cross' not in globals(): cross=m; print('principal>interest at month',m,m/12)
print('total interest',ti, 'total paid',pay*360)
# extra 200
b=P; ti2=0; m=0
while b>0.005:
    m+=1; i=b*r; ti2+=i; p=min(pay+200-i,b+0) ; b-=p
print('extra200 months',m, 'early by months',360-m, divmod(360-m,12),'interest',ti2,'saved',ti-ti2)
