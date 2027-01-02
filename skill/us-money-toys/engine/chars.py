from house import *
WSK=(.60,.30,.15);WHAIR=(.022,.016,.014);IV=(.80,.70,.52);RED=(.62,.045,.025);SAF=(.85,.25,.03);TEAL=(.03,.22,.24);DARK=(.012,.010,.010);GOLD=(.85,.50,.10)
def lathe(m,M,ys,rs,col,mat=1,flat=.86,rings=9.,nu=44,bend=None):
    ys=np.asarray(ys,float);rs=np.asarray(rs,float); th=np.linspace(0,2*np.pi,nu); v=np.stack(np.broadcast_arrays(rs[:,None]*np.sin(th),ys[:,None],rs[:,None]*np.cos(th)*flat),-1)
    if bend is not None: v[...,2]+=bend(ys)[:,None]
    dt=np.gradient(v,axis=0);du=np.gradient(v,axis=1);du[:,0]=du[:,-1]=(v[:,1]-v[:,-2]); n=nrm(np.cross(du,dt)); s=np.sign((n*np.stack(np.broadcast_arrays(np.sin(th),np.zeros((len(ys),1)),np.cos(th)),-1)).sum()); n*=s
    uv=np.stack(np.broadcast_arrays(th/6.283,(ys-ys[0])[:,None]*rings),-1); m.grid(v@M[:3,:3].T+M[:3,3],n@M[:3,:3].T,uv,np.asarray(col,float),mat)
def smp(y,ks): from scipy.interpolate import PchipInterpolator as I; a=np.array(ks,float); return I(a[:,0],a[:,1])(y)
STY=dict(son=dict(leg=.60,kurta=.32,sh=.215,head=.255,col=IV,trim=RED,pant=(.70,.62,.48),hat='hair',stache=.55,skin=WSK),
 papa=dict(leg=.60,kurta=.27,sh=.245,head=.265,col=IV,trim=RED,pant=(.75,.68,.55),hat='pagdi',stache=1.45,skin=WSK),
 papaS=dict(leg=.70,kurta=.16,sh=.270,head=.215,col=IV,trim=RED,pant=IV,hat='pagdi',stache=1.45,skin=WSK,lt=1.45,ch=1.04),
 boy=dict(leg=.36,kurta=.18,sh=.150,head=.235,col=TEAL,trim=GOLD,pant=(.30,.05,.03),hat='hair',stache=0,skin=WSK,ch=.72),
 girl=dict(leg=.33,kurta=.26,sh=.140,head=.230,col=(.86,.42,.03),trim=RED,pant=(.55,.05,.05),hat='pig',stache=0,skin=WSK,ch=.68))
