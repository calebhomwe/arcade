"""Real touches, start to end, upright and sideways (Chromium): an old save, a whole Dinner rush, the big finish
and its photo, and the helper job collected once only.  usage: play_more.py [--old=old.json] [--shots=dir]"""
import sys,json,time,os
from playwright.sync_api import sync_playwright
import srv
opt=dict(a[2:].split('=',1) for a in sys.argv[1:] if '=' in a)
D=opt.get('shots',os.path.join(os.path.dirname(os.path.abspath(__file__)),'shots'))+'/';os.makedirs(D,exist_ok=True)
_s,U=srv.start();bad=[]
def ok(n,c,d=''):
    print(('  ok   ' if c else '  FAIL ')+n+(' '+str(d) if d!='' else ''),flush=True)
    if not c: bad.append(n+' '+str(d))
# real touches: Chromium through the browser's own touch pipeline, WebKit through its mouse pipeline (Playwright has no touch moves there)
class Finger:
    def __init__(s,pg,ctx,eng): s.pg=pg;s.d=False;s.c=ctx.new_cdp_session(pg) if eng=='chromium' else None
    def go(s,x,y,down):
        if s.c:
            p=[{'x':x,'y':y}]
            if down: s.c.send('Input.dispatchTouchEvent',{'type':'touchMove' if s.d else 'touchStart','touchPoints':p})
            elif s.d: s.c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
        else:
            s.pg.mouse.move(x,y)
            if down and not s.d: s.pg.mouse.down()
            if not down and s.d: s.pg.mouse.up()
        s.d=down
    def drag(s,a,b,n=8):
        s.go(*a,True)
        for i in range(1,n+1): s.go(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n,True)
        s.go(*b,False)
STEP="""dt=>{const s=CK.s,o={scr:document.body.dataset.screen};if(!s||o.scr!=='cooking')return o;o.ph=s.ph;o.i=s.i;o.m=s.i>=0?s.plan[s.i].m:'';o.res=s.res.map(r=>+r.q.toFixed(2));if(s.ph==='play'){const b=s.cur.bot(dt);if(b)Object.assign(o,{x:b.x,y:b.y,d:b.d});}return o;}"""
def cook(pg,f,name,rotate=None,limit=150):
    last=time.time();t0=last;seen=set();r=[];turned=False
    while time.time()-t0<limit:
        n=time.time();st=pg.evaluate(STEP,min(n-last,.08));last=n
        if st['scr']!='cooking': return r,seen,time.time()-t0
        r=st.get('res',r)
        if st.get('x') is not None: f.go(st['x'],st['y'],st['d'])
        elif f.d: f.go(5,5,False)
        k=(st.get('i'),st.get('m'))
        if st.get('ph')=='play' and k not in seen and st.get('d'):
            seen.add(k);pg.screenshot(path=f"{D}{name}_{k[0]}{k[1]}.png");last=time.time()
        if rotate and not turned and st.get('ph')=='play' and st.get('i')==1: turned=True;f.go(5,5,False);rotate();last=time.time()
    raise Exception(f'stuck: {st}')
