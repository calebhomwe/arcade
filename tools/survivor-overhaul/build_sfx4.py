#!/usr/bin/env python3
"""Adds the calmer level-up, pickup, reward and slot-machine sounds to assets/sfx3 from CC0 recordings: each sound is a layered mix [file, delay_ms, gain_dB, pitch, optional ffmpeg filter]."""
import csv,os,subprocess,sys,json,urllib.parse,re
SRC='/tmp/sfxsrc';OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True);os.makedirs(SRC+'/dl',exist_ok=True)
R=[r['path'] for r in csv.DictReader(open(SRC+'/cat.csv'))]
def find(n):
    if '/' in n: m=[p for p in R if n in p]
    else: m=[p for p in R if p.split('/')[-1]==n]
    if not m: raise SystemExit('missing '+n)
    return m[0]
used={}
def get(n):
    p=find(n);d=SRC+'/dl/'+re.sub(r'[^A-Za-z0-9.]','_',p)
    if not os.path.exists(d) or os.path.getsize(d)<200:
        subprocess.run(['curl','-sf','-m','60','-o',d,'https://raw.githubusercontent.com/Robj1925/free-sfx-library/HEAD/'+urllib.parse.quote(p)],check=True)
    used[p]=1;return d
W='warfork-cc0/sounds/weapons/'
S={ # calmer set: no mallets, steel drums or chip-tune notes. name:(max_seconds,[variants of layers])
 'lvl':(.55,[[['whoosh-medium-soft.wav',0,-2,1.15,'lowpass=f=5200'],['impact-heavy-soft.wav',70,0,.62,'lowpass=f=900'],['shimmer-short-soft.wav',60,-15,.8,'lowpass=f=6500']],[['whoosh-medium-soft.wav',0,-2,1.05,'lowpass=f=4800'],['impact-heavy-soft.wav',80,0,.58,'lowpass=f=900'],['shimmer-short-soft.wav',70,-15,.72,'lowpass=f=6500']],[['whoosh-medium-soft.wav',0,-2,1.25,'lowpass=f=5600'],['impact-heavy-soft.wav',60,0,.66,'lowpass=f=900'],['shimmer-short-soft.wav',50,-15,.88,'lowpass=f=6500']]]),
 'gem':(.09,[[['pop-small-bubble.wav',0,0,p,'lowpass=f=2600']] for p in (.8,.88,.95,1.03)]),
 'cash':(.4,[[['money-coin-drop.wav',0,0,p,'lowpass=f=7500']] for p in (.95,1.02,1.08)]),
 'reveal':(1.1,[[['shimmer-medium-soft.wav',0,-4,.85,'lowpass=f=7000'],['boom-hit-soft.wav',0,0,1],['whoosh-medium-soft.wav',0,-4,1]]]),
 'mission':(.5,[[['shimmer-short-soft.wav',0,0,.75,'lowpass=f=5200'],['mechanical-latch-light.wav',0,-6,1]]]),
 'wave':(1.2,[[['impact-deep-soft.wav',0,0,.9],['whoosh-slow-hard.wav',0,-6,1.1,'lowpass=f=5000']]]),
 'relicb':(1.3,[[['boom-hit-soft.wav',0,0,.9],['reverse-whoosh-medium-soft.wav',0,-3,1.2],['shimmer-medium-sparkle.wav',90,-9,.8,'lowpass=f=7000']]]),
 'winb':(1.6,[[['jingles_HIT15.ogg',0,0,.9],['boom-hit-strong.wav',0,-3,1],['impact-deep-hard.wav',0,-4,1]]]),
 'fuse':(.8,[[['metal-hammer-hit-1.wav',0,0,.9],['whoosh-fast-medium.wav',0,-5,1],['shimmer-short-soft.wav',60,-12,.8]]]),
 'lever':(.55,[[['mechanical-ratchet-heavy.wav',0,0,.9],['mechanical-latch-heavy.wav',330,0,.8]]]),
 'reel':(.05,[[['mechanical-switch-light.wav',0,0,p,'lowpass=f=5000']] for p in (.9,1,1.1)]),
 'stop':(.3,[[['mechanical-latch-heavy.wav',0,0,p],['impact-medium-firm.wav',0,-2,p*.9]] for p in (.85,.95,1.06)]),
 'pour':(1.1,[[['money-coins-pour.wav',0,0,1],['money-coin-stack.wav',200,-4,1]]]),
 'tense':(1.0,[[['riser-1s-strong.wav',0,0,1.05,'lowpass=f=4000']]]),
 'bigwin':(2.2,[[['jingles_HIT11.ogg',0,0,.95],['boom-hit-strong.wav',0,-2,.9],['money-coins-pour.wav',350,-3,1],['money-coins-pour.wav',1050,-5,.93]]]),
}
TIGHT={'gem','cash','reel','stop'} # start on the hit
manifest={};SR=32000
for name,(mx,vs) in S.items():
    fl=[]
    for vi,layers in enumerate(vs):
        cmd=['ffmpeg','-hide_banner','-loglevel','error','-y'];fc=[]
        for i,L in enumerate(layers):
            cmd+=['-i',get(L[0])]
            x=f'[{i}:a]aformat=channel_layouts=mono,aresample=44100,silenceremove=start_periods=1:start_threshold=-46dB:start_silence=0.002,asetrate={int(44100*L[3])},aresample={SR}'
            if len(L)>4: x+=','+L[4]
            # level every layer to the same peak first so the dB offsets mean something
            fc.append(x+f',aformat=sample_fmts=fltp[a{i}]')
        # pass 1 per layer peak
        gains=[]
        for i,L in enumerate(layers):
            r=subprocess.run(['ffmpeg','-hide_banner','-i',get(L[0]),'-af',fc[i][len(f'[{i}:a]'):].replace(f'[a{i}]','')+',volumedetect','-f','null','-'],capture_output=True,text=True).stderr
            pk=float(re.search(r'max_volume: (-?[\d.]+)',r).group(1));gains.append(-3-pk+L[2])
        g=';'.join(fc)+';'+';'.join(f'[a{i}]volume={gains[i]:.2f}dB,adelay={L[1]}[b{i}]' for i,L in enumerate(layers))
        fo=min(.35,mx*.4)
        g+=';'+''.join(f'[b{i}]' for i in range(len(layers)))+f'amix=inputs={len(layers)}:normalize=0:duration=longest,highpass=f=35,atrim=0:{mx},afade=t=out:st={mx-fo:.3f}:d={fo:.3f},alimiter=limit=0.89:level=true'+(',silenceremove=start_periods=1:start_threshold=-27dB:start_silence=0.003' if name in TIGHT else '')+'[o]'
        ext='wav' if mx<=.6 else 'mp3';f=f'{name}{vi+1 if len(vs)>1 else ""}.{ext}'
        cmd+=['-filter_complex',g,'-map','[o]','-ac','1','-ar',str(SR)]+(['-c:a','pcm_s16le'] if ext=='wav' else ['-c:a','libmp3lame','-b:a','80k'])+[OUT+'/'+f]
        subprocess.run(cmd,check=True);fl.append(f)
    manifest[name]=fl
# QA: duration, RMS of loudest 100 ms, onset
import wave,array,math
q={}
for n,fl in manifest.items():
    for f in fl:
        raw=subprocess.run(['ffmpeg','-loglevel','error','-i',OUT+'/'+f,'-f','s16le','-ac','1','-ar','32000','-'],capture_output=True).stdout
        a=array.array('h',raw);w=3200;hop=800
        e=[math.sqrt(sum(v*v for v in a[i:i+w:4])/(w/4))/32768 for i in range(0,max(1,len(a)-w//2),hop)]
        on=next((i for i,v in enumerate(a) if abs(v)>1600),0)/32
        q[f]=(round(len(a)/32000,2),round(20*math.log10(max(e)+1e-6),1),round(on,1))
json.dump({'m':manifest,'q':q},open(SRC+'/manifest4.json','w'))
for f,v in q.items(): print(f'{f:18s} dur {v[0]:5.2f}s  loud {v[1]:6.1f} dB  onset {v[2]:6.1f} ms')
open(SRC+'/used4.txt','w').write('\n'.join(sorted(used)))
print(sum(os.path.getsize(OUT+'/'+f) for f in q)//1024,'KB',len(q),'files')
