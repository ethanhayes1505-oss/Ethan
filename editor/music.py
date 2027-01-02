import numpy as np,wave
SR=44100
rng=np.random.default_rng(4)
def env(n,d): return np.exp(-np.arange(n)/SR/d)
def kick(): n=int(.3*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(48*t+ (140/38)*(1-np.exp(-38*t))))*env(n,.11)
def hat(d=.025): n=int(.12*SR);x=rng.standard_normal(n);x=np.diff(x,prepend=0);return .28*x*env(n,d)
def clap(): n=int(.25*SR);x=rng.standard_normal(n);X=np.fft.rfft(x);f=np.fft.rfftfreq(n,1/SR);X[(f<900)|(f>5500)]=0;return 1.3*np.fft.irfft(X,n)*env(n,.06)
def tone(f,d,kind='pad'):
    n=int(d*SR);t=np.arange(n)/SR
    if kind=='bass': y=np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t);return np.tanh(1.3*y)*np.minimum(1,t/.008)*np.minimum(1,(d-t)/.03)*np.exp(-t/.5)
    if kind=='pluck': return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(5+3*k))/k for k in range(1,6))*np.minimum(1,t/.003)*np.minimum(1,(d-t)/.02)
    return sum(np.sin(2*np.pi*f*k*(1+dt)*t)/k**1.7 for k in(1,2,3) for dt in(-.002,.002))*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.1)
def add(b,x,t,g):
    i=int(t*SR)
    if i<len(b): x=x[:len(b)-i]; b[i:i+len(x)]+=g*x
N=lambda m:440*2**((m-69)/12)
S={ # bpm, chords, style
'house':(120,[(57,60,64,67),(53,57,60,64),(48,55,60,64),(55,59,62,67)]),
'chill':(100,[(53,57,60,64),(52,55,59,62),(50,53,57,60),(48,52,55,59)]),
'lofi':(90,[(50,53,57,60),(55,59,62,65),(48,52,55,59),(57,60,64,67)]),
'hype':(150,[(52,55,59,64),(52,55,59,64),(48,52,55,60),(50,54,57,62)])}
def make(st,T,sfx):
    bpm,ch=S[st];q=60/bpm;n=int(T*SR);dr=np.zeros(n);mu=np.zeros(n);b=0;duck=np.ones(n)
    while b*q<T:
        t=b*q;c=ch[(b//4)%4]
        if b%4==0:
            for m in c: add(mu,tone(N(m),4*q),t,.055 if st!='hype' else .035)
        if st=='house':
            add(dr,kick(),t,.8);add(dr,hat(.04),t+q/2,.5);b%2 and add(dr,clap(),t,.4);add(mu,tone(N(c[0]-24),q*.45,'bass'),t+q/2,.33)
            for k in range(4): add(mu,tone(N(c[(b+k*3)%4]+12),.3,'pluck'),t+k*q/4,.07)
        elif st=='hype':
            b%4==0 and add(dr,kick(),t,1);b%8==3 and add(dr,kick(),t+q/2,.9);b%4==2 and add(dr,clap(),t,.6)
            for k in range(2+(b%8==7)*2): add(dr,hat(),t+k*q/(2+(b%8==7)*2),.45)
            b%4 in(0,3) and add(mu,tone(N(c[0]-24),q*1.4,'bass'),t,.5);add(mu,tone(N([c[3],c[1],c[2],c[1]][b%4]+12),.35,'pluck'),t,.14)
        else:
            sw=.08*q if st=='lofi' else 0
            b%4 in(0,) and add(dr,kick(),t,.85);b%4==2 and add(dr,kick(),t+q/2+sw,.6);b%2 and add(dr,clap(),t,.35)
            add(dr,hat(),t,.3);add(dr,hat(),t+q/2+sw,.2);b%2==0 and add(mu,tone(N(c[0]-12 if c[0]<52 else c[0]-24),q*1.5,'bass'),t,.36)
            add(mu,tone(N(c[b%4]+12),.6,'pluck'),t,.12);add(mu,tone(N(c[(b+2)%4]+12),.5,'pluck'),t+q/2+sw,.08)
        b+=1
    y=dr*.8+mu
    for kind,t in sfx:
        if kind=='on':
            add(y,hat(.004),t,2.2); d=.7;nn=int(d*SR);tt=np.arange(nn)/SR;add(y,(np.sin(2*np.pi*(300*tt+450*tt**2))+.5*np.sin(2*np.pi*(600*tt+900*tt**2)))*np.minimum(1,tt/.2)*np.exp(-tt*3),t,.22)
        else:
            d=.36;nn=int(d*SR);x=rng.standard_normal(nn);k=24;x=np.convolve(x,np.ones(k)/k,'same');e=np.sin(np.pi*np.linspace(0,1,nn))**3;add(y,x*e,max(0,t-d*.6),.9)
    y=np.tanh(1.1*y/np.abs(y).max()*1.2)*.8;f=int(.25*SR);y[-f:]*=np.linspace(1,0,f)
    return y
def save(p,y):
    w=wave.open(p,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32000).astype('<i2').tobytes())
