#!/usr/bin/env python3
"""99991 - LIGHT-V1 / DECO-V1: 3D grass, flowers, leaves, shells, snow and stones on the ground, and a light for every map (sun from the top left,
cool shade at the edges, moving cloud shadows, glow on the lava and neon maps). Art: parts/art3d/deco.py, pack_deco.py. Usage: python3 99991_light.py index.html"""
import sys,os,json
path=sys.argv[1]; s=open(path,encoding='utf-8').read(); here=os.path.dirname(os.path.abspath(__file__))
if 'LIGHT-V1' in s: raise SystemExit('99991: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: raise SystemExit(f'99991: anchor {k}x (want {c}): {o[:100]!r}')
    s=s.replace(o,n)
A=json.load(open(here+'/parts/deco.json'))
rep("let score=0;\nlet paused=false;","""/*DECO-V1*/
const DECO={A:"""+json.dumps(A,separators=(',',':'))+""",im:null,
  S:{streets:['gr0','gr1','gr2','gr0','gr1','fw0','fw1','fw2','fw3','pk0','pk1'],elah:['gr0','gr1','gr2','gr1','fw0','fw1','fw0','ps0','pk1'],autumn:['ag0','ag1','ag0','lf0','lf1','lf0','lf1','ms0','pk0'],desert:['dg0','dg1','dg0','ps0','ps1','ps0'],jericho:['dg0','dg1','dg1','ps0','ps1'],coast:['dg0','dg1','sh0','sh1','sh0','ps0','ps1'],tundra:['sn0','sn0','sn1','sn1','sn0','ic0','pk1'],ember:['bg0','bg0','hk0','hk1','hk0','hk1'],neon:['nb0','nb0','nb1','nb0','pk1']},
  load(){const i=new Image();i.onload=()=>{const d=()=>{this.im=i;chunkCache.clear();_mapThumbs.clear();if(typeof HOME!=='undefined'&&HOME.cv){HOME.mk=null;HOME.ui();}};i.decode?i.decode().then(d,d):d();};i.src='assets/looks/deco.webp';},
  /* patches of small things, painted into the ground once */
  scatter(g,TH,bx,by,cx,cy){const L=this.S[TH.id];if(!this.im||!L)return;const q=[],R=mkRng((cx*92837111)^(cy*689287499)^((TH.id.charCodeAt(0)*31+TH.id.charCodeAt(2)*1009+TH.id.length)*7919));for(let i=0;i<9;i++){const x0=R()*CHUNK,y0=R()*CHUNK,n=2+Math.floor(R()*4),f=L[Math.floor(R()*L.length)];for(let j=0;j<n;j++){const x=x0+(R()-.5)*110,y=y0+(R()-.5)*84,n2=R()<.5?f:L[Math.floor(R()*L.length)],k=.36+.18*R(),fl=R()<.5;if(x<18||x>CHUNK-18||y<26||y>CHUNK-6||nearAnyRoad(bx+x,by+y,64))continue;q.push([x,y,n2,k,fl]);}}
    q.sort((a,b)=>a[1]-b[1]);for(const [x,y,n,k,fl] of q){const a=this.A[n];g.fillStyle='rgba(16,26,34,.20)';g.beginPath();g.ellipse(x+3,y,a[2]*k*.42,a[2]*k*.15,0,0,6.283);g.fill();g.save();g.translate(x,y);if(fl)g.scale(-1,1);g.drawImage(this.im,a[0],a[1],a[2],a[3],-a[4]*k,-a[5]*k,a[2]*k,a[3]*k);g.restore();}}
};
/*LIGHT-V1*/
const LIGHT={k:'',cv:null,
  /* sun colour, sun strength, shade colour, shade strength */
  T:{streets:['255,244,196',.20,'18,44,92',.30],elah:['255,238,176',.22,'40,60,50',.28],autumn:['255,206,128',.24,'92,34,40',.32],desert:['255,226,150',.24,'120,58,30',.30],jericho:['255,214,140',.24,'110,54,34',.30],coast:['255,250,214',.24,'16,86,120',.28],tundra:['240,250,255',.20,'44,84,150',.32],ember:['255,150,70',.16,'40,6,20',.50],neon:['120,220,255',.10,'30,8,70',.46]},
  screen(ctx){const id=themeFor().id,k=id+W+'x'+H;if(k!==this.k){this.k=k;const c=this.cv||(this.cv=document.createElement('canvas')),w=c.width=Math.ceil(W/4),h=c.height=Math.ceil(H/4),g=c.getContext('2d'),t=this.T[id]||this.T.streets,m=Math.max(w,h);let r=g.createRadialGradient(w*.10,h*.02,0,w*.10,h*.02,m*.85);r.addColorStop(0,'rgba('+t[0]+','+t[1]+')');r.addColorStop(.5,'rgba('+t[0]+','+t[1]*.35+')');r.addColorStop(1,'rgba('+t[0]+',0)');g.fillStyle=r;g.fillRect(0,0,w,h);r=g.createRadialGradient(w*.44,h*.44,m*.30,w*.44,h*.44,m*.80);r.addColorStop(0,'rgba('+t[2]+',0)');r.addColorStop(1,'rgba('+t[2]+','+t[3]+')');g.fillStyle=r;g.fillRect(0,0,w,h);}ctx.imageSmoothingEnabled=true;ctx.drawImage(this.cv,0,0,W,H);
    if(id==='ember'){const q=.5+.5*Math.sin(performance.now()/900),z=ctx.globalAlpha;ctx.globalAlpha=.10+.06*q;ctx.globalCompositeOperation='lighter';const G=ANIME.glowSpr('#ff5a1f');ctx.drawImage(G,-W*.3,H*.55,W*1.6,H*.9);ctx.globalAlpha=z;ctx.globalCompositeOperation='source-over';}}
};
let score=0;\nlet paused=false;""")
rep("    propsHD(g,TH,bx,by,cx,cy,R,c);\n","    DECO.scatter(g,TH,bx,by,cx,cy);\n    propsHD(g,TH,bx,by,cx,cy,R,c);\n")
rep("LOOT.load();PROPS.load();","LOOT.load();DECO.load();PROPS.load();")
rep("  /* night vignette -- ATMOS-PATCH-RB","  LIGHT.screen(ctx);\n  /* night vignette -- ATMOS-PATCH-RB")
rep("rg.addColorStop(0,'rgba(18,32,16,0.11)');\n    rg.addColorStop(1,'rgba(18,32,16,0)');","rg.addColorStop(0,'rgba(16,28,48,0.17)');\n    rg.addColorStop(.7,'rgba(16,28,48,0.10)');\n    rg.addColorStop(1,'rgba(16,28,48,0)');")
# the shared hash only gives low numbers, so the same tree was picked every time: give the scenery an even one
a=s.index('const PROPS={');b=s.index('/*FX-V1',a) if '/*FX-V1' in s[a:a+30000] else s.index('\n};',a)
s=s[:a]+s[a:b].replace('hash2(','PROPS.rnd(')+s[b:]
rep("ok:false,CS:1,n:0,\n  load(){","ok:false,CS:1,n:0,rnd(x,y){const v=Math.sin(x*12.9898+y*78.233)*43758.5453;return v-Math.floor(v);},\n  load(){")
s='\n'.join(l.replace('hash2(','PROPS.rnd(') if l.startswith('function draw') and 'PROPS.put(' in l else l for l in s.split('\n'))
open(path,'w',encoding='utf-8').write(s); print('99991: applied')
