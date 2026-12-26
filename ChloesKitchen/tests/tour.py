"""Walks through every screen by tapping, takes a picture of each, and reports page errors, elements outside the screen,
small tap targets and texts that are cut. usage: tour.py [--land] [--webkit] [--only a,b] [--save json]"""
import sys,json
from playwright.sync_api import sync_playwright
import srv
land='--land' in sys.argv;eng='webkit' if '--webkit' in sys.argv else 'chromium'
only=None
for a in sys.argv:
    if a.startswith('--only='): only=a[7:].split(',')
W,H=(844,390) if land else (390,844)
_s,U=srv.start();U+='?day=2026-12-24'
OUT=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'shots','')
CHECK="""()=>{const W=innerWidth,H=innerHeight,bad=[];const vis=e=>{const s=getComputedStyle(e);if(s.visibility==='hidden'||s.display==='none'||+s.opacity<.05)return false;let p=e;while(p){if(getComputedStyle(p).display==='none')return false;p=p.parentElement;}return true;};
 const inScroll=e=>e.closest('.scroll,.hs,.md,.pbox,.heads');
 document.querySelectorAll('button,input').forEach(e=>{if(!vis(e))return;const r=e.getBoundingClientRect();if(r.width<1)return;if(!inScroll(e)&&(r.left<-1||r.right>W+1||r.top<-1||r.bottom>H+1))bad.push('outside: '+(e.id||e.className)+' '+[r.left,r.top,r.right,r.bottom].map(Math.round));
  const sw=e.classList.contains('sw');if(!sw&&(r.width<43.5||r.height<43.5))bad.push('small: '+(e.id||e.className)+' '+Math.round(r.width)+'x'+Math.round(r.height));});
 document.querySelectorAll('b,small,h2,h3,p,span.chip,.say').forEach(e=>{if(!vis(e)||e.children.length>3)return;if(e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).overflow!=='visible'&&e.clientWidth>0)bad.push('cut: '+(e.textContent||'').slice(0,40));});
 return bad.slice(0,14);}"""
with sync_playwright() as p:
    b=getattr(p,eng).launch();c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=1.5,has_touch=True,is_mobile=True);pg=c.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:errs.append('C '+m.text[:200]) if m.type=='error' else None)
    n=[0]
    def shot(name,wait=450):
        pg.wait_for_timeout(wait);r=pg.evaluate(CHECK)
        if only is None or any(name.startswith(o) for o in only): pg.screenshot(path=OUT+f'ui_{name}{"_L" if land else ""}{"_W" if eng=="webkit" else ""}.png')
        for x in r: print(name,'|',x)
        while errs: print(name,'ERROR',errs.pop(0))
        n[0]+=1
    tap=lambda s:pg.locator(s).first.tap()
    pg.goto(U);shot('title',900)
    tap('#s-title');shot('who',500)
    pg.locator('.whoc[data-c=micah]').tap();pg.locator('#whoN').fill('Caleb');shot('who2',300);tap('#whoB');shot('home',700)
    tap('#hPan');shot('pantry',600)
    r=pg.evaluate("()=>{const L=dishesIn(S.pantry);return L.map(r=>[r.id,r.need,r.tool])}");print('pantry holds',r)
    d=r[0]
    def drag(sel,to):
        a=pg.locator(sel).first.bounding_box();t=pg.locator(to).bounding_box()
        x,y=a['x']+a['width']/2,a['y']+a['height']/2;X,Y=t['x']+t['width']/2,t['y']+t['height']/2
        pg.evaluate("""([sel,x,y,X,Y])=>{const b=document.querySelector(sel);const f=(n,x,y)=>b.dispatchEvent(new PointerEvent(n,{bubbles:true,cancelable:true,pointerId:7,pointerType:'touch',isPrimary:true,clientX:x,clientY:y}));f('pointerdown',x,y);for(let i=1;i<=8;i++)f('pointermove',x+(X-x)*i/8,y+(Y-y)*i/8);f('pointerup',X,Y);}""",[sel,x,y,X,Y])
    for i in d[1]: drag(f'.pi[data-id={i}]','#pBoard')
    shot('pantry2',300);tap(f'.pi[data-id={d[2]}]');shot('pantry3',500);tap('#pCook');shot('dish',600)
    pg.locator('.md .mx').tap();pg.wait_for_timeout(200);tap('#hbSet');pg.wait_for_timeout(300)
    for s in ('map','book'): tap(f'.nb[data-go={s}]');shot(s,600)
    tap('.tab[data-t=menus]');shot('menus',400);tap('.tab[data-t=skills]');shot('skills',400)
    pg.evaluate("()=>{S.coins=2000;save();}")
    tap('.nb[data-go=kitchen]');shot('kitchen',1200);tap('.tab[data-t=decor]');shot('kitchen_decor',300);tap('.kc[data-id=cat]');shot('kitchen_cat',1200);tap('.tab[data-t=up]');shot('kitchen_up',300)
    tap('.nb[data-go=chef]');shot('me',600);tap('.tab[data-t=goals]');shot('goals',300);tap('.tab[data-t=friends]');shot('friends',300)
    tap('#hbSet');shot('settings',400);tap('#hbSet');pg.wait_for_timeout(300)
    # a dish that is already done: results by the self-player, then the result screen
    pg.evaluate("()=>{const a=QA.play('pancakes',{n:0});const s={r:R('pancakes'),o:{},res:a.res,plan:planFor(R('pancakes')),sc:a.sc,t:0,pt:0,shake:0};S.grace=dayKey();go('cooking');layout();CK.s=s;CK.loop();CK.finish();}");shot('moment',1200);pg.wait_for_function("document.body.dataset.screen==='result'",timeout=9000);shot('result',3800)
    tap('#rN');shot('next',700);pg.evaluate("closeM()");pg.wait_for_timeout(200)
    pg.evaluate("()=>{pairUp('salad')}");shot('pair',500);tap('#pGo');pg.wait_for_function("CK.s&&CK.s.ph==='pass'",timeout=6000);shot('pass',400);tap('#passB');shot('cook',700)
    pg.evaluate("CK.pause()");shot('pause',400);tap('#pHome');pg.wait_for_timeout(300)
    pg.evaluate("()=>{for(const m of MENUS[0].d)S.mast[m]={m:3,best:90,plays:1};showMenu(MENUS[0]);}");shot('menu_grace',1700);shot('menu',4000)
    print(eng,W,H,'screens',n[0]);b.close()