SHADOW=False
def toy(m,root,q,who='son'):
    """+z forward, y up, soles at 0. returns joints"""
    S=STY[who]; S=dict(S,**q['S']) if 'S' in q else S; g=lambda k,d=0.:q.get(k,d); L=S['leg']; ch=S.get('ch',1.); hipY=L+.055+g('bob'); H=root@TM(Ry(g('hipyaw')),(0,hipY,0)); B=H@TM(Rx(g('lean'))@Rz(g('roll'))); sk=S['skin']; J={}; HC=S.get('hairc',WHAIR); SHOE=S.get('shoe',(.10,.035,.02))
    w=.095*ch+.0; r1,r2=.080*ch*S.get('lt',1.),.060*ch
    if g('sit'):
        for sg in (-1,1):
            kn=np.array([sg*.40*ch,.03,.26*ch]);ft=np.array([-sg*.10*ch,-.045,.34*ch]); m.tube(H,[(sg*w*.9,-.0,.0),(kn+[sg*w,0,0])/2+[0,.02,0],kn],[.105*ch,.10*ch,.078*ch],S['pant'],0,.05,16); m.tube(H,[kn,(kn+ft)/2,ft],[.078*ch,.068*ch,.052*ch],S['pant'],0,.05,16); m.ell(H,ft+[-sg*.05*ch,-.01,.02],(.095*ch,.040*ch,.050*ch),sk,1,.05,16,10)
    else:
        for sg,k in ((-1,'R'),(1,'L')):
            A=H@TM(Rz(sg*g('splay'+k))@Rx(-g('hip'+k)),(sg*w,0,0)); l=L*.5; m.tube(A,[(0,.0,0),(0,-l*.5,0),(0,-l,0)],[r1*1.12,r1,r1*.86],S['pant'],0,.05,16); K=A@TM(Rx(g('knee'+k)),(0,-l,0)); m.tube(K,[(0,0,0),(0,-l*.5,0),(0,-l*.90,0)],[r1*.86,r1*.80,r1*(.74 if 'lt' not in S else .46)],S['pant'],0,.05,16)
            Fo=K@TM(Rx(g('ank'+k)),(0,-l,0)); m.ell(Fo,(0,-.005,.045*ch),(.056*ch,.042*ch,.108*ch),SHOE,1,.05,18,10); J['foot'+k]=Fo
    # kurta + chest, one turned piece
    sh=S['sh'];kl=S['kurta']*(.32 if g('sit') else 1.); T=.50*ch; ys=np.linspace(-kl,T,30); fl=(.045 if who not in ('papaS','jake','mia','officer','sam','rosa') else .0)*(0 if g('sit') else 1); rs=smp(ys,[(-kl,sh*1.02+fl),(-kl*.5,sh*.98+fl*.45),(0.02,sh*.90),(T*.45,sh*.97),(T*.78,sh*.92),(T*.93,sh*.58),(T,sh*.34)]); rs=rs*(1+.012*np.sin(g('breath'))*np.exp(-((ys-T*.6)/.2)**2)); sw=g('swing'); m.lathe(B,ys,rs,S['col'],1,.80,44,lambda y:np.where(y<0,-y*sw,0)+S.get('belly',0)*np.exp(-((y-T*.22)/(T*.34))**2))
    if S.get('hem',1): m.tube(B,[((sh*1.02+fl)*np.sin(a),-kl+.012,(sh*1.02+fl)*.80*np.cos(a)+kl*sw) for a in np.linspace(0,2*np.pi,33)],.014 if not SHADOW else .004,S['trim'],1,.05,8,False)
    if S.get('placket',0): m.tube(B,[(0,T*.93,sh*.50),(0,T*.80,sh*.735),(0,T*.60,sh*.785),(0,T*.45,sh*.785)],.010,S['trim'],1,.05,8)
    if S.get('collar'): m.tube(B,[((sh*.52)*np.sin(a),T*.93,(sh*.52)*.80*np.cos(a)) for a in np.linspace(-2.6,2.6,15)],.026,S['collar'],1,.05,8,True)
    al=.255*ch; bz=S.get('belly',0)
    if S.get('tie'): m.tube(B,[(0,T*.93,sh*.46),(0,T*.86,sh*.74)],[.030,.022],S['tie'],1,.05,10); m.tube(B,[(0,T*.82,sh*.735+bz*.1),(0,T*.55,sh*.80+bz*.5),(0,T*.22,sh*.79+bz*1.0)],[.020,.036,.046],S['tie'],1,.05,10,True,.45)
    if S.get('sash'): m.tube(B,[(-sh*.72,T*.02,sh*.46),(-sh*.52,T*.27,sh*.72),(0,T*.55,sh*.84),(sh*.55,T*.86,sh*.55),(sh*.62,T*.90,0),(sh*.55,T*.70,-sh*.62),(sh*.5,T*.1,-sh*.86),(sh*.45,-kl*.7,-sh*1.0)],[.012,.050,.066,.060,.060,.075,.09,.08],S['sash'],8,.05,14,True,.42)
    for sg,k in ((-1,'R'),(1,'L')):
        A=B@TM(Rz(sg*g('abd'+k,.14))@Rx(-g('sh'+k))@Ry(g('tw'+k)),(sg*sh*.90,T*.80,0)); m.tube(A,[(0,.01,0),(0,-al*.5,0),(0,-al,0)],[.078*ch,.072*ch,.064*ch],S.get('slv',S['col']),1,.09,18); E=A@TM(Rx(-g('el'+k,.15))@Rz(sg*g('eo'+k)),(0,-al,0)); m.tube(E,[(0,0,0),(0,-al*.45,0),(0,-al*.80,0)],[.064*ch,.062*ch,.066*ch],S.get('slv',S['col']),1,.09,18); W=E@TM(Rx(-g('wr'+k)),(0,-al*.95,0)); m.ell(W,(0,-.028*ch,0),(.050*ch,.066*ch,.040*ch),sk,1,.09,18,12)
        if g('open'+k):
            for i,a in enumerate((-.45,-.15,.15,.45)): m.tube(W,[(np.sin(a)*.03*ch,-.07*ch,0),(np.sin(a)*.085*ch,-(.07+.075*np.cos(a))*ch,0)],.0165*ch,sk,1,.09,10)
            m.tube(W,[(-sg*.035*ch,-.02*ch,.01),(-sg*.090*ch,-.055*ch,.02)],.017*ch,sk,1,.09,10)
        else: m.tube(W,[(-sg*.030*ch,-.005,.014),(-sg*.052*ch,-.040*ch,.030)],.018*ch,sk,1,.09,10)
        J['hand'+k]=W; J['el'+k]=E
    N=B@TM(p=(0,T-.02,0)); m.tube(N,[(0,-.03,0),(0,.07,0)],.070*ch,sk,1,.09,18); hr=S['head']; Hd=N@TM(Ry(g('hy'))@Rx(g('hx'))@Rz(g('hz')),(0,.05,0)); c=np.array([0,hr*.92,.01]); J['head']=Hd;J['hc']=c;J['body']=B
    m.ell(Hd,c,(hr*.98,hr*1.02,hr*.95),sk,1,.13,48,34); hat=S['hat']
    if hat in('hair','pig','bun','pony'):
        m.ell(Hd,c+(0,hr*.10,-hr*.09),(hr*1.045,hr*1.02,hr*1.0),HC,1,.10,48,30,(-26,90),Rx(-.50)); m.ell(Hd,c+(hr*.30,hr*.80,hr*.42),(hr*.55,hr*.24,hr*.36),HC,1,.10,24,14,tilt=Rz(-.35)); m.ell(Hd,c+(-hr*.38,hr*.80,hr*.40),(hr*.45,hr*.22,hr*.34),HC,1,.10,24,14,tilt=Rz(.40))
        if hat=='bun': m.ell(Hd,c+(0,hr*.42,-hr*1.12),(hr*.46,hr*.44,hr*.40),HC,1,.1,24,16)
        if hat=='pony': sw_=g('pig'); m.ell(Hd,c+(0,hr*.55,-hr*.98),(hr*.22,hr*.22,hr*.22),HC,1,.1,16,12); m.tube(Hd,[c+(0,hr*.55,-hr*1.05),c+(0,hr*.25,-hr*1.40-sw_*.02),c+(0,-hr*.45,-hr*1.38-sw_*.05),c+(0,-hr*.95,-hr*1.20)],[.07,.09,.07,.02],HC,1,.05,14)
        if hat=='pig':
            for sg in (-1,1): sw_=g('pig'); m.ell(Hd,c+(sg*hr*1.02,hr*.42,-hr*.15),(.030,.030,.030),RED,1,.1,14,10); m.tube(Hd,[c+(sg*hr*1.10,hr*.45,-hr*.18),c+(sg*hr*1.42,hr*.28+sw_*.02,-hr*.2),c+(sg*hr*1.58,-hr*.18+sw_*.05,-hr*.2)],[.045,.062,.020],HC,1,.05,14)
        elif who=='boy': m.tube(Hd,[c+(0,hr*1.05,-.02),c+(.02,hr*1.28,-.05),c+(.06,hr*1.30,-.10)],[.03,.022,.008],HC,1,.05,10)
    elif hat=='cap':
        CC=S.get('capc',(.10,.25,.62)); m.ell(Hd,c+(0,hr*.18,-hr*.02),(hr*1.05,hr*.92,hr*1.04),CC,8,.10,40,24,(-5,90)); m.ell(Hd,c+(0,hr*.20,hr*.98),(hr*.80,hr*.07,hr*.55),CC,8,.10,26,10,tilt=Rx(-.12)); m.ell(Hd,c+(0,hr*1.08,0),(.03,.02,.03),CC,8,.1,10,8)
        m.ell(Hd,c+(0,-hr*.05,-hr*.30),(hr*1.0,hr*.55,hr*.80),HC,1,.10,30,16,(-40,40))
    elif hat=='bald':
        m.ell(Hd,c+(0,-hr*.06,-hr*.15),(hr*.995,hr*.98,hr*.98),HC,1,.1,36,14,(-38,22)); m.tube(Hd,[c+(-.05,hr*1.0,.05),c+(.02,hr*1.07,.02),c+(.09,hr*1.02,-.02)],[.006,.012,.004],HC,1,.1,8)
    else: # pagdi: rope of cloth wound round and round, with a tail
        a=np.linspace(0,2*np.pi*4.0,120); u=a/a[-1]; rad=hr*(1.10-.10*np.abs(u*2-.7)); rad=rad*(.55 if SHADOW else 1); P_=np.stack([rad*np.sin(a+.6)*1.02,hr*(.30+.62*u)+hr*.16*np.sin(a+2.2),rad*np.cos(a+.6)*.98-hr*.04],1)+c; m.tube(Hd,P_,hr*.21*(1-.25*u),SAF,8,.10,16); m.ell(Hd,c+(0,hr*.55,-hr*.04),(hr*.98,hr*.66,hr*.94),SAF,8,.06,30,18)
        tw=g('tail')
        if SHADOW: m.ell(Hd,c+(0,hr*.56,-hr*.02),(hr*1.20,hr*.60,hr*1.27),SAF,8,.06,36,20,tilt=Rx(-.24)); m.ell(Hd,c+(0,hr*.98,-hr*.10),(hr*1.0,hr*.62,hr*1.13),SAF,8,.06,30,18); m.tube(Hd,[c+(0,hr*1.25,hr*.55),c+(0,hr*1.62,hr*.50),c+(0,hr*1.86,hr*.22)],[.030,.050,.012],SAF,8,.1,12); 1 or m.tube(Hd,[c+(0,hr*.35,-hr*1.10),c+(0,-hr*.25,-hr*1.26),c+(0,-hr*1.00-tw*.02,-hr*1.22-tw*.07)],[.040,.052,.040],SAF,8,.1,12)
        else: m.tube(Hd,[c+(hr*.2,hr*.35,-hr*1.02),c+(hr*.25,-hr*.30,-hr*1.28-tw*.06),c+(hr*.28,-hr*1.05,-hr*1.36-tw*.16),c+(hr*.3,-hr*1.62,-hr*1.40-tw*.30)],[.055,.080,.105,.110],SAF,8,.10,14,True,1.0 if SHADOW else .45)
    for sg in (-1,1): m.ell(Hd,c+(sg*hr*.98,-hr*.06,-.015),(.030*hr/.25,.050*hr/.25,.034*hr/.25),sk,1,.13,14,10)
    if S.get('glass'):
        for sg in (-1,1): m.tube(Hd,[c+(sg*hr*.37+hr*.265*np.sin(a),hr*.09+hr*.265*np.cos(a),hr*1.03-abs(np.sin(a)*sg+.2)*.012) for a in np.linspace(0,2*np.pi,22)],.0105,S['glass'],6,.1,8,False); m.tube(Hd,[c+(sg*hr*.62,hr*.11,hr*.98),c+(sg*hr*1.0,hr*.10,hr*.10)],.008,S['glass'],6,.1,6)
        m.tube(Hd,[c+(-hr*.11,hr*.12,hr*1.05),c+(0,hr*.16,hr*1.07),c+(hr*.11,hr*.12,hr*1.05)],.009,S['glass'],6,.1,6)
    if S.get('bindi'): m.ell(Hd,c+(0,hr*.34,hr*.915),(.014,.014,.006),(.7,.02,.03),1,.1,10,8)
    if S.get('ear'):
        for sg in (-1,1): m.ell(Hd,c+(sg*hr*1.04,-hr*.32,.0),(.020,.028,.020),(1.,.68,.16),6,.1,10,8)
    k_=hr/.25; ns=1.25 if hat=='pagdi' else 1.;  m.ell(Hd,c+(0,-hr*.10,hr*.97),(.032*k_*ns,.034*k_*ns,.040*k_*ns*ns),tuple(np.array(sk)*1.08),1,.13,16,12)
    lid=g('lid',1.);lx,ly=g('lookx'),g('looky')
    for sg,k in ((-1,'R'),(1,'L')):
        e=c+(sg*hr*.37,hr*.09,hr*.855)
        if lid>.14: m.ell(Hd,e+(lx*.012,ly*.012,0),(.034*k_,.044*k_*lid,.020),DARK,2,.1,18,14); m.ell(Hd,e+(lx*.012+.009,ly*.012+.013*lid,.0165),(.010,.010*lid,.004),(1.6,1.6,1.6),3,.1,8,6)
        else: cu=g('eyecurve',-1.); m.tube(Hd,[e+(x*.036*k_,cu*.013*(1-x*x),.010-.009*x*x) for x in np.linspace(-1,1,9)],.0062,DARK,2,.1,8)
        by,ba=g('brow'),g('browa'); m.tube(Hd,[e+(x*.044*k_,(.064+by*.02)*k_+(-sg*x)*ba*.020-.012*x*x,.006-.013*x*x-.012) for x in np.linspace(-1,1,7)],[.006,.010,.011,.011,.011,.010,.006],HC,1,.1,8)
        bl=g('blush',.35); m.ell(Hd,c+(sg*hr*.60,-hr*.26,hr*.715),(.036*k_,.027*k_,.012),lerp(sk,(.72,.10,.06),bl),1,.2,14,10,tilt=Ry(sg*.68))
        tr=g('tear'+k)
        if tr>0: yy=-.02-.17*tr;xx=sg*(.105+.03*tr);zz=np.sqrt(max(1-(xx/(hr*.98))**2-(yy/(hr*1.02))**2,0))*hr*.95; m.ell(Hd,c+(xx,yy,zz+.002),(.0115,.0155,.010),(.6,.7,.85),5,.1,12,10)
    st=S['stache']; sml=g('smile')
    if st>1 and SHADOW: m.tube(Hd,[c+(0,-hr*.40,hr*.75),c+(0,-hr*.52,hr*1.02),c+(0,-hr*.47,hr*1.24),c+(0,-hr*.24,hr*1.36),c+(0,-hr*.08,hr*1.33)],[.026,.030,.023,.013,.004],HC,1,.1,10)
    if st>0:
        col=HC
        for sg in (-1,1): m.tube(Hd,[c+(sg*.004,-hr*.27,hr*.955),c+(sg*.045*st**.6,-hr*.285+sml*.004,hr*.925),c+(sg*.085*st**.8,-hr*.25+.006*st+sml*.010,hr*.84),c+(sg*.105*st**.9,-hr*.25+.030*st**1.5+sml*.012,hr*.76)],[.013*st**.5,.0165*st**.5,.012*st**.5,.004],col,1,.1,10)
    if g('maw')>.05:
        mw=g('maw'); m.ell(Hd,c+(0,-hr*(.50+.10*mw),hr*.80),(hr*.34,hr*.10+hr*.24*mw,hr*.16),(.02,.004,.004),2,1,22,14); m.ell(Hd,c+(0,-hr*(.60+.20*mw),hr*.86),(hr*.20,hr*.08*mw,hr*.12),(.7,.12,.10),1,1,14,10); return J
    w_=.046+.016*abs(sml); m.tube(Hd,[c+(x*w_,-hr*(.42 if st>0 else .38)+sml*.020*x*x-.004*sml,hr*.885-.016*x*x) for x in np.linspace(-1,1,11)],.0065+g('mopen')*.008,(.20,.025,.02),2,.1,8)
    return J
