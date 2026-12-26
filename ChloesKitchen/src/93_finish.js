/* ---------- steps 4: the finish ----------
   season · spread · pipe · top (decorate) · stack · plate */
/* small things art does not have (yet), drawn here; everything else goes to ART.bit */
const BITS={
 tomato(c,s){c.fillStyle='#b3281a';el(c,0,s*.05,s*.5,s*.46);c.fill();c.fillStyle='#ef5a45';el(c,0,0,s*.48,s*.43);c.fill();c.fillStyle='#ff9a86';for(let i=0;i<4;i++){const a=i*PI/2+.4;el(c,Math.cos(a)*s*.23,Math.sin(a)*s*.2,s*.13,s*.11);c.fill();}},
 cuke(c,s){c.fillStyle='#3f8f3a';el(c,0,s*.04,s*.48,s*.44);c.fill();c.fillStyle='#dcf3b8';el(c,0,0,s*.41,s*.37);c.fill();c.fillStyle='#f6fbdf';for(let i=0;i<6;i++){const a=i*TAU/6;el(c,Math.cos(a)*s*.2,Math.sin(a)*s*.18,s*.05,s*.04);c.fill();}},
 basil(c,s){for(const d of[-1,1]){c.save();c.rotate(d*.7);c.fillStyle='#2f7a24';c.beginPath();c.ellipse(d*s*.24,s*.03,s*.32,s*.19,0,0,TAU);c.fill();c.fillStyle='#63b648';c.beginPath();c.ellipse(d*s*.24,0,s*.3,s*.17,0,0,TAU);c.fill();c.strokeStyle='#a5dc84';c.lineWidth=s*.035;c.beginPath();c.moveTo(0,0);c.lineTo(d*s*.46,0);c.stroke();c.restore();}},
 mint(c,s){BITS.basil(c,s*.95);},
 mushroom(c,s){c.fillStyle='#a8896a';c.beginPath();c.moveTo(-s*.46,s*.02);c.bezierCurveTo(-s*.44,-s*.5,s*.44,-s*.5,s*.46,s*.02);c.quadraticCurveTo(s*.3,s*.14,s*.14,s*.08);c.lineTo(s*.12,s*.42);c.quadraticCurveTo(0,s*.5,-s*.12,s*.42);c.lineTo(-s*.14,s*.08);c.quadraticCurveTo(-s*.3,s*.14,-s*.46,s*.02);c.fill();c.fillStyle='#fff4e4';c.save();c.scale(.84,.84);c.beginPath();c.moveTo(-s*.46,s*.02);c.bezierCurveTo(-s*.44,-s*.5,s*.44,-s*.5,s*.46,s*.02);c.quadraticCurveTo(s*.3,s*.14,s*.14,s*.08);c.lineTo(s*.12,s*.42);c.quadraticCurveTo(0,s*.5,-s*.12,s*.42);c.lineTo(-s*.14,s*.08);c.quadraticCurveTo(-s*.3,s*.14,-s*.46,s*.02);c.fill();c.restore();},
 olive(c,s){c.fillStyle='#2f3a1c';el(c,0,s*.03,s*.36,s*.33);c.fill();c.fillStyle='#5b6b35';el(c,0,0,s*.35,s*.31);c.fill();c.fillStyle='#ffd561';el(c,0,0,s*.14,s*.12);c.fill();},
 lemon(c,s){c.fillStyle='#e0a91c';el(c,0,s*.05,s*.56,s*.5);c.fill();c.fillStyle='#ffe14f';el(c,0,0,s*.55,s*.49);c.fill();c.fillStyle='#fffbe0';el(c,0,0,s*.46,s*.41);c.fill();c.fillStyle='#ffec86';for(let i=0;i<8;i++){const a=i*TAU/8;c.beginPath();c.moveTo(Math.cos(a)*s*.05,Math.sin(a)*s*.05);c.arc(0,0,s*.38,a+.09,a+TAU/8-.09);c.closePath();c.fill();}},
 marsh(c,s){c.fillStyle='#e8c9d2';rr(c,-s*.36,-s*.26,s*.72,s*.62,s*.2);c.fill();c.fillStyle='#ffffff';rr(c,-s*.36,-s*.34,s*.72,s*.6,s*.2);c.fill();c.fillStyle='#ffe3ec';el(c,0,-s*.2,s*.29,s*.12);c.fill();},
 button(c,s,i){const q=[['#ff7b9c','#d02a58'],['#7ed06a','#3f8f3a'],['#7ab8ff','#2f6fc4'],['#ffd257','#d98a06']][(i||0)%4];c.fillStyle=q[1];el(c,0,s*.08,s*.4,s*.36);c.fill();c.fillStyle=q[0];el(c,0,0,s*.4,s*.36);c.fill();c.fillStyle='rgba(255,255,255,.75)';el(c,-s*.13,-s*.13,s*.12,s*.08);c.fill();},
 eye(c,s){c.fillStyle='#fff';el(c,0,0,s*.27,s*.26);c.fill();c.fillStyle='#4a2511';el(c,s*.03,s*.03,s*.15,s*.16);c.fill();c.fillStyle='#fff';el(c,-s*.03,-s*.04,s*.05,s*.05);c.fill();},
 greens(c,s){for(let i=0;i<3;i++){c.save();c.rotate(i*2.1);c.fillStyle=i%2?'#6dc44a':'#8ed86a';c.beginPath();c.ellipse(s*.16,0,s*.34,s*.2,0,0,TAU);c.fill();c.restore();}},
 onion(c,s){c.strokeStyle='#d9a9cf';c.lineWidth=s*.13;for(const r of[.4,.22]){c.beginPath();c.ellipse(0,0,s*r,s*r*.9,0,0,TAU);c.stroke();}c.strokeStyle='#fff4fb';c.lineWidth=s*.07;for(const r of[.4,.22]){c.beginPath();c.ellipse(0,-s*.02,s*r,s*r*.9,0,0,TAU);c.stroke();}},
 ice(c,s){c.fillStyle='rgba(190,230,245,.75)';rr(c,-s*.4,-s*.36,s*.8,s*.76,s*.16);c.fill();c.fillStyle='rgba(255,255,255,.75)';rr(c,-s*.3,-s*.28,s*.42,s*.26,s*.1);c.fill();}};