OLD=open(opt['old']).read() if 'old' in opt else None
with sync_playwright() as p:
    b=p.chromium.launch()
    for tag,W,H in (('up',390,844),('side',844,390)):
        print('==',tag,flush=True)
        c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=1.5,has_touch=True,is_mobile=True);pg=c.new_page();err=[]
        pg.on('pageerror',lambda e:err.append(str(e)[:300]));pg.on('console',lambda m:err.append(m.text[:200]) if m.type=='error' else None)
        ev=pg.evaluate;tap=lambda s:pg.locator(s).first.tap();scr=lambda:ev("document.body.dataset.screen")
        shot=lambda n:pg.screenshot(path=f'{D}{n}_{tag}.png')
        pg.goto(U+'?day=2026-12-26');pg.wait_for_timeout(700)
        if OLD:
            ev("s=>{for(const k in s)localStorage.setItem(k,s[k]);}",json.loads(OLD));pg.reload();pg.wait_for_timeout(800)
            r=ev("({coins:S.coins,m:Object.fromEntries(Object.entries(S.mast).map(([k,v])=>[k,v.m])),name:S.name})")
            ok('old save opens with its medals',r=={'coins':777,'m':{'pancakes':3,'salad':2,'soup':1},'name':'Nia'},r)
        tap('#s-title');pg.wait_for_timeout(500)
        if scr()=='who': tap('.whoc[data-c=chloe]');tap('#whoB');pg.wait_for_timeout(600)
        f=Finger(pg,c,'chromium')
        if OLD:
            tap('[data-go=book]');pg.wait_for_timeout(400);shot('oldbook');tap('[data-go=home]');pg.wait_for_timeout(400)
        def play(name):
            pg.wait_for_function("CK.s&&CK.s.cur&&document.body.dataset.screen==='cooking'",timeout=9000)
            t=time.time();last=t
            while time.time()-t<150:
                n=time.time();st=ev(STEP,min(n-last,.08));last=n
                if st['scr']!='cooking' or st.get('ph') in('moment','finished'): break
                if st.get('x') is not None: f.go(st['x'],st['y'],st['d'])
                elif f.d: f.go(5,5,False)
            if f.d: f.go(5,5,False)
            return st
        # ---- the whole Dinner rush
        c0=ev("S.coins");d0=ev("DAILY.get().n");tap('#hRush');pg.wait_for_timeout(500);shot('rush');n=ev("RUSH.q.orders.length");done=0
        for i in range(n):
            tap('#ruGo');play('rush');pg.wait_for_selector('#modal.on',timeout=9000);pg.wait_for_timeout(600);done+=1
        pg.wait_for_timeout(500);shot('rushend');r=ev("({coins:S.coins,day:S.rushDay,q:RUSH.q,text:document.querySelector('#modal').textContent})")
        job=30 if d0<2 and ev("DAILY.get().n")>=2 else 0;pay=r['coins']-c0-job
        ok(f'rush of {n} orders to the end screen, coins paid',done==n and 'Everybody is fed' in r['text'] and 0<pay<=40 and r['q'] is None,{'pay':pay,'job':job})
        tap('#ruE');pg.wait_for_timeout(500);ok('back home after the rush',scr()=='home' and pg.locator('#modal.on').count()==0)
        # ---- a dish, the last touch, the photo
        ev("openDish('pancakes')");pg.wait_for_timeout(500);tap('#dGo');st=play('dish');ok('dish ends in the big moment',st.get('ph')=='moment',st.get('ph'))
        pg.wait_for_timeout(500);f.go(W/2,H/2,True);f.go(W/2,H/2,False);pg.wait_for_timeout(120)
        ok('the tap adds the last touch',ev("MOMENT.tg>0&&MOMENT.tg<1.8"),ev("MOMENT.tg"));pg.wait_for_timeout(1000);shot('finish')
        pg.wait_for_function("document.body.dataset.screen==='result'",timeout=9000);pg.wait_for_timeout(3000)
        tap('#rH');pg.wait_for_timeout(500);tap('[data-go=book]');pg.wait_for_timeout(400);tap('.tab[data-t=photos]');pg.wait_for_timeout(600);shot('photo')
        ok('photo is in the Book',pg.locator('.pola[data-d=pancakes]').count()==1)
        # ---- the helper job: paid once
        ev("S.daily=null;save();go('home')");pg.wait_for_timeout(400);k=ev("DAILY.get().k");c0=ev("S.coins");paid=[]
        for i in range(3):
            if i==0: tap('#hJob')
            else: tap('#agn')
            play('job');pg.wait_for_selector('#agn',timeout=9000);pg.wait_for_timeout(500);paid.append(ev("S.coins")-c0)
        ok(f'helper job ({k}) pays 30 after two good goes and never again',paid==[0,30,30],paid)
        tap('#bk');pg.reload();pg.wait_for_timeout(800);r=ev("({n:DAILY.get().n,coins:S.coins,ph:!!S.photos.pancakes})");ok('after a reload the job stays done, photo kept',r['n']==2 and r['coins']==c0+30 and r['ph'],r)
        ok('no errors',not err and not ev("CK.errs"),(err+ev("CK.errs"))[:3])
        c.close()
    b.close()
print('ALL GOOD' if not bad else f'{len(bad)} PROBLEMS')