def walk(ph,A=.42,run=0.):
    s,c=np.sin(ph),np.cos(ph); kn=lambda p:.10+(.66+.7*run)*max(0,np.sin(p+2.15))**1.4
    q=dict(hipR=A*s,hipL=-A*s,kneeR=kn(ph),kneeL=kn(ph+np.pi),shR=-A*.75*s,shL=A*.75*s,elR=.28+.9*run,elL=.28+.9*run,lean=.04+.2*run,bob=.014*np.cos(2*ph)*(1+1.5*run)-.010,hipyaw=.08*s,roll=.02*c,swing=.10*np.sin(2*ph+.5)*.5,tail=.6+.5*np.sin(2*ph)+run); q['ankR']=-(q['kneeR']-q['hipR'])*.5;q['ankL']=-(q['kneeL']-q['hipL'])*.5; return q

AOI=(.10,.055,.03)
_B=dict(trim=(.9,.9,.9),skin=(.62,.32,.16))
STY=dict(
 raju=dict(_B,leg=.58,kurta=.10,sh=.215,head=.265,col=(.12,.36,.74),trim=(.10,.30,.62),pant=(.07,.07,.10),hat='hair',stache=.55),
 rajuo=dict(_B,leg=.58,kurta=.10,sh=.225,head=.265,col=(.12,.36,.74),trim=(.10,.30,.62),pant=(.07,.07,.10),hat='hair',stache=.55,hairc=(.62,.62,.62),glass=(.1,.1,.1)),
 wife=dict(_B,lt=.80,leg=.52,kurta=.36,sh=.185,head=.262,col=(.80,.06,.24),trim=GOLD,pant=(.95,.62,.10),hat='bun',stache=0,bindi=1,ear=1,sash=(.98,.62,.10)),
 kid=dict(_B,leg=.34,kurta=.07,sh=.155,head=.255,col=(1.,.42,.02),trim=(.75,.06,.03),pant=(.06,.32,.22),hat='hair',stache=0,ch=.72,shoe=(.7,.05,.04)),
 dadi=dict(_B,leg=.46,kurta=.38,sh=.20,head=.255,col=(.62,.52,.86),trim=(.95,.95,.95),pant=(.9,.9,.9),hat='bun',stache=0,hairc=(.74,.74,.76),glass=(.55,.38,.08),sash=(.90,.90,.93)),
 maa=dict(_B,leg=.46,kurta=.40,sh=.20,head=.258,col=(.72,.10,.10),trim=GOLD,pant=(.72,.10,.10),hat='bun',stache=0,hairc=(.42,.41,.42),bindi=1,ear=1,sash=(.93,.86,.70)),
 babu=dict(_B,leg=.46,kurta=.10,sh=.335,head=.285,col=(.10,.10,.10),slv=(.88,.88,.86),trim=(.06,.06,.06),pant=(.22,.22,.22),hat='bald',stache=1.55,hairc=(.03,.03,.03),glass=(.02,.02,.02),tie=(.75,.75,.75),belly=.15,ch=1.16,lt=1.0,skin=(.80,.70,.58)))
