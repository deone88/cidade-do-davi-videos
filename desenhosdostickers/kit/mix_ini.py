import numpy as np, soundfile as sf, json
TT=json.load(open('t.json'));K=TT['K']
SR=48000;END=TT['END'];N=int(END*SR);C0=5.8;rng=np.random.default_rng(3)

vo=np.zeros(N);mu=np.zeros(N);fx=np.zeros(N)
def add(b,a,t,g=1):
    i=int(t*SR);a=a[:max(0,N-i)];b[i:i+len(a)]+=a*g
v_,_=sf.read('vo.wav');add(vo,v_,0)
vo=np.tanh(vo*1.9);vo*=.86/np.abs(vo).max()
T=lambda d:np.arange(int(d*SR))/SR
def pl(f,d=.5,k=9):t=T(d);return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*12)+.15*np.sin(2*np.pi*f*3.9*t)*np.exp(-t*30))*np.exp(-t*k)*np.minimum(1,t*400)
def sw(f0,f1,d,k=2):t=T(d);f=f0*(f1/f0)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t*200)*np.exp(-t*k)*np.minimum(1,(d-t)*60)
def nz(d,lo,hi):
    n=int(d*SR);F=np.fft.rfft(rng.standard_normal(n));q=np.fft.rfftfreq(n,1/SR);F*=np.exp(-(np.log((q+1)/np.sqrt(lo*hi))/np.log(hi/lo)*1.6)**2);a=np.fft.irfft(F,n);return a/np.abs(a).max()
m=lambda k:440*2**((k-69)/12)
def boom(t,g=.5):add(fx,sw(130,38,.5,6),t,g);add(fx,nz(.12,200,3000)*np.exp(-T(.12)*35),t,g*.6)
def wh(t):add(fx,nz(.4,500,4000)*np.sin(np.pi*T(.4)/.4)**2,t-.2,.22)
def cash(t):
    add(fx,nz(.06,3000,9000)*np.exp(-T(.06)*40),t,.3)
    for f in(88,93):add(fx,pl(m(f),.8,6),t+.07,.2)
def buzz(t):q=T(.3);add(fx,np.tanh(3*np.sin(2*np.pi*125*q))*np.exp(-q*5),t,.16)
def ding(t,n=88,g=.18):add(fx,pl(m(n),.9,5),t,g)
def pop(t,f=500,g=.2):add(fx,sw(f,f*2.1,.09,9),t,g)
def quack(t,f=300,g=.16):
    q=T(.17);w=f*(1+.25*np.sin(np.pi*q/.17));add(fx,np.tanh(3*np.sin(2*np.pi*np.cumsum(w)/SR))*np.sin(np.pi*q/.17)**.7*(1+.5*np.sin(2*np.pi*70*q)),t,g)
def riser(t,d=1.2,g=.2):
    e=(T(d)/d)**2;add(fx,nz(d,400,6000)*e,t-d,g)
def bark(t):
    q=T(.13);add(fx,(np.tanh(4*np.sin(2*np.pi*np.cumsum(420*np.exp(-q*5)+160)/SR))*.6+.4*nz(.13,400,2500)[:len(q)])*np.sin(np.pi*q/.13),t,.24)
def heartb(t):add(fx,sw(80,45,.2,12),t,.6);add(fx,sw(70,40,.2,12),t+.18,.45)

def pout(t,g=.3):
    for i,(f,d) in enumerate(((58,.28),(57,.28),(56,.28),(55,.75))):q=T(d);f=m(f);add(fx,np.tanh(2.5*np.sin(2*np.pi*f*q+(.5*np.sin(2*np.pi*6*q) if i==3 else 0)))*np.minimum(1,q*40)*np.exp(-q*(3 if i<3 else 2))*np.minimum(1,(d-q)*30),t+i*.3,g*.45)
def tada(t):
    for n in(72,76,79,84):add(fx,pl(m(n),1.1,3.5),t,.13)
def claps(t,d=1.6,g=.05,n=70):
    r=np.random.default_rng(int(t*100))
    for x in r.random(n)*d:add(fx,nz(.05,900,4500)*np.exp(-T(.05)*70),t+x,g*(1-.6*x/d)*(.5+r.random()))
def aww(t,g=.05):
    q=T(1.0);r=np.random.default_rng(int(t*77))
    for i in range(9):
        f=170+r.random()*190;w=f*(1.12-.3*q);add(fx,sum(np.sin(2*np.pi*h*np.cumsum(w)/SR+i)*a for h,a in((1,1),(2,.6),(3,.5),(4,.2)))*np.sin(np.pi*q)**.8,t+r.random()*.08,g/3)
def claps(t,d=1.6,g=.05,n=70):
    r=np.random.default_rng(int(t*100))
    for x in r.random(n)*d:add(fx,nz(.05,900,4500)*np.exp(-T(.05)*70),t+x,g*(1-.6*x/d)*(.5+r.random()))