function bit(c,n,x,y,s,rot,i){if(BITS[n]&&!ART.known('bit.'+n)){ART.shadow(c,x+s*.05,y+s*.24,s*.44,s*.26,.3);c.save();c.translate(x,y);if(rot&&n!=='marsh')c.rotate(rot);BITS[n](c,s,i);c.restore();}else ART.bit(c,n,x,y,s,rot||0);}
/* a dish seen from above while it is being finished. a,b half size of the part you work on (in units of R), box or round */
const swirlC=(c,x,y,r,kind,n)=>{const P=[];for(let i=0;i<=54;i++){const t=i/54,a=t*TAU*(n||2.3),q=r*(1-t*.94);P.push({x:x+Math.cos(a)*q,y:y+Math.sin(a)*q*.88-t*r*.34});}ART.pipe(c,P,r*.5,kind||'cream');};
const BASE={
 pancakes:{a:.68,b:.58,d(c,x,y,r){topPlate(c,x,y+r*.1,r);for(let i=0;i<3;i++)ART.cook(c,'pancake',x+(i-1)*r*.03,y+r*.12-i*r*.1,r*1.5,.5,{shadow:true});},dy:-.06},
 toast:{a:.76,b:.66,box:1,d(c,x,y,r){ART.cook(c,'toast',x,y,r*1.72,.5,{shadow:true});}},
 bread:{a:.76,b:.66,box:1,d(c,x,y,r){ART.cook(c,'toast',x,y,r*1.72,.03,{shadow:true});}},
 eggs:{a:.62,b:.5,d(c,x,y,r){topPlate(c,x,y,r);ART.cook(c,'toast',x-r*.12,y+r*.02,r*1.2,.5,{shadow:true,rot:-.12});ART.cook(c,'eggs',x+r*.04,y-r*.02,r*1.24,.42,{shadow:true});}},
 frenchtoast:{a:.68,b:.56,d(c,x,y,r){topPlate(c,x,y,r);ART.cook(c,'toast',x-r*.2,y-r*.1,r*1.06,.5,{shadow:true,rot:-.2});ART.cook(c,'toast',x+r*.18,y+r*.1,r*1.06,.52,{shadow:true,rot:.14});}},
 avotoast:{a:.66,b:.56,box:1,d(c,x,y,r){topPlate(c,x,y,r);ART.cook(c,'toast',x,y,r*1.36,.5,{shadow:true});ball(c,x,y-r*.02,r*.58,r*.5,'#e2f0a2,#b7d063,#8aa83c');bit(c,'tomato',x-r*.26,y-r*.12,r*.42);bit(c,'tomato',x+r*.24,y+r*.12,r*.42);bit(c,'tomato',x+r*.18,y-r*.24,r*.36);}},
 porridge:{a:.78,b:.66,d(c,x,y,r,t){topBowl(c,x,y,r,'cream',{t});for(let i=0;i<5;i++){const a=i*.5-2.4;ball(c,x+Math.cos(a)*r*.5,y+Math.sin(a)*r*.44,r*.13,r*.11,'#fffbe2,#f6e6a4,#cfa84a');}}},
 salad:{a:.74,b:.62,d(c,x,y,r,t){topBowl(c,x,y,r,'salad',{t});for(let i=0;i<17;i++){const a=i*2.4,q=Math.sqrt(i/17)*.72*r;bit(c,['greens','cuke','tomato'][i%3],x+Math.cos(a)*q,y+Math.sin(a)*q*.86,r*.3,a);}}},
 fruitsalad:{a:.74,b:.62,d(c,x,y,r,t){topBowl(c,x,y,r,'eggwash',{t});for(let i=0;i<19;i++){const a=i*2.4,q=Math.sqrt(i/19)*.72*r;bit(c,['berry','blue','lemon','cherry'][i%4],x+Math.cos(a)*q,y+Math.sin(a)*q*.86,r*.26,a);}}},
 lemonade:{a:.66,b:.56,d(c,x,y,r,t){topBowl(c,x,y,r*.94,'eggwash',{t,col:['#f4fbff','#d9eef6','#9cc6d6']});[[-.3,.2],[.32,.24],[.02,-.34]].forEach((p,i)=>bit(c,'ice',x+p[0]*r,y+p[1]*r+Math.sin(t*1.5+i)*2,r*.36,i));}},
 soup:{a:.76,b:.64,d(c,x,y,r,t){topBowl(c,x,y,r,'soup',{t,ang:t*.05});}},
 milkshake:{a:.6,b:.52,d(c,x,y,r,t,st){topBowl(c,x,y,r*.92,'smoothie',{t,col:['#f4fbff','#e3f1f6','#a9c9d6']});if(st==='top')swirlC(c,x,y+r*.1,r*.6,'cream');}},
 hotchocolate:{a:.62,b:.54,d(c,x,y,r,t,st){c.strokeStyle='#e9c0cb';c.lineWidth=r*.17;c.beginPath();c.ellipse(x+r*.98,y,r*.22,r*.28,0,-PI/2,PI/2);c.stroke();topBowl(c,x,y,r*.92,'chocolate',{t,col:['#ffffff','#ffeef2','#e79bb0']});if(st==='top')swirlC(c,x,y+r*.1,r*.6,'cream');}},
 cookies:{a:.8,b:.7,tray:1,spots:[[-.45,-.36],[.45,-.36],[-.45,.4],[.45,.4]],sr:.36,d(c,x,y,r){BASE.cookies.spots.forEach(p=>ART.cook(c,'cookies',x+p[0]*r*1.1,y+p[1]*r*1.05,r*.86,.06,{shadow:true}));}},
 cupcake:{a:.72,b:.63,tray:1,d(c,x,y,r){if(ART.known('cupcake.plain')){ART.draw(c,'cupcake.plain',x,y,r*1.9,{shadow:true});return;}paperCase(c,x,y,r*.95,0,.5);}},
 cupcakes:{a:.56,b:.48,tray:1,d(c,x,y,r){paperCase(c,x,y,r*.95,0,.5);swirlC(c,x,y+r*.12,r*.74,'pinkicing',2.6);}},
 rolls:{a:.86,b:.72,tray:1,d(c,x,y,r){[[-.44,-.36],[.44,-.36],[-.44,.38],[.44,.38]].forEach(p=>cookPic(c,'breadroll',x+p[0]*r*1.05,y+p[1]*r,r*.84,.06,{shadow:true}));}},
 apples:{a:.76,b:.64,d(c,x,y,r,t){topBowl(c,x,y,r,'custard',{t});for(let i=0;i<20;i++){const a=i*2.4,q=Math.sqrt(i/20)*.74*r;c.save();c.translate(x+Math.cos(a)*q,y+Math.sin(a)*q*.86);c.rotate(a*1.7);ART.shadow(c,1,r*.05,r*.17,r*.09,.25);c.fillStyle='#d8352f';c.beginPath();c.ellipse(0,0,r*.18,r*.12,0,PI,TAU);c.fill();c.fillStyle='#fffbe2';c.beginPath();c.ellipse(0,r*.015,r*.165,r*.105,0,0,TAU);c.fill();c.fillStyle='#f3e3a6';c.beginPath();c.ellipse(0,r*.04,r*.1,r*.045,0,0,TAU);c.fill();c.restore();}}},
 pie:{a:.8,b:.7,d(c,x,y,r){piePic(c,x,y,r*1.9,.05);}},
 patty:{a:.66,b:.56,d(c,x,y,r,t,st,o){ART.cook(c,'patty',x,y,r*1.6,o&&o.k==='ketchup'?.5:.02,{shadow:true});}},
 pizza:{a:.8,b:.7,d(c,x,y,r,t,st){pizzaPic(c,x,y,r*2,.02,st==='top');}},
 skewers:{a:.9,b:.62,box:1,d(c,x,y,r){[-.42,0,.42].forEach(v=>cookPic(c,'skewer',x,y+v*r,r*1.96,.02,{shadow:true}));}},
 friedrice:{a:.76,b:.66,d(c,x,y,r,t){topBowl(c,x,y,r,'custard',{t});riceTop(c,x,y+r*.12,r*.78,r*.62,.35);}},
 gingerbread:{a:.7,b:.78,tray:1,man:1,d(c,x,y,r){if(ART.known('gingerbread.plain')){ART.draw(c,'gingerbread.plain',x,y,r*1.9,{shadow:true});return;}gingerPic(c,x,y,r*.84,.5);}},
 starbiscuit:{a:.62,b:.56,tray:1,d(c,x,y,r){if(ART.known('starbiscuit.plain')){ART.draw(c,'starbiscuit.plain',x,y,r*1.9,{shadow:true});return;}starPic(c,x,y,r*.92,.5);}},
 star:{a:.62,b:.56,tray:1,star:1,d(c,x,y,r){starPic(c,x,y,r*.95,.42);}},
 starbiscuits:{a:.86,b:.72,tray:1,d(c,x,y,r){[[-.46,-.34],[.46,-.3],[-.02,.36]].forEach(p=>{const X=x+p[0]*r*1.05,Y=y+p[1]*r;starPic(c,X,Y,r*.46,.5);ball(c,X,Y,r*.17,r*.15,'#ff8a9a,#d6213f,#8a0d24');});}},
 mincepies:{a:.86,b:.72,tray:1,d(c,x,y,r){[[-.46,-.34],[.46,-.3],[-.02,.38]].forEach(p=>cookPic(c,'mincepie',x+p[0]*r*1.05,y+p[1]*r,r*.86,.5,{shadow:true}));}},
 roast:{a:.72,b:.66,tray:1,d(c,x,y,r,t,st,o){for(let i=0;i<8;i++){const a=i*TAU/8+.3;cookPic(c,'potato',x+Math.cos(a)*r*1.02,y+Math.sin(a)*r*.82,r*.3,st==='spread'?.5:.12);}if(ART.known('roastchicken.c0'))ART.cook(c,'roastchicken',x,y,r*1.6,st==='spread'?.42:.04,{shadow:true});else{ART.shadow(c,x,y+r*.2,r*.8,r*.7,.35);roastPic(c,x,y,r*1.64,st==='spread'?.42:.04);}}},
 house:{a:.8,b:.8,tray:1,d(c,x,y,r){housePic(c,x,y,r,0);}},
 roof:{a:.9,b:.6,tray:1,d(c,x,y,r){const q=['#d99a5e','#b06c30','#6b3a14'];ART.shadow(c,x+r*.04,y+r*.12,r*1.02,r*.72,.35);c.fillStyle=q[2];rr(c,x-r*.96,y-r*.6,r*1.92,r*1.3,r*.08);c.fill();c.fillStyle=lg(c,x-r,y-r*.6,x+r*.6,y+r*.6,[[0,q[0]],[1,q[1]]]);rr(c,x-r*.96,y-r*.66,r*1.92,r*1.28,r*.08);c.fill();}},
 gingerhouse:{a:.8,b:.72,tray:1,d(c,x,y,r){housePic(c,x,y,r,1);}}};
