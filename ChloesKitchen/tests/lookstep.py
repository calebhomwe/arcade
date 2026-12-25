"""Plays single steps with real touch input and takes pictures on the way.
usage: lookstep.py name=json [name=json ...] [--land] [--webkit] [--shots=1.0,2.5] [--id=pancakes]
Chromium uses real touch events from the browser's own input pipeline; WebKit uses tap/drag through pointer events."""
import sys,json,time
from playwright.sync_api import sync_playwright
import srv
args=[a for a in sys.argv[1:] if '=' in a and not a.startswith('--')]
land='--land' in sys.argv;shots=[0.55,2.0,4.0]
for a in sys.argv:
    if a.startswith('--shots='): shots=[float(x) for x in a[8:].split(',')]
W,H=(844,390) if land else (390,844)
_s,U=srv.start();D=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'shots','')
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=1.5,has_touch=True,is_mobile=True);pg=c.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:400]))
    pg.goto(U+'?day=2026-12-24');pg.wait_for_timeout(600);pg.evaluate("()=>{S.cook='chloe';S.st.meals=3;go('home');}");cdp=c.new_cdp_session(pg)
    for a in args:
        name,cfg=a.split('=',1);cfg=json.loads(cfg);rid=cfg.pop('id','pancakes');pg.evaluate("([c,id])=>{window.__done=null;CK.start(id,{only:c,back:()=>{}});const pd=practiceDone;window.practiceDone=pd;}",[cfg,rid])
        t0=time.time();down=False;i=0;last=time.time();phase='';pg.wait_for_function("CK.s&&CK.s.cur",timeout=9000);t0=time.time();q=None
        while time.time()-t0<40:
            now=time.time();dt=now-last;last=now
            st=pg.evaluate("dt=>{const s=CK.s;if(!s||s.ph==='finished'||document.body.dataset.screen!=='cooking')return {ph:'gone',q:s&&s.res[0]&&s.res[0].q};const o={ph:s.ph,t:s.K?s.K.t:0,q:s.res[0]&&s.res[0].q};if(s.ph==='play'){const b=s.cur.bot?s.cur.bot(dt):null;if(b){o.x=b.x;o.y=b.y;o.d=b.d;}}return o;}",min(dt,.08))
            if st.get('q') is not None: q=st['q']
            if st['ph']=='gone': break
            if st.get('x') is not None:
                pt=[{'x':st['x'],'y':st['y']}]
                if st['d'] and not down: cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':pt});down=True
                elif st['d']: cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':pt})
                elif down: cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});down=False
            elif down: cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});down=False
            if i<len(shots) and time.time()-t0>shots[i]: pg.screenshot(path=f'{D}{name}{"_L" if land else ""}_{i}.png');i+=1;last=time.time()
            if st['ph']=='judge' and phase!='judge': pg.screenshot(path=f'{D}{name}{"_L" if land else ""}_e.png');last=time.time()
            phase=st['ph']
        if down: cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});down=False
        e=pg.evaluate("CK.errs.splice(0).slice(0,2)");print(name,'q',None if q is None else round(q,2),round(time.time()-t0,1),'s',e or '')
        pg.evaluate("closeM()")
    if errs: print('PAGE',errs[:6])
    b.close()
