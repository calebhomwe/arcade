# small-speaker check (a rough model of a phone: steep loss under ~350 Hz, gentle loss above 9 kHz) and loop seam check on the ENCODED files
import json, re, subprocess, glob, os, sys, numpy as np; sys.path.insert(0,'/home/claude/work/chloe-sound/build'); import lib as L
G='/home/claude/arcade-chloe/ChloesKitchen/'; S=json.loads(re.search(r'const SND=(\{.*\});',open(G+'src/41_sounds.js').read()).group(1)); SR=44100
phone=lambda x:L.lp(L.hp(L.hp(x,330),200,1),9500,1)
P={}
for p,f in S['f'].items():
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',G+S['dir']+f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(float); o=int(np.argmax(np.abs(y[:int(.135*SR)])))/SR-S['mark']; P[p]=(y,o)
cutx=lambda p,a,d:P[p][0][int((P[p][1]+a)*SR):int((P[p][1]+a+d)*SR)]
rows=[]
for n,v in S['s'].items():
    T=[cutx(v[0],v[i],v[i+1]) for i in range(1,len(v),2)]; a=[L.hit(t) for t in T]; b=[L.hit(phone(t)) for t in T]; rows.append((np.mean(b)-np.mean(a),n,np.mean(a),np.mean(b),max(b)-min(b)))
print('one-shots: loss on a small speaker, dB (worst first) | hit full | hit phone | spread between takes on phone'); 
for r in sorted(rows)[:34]: print(f'  {r[1]:16s} {r[0]:6.1f} | {r[2]:6.1f} | {r[3]:6.1f} | {r[4]:4.1f}')
print('  widest spread between takes:',[(r[1],round(r[4],1)) for r in sorted(rows,key=lambda z:-z[4])[:14]])
print('loops:')
for n,(p,a,d) in S['l'].items():
    x=cutx(p,a,d); y=np.concatenate([x,x,x]); h=L.hp(y,2500); e=np.sqrt(np.convolve(h*h,np.ones(66)/66,'same')); j=len(x); jump=e[j-40:j+40].max()/np.sort(e)[int(.995*len(e))]; step=abs(y[j]-y[j-1])/(np.percentile(np.abs(np.diff(x)),99)+1e-9)
    print(f'  {n:10s} {d:5.2f}s full {L.lufs(y):6.1f} phone {L.lufs(phone(y)):6.1f} loss {L.lufs(phone(y))-L.lufs(y):5.1f} | seam: click {jump:4.2f} step {step:4.2f}{"  <-- CHECK" if jump>1.3 or step>1.6 else ""}')
