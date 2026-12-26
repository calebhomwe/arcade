"""99995: the players grow too. Five builds by player level for every hero and look, small growth inside a run, and the moment a new build is reached.
Usage: python3 99995_builds.py path/to/index.html   (after 99993_pets.py and 99994_fixes.py)"""
import sys,os
f=sys.argv[1]; s=open(f,encoding='utf-8').read(); P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'parts')
if 'BUILDS-V1' in s: print('99995: already in'); raise SystemExit
def r(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit('99995: expected %d found %d: %s'%(n,c,a[:120]))
    s=s.replace(a,b)
J=open(os.path.join(P,'builds.js'),encoding='utf-8').read(); core=J.split('/*==CORE==*/')[1].split('/*==LAB==*/')[0]
r("/*LOOKS-V1: 3D-rendered people.",core.strip()+"\n/*LOOKS-V1: 3D-rendered people.")
# the look system: one more thing in the key, the body reshaped before the head goes on
r("L.o,L.oc,L.ac,v||''].join();}","L.o,L.oc,L.ac,v||'',BUILD.b(L)].join();}")
r("s={k,L,v,P,ns,c:half?96:192,row:0,ok:false,at:performance.now()};","s={k,L,v,P,ns,c:half?96:192,row:0,ok:false,at:performance.now(),b:BUILD.b(L)};s.F=s.b?BUILD.f(L):null;s.cw=s.b?BUILD.cw(s.c/192):s.c;s.dy=s.b?BUILD.dy(s.c/192):0;")
r("const c=s.c,C=this.C,W=c*9,L=s.L;try{","const c=s.c,C=this.C,W=c*9,cw=s.cw,W2=cw*9,L=s.L;try{")
r("s.cv=this.cv(W,c*9);","s.cv=this.cv(W2,c*9);")
r("s.T=this.cv(W,c);s.S=this.cv(W,c);}","s.T=this.cv(W2,c);s.S=this.cv(W2,c);}")
r("T.clearRect(0,0,W,c);T.putImageData(this.tint('b_'+L.o,0,r*C,C*9,C,W,c,this.pal(L,L.oc,s.v)),0,0,0,0,W,c);","T.clearRect(0,0,W2,c);{const A=this.tint('b_'+L.o,0,r*C,C*9,C,W,c,this.pal(L,L.oc,s.v));if(s.F)T.putImageData(BUILD.row(A,k,r,s.F,o,h),0,0);else T.putImageData(A,0,0,0,0,W,c);}")
r("y=Math.round((a[1]-b[1])*k);T.save();T.beginPath();T.rect(d*c,0,c,c);T.clip();for(const q of s.hd)T.drawImage(q,d*c,0,c,c,d*c+x,y,c,c);T.restore();}","y=Math.round((a[1]-b[1])*k)+(s.F?s.dy-BUILD.up(s.F,k,(a[1]-b[1])*k):0);T.save();T.beginPath();T.rect(d*cw,0,cw,c);T.clip();for(const q of s.hd)T.drawImage(q,d*c,0,c,c,d*cw+(cw-c)/2+x,y,c,c);T.restore();}")
r("this.line(s.T,S,W,c,2.3*k);","this.line(s.T,S,W2,c,2.3*k);")
r("k=.62*(s.L.big||1),c=s.c,br=","k=.62*(s.L.big||1)*(o.grow||1),c=s.c,cw=s.cw,z=this.C/c,br=")
r("g.drawImage(s.cv,d*c,f*c,c,c,-this.FX,-this.FY,this.C,this.C);","g.drawImage(s.cv,d*cw,f*c,cw,c,-this.FX-(cw-c)/2*z,-this.FY-s.dy*z,cw*z,this.C);")
# the big portrait: taller, so there is room above the head
r("const T=this.cv(420,420),t=T.getContext('2d'),x=this.cv(420,420),X=x.getContext('2d');for(const q of P){X.clearRect(0,0,420,420);X.putImageData(this.tint(q[0],0,q[2],420,420,420,420,this.pal(L,q[1])),0,0,0,0,420,420);t.drawImage(x,0,0);}\n    this.line(T,X,420,420,3.2);",
  "const pd=BUILD.PAD,F=BUILD.b(L)?BUILD.f(L):null,up=F?Math.round(180*(F[1]-1)):0,T=this.cv(420,420+pd),t=T.getContext('2d'),x=this.cv(420,420+pd),X=x.getContext('2d');for(const q of P){X.clearRect(0,0,420,420+pd);const A=this.tint(q[0],0,q[2],420,420,420,420,this.pal(L,q[1])),bd=q===P[0];if(bd&&F)X.putImageData(BUILD.port(A,F),0,0);else X.putImageData(A,0,0,0,0,420,420);t.drawImage(x,0,bd?pd:pd-up);}x.up=up;\n    this.line(T,X,420,420+pd,3.2);")
r("g.drawImage(p,-205,-373);","g.drawImage(p,-205,-373-BUILD.PAD);")
r("g.drawImage(U.last,-205,-373);","g.drawImage(U.last,-205,-373-BUILD.PAD);")
r("q.drawImage(pt,22,22,376,376,0,0,Sz,Sz);","q.drawImage(pt,22-pt.up/2,22+BUILD.PAD-pt.up,376+pt.up,376+pt.up,0,0,Sz,Sz);")
r("g.drawImage(p,118,28,184,184,0,0,96,96);","g.drawImage(p,118,28+BUILD.PAD-p.up,184,184,0,0,96,96);")
r("g.drawImage(b.im,-205,-373);","g.drawImage(b.im,-205,-373-BUILD.PAD);")
r("g.drawImage(a,110,20,200,200,-6,4,92,92);g.drawImage(b,110,20,200,200,62,10,96,96);","g.drawImage(a,110,20+BUILD.PAD-a.up,200,200,-6,4,92,92);g.drawImage(b,110,20+BUILD.PAD-b.up,200,200,62,10,96,96);")
# picture memory: every sheet, portrait and helper canvas is emptied when it is done with
r("s.hd=s.T=s.S=null;","for(const x of s.hd.concat(s.T,s.S))freeCv(x);s.hd=s.T=s.S=null;")
r("s.dead=e;}","s.dead=e;for(const x of (s.hd||[]).concat(s.T,s.S,s.cv))freeCv(x);s.hd=null;setTimeout(()=>{if(this.sh.get(s.k)===s)this.sh.delete(s.k);},4000);}")
r("while(A.length>13){const s=A.shift();if(now-s.at<8000)break;s.cv.width=s.cv.height=1;this.sh.delete(s.k);}","let sum=0;for(const s of A)sum+=s.cv.width*s.cv.height*4;while(sum>56e6&&A.length>1){const s=A.shift();if(now-s.at<2500)break;sum-=s.cv.width*s.cv.height*4;freeCv(s.cv);this.sh.delete(s.k);}")
r("let p=this.pt.get(k);if(p)return p;","let p=this.pt.get(k);if(p){if(this.pt.size>12){this.pt.delete(k);this.pt.set(k,p);}return p;}")
r("x=this.cv(420,420+pd),X=x.getContext('2d');for(const q of P){","x=this.cv(420,420+pd),X=x.getContext('2d');if(!t||!X){freeCv(T);freeCv(x);return null;}for(const q of P){")
r("X.drawImage(T,0,0);this.pt.set(k,x);if(this.pt.size>26){const f=this.pt.keys().next().value;this.pt.delete(f);}return x;}","X.drawImage(T,0,0);freeCv(T);this.pt.set(k,x);if(this.pt.size>22){const f=this.pt.keys().next().value;freeCv(this.pt.get(f));this.pt.delete(f);}return x;}")
r("if(im)U.last=im;if(U.last){","if(im)U.last=im;if(U.last&&U.last.width){")
r("376+pt.up,376+pt.up,0,0,Sz,Sz);return c.toDataURL();}","376+pt.up,376+pt.up,0,0,Sz,Sz);const u=c.toDataURL();freeCv(c);return u;}")
r("    I.innerHTML=h;\n","    for(const c of I.querySelectorAll('canvas'))freeCv(c);I.innerHTML=h;\n")
r("I.className='stI big';I.innerHTML=","I.className='stI big';for(const c of I.querySelectorAll('canvas'))freeCv(c);I.innerHTML=")
r("    P.innerHTML={gear:()=>","    for(const c of P.querySelectorAll('canvas'))freeCv(c);P.innerHTML={gear:()=>")
# Safari may refuse a canvas: a missing glow is fine, a thrown error is not
r("glowSpr(col){let c=this.spr['g'+col];if(c)return c;c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');","blank(c){freeCv(c);return this.none||(this.none=Object.assign(document.createElement('canvas'),{width:1,height:1}));},\n  glowSpr(col){let c=this.spr['g'+col];if(c)return c;c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');if(!g)return this.blank(c);")
r("beamSpr(col){let c=this.spr['b'+col];if(c)return c;c=document.createElement('canvas');c.width=4;c.height=64;const g=c.getContext('2d');","beamSpr(col){let c=this.spr['b'+col];if(c)return c;c=document.createElement('canvas');c.width=4;c.height=64;const g=c.getContext('2d');if(!g)return this.blank(c);")
# the run
r("GEAR.apply();RETAIN.start();","GEAR.apply();BUILD.start();RETAIN.start();")
r("TEAM.update(dt);PETS.update(dt);","TEAM.update(dt);PETS.update(dt);BUILD.update(dt);")
r("CHIBI.draw(g,look,{form:fm||'',yaw:player._fa,","CHIBI.draw(g,look,{grow:BUILD.size(),form:fm||'',yaw:player._fa,")
# the moment a new build is reached: on the end screen or at home
r("return h+PETS.endHTML();}","if(BUILD.due())BUILD.check(1700);return h+PETS.endHTML();}")
r("saveMeta();showEl('start');renderHeroes();\n}","saveMeta();showEl('start');renderHeroes();BUILD.check(500);{const z=document.getElementById('zooCard');if(z)z.classList.remove('on');}\n}")
r("WHO.load();\n","WHO.load();\nBUILD.boot();\n")
# the hero page
r("""data-v="'+id+'">Change style</button></div></div>""","""data-v="'+id+'">Change style</button></div></div>'+BUILD.strip(id)+'""")
r("this.cv=this.$('hbCv');},","this.cv=this.$('hbCv');BUILD.fill();},")
r("PETS_LAB(A,F);","PETS_LAB(A,F);BUILDS_LAB(A,F);")
r("/*PETS-LAB:",J.split('/*==LAB==*/')[1].strip()+"\n/*PETS-LAB:")
css=open(os.path.join(P,'builds.css'),encoding='utf-8').read()
r("  /*PETS-V1*/",css+"  /*PETS-V1*/")
open(f,'w',encoding='utf-8').write(s); print('99995: applied',len(s))
