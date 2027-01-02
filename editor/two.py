import numpy as np,wave,subprocess,json,re
w=wave.open('au/12-50-38.wav');y=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f4')/32768
h=160;S=np.abs(np.stack([np.fft.rfft(y[i:i+512]*np.hanning(512)) for i in range(0,len(y)-512,h)]));L=np.log1p(20*S);on=np.maximum(np.diff(L,axis=0),0).sum(1);on-=on.mean();fs=100
ac=np.correlate(on,on,'full')[len(on)-1:];l=np.arange(33,100);P=l[ac[l].argmax()]
best=max((sum(on[int(p+k*P)] for k in range(int((len(on)-p)//P))),p) for p in range(P));ph=best[1]/fs+.016
beats=ph+np.arange(40)*P/fs;print('bpm',round(6000/P,1),'first beat',round(ph,2))
A0=.2;snap=lambda t:float(beats[abs(beats-t-A0).argmin()])-A0
t1,t2,t3,t4,t5=[snap(t) for t in(2.2,4.1,6.1,8.05,9.6)];T=11.8;print('cuts',[round(x,2) for x in(t1,t2,t3,t4,t5)])
src=open('new.py').read();R=dict(re.findall(r"'(12-[\d-]+)':(\([\d.,]+\))",src));R['12-51-44']='(.068,.097,.935,.881)'
c=__import__('cv2').VideoCapture('in2/12-50-38.mp4');c.set(0,9000);im=c.read()[1];H,w_=im.shape[:2];g=im.max(2);g[:int(.06*H)]=0
q=np.where((g>24).mean(1)>.3)[0];p=np.where((g[q[0]:q[-1]]>24).mean(0)>.3)[0];R['12-50-38']=str((float((p[0]+4)/w_),float((q[0]+4)/H),float((p[-1]-4)/w_),float((q[-1]-4)/H)))
M,B='12-52-06','12-51-44'
# file, start, caption crop, side, from, to, speed
SH=[(M,1.5,478,.5,0,t1,1),(B,1.58,552,.5,t1,t2,1),(M,8.44-(t4-t2),200,.6,t2,t4,1),('12-50-38',8.68,120,.5,t4,t5,1.02/(t5-t4)),(M,2.55,478,.5,t5,T,1.82/(T-t5))]
CP=[("Never let your mum try\nyour red light glasses 😭",0,t1),("Me: 10 minutes a day,\nminding my business",t1,t2),("Mum: “let me have\na quick go”",t2,t3),("Mum: “yeah, I’m\nkeeping these”",t3,t4),("Me, handing them over 😐",t4,t5),("Comment “Red” if your\nmum would steal them 👇",t5,T)]
subprocess.run(['node','cap5.js',json.dumps([(f'two/{i}.png',c[0]) for i,c in enumerate(CP)])],check=True)
inp=[];fl=[]
for i,(f,a,cap,cx,s,e,sp) in enumerate(SH):
    p,q,r,t=eval(R[f]);x,yy,W,H=p*1170,q*2532,(r-p)*1170,(t-q)*2532;Hh=min(H,W*16/9);Ww=Hh*9/16;x+=(W-Ww)/2;yy+=(H-Hh)/2;c=cap/1920*Hh;yy+=c;Hh-=c;w2=Hh*9/16;x+=(Ww-w2)*cx
    if not cap: x+=w2*.025;yy+=Hh*.02;w2*=.95;Hh*=.95
    E=lambda v:int(v)//2*2;n=round(e*30)-round(s*30)
    inp+=['-ss',f'{a:.3f}','-t',f'{(n/30)*sp:.3f}','-i',f'in2/{f}.mp4'];fl.append(f'[{i}:v]setpts=(PTS-STARTPTS)/{sp:.4f},fps=30,crop={E(w2)}:{E(Hh)}:{E(x)}:{E(yy)},hqdn3d=1:1:2:2,scale=1080:1920:flags=lanczos,unsharp=5:5:0.45,setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=1,trim=end_frame={n},settb=1/30,setpts=N[s{i}]')
fl.append('[s0][s1][s2][s3][s4]concat=n=5:v=1,settb=1/30[b0]')
for i,(c,s,e) in enumerate(CP): inp+=['-i',f'two/{i}.png'];fl.append(f"[b{i}][{5+i}:v]overlay=enable='between(n,{round(s*30)},{round(e*30)-1})'[b{i+1}]")
inp+=['-ss',str(A0),'-vn','-i','in2/12-50-38.mp4'];fl.append(f'[11:a]atrim=0:{T},asetpts=PTS-STARTPTS,loudnorm=I=-14:TP=-1.5,aresample=44100,afade=t=in:d=0.05,afade=t=out:st={T-.8:.2f}:d=0.8[a]')
o='/home/user/Ethan/posts/new/POST-THIS-2-mum-stole-them.mp4'
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fl),'-map','[b6]','-map','[a]','-t',str(T),'-c:v','libx264','-crf','14','-preset','fast','-maxrate','25M','-bufsize','50M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',o],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',o,'-vf','fps=2,scale=270:-2,tile=12x2','-frames:v','1','two/s.png'],check=True)
print(subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height,duration,bit_rate','-of','csv=p=0',o],capture_output=True,text=True).stdout)