BASE.roast1=BASE.roast;
function housePic(c,x,y,r,iced){if(!iced&&ART.known('house.front')){ART.draw(c,'house.front',x,y,r*1.9,{shadow:true});return;}const q=['#dba066','#b06c30','#6b3a14'],P=()=>{c.beginPath();c.moveTo(x,y-r*.92);c.lineTo(x+r*.86,y-r*.18);c.lineTo(x+r*.66,y-r*.18);c.lineTo(x+r*.66,y+r*.8);c.lineTo(x-r*.66,y+r*.8);c.lineTo(x-r*.66,y-r*.18);c.lineTo(x-r*.86,y-r*.18);c.closePath();};
  ART.shadow(c,x+r*.05,y+r*.12,r*.92,r*.9,.35);c.lineJoin='round';c.save();c.translate(0,r*.06);P();c.fillStyle=q[2];c.fill();c.strokeStyle=q[2];c.lineWidth=r*.1;c.stroke();c.restore();P();c.fillStyle=lg(c,x-r,y-r,x+r*.7,y+r,[[0,q[0]],[1,q[1]]]);c.fill();c.strokeStyle=q[1];c.lineWidth=r*.1;c.stroke();
  c.fillStyle=q[2];rr(c,x-r*.18,y+r*.28,r*.36,r*.52,r*.16);c.fill();for(const d of[-1,1]){c.fillStyle='#ffe08a';rr(c,x+d*r*.4-r*.13,y-r*.02,r*.26,r*.26,r*.05);c.fill();c.strokeStyle=q[2];c.lineWidth=r*.035;c.stroke();}
  if(iced)PATHS.house(0).forEach(s=>ART.pipe(c,s.map(p=>({x:x+p[0]*r*.8,y:y+p[1]*r*.8})),r*.085,'icing'));}
/* where the base lies, and how big */
function baseAt(on2,K,st){const b=BASE[on2]||BASE.pancakes,g=geo(b.tray?'tray':'board'),r=g.r*.735;return{g,b,x:g.x,y:g.y,r,cy:g.y+(b.dy||0)*r,a:b.a*r,bb:b.b*r,inn:(u,v)=>b.box?Math.abs(u)<1&&Math.abs(v)<1:u*u+v*v<1};}
const drawBase=(c,l,K,st,o)=>{paintScene(c,l.g);l.b.d(c,l.x,l.y,l.r,K.t,st,o);};
/* ===== SEASON: shake it evenly all over ===== */
const GRAIN={salt:['#ffffff',1.7,1],sugar:['#ffffff',2,1.5],cinnamon:['#a8622a',1.7,1.3],cocoa:['#6a3a20',1.8,1.4],pepper:['#3a2a20',1.6,.8],chive:['chive',9,.3],herbs:['parsley',9,.32],seed:['seed',8,.32]};
STEP.season=(o,K)=>{const q=GRAIN[o.s]||GRAIN.salt,pic=q[1]>5,cov=new Cover(9);let L0=null,cv2=null,cx=null,down=false,px=0,py=0,tx=0,ty=0,pace=new Pace(),fin=0,acc=0,tilt=0,dirx=0,shakes=0,no=-1,log=[];const goal=.94;
  const L=()=>{const l=baseAt(o.on,K,'season');if(no!==LY.no){no=LY.no;cov.ok.length&&0;if(!L0)cov.shape((u,v)=>l.inn(u,v));L0=l;const d=LY.dpr;cv2=document.createElement('canvas');cv2.width=Math.round(l.a*2.2*d);cv2.height=Math.round(l.bb*2.2*d);cx=cv2.getContext('2d');cx.setTransform(d,0,0,d,0,0);log.forEach(g=>stamp(l,g));}return l;};
  function stamp(l,g){const x=l.a*1.1+g[0]*l.a,y=l.bb*1.1+g[1]*l.bb;if(pic){ART.bit(cx,q[0],x,y,q[1]*K.z*(.8+.5*g[2]),g[2]*TAU);}else{cx.fillStyle=q[0];cx.globalAlpha=.5+.45*g[2];cx.beginPath();cx.arc(x,y,q[1]*K.z*(.55+.6*g[2]),0,TAU);cx.fill();cx.globalAlpha=1;}}
  const pr=()=>clamp(cov.done()/goal,0,1);
  return{len:1,pace:.7,upd(dt){const l=L();pace.upd(dt);tilt=lerp(tilt,down?1:0,1-Math.pow(.001,dt));if(!down){tx=lerp(tx||l.x,l.x,1-Math.pow(.02,dt));ty=lerp(ty||l.cy-l.bb*1.25,l.cy-l.bb*1.25,1-Math.pow(.02,dt));}K.loop('shake',down?clamp(pace.v/1300,0,1):0);
      if(pr()>=1&&!fin){fin=.001;down=false;FX.burst(l.x,l.cy,12,'#fff6c8','spark',1.2);}if(fin){fin+=dt;if(fin>.4)K.done(clamp(.46+.62*cov.even(),.4,1),'Keep moving, a little everywhere');}},
    down(x,y){if(fin)return;down=true;px=tx=x;py=ty=y;pace.set(x,y);A.sfx.season(o.s==='pepper'?'pepper':o.s==='salt'?'salt':'sprinkle');FX.burst(x,y,5,pic?'#ecd096':q[0],pic?'leaf':'dot',.4);},
    move(x,y){if(!down||fin)return;const l=L(),d=pace.move(x,y);acc+=d;const s=Math.sign(x-px);if(s&&s!==dirx){dirx=s;shakes++;if(shakes%3===0)A.sfx.season(o.s==='pepper'?'pepper':o.s==='salt'?'salt':'sprinkle');}
      while(acc>5*K.z){acc-=5*K.z;const n=pic?1:5;for(let i=0;i<n;i++){const a=Math.random()*TAU,r=Math.sqrt(Math.random())*l.a*.3,X=x+Math.cos(a)*r,Y=y+34*K.z*0+Math.sin(a)*r*.88,u=(X-l.x)/l.a,v=(Y-l.cy)/l.bb;if(l.inn(u,v)){const g=[u,v,Math.random()];if(log.length<900)log.push(g);stamp(l,g);}if(i===0&&Math.random()<.4)FX.add(pic?'leaf':'dot',X,Y-22*K.z,0,60*K.z,300*K.z,.16,(pic?3:1.6)*K.z,pic?(o.s==='seed'?'#ecd096':'#53a531'):q[0]);}
        cov.dab((x-l.x)/l.a,(y-l.cy)/l.bb,.44,.3*K.tol(1));}
      px=tx=x;py=ty=y;},
    up(){down=false;pace.off();},q:()=>clamp(pr(),.2,1)*.92,
    hand(k){const l=L();return{x:l.x+Math.sin(k*TAU*2)*l.a*.4,y:l.cy+Math.sin(k*TAU)*l.bb*.4,g:'drag'};},
    bot:strokes(()=>{if(fin)return null;const l=L();return{p:[{x:l.x,y:l.cy}],go:t=>{const g=cov.gap(),b={u:0,v:0};const s=Math.floor(t/.22),q=(s%2?1:-1);if(!l.t||l.s!==s){l.s=s;l.t=g||b;}const T=l.t;return{x:l.x+(T.u+q*.2)*l.a*.9,y:l.cy+T.v*l.bb*.92};},until:t=>fin>0||t>14};}),
    draw(c){const l=L();drawBase(c,l,K,'season',o);if(cv2)c.drawImage(cv2,l.x-l.a*1.1,l.cy-l.bb*1.1,l.a*2.2,l.bb*2.2);
      if(!fin){const g=cov.gap();if(g&&pr()<1){c.strokeStyle='#fff';c.globalAlpha=.5+.4*Math.sin(K.t*7);c.lineWidth=3*K.z;c.setLineDash([7*K.z,7*K.z]);c.beginPath();c.ellipse(l.x+g.u*l.a,l.cy+g.v*l.bb,l.a*.24,l.a*.21,0,0,TAU);c.stroke();c.setLineDash([]);c.globalAlpha=1;}}
      const dust=o.s==='sugar'||o.s==='cocoa';ART.tool(c,dust?'sieve':'shaker',tx,ty-(dust?26:10)*K.z,(dust?104:62)*K.z,{rot:dust?clamp(pace.v/4000,0,.16)*dirx:tilt*PI*.92+Math.sin(K.t*34)*.1*tilt*clamp(pace.v/700,0,1),shadow:true,lift:26*K.z});ringBar(c,l.x,l.y,l.r*1.14,l.r*1.03,pr());}};};
