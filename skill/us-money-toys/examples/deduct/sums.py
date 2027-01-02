# deductible example (KFF 2026 average single deductible, healthcare.gov coinsurance definition)
D=1955; bill1=1200; bill2=2000; co=.20
paid1=min(bill1,D); left=D-paid1
p2_ded=min(left,bill2); rest=bill2-p2_ded; p2_co=round(rest*co); ins=rest-p2_co
print('jan: jake pays',paid1,'plan pays',bill1-paid1,'left on deductible',left)
print('june: deductible part',p2_ded,'rest',rest,'jake 20%',p2_co,'jake total',p2_ded+p2_co,'insurance',ins)
print('year: jake',paid1+p2_ded+p2_co,'insurance',ins,'of',bill1+bill2)
