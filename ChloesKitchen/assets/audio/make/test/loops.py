# every loop at five values, in both engines: does loudness and tone follow, are the seams clean?
from run import *
L_=[("sizzle",None),("simmer",None),("oven",None),("tap",None),("mixer",None),("blender",None)]+[("pour",k) for k in("water","milk","batter","syrup")]+[("stir",k) for k in("batter","eggs","dough","salad","beef","pot","smoothie")]+[(k,None) for k in("whisk","roll","knead","grate","peel","spread","shake")]
V=[.1,.3,.5,.75,1]; SEG=1.6
if __name__=='__main__':
    out={}
    with sync_playwright() as p:
        for n in ('chromium','webkit'):
            t=.2; plan=[]; at=[]
            for l,k in L_:
                for v in V: plan.append(f"[{t:.3f},A=>{{A.fill({v});A.loop('{l}',{v},{json.dumps(k)});return Object.keys(A.lp).length}}]"); at.append((l,k,v,t)); t+=SEG
                plan.append(f"[{t:.3f},A=>{{A.off();return 1}}]"); at.append((l,k,0,t)); t+=.8
            b,pg=page(p,n); r=pg.evaluate("async()=>offline(%f,[%s],{amb:0,music:0})"%(t+.5,','.join(plan))); b.close(); x=pcm(r); sf.write(f'{T}/loops_{n}.wav',x,44100); print(n,'errors',r['errs'],r['info']['err']); out[n]=x
    for l,k in L_:
        row=[]
        for n in out:
            q=[]
            for a in [z for z in at if z[0]==l and z[1]==k]:
                y=out[n][int((a[3]+(.45 if a[2] else .35))*44100):int((a[3]+(SEG if a[2] else .75))*44100)].mean(1); F=np.abs(np.fft.rfft(y))**2; f=np.fft.rfftfreq(len(y),1/44100); q.append((L.lufs(y) if a[2] else 20*np.log10(np.sqrt(np.mean(y*y))+1e-9),(f*F).sum()/(F.sum()+1e-12)))
            row.append(q)
        c,w=row; print(f"{l+(':'+k if k else ''):16s} LUFS "+' '.join(f'{z[0]:6.1f}' for z in c[:5])+f"  off {c[5][0]:6.0f} | tone "+' '.join(f'{z[1]:5.0f}' for z in c[:5])+' | webkit '+' '.join(f'{z[0]:6.1f}' for z in w[:5]))