/* ===== SPREAD: cover it right to the edge ===== */
const SPR={butter:['#fff6c4','#ffe488','#e3b94a'],jam:['#ff8494','#d6213f','#8a0d24'],avo:['#e6f2a8','#b9d265','#86a33a'],tomato:['#ff9468','#e24a2b','#a02310'],egg:['#ffe9a0','#f7c23c','#cf8c12'],marinade:['#f0a45c','#b4582a','#6e2c10'],glaze:['#f8c264','#c4701e','#7a3a0a']};
STEP.spread=(o,K)=>{const q=SPR[o.s]||SPR.butter,brush=/egg|marinade|glaze/.test(o.s),cov=new Cover(13);let no=-1,L0=null,M=null,mx=null,T=null,tx2=null,P=null,down=false,px=0,py=0,tx=0,ty=0,pace=new Pace(),fin=0,out=0,tot=0,log=[],rot=0;const goal=.95,W=()=>.34*(brush?1:1.02);
  const L=()=>{const l=baseAt(o.on,K,'spread');if(no!==LY.no){no=LY.no;if(!L0)cov.shape((u,v)=>l.b.star?starIn(u,v):l.inn(u,v));L0=l;const d=LY.dpr,w=Math.round(l.a*2.3*d),h=Math.round(l.bb*2.3*d);const mk=()=>{const v=document.createElement('canvas');v.width=w;v.height=h;return v;};M=mk();mx=M.getContext('2d');T=mk();tx2=T.getContext('2d');P=mk();const c=P.getContext('2d');
        c.fillStyle=lg(c,0,0,w,h,[[0,q[0]],[.5,q[1]],[1,q[1]]]);c.fillRect(0,0,w,h);c.lineCap='round';for(const[u,v,R]of[[.34,.36,.2],[.68,.54,.24],[.4,.7,.17]]){const sw=(dx,dy,col,lw)=>{c.strokeStyle=col;c.lineWidth=w*lw;c.beginPath();for(let i=0;i<=40;i++){const t=i/40,an=t*TAU*.62+u*9,d=w*R*(.7+.3*t);const X=u*w+Math.cos(an)*d+dx,Y=v*h+Math.sin(an)*d*.85+dy;i?c.lineTo(X,Y):c.moveTo(X,Y);}c.stroke();};sw(0,w*.014,'rgba(90,20,0,.055)',.07);sw(0,-w*.006,'rgba(255,255,255,.09)',.045);}
        if(o.s==='tomato'||o.s==='avo'||o.s==='jam'){for(let i=0;i<40;i++){c.fillStyle=o.s==='jam'?'#ffd9a0':i%2?'#4f9a30':'#7a9a2a';el(c,HR[i+200]*w,HR[i+250]*h,w*.008,w*.006);c.fill();}}
        log.forEach(s=>line(l,...s));}return l;};
  function starIn(u,v){const a=Math.atan2(v,u)+PI/2,r=Math.hypot(u,v),k=Math.abs(((a/(TAU/5)%1)+1)%1-.5)*2;return r<lerp(.5,1.1,Math.pow(k,1.5));}
  function line(l,x0,y0,x1,y1){const d=LY.dpr,f=(u,v)=>[(u*l.a+l.a*1.15)*d,(v*l.bb+l.bb*1.15)*d],a=f(x0,y0),b=f(x1,y1);mx.lineCap='round';mx.strokeStyle='#000';mx.lineWidth=l.a*W()*1.16*d;mx.beginPath();mx.moveTo(a[0],a[1]);mx.lineTo(b[0]+.01,b[1]);mx.stroke();}
  const pr=()=>clamp(cov.done()/goal,0,1);
  return{len:1,pace:1,upd(dt){const l=L();pace.upd(dt);if(!down){tx=lerp(tx||l.x+l.a*.6,l.x+l.a*.7,1-Math.pow(.02,dt));ty=lerp(ty||l.cy+l.bb*.7,l.cy+l.bb*.8,1-Math.pow(.02,dt));}K.loop('spread',down?clamp(pace.v/1000,0,1):0);if(pr()>=1&&!fin){fin=.001;down=false;FX.burst(l.x,l.cy,14,['#fff6c8',q[1]],'spark',1.2);}if(fin){fin+=dt;if(fin>.4)K.done(clamp(1.04-out/Math.max(1,tot)*1.5,.4,1),'Stay on the food, right up to the edge');}},
    down(x,y){down=true;px=tx=x;py=ty=y;pace.set(x,y);this.move(x+.1,y);},
    move(x,y){if(!down||fin)return;const l=L(),d=pace.move(x,y),n=Math.max(1,Math.ceil(d/(7*K.z)));let any=0;for(let i=1;i<=n;i++){const X=lerp(px,x,i/n),Y=lerp(py,y,i/n);any+=cov.dab((X-l.x)/l.a,(Y-l.cy)/l.bb,W(),1);}
      const s=[(px-l.x)/l.a,(py-l.cy)/l.bb,(x-l.x)/l.a,(y-l.cy)/l.bb];if(log.length<700)log.push(s);line(l,...s);tot+=d;if(!l.inn(s[2]*.86,s[3]*.86))out+=d;if(d>1)rot=lerp(rot,Math.atan2(y-py,x-px)*.1,.2);px=tx=x;py=ty=y;},
    up(){down=false;pace.off();},q:()=>clamp(pr(),.2,1)*.92,
    hand(k){const l=L(),r=k*3;return{x:l.x+Math.sin(k*TAU*1.5)*l.a*.6,y:l.cy+lerp(-.6,.6,k)*l.bb,g:'drag'};},
    bot:strokes(()=>{if(fin)return null;const l=L();return{p:[{x:l.x,y:l.cy}],go:t=>{const g=cov.gap();const s=Math.floor(t/.13);if(l.s!==s||!l.t){l.s=s;l.f=l.t||{u:0,v:0};l.t=g||{u:0,v:0};}const k=(t/.13)%1;return{x:l.x+lerp(l.f.u,l.t.u,k)*l.a*.84,y:l.cy+lerp(l.f.v,l.t.v,k)*l.bb*.84};},until:t=>fin>0||t>14};}),
    draw(c){const l=L();drawBase(c,l,K,'spread',o);const X=l.x-l.a*1.15,Y=l.cy-l.bb*1.15,w=l.a*2.3,h=l.bb*2.3;/* keep the paint on the food */
      tx2.globalCompositeOperation='source-over';tx2.setTransform(1,0,0,1,0,0);tx2.clearRect(0,0,T.width,T.height);tx2.save();const d=LY.dpr;tx2.setTransform(d,0,0,d,0,0);tx2.beginPath();if(l.b.star)shapePath(tx2,'star',l.a*1.15,l.bb*1.15,l.r*.8);else if(l.b.box)rr(tx2,l.a*.15,l.bb*.15,l.a*2,l.bb*2,l.a*.2);else tx2.ellipse(l.a*1.15,l.bb*1.15,l.a*1.03,l.bb*1.03,0,0,TAU);tx2.clip();tx2.setTransform(1,0,0,1,0,0);tx2.drawImage(M,0,0);tx2.restore();
      if(!brush){tx2.globalCompositeOperation='source-in';tx2.fillStyle=q[2];tx2.fillRect(0,0,T.width,T.height);c.globalAlpha=.8;c.drawImage(T,X+1*K.z,Y+3.2*K.z,w,h);c.globalAlpha=1;}
      tx2.globalCompositeOperation='source-in';tx2.drawImage(P,0,0);c.globalAlpha=brush?.52:1;c.drawImage(T,X,Y,w,h);c.globalAlpha=1;
      if(!brush){/* a wet edge catches the window light */tx2.globalCompositeOperation='source-in';tx2.fillStyle='#fff';tx2.fillRect(0,0,T.width,T.height);tx2.globalCompositeOperation='destination-out';tx2.drawImage(M,2*d,4.5*d);c.globalAlpha=.42;c.drawImage(T,X,Y,w,h);c.globalAlpha=1;}
      if(!fin&&pr()>.6){const g=cov.gap();if(g){c.strokeStyle='#fff';c.globalAlpha=.5+.4*Math.sin(K.t*7);c.lineWidth=3*K.z;c.setLineDash([7*K.z,7*K.z]);c.beginPath();c.ellipse(l.x+g.u*l.a,l.cy+g.v*l.bb,l.a*.2,l.a*.18,0,0,TAU);c.stroke();c.setLineDash([]);c.globalAlpha=1;}}
      ART.tool(c,brush?'brush':o.s==='tomato'?'spoon':'knife',tx,ty,148*K.z,{rot,shadow:true});ringBar(c,l.x,l.y,l.r*1.14,l.r*1.03,pr());}};};
