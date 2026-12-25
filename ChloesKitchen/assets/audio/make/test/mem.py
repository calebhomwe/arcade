from run import *
with sync_playwright() as p:
    for n in ('chromium','webkit'):
        b,pg=page(p,n); pg.click('#b'); pg.wait_for_function("A.info().packs.serve==='ready'&&A.mu&&Object.keys(A.mu.s).length===3",timeout=30000)
        print(n,pg.evaluate("(()=>{let k=0,r=new Set(),o=[];for(const p in A.pk){const b=A.pk[p].b;k+=b.length*b.numberOfChannels*4;r.add(b.sampleRate);o.push(+(A.pk[p].o*1000).toFixed(1));}let m=0;for(const s in A.mu.s){const b=A.mu.s[s].b;m+=b.length*b.numberOfChannels*4;}return 'effects '+(k/1048576).toFixed(1)+' MB at '+[...r]+' Hz, one tune '+(m/1048576).toFixed(1)+' MB, start offsets ms '+o+' errors '+A.err})()")); b.close()
