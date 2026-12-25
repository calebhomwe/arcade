# the real game page (built into a temp file from the sources as they are now), driven live
from run import *
import glob, time, re
def build(o):
    R=lambda n:open(GAME+'/src/'+n,encoding='utf-8').read()
    js='\n'.join(R(os.path.basename(p)) for p in sorted(glob.glob(GAME+'/src/[0-9]*.js')))
    open(o,'w',encoding='utf-8').write(R('head.html').rstrip()+'\n<style>\n'+R('style.css')+'</style>\n</head>\n'+R('body.html')+'<script>\n'+js+'</script>\n</body>\n</html>\n')
build(T+'/game.html')
H.translate_path=lambda s,p,_o=http.server.SimpleHTTPRequestHandler.translate_path: T+'/game.html' if p.split('?')[0]=='/__g.html' else T+'/t.html' if p.split('?')[0]=='/__t.html' else _o(s,p)
REC='''()=>{const c=A.c,p=c.createScriptProcessor(4096,2,2);window.recd=[];p.onaudioprocess=e=>{const l=e.inputBuffer.getChannelData(0),r=e.inputBuffer.getChannelData(1);let s=0,k=0;for(let i=0;i<l.length;i++){const v=(l[i]+r[i])/2;s+=v*v;k=Math.max(k,Math.abs(l[i]),Math.abs(r[i]));}window.recd.push([c.currentTime,Math.sqrt(s/l.length),k]);};A.b.out.connect(p);p.connect(c.destination);}'''
LV='''(a)=>{const q=window.recd.filter(x=>x[0]>=a[0]&&x[0]<a[1]);const m=q.reduce((s,x)=>s+x[1]*x[1],0)/Math.max(1,q.length);return [Math.round(200*Math.log10(Math.sqrt(m)+1e-7))/10,Math.round(200*Math.log10(Math.max(1e-7,...q.map(x=>x[2]))))/10,q.length]}'''
if __name__=='__main__':
    with sync_playwright() as p:
        for n in ('chromium','webkit'):
            b=getattr(p,n).launch(); cx=b.new_context(viewport=dict(width=390,height=844),has_touch=True,is_mobile=(n=='chromium')); pg=cx.new_page(); E=[]; pg.on('pageerror',lambda e:E.append(str(e)[:200])); pg.on('console',lambda m:E.append('console '+m.text[:160]) if m.type=='error' else None)
            pg.goto(URL.replace('__t','__g')); pg.wait_for_timeout(1500); print('==',n,'before touch: context',pg.evaluate("String(A.c&&A.c.state)"),'screen',pg.evaluate("document.body.dataset.screen"))
            pg.touchscreen.tap(195,560); pg.wait_for_timeout(300); print(' 0.3 s after the first touch',pg.evaluate("JSON.stringify([A.c&&A.c.state,A.pk.ui&&A.pk.ui.s,A.tune])")); pg.wait_for_timeout(2500); print(' then',pg.evaluate("JSON.stringify(A.info())"))
            if n=='chromium':
                pg.evaluate(REC); t=lambda:pg.evaluate("A.c.currentTime"); a=t(); pg.wait_for_timeout(3000); z=t(); print(' home music rms/peak',pg.evaluate(LV,[a,z]))
                pg.evaluate("A.off();A.loop('stir',.8,'batter')"); pg.wait_for_timeout(180); x=pg.evaluate("[A.lp.stir&&A.lp.stir.v,A.b.duck.gain.value]"); pg.wait_for_timeout(700); print(' stir on',x,'0.7 s without calls ->',pg.evaluate("[A.lp.stir&&A.lp.stir.v,A.b.duck.gain.value]"))
                for v in (.2,.6,1):
                    pg.evaluate(f"A.loop('sizzle',{v})"); pg.wait_for_timeout(500); a=t(); pg.wait_for_timeout(1200); print('  sizzle',v,pg.evaluate(LV,[a,t()]),'music makes room',round(pg.evaluate("A.b.duck.gain.value"),2))
                pg.evaluate("A.off()"); pg.wait_for_timeout(1500); print(' off -> loops',pg.evaluate("Object.keys(A.lp)"),'duck back',round(pg.evaluate("A.b.duck.gain.value"),2))
                pg.evaluate("A.music('cook')"); pg.wait_for_timeout(2600); print(' cook:',pg.evaluate("JSON.stringify([A.tune,A.mu&&A.mu.cur,A.mu&&Object.keys(A.mu.s),A.mu&&+(A.mu.at-A.c.currentTime).toFixed(1)])"))
                pg.evaluate("S.cfg.mute=true;A.apply()"); pg.wait_for_timeout(600); a=t(); pg.wait_for_timeout(500); print(' mute',pg.evaluate(LV,[a,t()])); pg.evaluate("S.cfg.mute=false;A.apply()")
                pg.evaluate("Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))"); pg.wait_for_timeout(300); h=pg.evaluate("A.c.state"); pg.evaluate("Object.defineProperty(document,'hidden',{value:false,configurable:true});document.dispatchEvent(new Event('visibilitychange'))"); pg.wait_for_timeout(300); print(' hidden:',h,' shown again:',pg.evaluate("A.c.state"))
                k=pg.evaluate("(()=>{let n=0;for(let i=0;i<60;i++)if(A.sfx.tap())n++;return n})()"); print(' 60 taps in one frame play',k)
            print(' errors in page:',E[:6],'in sound:',pg.evaluate("A.info().err"),'guard',pg.evaluate("[typeof A.has,A.oldMusic]")); b.close()
