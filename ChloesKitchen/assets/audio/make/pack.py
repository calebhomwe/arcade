# puts every take and loop into a few files, encodes them, writes src/41_sounds.js, files.json and CREDITS.md
import sys, os, subprocess, hashlib, json, glob
import sfx, lib as L, numpy as np, soundfile as sf
GAME=os.environ.get('CHLOE_GAME','/home/claude/arcade-chloe/ChloesKitchen'); OUT=GAME+'/assets/audio'; TMP=L.ROOT+'/build/tmp'; os.makedirs(TMP,exist_ok=True); os.makedirs(OUT,exist_ok=True)
SR=L.SR; MARK=.060; HEAD=.150
def marker(n):                             # a 1 kHz pulse; the game looks for its peak to find the true zero, then never plays it
    t=np.arange(n)/SR-MARK; return .9*np.exp(-.5*(t/.0011)**2)*np.cos(2*np.pi*1000*t)
def encode(wav,name,kbps,ch,rate):
    mp3=f'{TMP}/{name}.mp3'
    subprocess.run(['ffmpeg','-v','error','-y','-i',wav,'-ac',str(ch),'-ar',str(rate),'-c:a','libmp3lame','-b:a',f'{kbps}k','-compression_level','0']+(['-joint_stereo','1'] if ch==2 else [])+['-map_metadata','-1','-id3v2_version','0','-write_id3v1','0',mp3],check=True)
    d=open(mp3,'rb').read(); h=hashlib.sha1(d).hexdigest()[:6]; fn=f'{name}-{h}.mp3'
    for o in glob.glob(f'{OUT}/{name}-*.mp3'): os.remove(o)
    open(f'{OUT}/{fn}','wb').write(d); return fn,len(d)
def check(fn,wav,ch):                      # decode again, line up on the marker, report the error
    y=subprocess.run(['ffmpeg','-v','error','-i',f'{OUT}/{fn}','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout; y=np.frombuffer(y,np.float32); x,_=sf.read(wav,always_2d=True); x=x.mean(1)
    p=int(np.argmax(np.abs(y[:int(.2*SR)]))); off=p-int(round(MARK*SR)); return off
RATE=dict(cut=(48,32000),egg=(48,32000),dough=(40,32000),cook=(48,32000),water=(48,32000),serve=(48,32000),ui=(48,32000))
def main(music=True):
    for f in sfx.ALL: f()
    M=json.load(open(TMP+'/medal.json')) if False else None
    for k in ('bronze','silver','gold'):
        p=f'{L.ROOT}/build/music/medal_{k}.wav'
        if os.path.exists(p): x,_=sf.read(p,always_2d=True); x=x.mean(1); sfx.G['medal_'+k]=dict(pack='ui',takes=[L.limit(x*L.db(-19-L.lufs(x)),-3)])
    packs={}; man={}; loops={}
    for n,g in sfx.G.items(): packs.setdefault(g['pack'],[]).append((n,g))
    files={}; total=0
    for p,items in packs.items():
        buf=[marker(int(HEAD*SR))]; pos=int(HEAD*SR)
        for n,g in [i for i in items if not i[1].get('loop')]:
            T=[]
            for x in g['takes']: T+=[round(pos/SR,4),round(len(x)/SR,4)]; buf+= [x,np.zeros(int(.045*SR))]; pos+=len(x)+int(.045*SR)
            man[n]=(p,T)
        for n,g in [i for i in items if i[1].get('loop')]:
            x=g['takes'][0]; a=int(.07*SR); b=int(.10*SR); r=np.tile(x,3); y=r[len(x)-a:2*len(x)+b].copy(); y[:200]*=np.linspace(0,1,200); y[-400:]*=np.linspace(1,0,400)
            loops[n]=(p,round((pos+a)/SR,5),round(len(x)/SR,5)); buf+=[y,np.zeros(int(.03*SR))]; pos+=len(y)+int(.03*SR)
        x=np.concatenate(buf); w=f'{TMP}/{p}.wav'; sf.write(w,x,SR); kb,rt=RATE[p]; fn,sz=encode(w,p,kb,1,rt); files[p]=fn; total+=sz
        print(f"{p:6s} {len(x)/SR:6.1f}s {sz/1024:6.0f} KB {fn} shift {check(fn,w,1)} samples")
    mus={}
    for w in sorted(glob.glob(L.ROOT+'/build/music/*_[A-Z].wav')):
        n,s=os.path.basename(w)[:-4].split('_'); x,_=sf.read(w,always_2d=True); 
        import songs; f,al=songs.PIECES[n]
        if s not in al: continue
        ln=json.load(open(L.ROOT+'/build/music/len.json'))[f'{n}_{s}']; h=np.repeat(marker(int(HEAD*SR))[:,None],2,1); y=np.concatenate([h,x]); t=f'{TMP}/m_{n}_{s}.wav'; sf.write(t,y,SR)
        fn,sz=encode(t,f'music-{n}-{s.lower()}',64,2,32000); total+=sz; mus.setdefault(n,{})[s]=[fn,round(ln,4)]; print(f"{n}_{s} {len(x)/SR:5.1f}s {sz/1024:5.0f} KB shift {check(fn,t,2)}")
    js='/* written by assets/audio/make/pack.py: where every recording sits inside its file. Times in seconds from the file\'s own zero.\n   s: name -> [pack, start,length, start,length, ...]   l: loop -> [pack, start, length]   m: tune -> section -> [file, bars in seconds] */\nconst SND='+json.dumps(dict(dir='assets/audio/',mark=MARK,head=HEAD,f=files,s={k:[v[0]]+v[1] for k,v in man.items()},l={k:list(v) for k,v in loops.items()},m=mus),separators=(',',':'))+';\n'
    open(GAME+'/src/41_sounds.js','w').write(js)
    fj=GAME+'/files.json'; F=json.load(open(fj)) if os.path.exists(fj) else []; F=[f for f in F if not f.startswith('assets/audio/')]+sorted('assets/audio/'+os.path.basename(f) for f in glob.glob(OUT+'/*.mp3')); open(fj,'w').write('[\n'+',\n'.join(' '+json.dumps(f) for f in F)+'\n]\n')
    json.dump({k:sorted(v) for k,v in L.USED.items()},open(L.ROOT+'/build/used.json','w'),indent=0)
    print('total',round(total/1048576,2),'MB,',len(js),'bytes of manifest')
if __name__=='__main__': main()
