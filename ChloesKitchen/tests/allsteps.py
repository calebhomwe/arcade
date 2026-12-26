"""One picture of every kind of step, part of the way through, played by the self-player at a fixed frame rate.
usage: allsteps.py [--land] [--only=crack,stir] [--at=0.45] [--out=dir] [--sheet=file.jpg]"""
import sys,json,os
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
import srv
opt=dict(a[2:].split('=',1) if '=' in a else (a[2:],'1') for a in sys.argv[1:] if a.startswith('--'))
land='land' in opt;W,H=(844,390) if land else (390,844);at=float(opt.get('at',.45))
D=opt.get('out',os.path.join(os.path.dirname(os.path.abspath(__file__)),'shots'));os.makedirs(D,exist_ok=True)
# kind: (dish, settings of the step)
CFG={'slice':('salad',{'f':'tomato','n':5}),'peel':('applepie',{'f':'apple'}),'grate':('grilledcheese',{'f':'cheese'}),'wash':('lemonade',{'f':'lemon','n':3}),
 'crack':('pancakes',{'n':2}),'squeeze':('lemonade',{'f':'lemon','n':3}),'mash':('avotoast',{'f':'avocado'}),'stir':('pancakes',{'c':'batter','parts':['flour','egg','milk']}),
 'whisk':('scramble',{'c':'egg'}),'blend':('milkshake',{'c':'smoothie'}),'knead':('pizza',{'n':10}),'shape':('burger',{'f':'patty','n':2}),
 'roll':('pizza',{'shape':'round'}),'cut':('gingerbread',{'s':'man','n':5,'food':'gingerbread'}),'fold':('dumplings',{'k':'dumpling','n':3}),
 'skewer':('kebabs',{'order':['chicken','pepper','onion','chicken','mushroom'],'n':2}),'dip':('frenchtoast',{'f':'bread','c':'eggwash','n':2}),
 'pour':('pancakes',{'q':'batter','into':'pan','n':3}),'ladle':('soup',{'q':'soup','n':3}),'fry':('pancakes',{'f':'pancake','n':3,'sides':2}),
 'toss':('berrycakes',{'f':'pancake','n':3}),'simmer':('soup',{'q':'soup','ev':[['add','onion'],['add','tomato'],['stir'],['down'],['season','salt']]}),
 'bake':('cookies',{'f':'cookies','n':6,'deg':180}),'season':('scramble',{'s':'chive','on':'eggs'}),'spread':('pizza',{'s':'tomato','on':'pizza'}),
 'pipe':('cupcakes',{'k':'icing','path':'swirl','on':'cupcake'}),'top':('pancakes',{'on':'pancakes','bits':[['butter',1],['berry',4]]}),
 'stack':('burger',{'items':['bunB','patty','cheese','lettuce','tomato','bunT'],'on':'plate'}),'plate':('kebabs',{'set':'kebabs'})}
PLAY="""([id,cfg,at])=>{CK.start(id,{only:cfg,relax:true});const s=CK.s;return true;}"""
STEP="""at=>{const s=CK.s,dt=1/60;if(!s||!s.cur)return false;s.paused=true;if(s.ph==='card'||s.ph==='slide'){s.ph='play';s.pt=0;s.K.live=true;s.old=null;CK.hideCard();$('#palB').classList.remove('on');}
  /* how long the whole step takes, then the same again up to the asked share of it */
  let down=false;const run=(sec)=>{for(let t=0;t<sec&&s.ph==='play';t+=dt){const cur=s.cur,b=cur.bot(dt);if(b&&b.d){s.ptr=1;s.px=b.x;s.py=b.y;if(!down){down=true;cur.down&&cur.down(b.x,b.y);}else cur.move&&cur.move(b.x,b.y);}else if(down){down=false;s.ptr=null;if(s.ph==='play')cur.up&&cur.up(b?b.x:s.px,b?b.y:s.py,false);}CK.upd(dt);}return s.ph;};
  run(at);CK.draw(gx);return true;}"""
FULL={'slice':4,'peel':5,'grate':4,'wash':4,'crack':4,'squeeze':5,'mash':4,'stir':5,'whisk':6,'blend':5,'knead':6,'shape':5,'roll':4,'cut':3,'fold':7,'skewer':5,'dip':6,'pour':5,'ladle':7,'fry':8,'toss':6,'simmer':9,'bake':7,'season':4,'spread':4,'pipe':4,'top':2,'stack':6,'plate':4}
_s,U=srv.start();names=opt['only'].split(',') if 'only' in opt else list(CFG)
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=1.5,has_touch=True,is_mobile=True);pg=c.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.goto(U+'?day=2026-12-24');pg.wait_for_timeout(700)
    pg.evaluate("()=>{S.cook='chloe';S.st.meals=3;for(const k in STEPS)S.seen[k]=5;go('home');}")
    for n in names:
        rid,cfg=CFG[n];cfg=dict(cfg,m=n,hard=.1,v=0,l=cfg.get('l',''))
        pg.evaluate(PLAY,[rid,cfg,at]);pg.wait_for_function("CK.s&&CK.s.cur",timeout=9000);pg.wait_for_timeout(350)
        pg.evaluate(STEP,FULL[n]*at);pg.wait_for_timeout(250);pg.screenshot(path=f'{D}/st_{n}{"_L" if land else ""}.png')
        e=pg.evaluate("CK.errs.splice(0).slice(0,2)")
        if e or errs: print(n,e,errs[:3]);errs.clear()
    b.close()
if 'sheet' in opt:
    cols=4 if land else 8;tw=480 if land else 250;th=int(tw*H/W);rows=(len(names)+cols-1)//cols
    out=Image.new('RGB',(cols*(tw+6),rows*(th+22)),'white');d=ImageDraw.Draw(out)
    for i,n in enumerate(names):
        x,y=(i%cols)*(tw+6),(i//cols)*(th+22);d.text((x+4,y+5),n,fill='black')
        out.paste(Image.open(f'{D}/st_{n}{"_L" if land else ""}.png').convert('RGB').resize((tw,th),Image.LANCZOS),(x,y+20))
    out.save(opt['sheet'],quality=86);print(out.size,opt['sheet'])