/* ===== PIPE: follow the line ===== */
const arcP=(cx,cy,rx,ry,a0,a1,n)=>Array.from({length:n+1},(_,i)=>{const a=lerp(a0,a1,i/n);return[cx+Math.cos(a)*rx,cy+Math.sin(a)*ry];});
const PATHS={
 swirl:()=>[Array.from({length:70},(_,i)=>{const t=i/69,a=t*TAU*2.3-PI/2,r=.95-.85*t;return[Math.cos(a)*r,Math.sin(a)*r];})],
 loops:()=>[Array.from({length:90},(_,i)=>{const t=i/89,a=t*TAU*4;return[lerp(-.8,.8,t)-Math.cos(a)*.18+.18*(1-2*t)*0,Math.sin(a)*.42];})],
 zigzag:()=>[Array.from({length:7},(_,i)=>[lerp(-.82,.82,i/6),i%2?-.55:.55])],
 smile:()=>[arcP(-.34,-.28,.1,.13,0,TAU,12),arcP(.34,-.28,.1,.13,0,TAU,12),arcP(0,-.02,.62,.6,PI*.88,PI*.12,26)],
 petals:()=>[Array.from({length:101},(_,i)=>{const a=i/100*TAU-PI/2,r=.62+.32*Math.cos(5*(a+PI/2));return[Math.cos(a)*r,Math.sin(a)*r];})],
 star:()=>[Array.from({length:11},(_,i)=>{const a=-PI/2+i*PI/5,r=i%2?.56:1.12;return[Math.cos(a)*r,Math.sin(a)*r];})],
 man:()=>[Array.from({length:15},(_,i)=>[lerp(-.44,.44,i/14),-.38+(i%2?.06:-.02)+Math.pow(lerp(-1,1,i/14),2)*-.05]),Array.from({length:7},(_,i)=>[-.98+i*.012,lerp(-.38,.06,i/6)]),Array.from({length:7},(_,i)=>[.98-i*.012,lerp(-.38,.06,i/6)]),arcP(0,-.72,.2,.2,PI*.85,PI*.15,10),Array.from({length:8},(_,i)=>[lerp(-.78,-.26,i/7),.94+(i%2?.05:-.03)]),Array.from({length:8},(_,i)=>[lerp(.26,.78,i/7),.94+(i%2?.05:-.03)])],
 house:()=>[[[-1.04,-.2],[0,-1.12],[1.04,-.2]],[[-.24,.98],[-.24,.5],[-.12,.36],[.12,.36],[.24,.5],[.24,.98]],[[-.66,-.05],[-.34,-.05],[-.34,.32],[-.66,.32],[-.66,-.05]],[[.34,-.05],[.66,-.05],[.66,.32],[.34,.32],[.34,-.05]]],
 scallop:()=>[-.62,.02,.66].map(y=>{const P=[];for(let j=0;j<4;j++)arcP(-.72+j*.48,y,.24,.34,PI,0,9).forEach((p,i)=>{if(i||!j)P.push([p[0],y+(y+.0>-9?Math.abs(p[1]-y):0)]);});return P;})};