# American cast (Jake: red tee + blue cap, Mia: yellow top, loan officer: suit, always grey ink)
STY.update(
 jake=dict(_B,leg=.60,kurta=.07,sh=.225,head=.262,col=(.80,.10,.07),trim=(.66,.07,.05),pant=(.16,.27,.48),hat='cap',capc=(.10,.28,.70),stache=0,skin=(.86,.62,.46),hairc=(.30,.18,.08),hem=0,collar=(.70,.08,.06),shoe=(.92,.92,.90)),
 mia=dict(_B,leg=.55,kurta=.12,sh=.195,head=.258,col=(.99,.78,.12),trim=(.90,.62,.05),pant=(.18,.22,.36),hat='pony',stache=0,skin=(.45,.27,.16),hairc=(.05,.035,.03),hem=0,ear=1,shoe=(.85,.20,.15)),
 officer=dict(_B,leg=.48,kurta=.16,sh=.30,head=.272,col=(.32,.34,.37),slv=(.32,.34,.37),trim=(.25,.26,.28),pant=(.30,.32,.35),hat='hair',stache=0,hairc=(.12,.10,.09),glass=(.05,.05,.05),tie=(.55,.12,.14),collar=(.95,.95,.95),belly=.10,ch=1.12,lt=1.0,skin=(.86,.70,.58),hem=0,shoe=(.05,.04,.04)))
