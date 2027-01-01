"""Hanon practice videos, 1920x1080, 30 fps, 50 bpm.
usage: video.py <folder of Salamander mp3s> <work folder> [numbers...]   |   video.py --still <number> <second> <out.png>"""
import sys,os,json,subprocess,wave,bisect,numpy as np
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); D=json.load(open(HERE+'/hanon.json',encoding='utf-8'))
W,H,FPS,BPM=1920,1080,30,50; BEAT=60/BPM; U=BEAT/4; LEAD=4*BEAT; TOP,KT=236,850; PX=7; PPS=PX*FPS; SR=44100
BG,PANEL,INK,SOFT,LINE=(232,241,240),(246,250,249),(28,54,60),(86,112,116),(206,221,220)
COL={'rh':(190,84,104),'lh':(38,104,148)}; PALE={'rh':(246,220,225),'lh':(212,230,241)}
F=lambda f,s:ImageFont.truetype('C:/Windows/Fonts/'+f,s)
fT,fM,fB,fS,fL,fF,fK,fC=F('Candarab.ttf',60),F('segoeui.ttf',28),F('segoeuib.ttf',40),F('segoeui.ttf',23),F('segoeuib.ttf',29),F('segoeuib.ttf',20),F('segoeui.ttf',25),F('Candarab.ttf',130)
L='C C# D Eb E F F# G G# A Bb B'.split(); nm=lambda p:L[p%12]
blk=lambda x:x%12 in(1,3,6,8,10)
def song(k):
    """(start, length, key, hand, finger) in seconds; the last note is held for one measure"""
    d=D[str(k)]; ev=[(i*U,U,d[h][i],h,d[h[0]+'f'][i]) for h in('lh','rh') for i in range(d['n']*8)]; e=d['n']*8*U
    return sorted(ev+[(e,8*U,p,h,0) for h in('lh','rh') for p in d['end'][h]]),e+8*U
def layout(k):
    lo,hi=(36,91) if k==20 else (33,84); nw=sum(not blk(x) for x in range(lo,hi+1)); w=W/nw; K={}; i=0
    for x in range(lo,hi+1):
        if blk(x): K[x]=(i*w-w*.29,i*w+w*.29)
        else: K[x]=(i*w,(i+1)*w); i+=1
    return K
def roll(k,ev,total,K):
    """the whole falling picture as one tall image; time runs upwards, 7 pixels per frame"""
    d=D[str(k)]; hs=int((LEAD+total+2)*PPS)+KT; im=Image.new('RGB',(W,hs),BG); g=ImageDraw.Draw(im); Y=lambda t:hs-round(t*PPS)
    for x,(a,b) in K.items():
        if x%12==0: g.rectangle((a,0,a+1,hs),fill=LINE)
    for m in range(d['n']+1):
        y=Y(LEAD+m*8*U); g.rectangle((0,y-1,W,y),fill=(178,200,199)); g.text((W-16,y-4),str(m+1),font=fK,fill=SOFT,anchor='rs')
        y=Y(LEAD+(m*8+4)*U); g.rectangle((0,y,W,y),fill=(216,229,228))
    for s,l,x,h,f in ev:
        a,b=K[x]; y1=Y(LEAD+s)-3; y0=Y(LEAD+s+l)+3; a+=3; b-=3; g.rounded_rectangle((a,y0,b,y1),10,fill=COL[h]); cy=y1-27
        if f: g.text((a+(b-a)*.28,cy),nm(x),font=fL,fill='white',anchor='mm'); cx=b-(b-a)*.28; g.ellipse((cx-13,cy-13,cx+13,cy+13),fill='white'); g.text((cx,cy-1),str(f),font=fF,fill=COL[h],anchor='mm')
        else: g.text(((a+b)/2,cy),nm(x),font=fL,fill='white',anchor='mm')
    return np.asarray(im),hs
