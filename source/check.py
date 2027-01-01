"""Checks the finished videos: format, full decode, lit keys and sounding letters against hanon.json. usage: check.py [numbers...]"""
import sys,os,json,subprocess,numpy as np
from multiprocessing import Pool
import video as v
def one(k):
    f=os.path.join(os.path.dirname(v.HERE),'videos',f'Hanon {k:02}.mp4'); p=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration:stream=codec_name,width,height,r_frame_rate,nb_frames','-of','json',f],capture_output=True).stdout); s=p['streams'][0]
    d=v.D[str(k)]; n=d['n']*8; K=v.layout(k); ev,total=v.song(k); N=round((v.LEAD+total+1.2)*v.FPS); bad=[]
    if not(s['codec_name']=='h264' and (s['width'],s['height'],s['r_frame_rate'])==(1920,1080,'30/1') and int(s['nb_frames'])==N and p['streams'][1]['codec_name']=='aac'): bad.append(('format',s,N))
    # every frame is decoded; one row of the keyboard (finger-free height) is kept
    q=subprocess.run(['ffmpeg','-v','error','-threads','1','-i',f,'-vf','crop=1920:2:0:976,format=rgb24','-f','rawvideo','-'],capture_output=True); a=np.frombuffer(q.stdout,np.uint8).reshape(-1,2,1920,3)
    if q.stderr or len(a)!=N: bad.append(('decode',q.stderr[:200],len(a)))
    col={h:np.array(c) for h,c in v.COL.items()}
    def lit(fr):
        r=set()
        for x,(l,t) in K.items():
            if v.blk(x): continue
            c=a[fr,0,int(l)+6:int(l)+12].mean(0)
            for h in col:
                if np.abs(c-col[h]).max()<25: r.add((x,h))
        return r
    notes=0
    for i in range(n+1):
        want={(x,h) for s0,l,x,h,g in ev if abs(s0-i*v.U)<1e-6}; f0=round((v.LEAD+i*v.U)*v.FPS)
        for fr in (f0,f0+8):                                             # first and last frame of each note
            if lit(fr)!=want: bad.append(('keys',i//8+1,i%8+1,fr-f0))
        notes+=len(want)
    if lit(f0-9*4*4-1)==set() or lit(5)!=set(): bad.append('count-in')
    w=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','22050','-f','f32le','-'],capture_output=True).stdout,np.float32); ok=0; off=[]
    for i in range(n):
        o=int((v.LEAD+i*v.U)*22050); z=np.abs(np.fft.rfft(w[o+1100:o+6400]*np.hanning(5300),65536)); hz=lambda x:440*2**((x-69)/12)
        e={x:max(z[int(hz(x+12*j)*65536/22050)-9:int(hz(x+12*j)*65536/22050)+10].max() for j in(0,1)) for x in range(d['rh'][i]-6,d['rh'][i]+6) if not v.blk(x)}   # which letter is loudest
        m=max(e,key=e.get); ok+=(m==d['rh'][i]); 
        if m!=d['rh'][i]: off.append((i//8+1,i%8+1,v.nm(d['rh'][i]),v.nm(m)))
    e=np.array([np.sqrt((w[j:j+110]**2).mean()) for j in range(0,len(w)-110,110)]); g=np.maximum(0,np.diff(np.log(e+1e-4))); sh=[sum(g[round((v.LEAD+i*v.U)*22050/110)+j] for i in range(n)) for j in range(-15,16)]
    return k,p['format']['duration'],notes,bad[:5],f'{ok}/{n}',off[:4],(int(np.argmax(sh))-15)*5,round(20*np.log10(np.abs(w).max()),1)
if __name__=='__main__':
    todo=[int(x) for x in sys.argv[1:]] or range(1,21)
    with Pool(2) as P:
        for r in P.imap(one,todo): print('No. %d  %ss  notes %d  problems %s  letters heard %s %s  sync %+d ms  peak %s dB'%r,flush=True)