STY.update(
 sam=dict(_B,leg=.60,kurta=.10,sh=.235,head=.262,col=(.16,.38,.22),trim=(.10,.25,.14),pant=(.20,.28,.45),hat='hair',stache=0,skin=(.30,.18,.10),hairc=(.03,.02,.02),hem=0,collar=(.12,.30,.17),shoe=(.38,.24,.12)),
 rosa=dict(_B,leg=.54,kurta=.14,sh=.195,head=.256,col=(.46,.30,.62),trim=(.36,.22,.50),pant=(.12,.12,.14),hat='pony',stache=0,skin=(.78,.56,.40),hairc=(.22,.12,.06),hem=0,shoe=(.95,.95,.95)))
S0=2.5
def put_(x,z,yaw=0.,y=0.,s=S0): return TM(Ry(yaw)*s,(x,y,z))
def rupee(m,M,s,col,mat=6,r=.030): # draws a dollar sign (name kept so old calls still work)
    t=np.linspace(0,1,40); a=np.pi*(.25+1.5*t); P_=[np.array([.26*s*np.cos(q)*(1 if q<np.pi else 1),0,0]) for q in a]
    S1=[np.array([.24*s*np.cos(q),.27*s+.20*s*np.sin(q),0]) for q in np.linspace(.15*np.pi,1.5*np.pi,22)]
    S2=[np.array([-.24*s*np.cos(q),-.13*s+.20*s*np.sin(q),0]) for q in np.linspace(.5*np.pi,-.85*np.pi,22)]
    m.tube(M,S1+S2[1:],r,col,mat,0,10); m.tube(M,[np.array([0,-.48*s,0]),np.array([0,.62*s,0])],r*.85,col,mat,0,10)
