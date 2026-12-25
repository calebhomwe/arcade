import sys, os; sys.path.insert(0,'/home/claude/work/chloe-sound/build')
import sfx, lib, numpy as np, soundfile as sf
out='/home/claude/work/chloe-sound/build/out'; os.makedirs(out,exist_ok=True)
for f in sys.argv[1:]: getattr(sfx,f)()
tot=0
for n,g in sfx.G.items():
    d=[len(t)/lib.SR for t in g['takes']]; tot+=sum(d)
    x=np.concatenate([np.concatenate([t,np.zeros(int(.12*lib.SR))]) for t in g['takes']])
    F=np.abs(np.fft.rfft(x))**2; f=np.fft.rfftfreq(len(x),1/lib.SR); hf=10*np.log10(F[f>6000].sum()/F.sum()+1e-9); c=(f*F).sum()/F.sum()
    print(f"{n:16s} {g['pack']:6s} n{len(d)} len {' '.join('%.2f'%v for v in d):32s} LUFS {lib.lufs(x):6.1f} pk {20*np.log10(np.abs(x).max()):5.1f} >6k {hf:5.1f} cen {c:5.0f} edges {max(abs(t[0]) for t in g['takes']):.4f} {max(abs(t[-1]) for t in g['takes']):.4f}")
    for k,t in enumerate(g['takes']): sf.write(f'{out}/{n}_{k}.wav',t,lib.SR)
print('total',round(tot,1),'s')
