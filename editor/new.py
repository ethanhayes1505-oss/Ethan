import cv2,numpy as np,subprocess,json,sys,os
from multiprocessing import Pool
import music
from nzr import R
cv2.setNumThreads(1)
R=dict(R);R['23-05-30']=(.123,.120,.900,.828)
R.update({'12-50-05':(.056,.087,.949,.888),'12-49-46':(.090,.092,.924,.843),'12-50-59':(.078,.097,.925,.860),'12-53-27':(.100,.091,.941,.852),'12-49-28':(.058,.080,.960,.892),'12-51-25':(.080,.119,.915,.871),'12-49-09':(.060,.092,.936,.882),'12-53-46':(.086,.103,.932,.867),'12-52-06':(.078,.091,.968,.894)})
F=lambda s:s if s[:3]=='12-' else '23-'+s
# shot: file, start, end, bottom of old caption (0-1920)
SH={'c1':('12-50-05',.3,1.64,420),'c2':('12-50-05',1.74,3.0,420),'v':('12-50-05',3.12,5.3,425),
'h1':('12-50-59',1.56,3.7,478,0),'h2':('12-49-46',.95,3.36,388,0),'g':('12-53-27',5.06,9.0,565,.62),'mir':('12-53-27',.1,2.05,565),
'k1':('12-51-25',1.32,2.84,500),'k2':('12-51-25',2.93,3.84,500),'w1':('12-49-09',3.8,6.15,420),'cp':('12-49-28',5.95,8.66,350,1),
'b1':('12-53-46',9.02,9.9,560),'b2':('12-53-46',9.98,10.66,560),'f1':('12-53-46',10.76,12.3,560),'f2':('12-53-46',12.36,12.93,560),
'mu':('12-52-06',1.2,4.38,478),'mu2':('12-52-06',4.5,8.4,300),
'A1':('03-39',.97,2.4,455),'A2':('03-39',2.45,3.33,455),'A3':('03-39',3.42,4.3,455),'A4':('03-39',4.42,5.7,455),
'U1':('05-15',2.02,3.5,418),'U2':('05-15',3.6,5.05,418),'P1':('05-15',5.2,6.02,418),'P2':('05-15',6.12,7.22,418),
'D1':('04-27',1.6,2.7,535),'D2':('04-27',6.62,9.45,535),'G0':('05-47',.05,1.68,498),'G1':('05-47',1.8,2.76,498),'G3':('05-47',6.75,9.7,498),
'W1':('07-55',4.68,6.12,560),'W2':('07-55',1.5,2.74,610),'W3':('07-55',2.85,4.3,610),
'M0':('08-25',.82,1.93,498),'M1':('08-25',0,.7,498),'M2':('08-25',2.05,4.75,498),'M3':('08-25',4.9,6.8,498),'M4':('08-25',7.5,9.35,498),
'N0':('09-24',.82,1.82,420),'N1':('09-24',0,.7,420),'N2':('09-24',1.95,3.06,420),'N3':('09-24',3.2,4.33,420),'N4':('09-24',4.45,5.85,420),'N5':('09-24',6.0,8.45,420),
'B0':('05-30',.45,1.9,545),'B1':('05-30',8.66,9.57,545),'B2':('05-30',6.45,7.38,520),'J1':('03-56',9.95,11.2,610),'J2':('03-56',.03,.85,610)}
# stock: file,start,end,crop x for 1215 wide (None = vertical)
ST={'clock':('s4/4758.mp4',.3,2.6,-2126),'cream':('s4/51173.mp4',16.7,18.7,1060),'office':('stock/39854.mp4',1.8,4.5,None),
'alarm':('s5/50753.mp4',.3,3.4,-1950),'wake':('s5/50754.mp4',1.2,6,1300),'bed':('s5/42896.mp4',4.6,7.6,1500),'sofa':('s5/4548.mp4',1,5,-2250),
'yawn':('s5/51324.mp4',2,6.6,1150),'sleepy':('s5/51405.mp4',4.3,7,None)}
CAPSH=json.load(open('new.json'))
W,H=1080,1920
def src(k):
    if k in ST:
        f,a,b,x=ST[k]
        if x is not None and x<0: return (f,a,b,900,1600,-x,560)
        return (f,a,b,1214,2160,x,0) if x is not None else (f,a,b,1080,1920,0,0)
    s,a,b,cap=SH[k][:4];cx=SH[k][4] if len(SH[k])>4 else .5;f=F(s);p,q,r,t=R[f];x,y,w,h=p*1170,q*2532,(r-p)*1170,(t-q)*2532
    Hh=min(h,w*16/9);Ww=Hh*9/16;x+=(w-Ww)/2;y+=(h-Hh)/2;c=cap/1920*Hh;y+=c;Hh-=c;w2=Hh*9/16;x+=(Ww-w2)*cx
    e=lambda v:int(v)//2*2
    return ('in2/' if f[:3]=='12-' else 'in/')+f+'.mp4',a,b,e(w2),e(Hh),e(x),e(y)