def keys(k,on,K):
    im=Image.new('RGB',(W,H-KT),INK); g=ImageDraw.Draw(im); h=H-KT
    for x,(a,b) in K.items():
        if blk(x): continue
        c=on.get(x); off=x<36; g.rectangle((a+1,4,b-1,h),fill=COL[c[0]] if c else (214,222,222) if off else (252,253,253))
        g.text(((a+b)/2,h-26),nm(x)+(str(x//12-1) if x%12==0 else ''),font=fL if c else fK,fill='white' if c else INK if x%12==0 else SOFT,anchor='mm')
        if c and c[1]: cx=(a+b)/2; g.ellipse((cx-20,h-90,cx+20,h-50),fill='white'); g.text((cx,h-71),str(c[1]),font=fL,fill=COL[c[0]],anchor='mm')
    for x,(a,b) in K.items():
        if blk(x): g.rounded_rectangle((a,0,b,112),5,fill=(44,66,72))
    g.rectangle((0,0,W,3),fill=SOFT); return np.asarray(im)
def header(k,i):
    """i = sixteenth note number, negative during the count-in"""
    d=D[str(k)]; n=d['n']; im=Image.new('RGB',(W,TOP),PANEL); g=ImageDraw.Draw(im); g.rectangle((0,TOP-2,W,TOP),fill=(178,200,199)); m=max(0,i)//8; last=m>=n
    g.text((48,66),f'Hanon No. {k}',font=fT,fill=INK,anchor='lm')
    g.text((48,126),'Last note, hold it' if last else f'Measure {m+1} of {n}, '+('going up' if m<d['turn'] else 'coming down'),font=fM,fill=INK,anchor='lm'); g.text((48,168),d['focus'],font=fS,fill=SOFT,anchor='lm')
    low=not last and any(p<36 for p in d['lh'][m*8:m*8+8])
    if low: g.text((48,204),'B1 is below a 61-key keyboard: leave it out',font=fS,fill=COL['lh'],anchor='lm')
    x0=640
    if last: g.text((x0+380,118),'Right hand E and C, left hand two Cs' if k==20 else 'C in both hands',font=fB,fill=INK,anchor='mm')
    else:
        for h,y in(('rh',66),('lh',166)):
            g.text((x0-18,y),'Right' if h=='rh' else 'Left',font=fS,fill=COL[h],anchor='rm')
            for j in range(8):
                q=m*8+j; x=x0+j*94+(14 if j>3 else 0); act=q==i; g.rounded_rectangle((x,y-40,x+86,y+40),12,fill=COL[h] if act else PALE[h]); c='white' if act else COL[h]
                g.text((x+30,y-1),nm(d[h][q]),font=fB,fill=c,anchor='mm'); g.ellipse((x+48,y-15,x+78,y+15),fill='white'); g.text((x+63,y-1),str(d[h[0]+'f'][q]),font=fF,fill=COL[h],anchor='mm')
    g.text((1872,66),'50 bpm',font=fB,fill=INK,anchor='rm'); b=(i//4)%2
    for j in(0,1): cx=1790+j*58; act=b==j and not(last and i>=n*8+8); g.ellipse((cx-22,136,cx+22,180),fill=INK if act else BG,outline=SOFT,width=2); g.text((cx,157),str(j+1),font=fF,fill='white' if act else SOFT,anchor='mm')
    return np.asarray(im)
def frames(k,only=None,part=False):
    ev,total=song(k); K=layout(k); R,hs=roll(k,ev,total,K); N=int(round((LEAD+total+1.2)*FPS)); hc=kc=None; top=low=None
    for f in range(N) if only is None else [only]:
        i=int(np.floor((f/FPS-LEAD)/U+1e-6)); n=D[str(k)]['n']*8; i=min(i,n+8)
        new=i<0 or i!=hc
        if i!=hc: top=header(k,i); hc=i
        ks=min(i,n) if i<n+8 else -1
        new=new or ks!=kc
        if ks!=kc: t=ks*U+U/2; low=keys(k,{x:(h,g) for s,l,x,h,g in ev if s<=t<s+l} if ks>=0 else {},K); kc=ks
        if part and not new: yield None; continue
        y1=hs-f*PX; mid=R[y1-(KT-TOP):y1]
        if i<0:
            im=Image.fromarray(mid.copy()); g=ImageDraw.Draw(im); g.ellipse((W/2-110,170,W/2+110,390),fill=PANEL,outline=SOFT,width=3); g.text((W/2,284),str((i+16)//4%2+1),font=fC,fill=INK,anchor='mm'); g.text((W/2,430),'Count in',font=fM,fill=INK,anchor='mm'); mid=np.asarray(im)
        yield np.concatenate((top,mid,low)) 
def yuv(a):
    """RGB picture -> full-size Y, U, V (BT.709, video range)"""
    y=(.2126,.7152,.0722); k=219/255; cb=224/255/1.8556; cr=224/255/1.5748
    M=(y[0]*k,y[1]*k,y[2]*k,16.5, -y[0]*cb,-y[1]*cb,(1-y[2])*cb,128.5, (1-y[0])*cr,-y[1]*cr,-y[2]*cr,128.5)
    return [np.asarray(c) for c in Image.fromarray(a).convert('RGB',M).split()]
half=lambda c:np.asarray(Image.fromarray(c).reduce(2))
def video_bytes(k):
    """the same pictures as frames(), converted once and then only cut out, which is much faster"""
    ev,total=song(k); K=layout(k); R,hs=roll(k,ev,total,K); n=D[str(k)]['n']*8; N=int(round((LEAD+total+1.2)*FPS)); h=KT-TOP
    P=[yuv(R[i:i+2000]) for i in range(0,hs,2000)]; Y,Uc,Vc=(np.concatenate([p[j] for p in P]) for j in range(3)); del P,R
    C=[]                                                         # colour planes for even and odd cut positions
    for q in(0,1): e=q+(hs-q)//2*2; C.append((half(Uc[q:e]),half(Vc[q:e])))
    del Uc,Vc; hc=kc=None
    for f,fr in enumerate(frames(k,part=True)):
        if fr is not None: a=yuv(fr); full=(a[0],half(a[1]),half(a[2]))
        if f<round(LEAD*FPS): yield b''.join(p.tobytes() for p in full); continue
        y0=hs-f*PX-h; q=y0%2; u=(y0-q)//2
        yield b''.join((full[0][:TOP].tobytes(),Y[y0:y0+h].tobytes(),full[0][KT:].tobytes(),*(x for j in(1,2) for x in(full[j][:TOP//2].tobytes(),C[q][j-1][u:u+h//2].tobytes(),full[j][KT//2:].tobytes()))))
def samples(src):
    S={}
    for o in range(1,8):
        for n,s in(('C',0),('Ds',3),('Fs',6),('A',9)):
            f=f'{src}/{n}{o}.mp3'
            if os.path.exists(f) and 1<o<7:
                a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-t','6','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2); e=np.abs(a).max(1); S[12*(o+1)+s]=a[max(0,int(np.argmax(e>e.max()*.02))-60):]
    return S
def lowpass(a,fc):
    n=1<<int(np.ceil(np.log2(len(a)))); f=np.fft.rfftfreq(n,1/SR); return np.fft.irfft(np.fft.rfft(a,n,axis=0)/np.sqrt(1+(f/fc)**4)[:,None],n,axis=0)[:len(a)]
def sound(k,S,out):
    ev,total=song(k); mix=np.zeros((int(SR*(LEAD+total+1.2)),2),np.float32); C={}; rng=np.random.default_rng(k)
    for s,l,x,h,f in ev:
        if x not in C:
            r=min(S,key=lambda q:abs(q-x)); q=2**((x-r)/12); i=np.arange(0,min(len(S[r])-1,SR*4*q),q); j=i.astype(int); fr=(i-j)[:,None]; C[x]=lowpass(S[r][j]*(1-fr)+S[r][j+1]*fr,6500).astype(np.float32)
        y=C[x][:int((l+.5)*SR)].copy(); rel=int(l*.97*SR); y[rel:]*=np.exp(-np.arange(len(y)-rel)/SR/.07)[:,None]
        beat=round(s/U)%4==0; o=int((LEAD+s)*SR); q=min(len(y),len(mix)-o); mix[o:o+q]+=y[:q]*(.62 if beat else .52)*(.92 if h=='lh' else 1)*rng.uniform(.97,1.03)
    tt=np.arange(int(.06*SR))/SR; pk=np.abs(mix).max()
    for b in range(4+D[str(k)]['n']*2):                                   # soft metronome
        c=np.sin(2*np.pi*(1250 if b%2==0 else 950)*tt)*np.exp(-tt/.011)*pk*(.30 if b<4 else .13); o=int(b*BEAT*SR); mix[o:o+len(c)]+=c[:,None]
    Lr=int(SR*1.4); t=np.arange(Lr)/SR; ir=rng.standard_normal((Lr,2))*np.exp(-t/.25)[:,None]; ir[:int(.015*SR)]=0; ir=lowpass(ir,3000); ir/=np.sqrt((ir**2).sum(0)); n=1<<int(np.ceil(np.log2(len(mix)+Lr)))
    y=mix+.10*np.stack([np.fft.irfft(np.fft.rfft(mix[:,c],n)*np.fft.rfft(ir[:,c],n),n)[:len(mix)] for c in(0,1)],1); q=int(1.0*SR); y[-q:]*=np.linspace(1,0,q)[:,None]; y*=.85/np.abs(y).max()
    with wave.open(out,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype('<i2').tobytes())
def make(a):
    k,src,work=a; wav=f'{work}/{k:02}.wav'; tmp=f'{work}/{k:02}.mp4'; sound(k,samples(src),wav)
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-c:v','libx264','-preset','veryfast','-tune','animation','-crf','20','-g','60','-threads','1','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',tmp],stdin=subprocess.PIPE)
    for f in video_bytes(k): p.stdin.write(f)
    p.stdin.close(); assert p.wait()==0; out=os.path.join(os.path.dirname(HERE),'videos',f'Hanon {k:02}.mp4'); os.makedirs(os.path.dirname(out),exist_ok=True); import shutil; shutil.move(tmp,out); os.remove(wav); return k
if __name__=='__main__':
    if sys.argv[1]=='--still': Image.fromarray(next(frames(int(sys.argv[2]),round(float(sys.argv[3])*FPS)))).save(sys.argv[4]); sys.exit()
    todo=[int(x) for x in sys.argv[3:]] or range(1,21)
    with Pool(2) as P:
        for k in P.imap_unordered(make,[(k,sys.argv[1],sys.argv[2]) for k in todo]): print('done',k,flush=True)
