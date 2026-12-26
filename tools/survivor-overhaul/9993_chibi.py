#!/usr/bin/env python3
"""9993 - CHIBI-V1: upright anime-style characters for the hero, comrades, cages, cards and menu, replacing the overhead blobs.
Art lives in parts/chibi.js. Usage: python3 9993_chibi.py index.html"""
import sys,os
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'CHIBI-V1' in s: raise SystemExit('9993: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: raise SystemExit(f'9993: anchor {k}x (want {c}): {o[:80]!r}')
    s=s.replace(o,n)
art=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'parts','chibi.js'),encoding='utf-8').read()
rep("const TEAM_KINDS={",art+"const TEAM_KINDS={")
rep("function heroPortraitURL(id,Sz){\n","function heroPortraitURL(id,Sz){\n  return CHIBI.url(id,Sz);\n")
# comrades
i=s.index("    else{const I=TEAM_ITEMS[it],b=I.big?1.18:1;"); j=s.index("  icon(it){const I=TEAM_ITEMS[it];",i)
s=s[:i]+"    else{g.save();g.translate(0,16);g.scale(.52,.52);CHIBI.draw(g,CHIBI.L[it],{yaw:o.yaw===undefined?1.3:o.yaw,aim:o.yaw===undefined?.4:o.yaw,ph:t*11,amp:mv||0,t,kick:o.kick>0?3:0});g.restore();}\n  },\n"+s[j:]
rep("g.translate(I.k==='mate'?19:22,I.k==='mate'?22:25);if(I.k==='mate')g.rotate(-0.5);","g.translate(22,I.k==='mate'?24:25);")
rep("ctx.ellipse(0,u.k==='mate'?6:12,13,5.5,0,0,6.283);ctx.fill();","ctx.ellipse(0,u.k==='mate'?14:12,13,5.5,0,0,6.283);ctx.fill();")
rep("ctx.ellipse(0,u.k==='mate'?6:12,17,7.5,0,0,6.283);ctx.stroke();","ctx.ellipse(0,u.k==='mate'?14:12,17,7.5,0,0,6.283);ctx.stroke();")
rep("if(u.k==='mate'){ctx.translate(0,-4);ctx.rotate(u.a);}else if(u.it!=='turtle')ctx.scale(u.dir,1);\n      this.art(ctx,u.it,now,","if(u.k==='mate'){ctx.translate(0,14);ctx.scale(.7,.7);CHIBI.draw(ctx,CHIBI.L[u.it],{yaw:u.a,ph:now*11+u.slot,amp:Math.min(1,u.mv||0),t:now+u.slot,kick:u.kick>0?3:0});ctx.restore();continue;}if(u.it!=='turtle')ctx.scale(u.dir,1);\n      this.art(ctx,u.it,now,")
# hero
rep("  g.save();g.translate(C,C);g.rotate(player._fa);g.scale(sx,sy);\n  paintHero(g,L,st,u,now/1000);\n  g.restore();","""  const HF=94,HG=15,look=CHIBI.L[CHIBI.K[player.heroImg]]||CHIBI.L[player.runHero]||CHIBI.L.survivor,fm=FORM.mode,K=.8*player.r/14;
  g.save();g.translate(C,HF);g.scale(sx*K,sy*K);
  CHIBI.draw(g,look,{yaw:player._fa,aim:player.faceT>0?(player.facing||0):player._fa,ph:player.animT*1.3,amp:(player.moving&&!dashing)?1:dashing?.5:0,t:now/1000,kick:player.faceT>.2?Math.min(3,(player.faceT-.2)*14):0,hair:fm==='gold'?'#ffe14d':fm==='silver'?'#e8eeff':null,tall:fm?1.22:1});
  g.restore();""")
rep("  FORM.tintHero(g,_hcv.width,_hcv.height);\n","")
rep("ctx.drawImage(_htv,p.x-C,p.y-C,HCV_SZ,HCV_SZ);","ctx.drawImage(_htv,p.x-C,p.y+HG-HF,HCV_SZ,HCV_SZ);")
i=s.index("  /*HERO-25D: camera tilt"); j=s.index("}\n",s.index("  ctx.globalAlpha=1;\n}",i)+18)
s=s[:i]+"  ctx.globalAlpha=al;ctx.drawImage(_hcv,px-C,py+HG-HF,HCV_SZ,HCV_SZ);\n  ctx.globalAlpha=1;\n"+s[j:]
rep("  drawShadow(px,py+6,player.moving?21:20,0.4);","  drawShadow(px,py+15,18,0.4);")
rep("  FORM.drawBack(px,py);\n","  FORM.drawBack(px,py-8);\n")
rep("  const bw=40,bx=px-bw/2,byy=py-32;","  const bw=40,bx=px-bw/2,byy=py+24;")
# cage and pointer icon
rep("  hero.src=heroPortraitCached('survivor',160);","  hero.src=heroPortraitCached(selectedHero,240);")
rep(".hcard img{height:96px;",".hcard img{height:104px;")
open(path,'w',encoding='utf-8').write(s); print('9993: applied')