dollar=rupee
CG=(1.,.58,.10);CD=(.52,.22,.02)
def coin(m,root,q):
    """the page's own mascot in the round. feet at 0, about 1.5 high"""
    g=lambda k,d=0.:q.get(k,d); o=m.own; m.own=q.get('own',REAL); R=.52; L=.30; B=root@TM(Ry(g('hipyaw'))@Rx(g('lean'))@Rz(g('roll')),(0,L+R*.94+g('bob'),0)); sq=g('sq'); 
    if sq: B=B@np.diag([1+sq*.5,1-sq,1+sq*.5,1.])
    D=B@TM(Rx(np.pi/2)); m.lathe(D,[-.115,-.115,-.10,-.02,.02,.10,.115,.115],[.01,R-.03,R,R+.008,R+.008,R,R-.03,.01],CG,6,1.,72)
    a=np.linspace(0,2*np.pi,73)
    for k in range(60): b=k*np.pi/30; m.tube(B,[((R+.004)*np.cos(b),(R+.004)*np.sin(b),-.09),((R+.004)*np.cos(b),(R+.004)*np.sin(b),.09)],.0125,CD,6,0,6)
    for z in (-.115,.115): m.tube(B,[(R*.90*np.cos(b),R*.90*np.sin(b),z) for b in a],.030,CG,6,0,10,False); m.tube(B,[(R*.80*np.cos(b),R*.80*np.sin(b),z) for b in a],.010,CD,6,0,8,False)
    rupee(m,B@TM(p=(0,.205,.122)),.34,CD,1,.026); rupee(m,B@TM(Ry(np.pi),(0,0,-.122)),.62,CD,1,.036)
    lid=g('lid',1.); lx,ly=g('lookx'),g('looky')
    for sg in (-1,1):
        e=np.array([sg*.165,-.055,.118]); 
        if lid>.15: m.ell(B,e,(.066,.082*lid,.022),(.97,.97,.95),2,0,22,14); m.ell(B,e+(lx*.022,ly*.022,.014),(.040,.052*lid,.018),(.02,.012,.01),2,0,18,12); m.ell(B,e+(lx*.022+.014,ly*.022+.020*lid,.032),(.012,.012*lid,.005),(1.,1.,1.),3,0,8,6)
        else: m.tube(B,[e+(x*.06,.014*(1-x*x)*1.6,.012) for x in np.linspace(-1,1,9)],.011,(.03,.015,.01),2,0,8)
        by,ba=g('brow'),g('browa'); m.tube(B,[e+(x*.062,.115+by*.035-sg*x*ba*.03-.014*x*x,.012) for x in np.linspace(-1,1,7)],[.007,.012,.014,.014,.014,.012,.007],CD,1,0,8)
        m.ell(B,(sg*.275,-.155,.112),(.052,.034,.012),(.95,.30,.12),1,0,14,8)
    mo=float(np.clip(g('mopen'),0,1)); sm_=g('smile',.8); y0=-.215
    if mo>.08: 
        m.ell(B,(0,y0-.022*mo,.112),(.085-.018*mo,.018+.058*mo,.020),(.22,.015,.012),2,0,20,12); m.ell(B,(0,y0-.050*mo-.008,.122),(.048,.022*mo+.004,.012),(.85,.16,.12),1,0,14,8)
    m.tube(B,[(x*.105,y0+.030*mo+sm_*.045*(x*x-.4),.120) for x in np.linspace(-1,1,13)],.0115,(.10,.03,.01),2,0,8)
    J={}
    for sg,k in ((-1,'R'),(1,'L')):
        A=B@TM(Rz(sg*(.35+g('abd'+k)))@Rx(-g('sh'+k)),(sg*R*.93,-.10,0)); l=.20; m.tube(A,[(0,0,0),(0,-l,0)],[.052,.048],CG,1,0,14); E=A@TM(Rx(-g('el'+k,.3))@Rz(sg*g('eo'+k)),(0,-l,0)); m.tube(E,[(0,0,0),(0,-l*.8,0)],[.048,.046],CG,1,0,14); W=E@TM(p=(0,-l*1.0,0)); m.tube(W,[(0,.045,0),(0,.015,0)],.066,CD,1,0,14); m.ell(W,(0,-.04,0),(.072,.080,.060),(.97,.95,.90),1,0,18,12)
        if g('pt'+k): m.tube(W,[(0,-.07,.0),(0,-.20,.0)],[.030,.026],(.97,.95,.90),1,0,12)
        elif g('open'+k):
            for b in (-.5,0,.5): m.tube(W,[(np.sin(b)*.04,-.08,0),(np.sin(b)*.10,-.17,0)],.026,(.97,.95,.90),1,0,10)
        m.tube(W,[(-sg*.05,-.02,.01),(-sg*.10,-.055,.03)],.026,(.97,.95,.90),1,0,10); J['hand'+k]=W
        Q=root@TM(Rx(-g('hip'+k)),(sg*.17,L+.06+g('bob')*.6,0)); m.tube(Q,[(0,0,0),(0,-L*.5,0)],[.060,.056],CG,1,0,14); K=Q@TM(Rx(g('knee'+k)),(0,-L*.5,0)); m.tube(K,[(0,0,0),(0,-L*.42,0)],[.056,.056],CG,1,0,14); m.tube(K,[(0,-L*.18,0),(0,-L*.55,0)],[.088,.080],CD,1,0,16); m.ell(K,(0,-L*.58,.055),(.092,.062,.135),CD,1,0,20,12)
    J['body']=B; m.own=o; return J
def person(m,root,q,who,own=REAL): o=m.own;m.own=own if who not in ('babu','officer') else INK; J=toy(m,root,q,'dadi' if 0 else who); m.own=o; return J
def suitcase(m,M,own=INK):
    o=m.own;m.own=own; m.rbox(M,(0,.32,0),(.44,.31,.13),.06,(.20,.20,.20),1); m.tube(M,[(-.13,.62,0),(-.12,.71,0),(.12,.71,0),(.13,.62,0)],.025,(.1,.1,.1),1,0,8); rupee(m,M@TM(p=(0,.34,.135)),.32,(.95,.95,.95),1,.022); m.own=o
STY.update( # doctor in teal scrubs (added 2 Jan 2027)
 drb=dict(_B,leg=.55,kurta=.16,sh=.20,head=.258,col=(.16,.52,.56),trim=(.12,.42,.46),pant=(.16,.52,.56),hat='bun',stache=0,skin=(.36,.22,.13),hairc=(.04,.03,.03),hem=0,ear=1,glass=(.08,.08,.08),shoe=(.95,.95,.95)))
