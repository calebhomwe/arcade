# every one-shot in every kind, in both engines, through the real mixer
from run import *
CALLS=["chop('carrot')","chop('onion')","chop('tomato')","chop('chive')","chop('bread')","peel()","grate()","skewer()","eggTap()","crack()","eggOpen()","plop('egg')","plop('berry')","plop('dough')","plop('water')","plop('heavy')","whisk()","slap()","press()","fold()","mash()","wash()","drip()",
"squeeze('lemon')","squeeze('sauce')","squeeze('cream')","season('salt')","season('pepper')","season('sprinkle')","season('flour')","place('soft')","place('bread')","place('leaf')","place('plate')","place('board')","place('pan')","scrape()","pour('water')","pour('milk')","pour('batter')","pour('syrup')",
"sizzle()","flip('up')","flip('land')","lid(true)","lid(false)","knob()","ovenDoor(true)","ovenDoor(false)","cupboard(true)","cupboard(false)","drawer(true)","drawer(false)","fridge(true)","fridge(false)","timer()","ding()","steam()",
"plate()","cutlery()","glass()","napkin()","towel()","bite('crunchy')","bite('soft')","sip()","good()","great()","perfect()","chime(95,2)","chime(75,0)","chime(40,0)","clap()","clap('few')","mm()","mm('big')","giggle()","ooh()","spoon()","done()","star()","medal('bronze')","medal('silver')","medal('gold')","coin()","buzz()","pass()","gift()",
"tap()","back()","toggle(true)","toggle(false)","open()","close()","page()","pop()","whoosh()","tick()","bell()"]
STEP={"pour":2.2,"sizzle":2.4,"ding":2.6,"clap('few')":2.6,"medal":4.2,"drawer":1.2,"gift":1.3,"steam":1.4,"bell":1.2}
if __name__=='__main__':
    t=.4; plan=[]; at=[]
    for c in CALLS:
        d=next((v for k,v in STEP.items() if c.startswith(k)),.95); plan.append(f"[{t:.3f},A=>A.sfx.{c}]"); at.append((c,t,d)); t+=d
    res={}
    with sync_playwright() as p:
        for n in ('chromium','webkit'):
            b,pg=page(p,n); r=pg.evaluate("async()=>offline(%f,[%s],{amb:0,music:0})"%(t+1,','.join(plan))); b.close(); x=pcm(r); sf.write(f'{T}/all_{n}.wav',x,44100)
            print(n,'load ms',r['load'],'errors',r['errs'],r['info']['err'],'packs',set(r['info']['packs'].values()),'not played',[at[i][0] for i,m in enumerate(sorted(r['marks'],key=lambda z:z[0])) if not m[1]]); res[n]=x
    print(f"{'call':22s} {'chromium pk / hit / >6k':28s} webkit hit")
    for c,t,d in at:
        o=[]
        for n in res:
            y=res[n][int(t*44100):int((t+d)*44100)].mean(1); F=np.abs(np.fft.rfft(y))**2; f=np.fft.rfftfreq(len(y),1/44100); o.append((20*np.log10(np.abs(res[n][int(t*44100):int((t+d)*44100)]).max()+1e-9),L.hit(y),10*np.log10(F[f>6000].sum()/(F.sum()+1e-12)+1e-9)))
        a,w=o; print(f"{c:22s} pk {a[0]:6.1f}  hit {a[1]:6.1f}  >6k {a[2]:6.1f}      {w[1]:6.1f} {'  <-- differs' if abs(a[1]-w[1])>4.5 else ''}")
