import subprocess,cv2,numpy as np,wave,glob,os,importlib.util,onnxruntime as o
from concurrent.futures import ThreadPoolExecutor
import new as N
L='/home/user/Ethan/library'
c=cv2.VideoCapture('in2/12-50-38.mp4');c.set(0,9000);im=c.read()[1];H,w=im.shape[:2];g=im.max(2);g[:int(.06*H)]=0
r=np.where((g>24).mean(1)>.3)[0];q=np.where((g[r[0]:r[-1]]>24).mean(0)>.3)[0];N.R['12-50-38']=((q[0]+3)/w,(r[0]+3)/H,(q[-1]-2)/w,(r[-1]-2)/H)
N.SH.update({'sofaw':('12-50-59',5.35,10.1,0),'bl1':('12-50-38',8.05,9.65,0),'bl2':('12-50-38',9.85,11.2,0),'t1':('12-49-09',1.1,3.65,0),'sm1':('12-49-09',6.3,9.4,0),'sink':('12-53-27',2.62,4.28,565)})
for k in('G0','G1','G3'): N.SH[k]=N.SH[k][:3]+(525,)
for k in('P1','P2','U1','U2'): N.SH[k]=N.SH[k][:3]+(445,)
D={'c1':'cucumber-woman puts cucumbers on','c2':'cucumber-woman cucumbers on, pulls a face','v':'cucumber-woman puts glasses on','h1':'cucumber-woman glasses on, husband behind','h2':'cucumber-woman glasses on, husband in doorway then leaves','sofaw':'cucumber-woman takes glasses off and smiles, husband on sofa','g':'grey-hair-man glasses on then shocked laugh','mir':'grey-hair-man mirror selfie, wife staring','sink':'hands press button over sink','k1':'hands unfold glasses in kitchen','k2':'hands light switches on in kitchen','t1':'bun-woman tired, points at eye','w1':'bun-woman puts glasses on','sm1':'bun-woman takes glasses off and smiles','cp':'couple smiling, boyfriend laughing behind','b1':'hands open the box','b2':'hands lift glasses out of box','f1':'hands unfold glasses by sofa','f2':'hands light switches on by sofa','mu':'mum and daughter laughing, glasses on','mu2':'mum takes glasses off, daughter watching','bl1':'blonde-woman takes glasses off in bed','bl2':'blonde-woman points under eye',
'A1':'curly-man puts glasses on','A2':'curly-man side profile, glasses on','A3':'curly-man turns head, glasses on','A4':'curly-man shirtless, glasses on','U1':'hands unfold glasses on desk','U2':'hands light switches on at desk','P1':'grey-tshirt-man puts glasses on','P2':'grey-tshirt-man surprised, talking','D1':'jacket-man puts glasses on','D2':'bedroom-man big smile','G0':'red-hair-woman tired, touches eyes','G1':'red-hair-woman lifts glasses up','G3':'red-hair-woman smiling','W1':'robe-woman puts glasses on','W2':'hands unbox in bathroom','W3':'hands light switches on in bathroom','M0':'brown-tshirt-man tired, rubs eye','M2':'brown-tshirt-man puts glasses on','M3':'brown-tshirt-man takes glasses off outside, smiles','M4':'hands unfold and light on, patterned cover','N0':'white-tshirt-man tired, rubs eye','N2':'white-tshirt-man puts glasses on','N3':'white-tshirt-man taps glasses','N4':'white-tshirt-man takes glasses off on balcony, smiles','N5':'hands unfold and light on, dark sofa','B0':'blazer-woman talking to camera','B1':'blazer-woman glasses on','J1':'long-hair-woman glasses on then off','J2':'long-hair-woman smiling'}
def go(k):
    f,a,b,w,h,x,y=N.src(k)
    if N.SH[k][3]==0: x+=int(w*.02)//2*2;y+=int(h*.02)//2*2;w=int(w*.96)//2*2;h=int(h*.96)//2*2
    n=D[k].replace(',','').replace(' ','-')+'.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',f,'-an','-vf',f'fps=30,crop={w}:{h}:{x}:{y}','-c:v','libx264','-crf','15','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',f'{L}/shots/{n}'],check=True)
    return n,round(b-a,1),w,os.path.basename(f)[:-4]
with ThreadPoolExecutor(4) as e: R=sorted(e.map(go,D))
d=os.path.dirname(importlib.util.find_spec('silero_vad').origin)+'/data/silero_vad.onnx';S=[]
op=o.SessionOptions();op.intra_op_num_threads=1;s=o.InferenceSession(d,op)
for f in sorted(glob.glob('in/*.mp4')+glob.glob('in2/*.mp4')):
    b=os.path.basename(f)[:-4]
    if b in('12-52-54','23-10-22','23-10-52','23-04-45','23-08-52','23-08-43'): continue
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-vn','-ac','1','-ar','16000','au/t.wav','-vn','-c:a','copy',f'{L}/audio/{b}.m4a'],check=True)
    w=wave.open('au/t.wav');y=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f4')/32768;st=np.zeros((2,1,128),'f4');cc=np.zeros(64,'f4');p=[]
    for i in range(0,len(y)-512,512): q,st=s.run(None,{'input':np.concatenate([cc,y[i:i+512]])[None],'state':st,'sr':np.array(16000,'int64')});cc=y[i+448:i+512];p.append(q[0,0])
    m=float(np.mean(np.array(p)>.5));S.append((b,round(len(y)/16000,1),'mostly instrumental' if m<.15 else 'some singing or talking' if m<.6 else 'singing or talking'))
t='# Clip library\n\nEvery shot has the old text cropped out. Shots with the same person name can be cut together into one story.\n\n## Shots\n\n| File | Seconds | Width | From recording |\n|---|---|---|---|\n'+''.join(f'| {a} | {b} | {c} | {d} |\n' for a,b,c,d in R)
t+='\n## Sound\n\nVoice check is automatic, so listen before using. The songs may be copyrighted.\n\n| File | Seconds | Sounds like |\n|---|---|---|\n'+''.join(f'| {a}.m4a | {b} | {c} |\n' for a,b,c in S)
t+='\n## Not used\n\n- 12-52-54: the box shows another brand, Botanique Paris\n- 23-10-22 and 23-10-52: look like real people, permission not confirmed\n- 23-04-45 and 23-08-52: too low quality\n- 23-08-43: too short\n'
open(L+'/INDEX.md','w').write(t);print(len(R),'shots',len(S),'sounds',*S,sep='\n')