def frames(k,n,sp,off):
    f,a,b,w,h,x,y=src(k);a+=off;need=n/30*sp
    if a+need>b+.02: sp=(b-a)/(n/30);need=b-a
    if sp<.7: print('SLOW',k,round(sp,2))
    vf=f'setpts=(PTS-STARTPTS)/{sp},fps=30,crop={w}:{h}:{x}:{y}'+('' if k in ST else ',hqdn3d=1.5:1.2:2.5:2.5')
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{a+.01:.3f}','-t',f'{need+.02:.3f}','-i',f,'-vf',vf,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,check=True).stdout
    v=np.frombuffer(r,np.uint8).reshape(-1,h,w,3)
    return v[np.minimum(np.arange(n),len(v)-1)]
def sharp(im):
    im=cv2.addWeighted(im,1.45,cv2.GaussianBlur(im,(0,0),1.3),-.45,0)
    return cv2.convertScaleAbs(im,alpha=1.03,beta=-3)
def render(n):
    v=CAPSH[n];bf=round(1800/music.S[v['m']][0]);out=f"/home/user/Ethan/posts/new/{n}.mp4"
    tot=sum(s[1] for c,ss in v['v'] for s in ss)*bf;sfx=[];t=0
    for c,ss in v['v']:
        for s in ss:
            if t and len(s)>2 and 'w' in s[2]: sfx.append(('w',t/30))
            if len(s)>2 and 'o' in s[2]: sfx.append(('on',t/30+.1))
            t+=s[1]*bf
    music.save(f'mus/{n}.wav',music.make(v['m'],tot/30,sfx))
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',f'mus/{n}.wav','-af','loudnorm=I=-15:TP=-1.5,aresample=44100','-t',f'{tot/30:.3f}','-c:v','libx264','-crf','14','-preset','veryfast','-threads','2','-maxrate','25M','-bufsize','50M','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
    q=0
    for ci,(c,ss) in enumerate(v['v']):
        cap=cv2.imread(f'cap5/{n}-{ci}.png',-1).astype('f4');cf=0;y0,y1=960,1260;cap=cap[y0:y1]
        for s in ss:
            k,be=s[0],s[1];fl=s[2] if len(s)>2 else '';N=be*bf;sp=s[3] if len(s)>3 else 1;off=s[4] if len(s)>4 else 0
            fr=frames(k,N,sp,off);h,w=fr.shape[1:3]
            for i in range(N):
                u=i/max(N-1,1);z=1.0+.05*u
                if q%2: z=1.06-.05*u
                if k in ST: z+=.0
                if 'w' in fl and i<5: z+=.10*(1-i/5)**2
                if 't' in fl: z*=1.12
                sx=w/W/z;sy=h/H/z;im=cv2.warpAffine(fr[i],np.array([[sx,0,(w-W*sx)/2],[0,sy,(h-H*sy)*.42]],'f8'),(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
                if k not in ST: im=sharp(im)
                if 'o' in fl and i<3: im=cv2.convertScaleAbs(im,alpha=1+.25*(1-i/3),beta=18*(1-i/3))
                cc=cap;al=1
                if ci and cf<5:
                    g=(cf+1)/5;ss_=.88+.12*(1-(1-g)**2);al=g
                    cc=cv2.warpAffine(cap,np.array([[ss_,0,540*(1-ss_)],[0,ss_,150*(1-ss_)]],'f8'),(W,y1-y0),flags=cv2.INTER_LINEAR)
                A=cc[...,3:]/255*al;im[y0:y1]=(im[y0:y1]*(1-A)+cc[...,:3]*A).astype('u1')
                p.stdin.write(im.tobytes());cf+=1
            q+=1
    p.stdin.close();assert p.wait()==0
    subprocess.run(['ffmpeg','-v','error','-y','-i',out,'-vf','fps=2.5,scale=110:-2,tile=26x1','-frames:v','1',f'pro/{n}.png'],check=True)
    return n,round(tot/30,2)
js=r"""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});for(const [f,t] of JSON.parse(process.argv[2])){await p.setContent(`<body style='margin:0;background:transparent'><div style='position:absolute;left:70px;top:980px;width:940px;height:250px;display:flex;align-items:center;justify-content:center;text-align:center;white-space:pre;font:500 68px/1.24 Inter,"Noto Color Emoji";letter-spacing:-.5px;color:#fff;-webkit-text-stroke:5px rgba(0,0,0,.85);paint-order:stroke fill;text-shadow:0 2px 10px rgba(0,0,0,.45)'><span>${t}</span></div>`);const w=await p.evaluate(()=>document.querySelector('span').offsetWidth);if(w>945)console.log('WIDE',f,w);await p.screenshot({path:f,omitBackground:true})}await b.close()})()"""
if __name__=='__main__':
    open('cap5.js','w').write(js);ns=sys.argv[1:] or list(CAPSH)
    subprocess.run(['node','cap5.js',json.dumps([(f'cap5/{n}-{i}.png',c) for n in ns for i,(c,_) in enumerate(CAPSH[n]['v'])])],check=True)
    with Pool(3) as P:
        for r in P.imap_unordered(render,ns): print(*r,flush=True)
