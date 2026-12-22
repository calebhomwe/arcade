#!/usr/bin/env python3
"""Builds assets/sfx3 from CC0 recordings: each sound is a layered mix [file, delay_ms, gain_dB, pitch, optional ffmpeg filter]."""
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
S={ # name:(max_seconds, [variants of layers])
 'kunai':(.3,[[['Whistle 2.wav',0,0,1.1]],[['Whistle 3.wav',0,0,1.05]],[['Swish 4.wav',0,0,1.2]]]),
 'slash':(.6,[[[W+'blade_strike1.ogg',0,0,1.05],['Swish 1.wav',0,-3,1]],[[W+'blade_strike2.ogg',0,0,1.1],['Swish 5.wav',0,-3,1]],[[W+'blade_strike3.ogg',0,0,1.05],['Slash.wav',10,-3,1]]]),
 'swing':(.5,[[['Classic Swish 1.wav',0,0,.85],['impact-heavy-soft.wav',90,-4,1]],[['Classic Swish 2.wav',0,0,.8],['impact-heavy-firm.wav',90,-5,.95]]]),
 'throw':(.5,[[['Swish 2.wav',0,0,.9]],[['Swish 3.wav',0,0,1]]]),
 'shotgun':(.95,[[[W+'riotgun_fire_strong.ogg',0,0,p],['impact-heavy-hard.wav',0,-3,.8]] for p in (.94,1,1.05)]),
 'gatling':(.17,[[[W+'machinegun_fire.ogg',0,0,p]] for p in (.94,1,1.06,1.1)]),
 'rifle':(.24,[[[W+'machinegun_fire.ogg',0,0,p]] for p in (1.2,1.27,1.33)]),
 'rocket':(.9,[[[W+'rocket_fire_strong.ogg',0,0,1],['whoosh-medium-hard.wav',0,-8,.9]]]),
 'boom':(1.3,[[[W+'gren_strong_explosion1.ogg',0,0,1],['boom-hit-soft.wav',0,-5,1]],[[W+'gren_strong_explosion2.ogg',0,0,.95],['boom-hit-soft.wav',0,-5,.95]],[['sci-fi-sounds/Audio/explosionCrunch_001.ogg',0,-1,1],['boom-hit-soft.wav',0,-5,1.05]]]),
 'bigboom':(2.2,[[[W+'rocket_strong_explosion.ogg',0,0,.85],['boom-hit-strong.wav',0,-3,.9],['lowFrequency_explosion_000.ogg',0,-4,1]]]),
 'zap':(.8,[[[W+'electrobolt_strong.ogg',0,0,1],['Misc/ogg/Electric3.ogg',0,-6,1]],[[W+'electrobolt_strong.ogg',0,0,1.1],['Misc/ogg/Electric2.ogg',0,-7,1.1]]]),
 'fire':(1.0,[[['glass_01.ogg',0,-3,1],['spell_fire_01.ogg',60,0,1]],[['glass_03.ogg',0,-3,1],['spell_fire_02.ogg',60,0,1]]]),
 'void':(.75,[[['forceField_001.ogg',0,0,.8]],[['forceField_003.ogg',0,0,.75]]]),
 'hit':(.22,[[['impactPunch_medium_00%d.ogg'%i,0,0,1.15]] for i in (0,1,2,3)]),
 'pop':(.16,[[['Thunk 1.wav',0,0,1.35],['impact-light-soft.wav',0,-4,1]],[['Thunk 2.wav',0,0,1.4],['impact-light-soft.wav',0,-4,1.1]],[['impactPunch_medium_004.ogg',0,0,1.6]]]),
 'hurt':(.5,[[['impactPunch_heavy_001.ogg',0,0,.9],['impact-deep-soft.wav',0,-4,1.1]],[['impactPunch_heavy_003.ogg',0,0,.9],['impact-deep-soft.wav',0,-4,1.15]]]),
 'punch':(.9,[[['whoosh-fast-hard.wav',0,-4,1.1],['soundkit',0,0,1]] for _ in ()] or [[['impactPunch_heavy_000.ogg',0,0,.82],['impact-deep-hard.wav',0,-2,1],['explosionCrunch_000.ogg',20,-8,1.1]],[['impactPunch_heavy_002.ogg',0,0,.8],['impact-deep-hard.wav',0,-2,.95],['explosionCrunch_000.ogg',20,-8,1.2]],[['impactPunch_heavy_004.ogg',0,0,.85],['impact-deep-firm.wav',0,-2,1],['explosionCrunch_000.ogg',20,-8,1]]]),
 'blink':(.35,[[['whoosh-fast-hard.wav',0,0,1.15],['teleport_01.ogg',0,-6,1.2]]]),
 'ki':(.26,[[[W+'plasmagun_strong%d.ogg'%i,0,0,1.05]] for i in (1,2,3)]),
 'charge':(.62,[[['riser-1s-strong.wav',0,0,1.9],[W+'electrobolt_hum.ogg',0,-4,1.3,'afade=t=in:d=0.5']]]),
 'beam':(1.05,[[[W+'instagun_strong.ogg',0,0,.85],[W+'laser_strong_fire.ogg',0,-3,.8],['thrusterFire_001.ogg',0,-5,1.2,'tremolo=f=22:d=0.5'],['impact-deep-hard.wav',0,-4,.9]]]),
 'cometcharge':(1.15,[[['reverse-whoosh-long-strong.wav',0,0,1.15],[W+'electrobolt_hum.ogg',0,-7,.8,'afade=t=in:d=0.9'],['Twirl Smol 1.wav',0,-10,.8]]]),
 'fling':(.8,[[['whoosh-slow-hard.wav',0,0,1.25]]]),
 'ascend':(3.4,[[['impact-deep-hard.wav',0,0,.85],['boom-hit-strong.wav',0,-2,1],['thrusterFire_002.ogg',60,-3,1.15,'tremolo=f=13:d=0.7,afade=t=out:st=1.8:d=1.5'],['thrusterFire_004.ogg',60,-8,1.7,'tremolo=f=19:d=0.6,afade=t=out:st=1.8:d=1.4'],['Misc/ogg/Electric2.ogg',250,-9,1],['Misc/ogg/Electric3.ogg',950,-9,.9],['Misc/ogg/Electric2.ogg',1600,-12,1.15]]]),
 'zen':(2.6,[[['gong_01.ogg',0,-3,1.3],['airy-shimmer-riser.wav',0,-4,1.5],['reverse-whoosh-medium-soft.wav',0,-4,1],['boom-hit-soft.wav',0,-6,1]]]),
 'dodge':(.32,[[['whoosh-fast-hard.wav',0,0,1.25]],[['whoosh-fast-medium.wav',0,0,1.4]]]),
 'dash':(.4,[[['whoosh-fast-medium.wav',0,0,.9]],[['whoosh-fast-hard.wav',0,-1,.85]]]),
 'roar':(2.4,[[['beast_or_animal/Growl 1.wav',0,0,.72],['boom-hit-strong.wav',0,-5,.8]]]),
 'enrage':(1.6,[[['80-CC0-creature-SFX/roar_02.ogg',0,0,.75],['80-CC0-creature-SFX/monster_04.ogg',0,-4,.7],['impact-deep-hard.wav',0,-3,.8]]]),
 'warn':(1.5,[[['bass-808-medium.wav',0,-2,1],['80-CC0-creature-SFX/monster_01.ogg',80,-3,.7]]]),
 'thunder':(3.2,[[['sfx100v2_thunder_01.ogg',0,0,1]]]),
 'deny':(.35,[[[W+'weapon_noammo.ogg',0,0,1]]]),
 'levelup':(1.3,[[['jingles_STEEL10.ogg',0,0,1],['whoosh-medium-soft.wav',0,-9,1.2]]]),
 'relic':(1.6,[[['jingles_STEEL07.ogg',0,0,1],['boom-hit-soft.wav',0,-4,1]]]),
 'win':(1.7,[[['jingles_STEEL02.ogg',0,0,1],['jingles_HIT15.ogg',0,-6,1]]]),
 'lose':(2.4,[[['boom-drop-soft.wav',0,0,1],['power-down-sweep.wav',0,-9,.8]]]),
 'shield':(.9,[[['warfork-cc0/sounds/items/shell_hit.ogg',0,0,1]]]),
 'crate':(1.6,[[['warfork-cc0/sounds/items/shell_pickup.ogg',0,0,1.1],['metal_hit_02.ogg',0,-6,1]]]),
 'merge':(1.2,[[['metal-hammer-hit-1.wav',0,0,1.1],['digital-power-up.wav',60,-7,1]]]),
 'equip':(.5,[[['warfork-cc0/sounds/items/weapon_pickup.ogg',0,0,1]]]),
 'place':(.5,[[['sfx100v2_metal_hit_01.ogg',0,0,1.1],['impact-heavy-soft.wav',0,-3,1]]]),
 'bark':(.45,[[['barking_01.ogg',0,0,1.15]],[['barking_02.ogg',0,0,1.2]]]),
 'heal':(.9,[[['warfork-cc0/sounds/items/health_25.ogg',0,0,1]]]),
 'bass':(1.0,[[['bass-808-short.wav',0,0,.9],['impact-deep-soft.wav',0,-6,1]]]),
}
TIGHT={'thunder','fling','deny','fire','hit','pop','blink','dodge','dash','equip','void','heal'} # start on the hit, no lead-in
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
json.dump({'m':manifest,'q':q},open(SRC+'/manifest.json','w'))
for f,v in q.items(): print(f'{f:18s} dur {v[0]:5.2f}s  loud {v[1]:6.1f} dB  onset {v[2]:6.1f} ms')
open(SRC+'/used.txt','w').write('\n'.join(sorted(used)))
print(sum(os.path.getsize(OUT+'/'+f) for f in q)//1024,'KB',len(q),'files')
