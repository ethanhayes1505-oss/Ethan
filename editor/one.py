import numpy as np,wave,subprocess,json,re
w=wave.open('au/12-50-05.wav');y=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f4')/32768
h=160;S=np.abs(np.stack([np.fft.rfft(y[i:i+512]*np.hanning(512)) for i in range(0,len(y)-512,h)]));L=np.log1p(20*S);on=np.maximum(np.diff(L,axis=0),0).sum(1);on-=on.mean();fs=100
ac=np.correlate(on,on,'full')[len(on)-1:];l=np.arange(33,100);P=l[ac[l].argmax()]
best=max((sum(on[int(p+k*P)] for k in range(int((len(on)-p)//P))),p) for p in range(P));ph=best[1]/fs+.016
beats=ph+np.arange(40)*P/fs;print('bpm',round(6000/P,1),'first beat',round(ph,2))
A0=.25;snap=lambda t:float(beats[abs(beats-t-A0).argmin()])-A0
t1,t2,t3,t4=[snap(t) for t in(2.5,3.94,5.94,7.75)];T=9.35;print('cuts',[round(x,2) for x in(t1,t2,t3,t4)])
src=open('new.py').read();R=dict(re.findall(r"'(12-[\d-]+)':(\([\d.,]+\))",src))
SH=[('12-50-05',.27,420,.5,0,t1),('12-50-05',3.14,425,.5,t1,t2),('12-49-46',1.0,388,0,t2,t3),('12-50-59',10.1-(T-t3),0,.5,t3,T)]
CP=[("Tired eyes in 1996 🥒",0,t1),("Tired eyes in 2027 🚨",t1,t2),("Him: “you look\nridiculous” 🙄",t2,t3),("Him now, pretending he\ndoesn’t want a go 😂",t3,t4),("Comment “Red” if\nyou want a pair 🚨",t4,T)]
subprocess.run(['node','cap5.js',json.dumps([(f'one/{i}.png',c[0]) for i,c in enumerate(CP)])],check=True)
inp=[];fl=[]
for i,(f,a,cap,cx,s,e) in enumerate(SH):
    p,q,r,t=eval(R[f]);x,yy,W,H=p*1170,q*2532,(r-p)*1170,(t-q)*2532;Hh=min(H,W*16/9);Ww=Hh*9/16;x+=(W-Ww)/2;yy+=(H-Hh)/2;c=cap/1920*Hh;yy+=c;Hh-=c;w2=Hh*9/16;x+=(Ww-w2)*cx
    if not cap: x+=w2*.025;yy+=Hh*.02;w2*=.95;Hh*=.95
    E=lambda v:int(v)//2*2;n=round(e*30)-round(s*30)
    inp+=['-ss',f'{a:.3f}','-t',f'{n/30+.3:.3f}','-i',f'in2/{f}.mp4'];fl.append(f'[{i}:v]fps=30,crop={E(w2)}:{E(Hh)}:{E(x)}:{E(yy)},hqdn3d=1:1:2:2,scale=1080:1920:flags=lanczos,unsharp=5:5:0.45,setsar=1,format=yuv420p,trim=end_frame={n},settb=1/30,setpts=N[s{i}]')
fl.append('[s0][s1][s2][s3]concat=n=4:v=1,settb=1/30[b0]')
for i,(c,s,e) in enumerate(CP): inp+=['-i',f'one/{i}.png'];fl.append(f"[b{i}][{4+i}:v]overlay=enable='between(n,{round(s*30)},{round(e*30)-1})'[b{i+1}]")
inp+=['-ss',str(A0),'-vn','-i','in2/12-50-05.mp4'];fl.append(f'[9:a]atrim=0:{T},asetpts=PTS-STARTPTS,loudnorm=I=-14:TP=-1.5,aresample=44100,afade=t=out:st={T-.5}:d=0.5[a]')
o='/home/user/Ethan/posts/new/POST-THIS-1996-vs-2027.mp4'
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fl),'-map','[b5]','-map','[a]','-t',str(T),'-c:v','libx264','-crf','14','-preset','fast','-maxrate','25M','-bufsize','50M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',o],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',o,'-vf','fps=2,scale=270:-2,tile=10x2','-frames:v','1','one/s.png'],check=True)
print(subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height,duration,bit_rate','-of','csv=p=0',o],capture_output=True,text=True).stdout)