STEP.pipe=(o,K)=>{const paths=(PATHS[o.path]||PATHS.swirl)(),kd={syrup:'syrup',honey:'honey',cream:'cream',icing:'icing',ketchup:'ketchup'}[o.k]||'icing',pt=[],hit=[];/* evenly spaced check points */
  paths.forEach((p,s)=>{let L=0;const seg=[];for(let i=1;i<p.length;i++){const d=dist(p[i][0],p[i][1],p[i-1][0],p[i-1][1]);seg.push(d);L+=d;}const n=Math.max(4,Math.round(L/.075));for(let j=0;j<=n;j++){let d=L*j/n,i=0;while(i<seg.length-1&&d>seg[i]){d-=seg[i];i++;}const k=seg[i]?clamp(d/seg[i],0,1):0;pt.push({u:lerp(p[i][0],p[i+1][0],k),v:lerp(p[i][1],p[i+1][1],k),s,j,n});hit.push(0);}});
  let down=false,px=0,py=0,st=[],cur=null,pace=new Pace(),fin=0,dv=[],far=0,sq=new Spring(200,12);const thin=/syrup|honey|ketchup/.test(o.k),wd=()=>(thin?11:o.on==='cupcake'||o.k==='cream'?25:12)*K.z;
  const L=()=>{const l=baseAt(o.on,K,'pipe');return l;},P=(l,p)=>({x:l.x+p.u*l.a,y:l.cy+p.v*l.bb});
  const got=()=>{let c=0;for(const h of hit)c+=h;return c/hit.length;},nxt=()=>{const i=hit.indexOf(0);return i;};
  function touch(x,y){const l=L(),R=K.tol(19*K.z)+(thin?0:4*K.z);let bd=1e9;for(let i=0;i<pt.length;i++){const p=P(l,pt[i]),d=dist(x,y,p.x,p.y);if(d<bd)bd=d;if(d<R)hit[i]=1;}dv.push(near01(bd,K.tol(9*K.z)));if(bd>R*2.4)far++;}
  return{len:1+Math.min(.5,paths.length*.06),pace:clamp(pt.length*.028,1.3,2.6),upd(dt){pace.upd(dt);sq.upd(dt);if(down&&!fin){K.loop('pour',clamp(.1+pace.v/2600,.08,.35),'syrup');if(got()>=.965){fin=.001;down=false;const l=L();FX.burst(l.x,l.cy,18,['#fff','#ffe08a','#ffb3c8'],'spark',1.3);}}
      if(fin){fin+=dt;if(fin>.45)K.done(clamp(.3*got()+.74*avg(dv.length?dv:[.4]),.4,1),'Slow and steady, right on the dots');}},
    down(x,y){if(fin)return;down=true;px=x;py=y;pace.set(x,y);cur=[{x,y}];st.push({p:cur,no:LY.no,W:LY.W,H:LY.H});A.sfx.squeeze(thin?'sauce':'cream');FX.ring(x,y,18*K.z,'#fff');touch(x,y);},
    move(x,y){if(!down||fin)return;const d=pace.move(x,y);if(d<3*K.z&&dist(px,py,x,y)<3*K.z)return;const n=Math.max(1,Math.ceil(dist(px,py,x,y)/(8*K.z)));for(let i=1;i<=n;i++){const X=lerp(px,x,i/n),Y=lerp(py,y,i/n);touch(X,Y);if(cur&&cur.length<420)cur.push({x:X,y:Y});}px=x;py=y;},
    up(){if(!down)return;down=false;pace.off();if(got()>.86&&!fin){fin=.001;const l=L();FX.burst(l.x,l.cy,12,['#fff','#ffe08a'],'spark',1.2);}},q:()=>clamp(got()*.6+.35*avg(dv.length?dv:[0]),.2,1),
    hand(k){const l=L(),n=nxt();if(n<0)return null;const s=pt[n].s,a=pt.findIndex(p=>p.s===s),m=pt[n].n,p=P(l,pt[Math.min(pt.length-1,a+Math.round(lerp(pt[n].j,m,k)))]);return{x:p.x,y:p.y,g:'drag'};},
    bot:strokes(()=>{if(fin)return null;const l=L(),n=nxt();if(n<0)return null;const s=pt[n].s,Q=pt.filter((p,i)=>p.s===s&&i>=n).map(p=>P(l,p));if(Q.length<2){const q=P(l,pt[n]);return{p:[{x:q.x-6*K.z,y:q.y},{x:q.x+6*K.z,y:q.y}],t:.1};}return{p:Q,t:Math.max(.35,Q.length*.055),gap:.1};}),
    draw(c){const l=L();drawBase(c,l,K,'pipe',o);const n=nxt(),cs=n>=0?pt[n].s:-1;
      for(let i=0;i<pt.length;i++){if(hit[i])continue;const p=P(l,pt[i]),on3=pt[i].s===cs;c.globalAlpha=on3?.95:.55;c.fillStyle='rgba(90,34,12,.45)';c.beginPath();c.arc(p.x,p.y+1.2*K.z,(on3?4.6:3.6)*K.z,0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(p.x,p.y,(on3?3.6:2.8)*K.z,0,TAU);c.fill();}c.globalAlpha=1;
      if(n>=0&&!down&&!fin){const p=P(l,pt[n]),z=(9+3*Math.sin(K.t*6))*K.z;c.fillStyle='#ff4f86';c.beginPath();c.arc(p.x,p.y,z,0,TAU);c.fill();c.strokeStyle='#fff';c.lineWidth=3*K.z;c.stroke();}
      for(const s of st){let Q=s.p;if(s.no!==LY.no)continue;ART.pipe(c,Q,wd(),kd);}
      if(down)ART.tool(c,thin?'sauce':'icingbag',px,py-2*K.z,(thin?60:92)*K.z,{rot:.32,shadow:false});}};};
/* ===== DECORATE: pop each one in its place ===== */
STEP.top=(o,K)=>{const list=[];o.bits.forEach(([n,k])=>{for(let i=0;i<k;i++)list.push(n);});const G=[],mid=/butter|cherry|lemon|heart/;let ring=list.filter(n=>!mid.test(n)).length,ri2=0,mi2=0;const b=BASE[o.on]||BASE.pancakes,ph0=K.rn()*TAU,cnt=list.filter(n=>mid.test(n)).length;
  list.forEach((n,i)=>{let u,v;if(b.man){if(n==='eye'){u=(G.filter(g=>g.n==='eye').length?1:-1)*.17;v=-.82;}else{const j=G.filter(g=>g.n===n).length;u=0;v=-.28+j*.27;}}
    else if(b.spots){const s=b.spots[i%4],a=i*2.1+ph0,q=.17;u=s[0]*1.32+Math.cos(a)*q;v=s[1]*1.46+Math.sin(a)*q;}
    else if(mid.test(n)){const a=mi2*TAU/Math.max(1,cnt)+.6;u=cnt>1?Math.cos(a)*.24:0;v=cnt>1?Math.sin(a)*.22:-.04;mi2++;}
    else{const a=ph0+ri2*TAU/ring,q=ring>6&&ri2%2?.4:.74;u=Math.cos(a)*q;v=Math.sin(a)*q;ri2++;}G.push({n,u,v,ok:false,x:0,y:0,sp:new Spring(320,11),rot:(HR[i+11]-.5)*1.4,k:0,i});});
  const pl=[],sc=[];let fin=0,last=null;const SZ={butter:.5,berry:.4,blue:.27,cherry:.36,chip:.2,seed:.3,chili:.26,crouton:.32,sprinkle:.24,heart:.3,star:.3,tomato:.42,basil:.4,mint:.38,mushroom:.4,olive:.28,lemon:.6,marsh:.36,button:.24,eye:.24,parsley:.3,nut:.24};
  const L=()=>baseAt(o.on,K,'top'),P=(l,g)=>({x:l.x+g.u*l.a,y:l.cy+g.v*l.bb});
  return{len:.45+list.length*.075,pace:.75,upd(dt){G.forEach(g=>{g.sp.upd(dt);if(g.ok&&g.k<1){g.k=Math.min(1,g.k+dt*6);if(g.k>=1){g.sp.hit(-9);A.sfx.pop();vib(6);FX.burst(L().x+g.x*L().a,L().cy+g.y*L().bb,5,'#fff6c8','spark',.7);}}});if(!fin&&pl.length>=G.length&&G.every(g=>g.k>=1)){fin=.001;}if(fin){fin+=dt;if(fin>.4)K.done(avg(sc),'Right on the glowing rings');}},
    down(x,y){if(fin)return;const l=L();let q=null,bd=1e9;G.forEach(g=>{if(g.ok)return;const p=P(l,g),d=dist(x,y,p.x,p.y);if(d<bd){bd=d;q=g;}});if(!q)return;if(bd>l.a*.62){K.ok(x,y-30*K.z,'On the food');return;}
      const v=near01(bd,K.tol(13*K.z));q.ok=true;const p=P(l,q),k=clamp(1-bd/(l.a*.6),0,1);q.x=(lerp(p.x,x,.6)-l.x)/l.a;q.y=(lerp(p.y,y,.6)-l.cy)/l.bb;pl.push(q);sc.push(Math.max(.42,v));if(v>.92)K.good(x,y-34*K.z);},move(){},up(){},
    q:()=>sc.length?avg(sc)*(.4+.6*pl.length/G.length):.3,
    hand(k){const l=L(),g=G.find(g=>!g.ok);if(!g)return null;const p=P(l,g);return{x:p.x,y:p.y-Math.abs(Math.sin(k*PI))*20*K.z,g:'press'};},
    bot:strokes(()=>{if(fin)return null;const l=L(),g=G.find(g=>!g.ok);if(!g)return null;return{p:[P(l,g)],t:.04,gap:.14};}),
    draw(c){const l=L();drawBase(c,l,K,'top',o);G.forEach(g=>{if(g.ok)return;const p=P(l,g),z=l.r*(SZ[g.n]||.3),k=.5+.5*Math.sin(K.t*5+g.i);c.globalAlpha=.4;bit(c,g.n,p.x,p.y,z*.9,g.rot,g.i);c.globalAlpha=1;c.strokeStyle='rgba(120,30,50,.35)';c.lineWidth=5*K.z;c.beginPath();c.ellipse(p.x,p.y,z*.62+k*2.5*K.z,z*.56+k*2.5*K.z,0,0,TAU);c.stroke();c.strokeStyle='#fff';c.lineWidth=3*K.z;c.stroke();});
      pl.slice().sort((a,b2)=>a.y-b2.y).forEach(g=>{const x=l.x+g.x*l.a,y=l.cy+g.y*l.bb,z=l.r*(SZ[g.n]||.3),e=g.k<1?1-g.k*g.k:0,s=g.sp.x*.02;c.save();c.translate(x,y-e*90*K.z);c.scale(1-s,1+s);bit(c,g.n,0,0,z*(1+e*.5),g.rot,g.i);c.restore();});
      pipsRow(c,l.x,l.y+l.r*1.12,G.length,pl.length);}};};
/* ===== STACK: drag it over and drop it straight ===== */
STEP.stack=(o,K)=>{const it=o.items,base=o.on||'plate',pl=[],sc=[];let i=0,hx=0,drag=null,fall=null,fin=0,wob=new Spring(60,4),sq=new Spring(260,10),t1=0,down=false,dx0=0;const LAY2=ART.LAYER||{},th=k=>((LAY2[k]||[.1,1])[0]);const NM={bread:'Bread',cheese:'Cheese',tomato:'Tomato',bunB:'Bottom bun',bunT:'Top bun',patty:'Patty',lettuce:'Lettuce',toast:'Toast'};
  const L=()=>{const g=geo('table',{dy:K.land?.1:.05}),w=(K.land?150:190)*K.z;return{g,x:g.x,base:g.base,w,top:Math.max(K.A.y0+(K.land?30:70)*K.z,g.base-w*1.55-40*K.z)};};
  const topY=l=>{let y=l.base-l.w*th(base);pl.forEach(p=>y-=l.w*th(p.k));return y;};
  const amp=()=>(26+78*K.hard)*K.z,idle=l=>l.x+Math.sin(t1*(1.5+K.hard))*amp()+(i%2?1:-1)*26*K.z;
  function drop(x){const l=L();fall={k:it[i],x,y:l.top,v:0};A.sfx.whoosh();}
  return{len:.3+it.length*.17,pace:1.1,upd(dt){const l=L();t1+=dt;wob.upd(dt);sq.upd(dt);if(!down&&!fall)hx=i<it.length?lerp(hx||idle(l),idle(l),1-Math.pow(.004,dt)):hx;
      if(fall){fall.v+=2700*K.z*dt;fall.y+=fall.v*dt;const y=topY(l);if(fall.y>=y){const lx=pl.length?pl[pl.length-1].x*0:0,d=fall.x-l.x,v=near01(Math.abs(d-lx),K.tol(11*K.z));pl.push({k:fall.k,x:clamp(d,-l.w*.2,l.w*.2)/l.w});sc.push(Math.max(.42,v));sq.hit(-9);wob.hit(clamp(d/l.w,-.4,.4)*9);A.sfx.place(/bread|bun|toast/.test(fall.k)?'bread':/lettuce/.test(fall.k)?'leaf':'soft');vib(8);K.shake(1.6);FX.burst(l.x+d,y,6,'#fff0c8','crumb',.6);
          if(v>.92)K.good(l.x,y-50*K.z,pick(['Straight as a tower!','Right on top!','Lovely!']));else K.ok(l.x,y-50*K.z,v<.5?'A bit wobbly, very tasty':'');fall=null;i++;hx=0;if(i>=it.length)fin=.001;}}
      if(fin){fin+=dt;if(fin>.55)K.done(avg(sc),'Line it up with the plate, then let go');}},
    down(x,y){if(fin||fall||i>=it.length)return;down=true;dx0=hx-x;drag=0;},move(x,y){if(!down)return;hx=clamp(x+dx0,K.A.x0+40*K.z,K.A.x1-40*K.z);},
    up(x,y,cx){if(!down)return;down=false;if(cx||fall||fin)return;drop(hx);},q:()=>sc.length?avg(sc)*(.4+.6*i/it.length):.3,
    hand(k){const l=L();if(i>=it.length||fall)return null;const h=idle(l);return{x:lerp(h,l.x,eio(clamp(k*1.5,0,1))),y:l.top,g:k<.85?'drag':'open'};},
    bot:strokes(()=>{if(fin||fall||i>=it.length)return null;const l=L();let fx=hx;return{p:[{x:fx,y:l.top}],gap:.3,go:t=>{if(t>.05)fx+=(l.x-hx)*.45;return{x:fx,y:l.top};},until:t=>Math.abs(hx-l.x)<1.5*K.z&&t>.12||t>2};}),
    draw(c){const l=L();paintScene(c,l.g);let y=l.base;const one=(k,x,y0,s)=>{c.save();c.translate(x,y0);c.scale(1-(s||0),1+(s||0));ART.stack(c,[k],0,0,l.w,{});c.restore();};
      one(base,l.x,y);y-=l.w*th(base);const w0=wob.x*.02;pl.forEach((p,j)=>{const s=j===pl.length-1?sq.x*.016:0,sway=w0*(j+1)*l.w*.05*(j+1);one(p.k,l.x+p.x*l.w+sway,y,s);y-=l.w*th(p.k)*(1+s);});
      if(i<it.length&&!fin){const k=it[i],ty=topY(l);c.globalAlpha=.32+.1*Math.sin(K.t*5);one(k,l.x,ty);c.globalAlpha=1;c.strokeStyle='#fff';c.lineWidth=3*K.z;c.setLineDash([8*K.z,8*K.z]);c.lineDashOffset=-K.t*20;const hw=l.w*.5*(LAY2[k]||[0,1])[1];c.globalAlpha=.8;for(const d of[-1,1]){c.beginPath();c.moveTo(l.x+d*hw,l.top+20*K.z);c.lineTo(l.x+d*hw,ty);c.stroke();}c.setLineDash([]);c.globalAlpha=1;
        const fx=fall?fall.x:hx||l.x,fy=fall?fall.y:l.top+Math.sin(K.t*3)*3*K.z;one(k,fx,fy);if(!fall)chip(c,NM[k]||k,fx,l.top-l.w*th(k)-24*K.z,17*K.z);}}};};
/* ===== PLATE UP: every part to its place ===== */
const PLATES={
 scramble:[['toast',-.24,-.02,.42],['eggs',.14,-.05,.46],['tomato',.3,.13,.2],['parsley',-.02,.16,.16]],
 kebabs:[['skewer',-.02,-.12,.72],['skewer',.04,.02,.72],['lemonh',.34,.16,.2],['greens',-.34,.14,.24]],
 friedrice:[['rice',0,-.05,.6],['eggf',.12,-.13,.3],['onion',-.2,.1,.18],['parsley',.26,.12,.16]],
 spaghetti:[['pasta',0,-.04,.64],['meatball',-.17,-.1,.2],['meatball',.05,-.17,.2],['meatball',.2,-.05,.2],['basil',-.01,-.02,.18]],
 dumplings:[['greens',-.02,-.1,.56],['dumpling',-.26,-.02,.27],['dumpling',0,-.09,.27],['dumpling',.26,-.02,.27],['sauce',.02,.13,.24]],
 jollof:[['jollof',-.08,-.05,.56],['chicken',.24,-.1,.3],['chicken',.3,.06,.28],['tomato',-.28,.12,.2],['tomato',-.12,.15,.2]],
 roast:[['roast',-.02,-.12,.54],['potato',-.33,.03,.2],['potato',-.22,.13,.2],['carrot',.3,.0,.24],['carrot',.24,.11,.24],['greens',.02,.15,.24]],
 gingerhouse:[['wall',0,-.16,.56],['chim',.2,-.41,.12],['roofL',-.17,-.3,.42],['roofR',.17,-.3,.42],['door',0,-.015,.13],['tree',-.42,.0,.2]]};
/* one part of a plate, front view; art's picture if there is one, else painted here */
function partPic(c,n,x,y,w,o){o=o||{};const a=c.globalAlpha,r=w/2,sh1=()=>{if(!o.flat)ART.shadow(c,x+w*.03,y+w*.17+(o.lift||0)*.6,w*.5,w*.17,.34);};y-=o.lift||0;
  if(n==='skewer'){sh1();c.save();c.translate(x,y);c.scale(1,.8);cookPic(c,'skewer',0,0,w,.5,{shadow:false});c.restore();}
  else if(n==='rice'||n==='jollof'){sh1();if(n==='rice')riceTop(c,x,y+w*.08,w*.5,w*.2,1);else{ball(c,x,y-w*.02,w*.5,w*.27,'#ff9d5c,#df4f24,#8f2710');for(let i=0;i<60;i++){const a2=i*2.4,d=Math.sqrt(i/60);c.fillStyle=i%8===0?'#7fc24e':i%8===4?'#ffd35c':i%2?'#ffb27a':'#f0703c';c.save();c.translate(x+Math.cos(a2)*w*.46*d,y-w*.03+Math.sin(a2)*w*.24*d);c.rotate(HR[i]*PI);c.beginPath();c.ellipse(0,0,w*.032,w*.014,0,0,TAU);c.fill();c.restore();}}}
  else if(n==='pasta'){sh1();ball(c,x,y,w*.5,w*.25,'#ffe9a0,#f3cc62,#b98a28');c.lineCap='round';for(let i=0;i<34;i++){const a2=i*2.4,d=.2+.7*HR[i];c.strokeStyle=i%2?'#ffe69a':'#d9a53c';c.lineWidth=w*.022;c.beginPath();c.ellipse(x+Math.cos(a2)*w*.1,y-w*.03+Math.sin(a2)*w*.05,w*.4*d,w*.18*d,HR[i+40]*.6-.3,a2,a2+2.4);c.stroke();}ART.liquid(c,'tomato',x,y-w*.12,w*.27,w*.1,{t:0});}
  else if(n==='meatball')cookPic(c,'meatball',x,y,w,.5,{shadow:!o.flat});
  else if(n==='dumpling'||n==='potato')cookPic(c,n,x,y,w,.5,{shadow:!o.flat});
  else if(n==='eggf'){sh1();c.fillStyle='#fffdf6';c.beginPath();for(let i=0;i<=24;i++){const a2=i/24*TAU,k=1+.1*Math.sin(a2*3+1);c.lineTo(x+Math.cos(a2)*r*k,y+Math.sin(a2)*r*.52*k);}c.fill();ball(c,x+w*.02,y-w*.06,w*.17,w*.14,'#fff3a8,#ffc42c,#e8900c');}
  else if(n==='lemonh'){sh1();c.save();c.translate(x,y);c.scale(1,.62);BITS.lemon(c,w*1.1);c.restore();}
  else if(n==='greens'){sh1();for(let i=0;i<7;i++){const a2=i*2.4;c.save();c.translate(x+Math.cos(a2)*w*.27,y+Math.sin(a2)*w*.09);c.rotate(a2);c.fillStyle=i%2?'#58ad3c':'#8ed86a';c.beginPath();c.ellipse(0,0,w*.22,w*.11,0,0,TAU);c.fill();c.strokeStyle='rgba(230,255,200,.6)';c.lineWidth=w*.014;c.beginPath();c.moveTo(-w*.16,0);c.lineTo(w*.16,0);c.stroke();c.restore();}}
  else if(n==='sauce'){sh1();c.fillStyle='#e79bb0';el(c,x,y+w*.12,w*.4,w*.13);c.fill();c.fillStyle='#fff';el(c,x,y,w*.5,w*.2);c.fill();ART.liquid(c,'gravy',x,y+w*.012,w*.42,w*.16,{t:0});}
  else if(n==='roast'){if(ART.known('chicken')){ART.draw(c,'chicken',x,y,w,{shadow:!o.flat});}else{sh1();c.save();c.translate(x,y);c.scale(1,.74);roastPic(c,0,0,w,.5);c.restore();}}
  else if(n==='carrot'||n==='chicken'&&!ART.known('chicken.bits')){if(n==='chicken'){cookPic(c,'chicken',x,y,w,.5,{shadow:!o.flat});}else{sh1();c.save();c.translate(x,y);c.rotate(-.35);for(let i=0;i<3;i++){c.fillStyle=['#c8651a','#f58a2a','#ffb066'][i];c.beginPath();c.ellipse(0,(i-1)*-w*.018,w*(.48-.05*i),w*(.13-.035*i),0,0,TAU);c.fill();}c.restore();}}
  else if(n==='wall'||n==='roofL'||n==='roofR'||n==='door'||n==='chim'||n==='tree'){const q=['#dba066','#b06c30','#6b3a14'],ic=p=>ART.pipe(c,p,w*.05,'icing');c.lineJoin='round';const F=(P,a2)=>{c.fillStyle=q[2];c.save();c.translate(w*.02,w*.05);P();c.fill();c.restore();P();c.fillStyle=lg(c,x-r,y-r,x+r,y+r,[[0,q[0]],[1,q[1]]]);c.fill();};
    if(n==='wall'){F(()=>{c.beginPath();c.moveTo(x-r*.86,y+r*.72);c.lineTo(x-r*.86,y-r*.2);c.lineTo(x,y-r*.86);c.lineTo(x+r*.86,y-r*.2);c.lineTo(x+r*.86,y+r*.72);c.closePath();});for(const d of[-1,1]){c.fillStyle='#ffe08a';rr(c,x+d*r*.5-r*.17,y-r*.08,r*.34,r*.34,r*.06);c.fill();ic([[-.17,-.08],[.17,-.08],[.17,.26],[-.17,.26],[-.17,-.08]].map(p=>({x:x+d*r*.5+p[0]*r,y:y+p[1]*r})));}}
    else if(n==='roofL'||n==='roofR'){const d=n==='roofL'?-1:1;F(()=>{c.beginPath();c.moveTo(x-d*r*.95,y-r*.62);c.lineTo(x-d*r*.72,y-r*.86);c.lineTo(x+d*r*.98,y+r*.36);c.lineTo(x+d*r*.76,y+r*.62);c.closePath();});ic(Array.from({length:9},(_,i)=>({x:lerp(x-d*r*.8,x+d*r*.86,i/8),y:lerp(y-r*.62,y+r*.5,i/8)+(i%2?r*.1:-r*.04)})));}
    else if(n==='door'){F(()=>{rr(c,x-r*.7,y-r*1.1,r*1.4,r*2,r*.6);});c.fillStyle='#ff7b9c';el(c,x+r*.36,y,r*.14,r*.14);c.fill();}
    else if(n==='chim'){F(()=>{c.beginPath();c.rect(x-r*.6,y-r*.9,r*1.2,r*1.9);});c.fillStyle='#fff';rr(c,x-r*.8,y-r*1.1,r*1.6,r*.5,r*.24);c.fill();}
    else{shapePath(c,'tree',x+w*.02,y+w*.04,r);c.fillStyle='#35761f';c.fill();shapePath(c,'tree',x,y,r);c.fillStyle='#7cc458';c.fill();for(let i=0;i<5;i++){c.fillStyle=['#ff7b9c','#ffd257','#fff'][i%3];el(c,x+(HR[i]-.5)*r*.9,y+(HR[i+4]*.9-.1)*r*.8,r*.09,r*.09);c.fill();}}}
  else if(BITS[n]&&n!=='greens'){sh1();c.save();c.translate(x,y);c.scale(1,.72);BITS[n](c,w);c.restore();}
  else if(n==='parsley'){c.save();c.translate(x,y);c.scale(1,.8);BITS.basil(c,w*1.1);c.restore();}
  else{const f={toast:'toast',eggs:'eggs',chicken:'chicken.bits'}[n]||n;if(ART.known(f)||n==='toast'&&ART.known('toast'))ART.draw(c,f,x,y,w,{shadow:!o.flat});else{c.save();c.translate(x,y);c.scale(1,.72);cookPic(c,n,0,0,w,.5,{shadow:!o.flat});c.restore();}}
  c.globalAlpha=a;}
STEP.plate=(o,K)=>{const set=PLATES[o.set]||PLATES.scramble,house=o.set==='gingerhouse',P=set.map((p,i)=>({n:p[0],u:p[1],v:p[2],w:p[3],ok:false,x:0,y:0,sp:new Spring(280,11),i})),sc=[];let cur=0,drag=null,back=null,fin=0,shine=0;
  const L=()=>{const g=geo('table',{dy:K.land?.04:-.06,dx:K.land?-.12:0}),W=g.w*(house?.86:1.06);return{g,x:g.x,y:g.y-(house?g.w*.02:0),W,hx:K.land?Math.min(K.A.x1-92*K.z,g.x+g.w*.5+140*K.z):g.x,hy:K.land?K.A.cy+16*K.z:Math.min(K.A.y1-74*K.z,g.y+g.w*.62)};};
  const pos=(l,p)=>({x:l.x+p.u*l.W,y:l.y+p.v*l.W}),hw=(l,p)=>Math.min(p.w*l.W,150*K.z);
  return{low:1,len:.25+set.length*.15,pace:1.1,upd(dt){P.forEach(p=>p.sp.upd(dt));if(back){back.t+=dt*5;if(back.t>=1)back=null;}if(fin){fin+=dt;shine=fin;if(fin>.7)K.done(avg(sc),'Match the pale shadow on the plate');}},
    down(x,y){if(fin||cur>=P.length)return;const l=L();if(dist(x,y,l.hx,l.hy)<Math.max(74*K.z,hw(l,P[cur])*.7)){drag={x,y,ox:l.hx-x,oy:l.hy-y,m:0};back=null;A.sfx.tap();}},
    move(x,y){if(!drag)return;drag.m+=dist(x,y,drag.x,drag.y);drag.x=x;drag.y=y;drag.ox*=.9;drag.oy*=.9;},
    up(x,y,cx){if(!drag)return;const l=L(),p=P[cur],q=pos(l,p),d=drag;drag=null;const X=x+d.ox,Y=y+d.oy,tap=d.m<10*K.z,e=tap?16*K.z:dist(X,Y,q.x,q.y);if(cx||e>l.W*.4){back={x:X,y:Y,t:0};if(!cx)K.ok(l.x,l.y-l.W*.34,'Onto the plate');return;}
      const v=near01(e,K.tol(13*K.z));p.ok=true;p.x=(lerp(q.x,tap?q.x:X,.55)-l.x)/l.W;p.y=(lerp(q.y,tap?q.y:Y,.55)-l.y)/l.W;p.sp.hit(-9);sc.push(Math.max(.42,v));A.sfx.place(house?'soft':'plate');vib(8);FX.burst(q.x,q.y,5,'#fff6c8','spark',.8);if(v>.92)K.good(q.x,q.y-50*K.z);cur++;if(cur>=P.length){fin=.001;FX.burst(l.x,l.y-l.W*.1,20,['#fff','#ffe08a','#ffb3c8'],'spark',1.5);}},
    q:()=>sc.length?avg(sc)*(.4+.6*cur/P.length):.3,
    hand(k){const l=L(),p=P[cur];if(!p)return null;const q=pos(l,p),e=eio(clamp(k*1.25,0,1));return{x:lerp(l.hx,q.x,e),y:lerp(l.hy,q.y,e),g:'drag'};},
    bot:strokes(()=>{if(fin)return null;const l=L(),p=P[cur];if(!p)return null;const q=pos(l,p);return{p:[{x:l.hx,y:l.hy},{x:(l.hx+q.x)/2,y:(l.hy+q.y)/2},q,q],t:.42,gap:.16};}),
    draw(c){const l=L();paintScene(c,l.g);if(house){c.fillStyle='#fff';el(c,l.x,l.y+l.W*.03,l.W*.5,l.W*.17);c.fill();}
      if(cur<P.length){const p=P[cur],q=pos(l,p);c.globalAlpha=.3+.1*Math.sin(K.t*5);partPic(c,p.n,q.x,q.y,p.w*l.W,{flat:1});c.globalAlpha=.9;c.strokeStyle='#ff4f86';c.lineWidth=3.5*K.z;c.setLineDash([9*K.z,8*K.z]);c.lineDashOffset=-K.t*20;c.beginPath();c.ellipse(q.x,q.y,p.w*l.W*.56,p.w*l.W*(house?.5:.36),0,0,TAU);c.stroke();c.setLineDash([]);c.globalAlpha=1;}
      P.forEach(p=>{if(!p.ok)return;const s=p.sp.x*.016,x=l.x+p.x*l.W,y=l.y+p.y*l.W;c.save();c.translate(x,y);c.scale(1-s,1+s);c.translate(-x,-y);partPic(c,p.n,x,y,p.w*l.W);c.restore();});
      if(!fin){c.fillStyle='rgba(74,37,17,.2)';const n=P.length-cur,w0=(K.land?104:128)*K.z;rr(c,l.hx-w0/2,l.hy-w0*.4+4*K.z,w0,w0*.8,22*K.z);c.fill();c.fillStyle='rgba(255,250,240,.95)';rr(c,l.hx-w0/2,l.hy-w0*.4,w0,w0*.8,22*K.z);c.fill();
        for(let j=Math.min(2,n-1);j>0;j--){const p=P[cur+j];c.globalAlpha=.5;partPic(c,p.n,l.hx+(K.land?0:(j===1?1:-1)*w0*.86),l.hy+(K.land?(j===1?1:-1)*w0*.78:0),44*K.z,{flat:1});c.globalAlpha=1;}
        const p=P[cur];if(p){let x=l.hx,y=l.hy+Math.sin(K.t*3)*2*K.z;if(drag){x=drag.x+drag.ox;y=drag.y+drag.oy;}else if(back){x=lerp(back.x,l.hx,eo(back.t));y=lerp(back.y,l.hy,eo(back.t));}const w=drag?p.w*l.W:Math.min(p.w*l.W,w0*.82);partPic(c,p.n,x,y,w,{lift:drag?14*K.z:0});}}
      else if(shine<.7){c.globalAlpha=.5*(1-shine/.7);c.fillStyle=lg(c,l.x-l.W*.5+shine*l.W,0,l.x-l.W*.2+shine*l.W,0,[[0,'rgba(255,255,255,0)'],[.5,'#fff'],[1,'rgba(255,255,255,0)']]);el(c,l.x,l.y,l.g.w*.5,l.g.w*.2);c.fill();c.globalAlpha=1;}}};};