def aww(t,g=.05):
    q=T(1.0);r=np.random.default_rng(int(t*77))
    for i in range(9):
        f=170+r.random()*190;w=f*(1.12-.3*q);add(fx,sum(np.sin(2*np.pi*h*np.cumsum(w)/SR+i)*a for h,a in((1,1),(2,.6),(3,.5),(4,.2)))*np.sin(np.pi*q)**.8,t+r.random()*.08,g/3)
b=60/112
def bass(f,d=.3):t=T(d);return np.tanh(1.6*np.sin(2*np.pi*f*t))*np.exp(-t*7)*np.minimum(1,t*300)*np.minimum(1,(d-t)*80)
def bell(t,g=.05):
    q=T(.16);add(mu,sum(np.sin(2*np.pi*f*q+f) for f in(5200,6100,7350,8230))/4*np.exp(-q*26),t,g)
def pz(n,t,g):add(mu,pl(m(n),.35,10),t,g)
def groove(t0,t1,P,ch,g=1):
    t=t0;q=0
    while t<t1-.1:
        n=P[q%16]
        if n:add(mu,bass(m(n)),t,.2*g)
        if q%4==2:
            for z in ch[(q//16)%len(ch)]:pz(z,t,.055*g)
        if q%2==0:add(mu,nz(.04,6000,12000)*np.exp(-T(.04)*80),t,.04*g)
        if q%8==4:add(mu,nz(.12,900,5000)*np.exp(-T(.12)*28),t,.08*g)
        t+=b/2;q+=1
HAP=[48,None,55,None,48,None,55,52,45,None,52,None,45,None,52,50];MIN=[45,None,None,45,48,None,45,None,44,None,None,44,47,None,44,None]
def viol(n,t,d,g=.06):
    q=T(d);v=np.cumsum(m(n)*(1+.006*np.sin(2*np.pi*5.5*q)*np.minimum(1,q*3)))/SR;add(fx,sum(np.sin(2*np.pi*h*v)/h for h in range(1,7))*np.minimum(1,q*8)*np.minimum(1,(d-q)*6),t,g)
E=TT['E']
def keys(t0,t1):
    x=t0
    while x<t1:add(fx,nz(.025,1800,7000)*np.exp(-T(.025)*110),x,.12);x+=.085
# musica natalina original: baixo + acordes + sininhos
CH=[(48,[64,67,72]),(45,[64,69,72]),(41,[65,69,72]),(43,[62,67,71])];ML=[79,76,79,84,None,81,79,None,77,76,74,77,None,74,71,None]
def nat(t0,t1,g=1,mel=1):
    t=t0;q=0
    while t<t1-.1:
        r,ch=CH[(q//8)%4]
        if q%4==0:add(mu,bass(m_(r)),t,.2*g)
        if q%4==2:
            for z in ch:pz(z,t,.05*g)
        if q%2==0:bell(t,.05*g)
        else:bell(t,.025*g)
        n=ML[(q//2)%16] if q%2==0 else None
        if n and mel:add(mu,pl(m_(n),.5,7),t,.075*g)
        t+=b/2;q+=1
m_=m
def sus(t0,t1,g=.05):
    d=t1-t0
    if d>.2:
        for n in(45,51,57):
            q=T(d);add(mu,np.sin(2*np.pi*m_(n)*q+2*np.sin(2*np.pi*6*q)*.1)*np.minimum(1,q*5)*np.minimum(1,(d-q)*6),t0,g)
def cric(t):
    for i in range(3):q=T(.05);add(fx,np.sin(2*np.pi*4300*q)*np.sin(np.pi*q/.05),t+i*.075,.12)
HP=[48,None,55,None,48,None,55,52,45,None,52,None,45,None,52,50];MN=[45,None,None,45,48,None,45,None,44,None,None,44,47,None,44,None]
C1=[[64,67,72],[60,64,69]];D1=[[60,64,69],[59,64,68]]
def groove(t0,t1,P,ch,g=1):
    t=t0;q=0
    while t<t1-.1:
        n=P[q%16]
        if n:add(mu,bass(m(n)),t,.2*g)
        if q%4==2:
            for z in ch[(q//16)%len(ch)]:pz(z,t,.055*g)
        if q%2==0:add(mu,nz(.04,6000,12000)*np.exp(-T(.04)*80),t,.04*g)
        if q%8==4:add(mu,nz(.12,900,5000)*np.exp(-T(.12)*28),t,.08*g)
        t+=b/2;q+=1
def bip(t0,t1):
    q=T(t1-t0);add(fx,np.sin(2*np.pi*1000*q)*np.minimum(1,q*200)*np.minimum(1,(t1-t0-q)*200),t0,.24)
def errado(t):
    for i in(0,1):q=T(.2);add(fx,np.tanh(2*np.sin(2*np.pi*165*q))*np.minimum(1,q*50)*np.minimum(1,(.2-q)*50),t+i*.24,.13)
def certo(t):ding(t,84,.2);ding(t+.1,91,.22);boom(t,.5)
def trem(t0,t1):
    for i in range(int((t1-t0)/.055)):add(fx,nz(.04,200,1400)*np.exp(-T(.04)*60),t0+i*.055,.13)
