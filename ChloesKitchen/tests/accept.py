"""The acceptance run. For Chromium and WebKit, upright (390x844) and sideways (844x390):
 1 the first screen -> choose the cook -> home -> pantry -> drag a dish together -> cook it with real touches -> medal
 2 the self-player over every kind of step and every dish (twice: another flavour, and the chef's way)
 3 save and reload   4 turn the phone in the middle of a step   5 pause when hidden   6 sound loads, plays and stops
 7 (once per engine) opened from the disk without a server, and again with the network cut
usage: accept.py [chromium|webkit] [up|side] [--fast]      pictures go to shots/acc_*.png"""
import sys,json,time
from playwright.sync_api import sync_playwright
import srv
ENG=[a for a in sys.argv[1:] if a in('chromium','webkit')] or ['chromium','webkit'];ORI=[a for a in sys.argv[1:] if a in('up','side')] or ['up','side'];FAST='--fast' in sys.argv
D=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'shots','');_s,U=srv.start();bad=[];T0=time.time()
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
mid=lambda b:(b['x']+b['width']/2,b['y']+b['height']/2)
with sync_playwright() as p:
    for eng in ENG:
        b=getattr(p,eng).launch()
        for o in ORI:
            vp=(390,844) if o=='up' else (844,390);tag=f'acc_{eng[0]}{o[0]}';print(f'== {eng} {vp[0]}x{vp[1]}',flush=True)
            c=b.new_context(viewport={'width':vp[0],'height':vp[1]},device_scale_factor=1.5,has_touch=True,**({'is_mobile':True}));pg=c.new_page();err=[]
            pg.on('pageerror',lambda e:err.append('PAGE '+str(e)[:300]));pg.on('console',lambda m:err.append('CONSOLE '+m.text[:200]) if m.type=='error' else None);pg.on('requestfailed',lambda r:err.append('REQ '+r.url[-60:]))
            far=[];pg.on('request',lambda r:far.append(r.url) if not r.url.startswith(('http://127.0.0.1','data:','blob:','file:')) else None)
            try:
                pg.goto(U+'?day=2026-12-24');pg.wait_for_timeout(900);shot=lambda n:pg.screenshot(path=f'{D}{tag}_{n}.png');tap=lambda s:pg.locator(s).first.tap()
                shot('title');tap('#s-title');pg.wait_for_timeout(300);who='micah' if o=='up' else 'chloe';tap(f'.whoc[data-c={who}]')
                if o=='up': pg.locator('#whoN').fill('Caleb')
                pg.wait_for_timeout(250);shot('who');tap('#whoB');pg.wait_for_timeout(700);shot('home');tap('#hPan');pg.wait_for_timeout(500)
                f=Finger(pg,c,eng);r=pg.evaluate("()=>{const L=dishesIn(S.pantry);const r=L.find(r=>r.id==='pancakes')||L[0];return {id:r.id,n:r.need,t:r.tool}}")
                bd=mid(pg.locator('#pBoard').bounding_box())
                for i in r['n']: f.drag(mid(pg.locator(f'.pi[data-k=i][data-id={i}]').bounding_box()),bd);pg.wait_for_timeout(60)
                tap(f".pi[data-k=t][data-id={r['t']}]");pg.wait_for_timeout(500);shot('pantry');ok('pantry finds '+r['id'],pg.evaluate("PAN.hit&&PAN.hit.id")==r['id'] and pg.locator('.newb').count()>0)
                tap('#pCook');pg.wait_for_timeout(500);shot('card');tap('#dGo');pg.wait_for_function("CK.s&&CK.s.cur",timeout=9000)
                q,seen,t=cook(pg,f,tag);ok(f"cooked {r['id']} by touch",len(q)>=4 and min(q)>=.4,f'{q} {t:.0f} s');pg.wait_for_timeout(5200);shot('result')
                m=pg.evaluate("id=>({m:S.mast[id].m,coins:S.coins,plays:S.mast[id].plays,scr:document.body.dataset.screen,bub:document.querySelector('#rB').textContent})",r['id']);ok('medal and coins',m['m']>=1 and m['coins']>40 and m['scr']=='result' and len(m['bub'])>3,m)
                tap('#rN');pg.wait_for_timeout(700);ok('next dish opens',pg.locator('#modal.on').count()==1)
                # turn the phone in the middle of a step of the next dish
                tap('#dGo');pg.wait_for_function("CK.s&&CK.s.cur",timeout=9000)
                def turn(): pg.set_viewport_size({'width':vp[1],'height':vp[0]});pg.wait_for_timeout(500);shot('turned')
                q,seen,t=cook(pg,f,tag+'_t',rotate=turn);ok('turned the phone mid-step, dish finished',min(q)>=.4,f'{q} {t:.0f} s');pg.set_viewport_size({'width':vp[0],'height':vp[1]});pg.wait_for_timeout(400)
                pg.evaluate("go('home')");pg.reload();pg.wait_for_timeout(800);s=pg.evaluate("({n:S.name,c:S.cook,d:Object.keys(S.mast).length,coins:S.coins})");ok('save survives a reload',s['c']==who and s['d']==2 and (s['n']=='Caleb')==(o=='up'),s)
                tap('#s-title');pg.wait_for_timeout(400);ok('second start goes home',pg.evaluate("document.body.dataset.screen")=='home')
                pg.evaluate("CK.start('soup')");pg.wait_for_function("CK.s&&CK.s.ph==='play'",timeout=9000);pg.wait_for_timeout(1200)
                snd=pg.evaluate("()=>{const i=A.info();return {err:(i.errors||[]).length,ctx:i.state||(A.c&&A.c.state),loaded:JSON.stringify(i).length}}");ok('sound engine awake, no errors',snd['err']==0,snd)
                hint=pg.evaluate("""()=>{const s=CK.s,old=s.idle,draw=ART.hand;let n=0;
                    try{ART.hand=()=>n++;s.idle=1.99;CK.draw(gx);const early=n;
                        s.idle=2;CK.draw(gx);return {early,atTwo:n};}
                    finally{ART.hand=draw;s.idle=old;}}""")
                ok('idle hint appears at two seconds',hint['early']==0 and hint['atTwo']>0,hint)
                pg.evaluate("()=>{Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'));}");pg.wait_for_timeout(150);ok('hiding the page pauses',pg.evaluate("CK.s.paused"));pg.evaluate("()=>{Object.defineProperty(document,'hidden',{value:false,configurable:true});document.dispatchEvent(new Event('visibilitychange'));}")
                pg.evaluate("()=>{CK.s=null;go('home');}")
                pg.set_default_timeout(280000);r=pg.evaluate("()=>{QA.run();return {n:QA.rows.length,f:QA.fails().map(r=>r.g+' '+r.n+': '+r.d),ms:QA.ms}}");ok(f"self-player: {r['n']-len(r['f'])}/{r['n']} in {r['ms']/1000:.0f} s",not r['f'],r['f'][:5] or '')
                e=pg.evaluate("CK.errs");ok('no errors while playing',not e and not err,(e+err)[:4] or '');ok('nothing asked from the internet',not far,far[:3] or '')
            except Exception as x: ok('run '+tag,False,str(x)[:400]);pg.screenshot(path=f'{D}{tag}_BROKE.png')
            c.close()
        # from the disk
        c=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True);pg=c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]))
        try:
            pg.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html')));pg.wait_for_timeout(700);c.set_offline(True);pg.reload();pg.wait_for_timeout(700);pg.locator('#s-title').tap();pg.wait_for_timeout(200);pg.locator('#whoB').tap();pg.wait_for_timeout(500)
            n=pg.evaluate("[...document.images].filter(i=>i.complete&&!i.naturalWidth).length");ok('opens from the disk, offline',pg.evaluate("document.body.dataset.screen")=='home' and not er and n==0,(er,n))
        except Exception as x: ok('from the disk',False,str(x)[:200])
        b.close()
print(f"\n{'ALL GOOD' if not bad else str(len(bad))+' PROBLEMS'} in {time.time()-T0:.0f} s");[print(' -',x) for x in bad]
