/* ============================================================================
   LIVE FOOD: everything that must follow the finger or change little by little.
   Interface: src/ART_API.md, section 7. Owner: art.
============================================================================ */
/* light, main, dark, shine 0..1 */
const LQ={batter:['#fff6d8','#f6dfa0','#d3a656',.5],egg:['#ffe98a','#ffc935','#dc9010',.8],eggwash:['#ffefb0','#fbd368','#d59c30',.7],milk:['#ffffff','#fdf8ef','#d9cdbb',.6],
 cream:['#fffefb','#fff5e2','#e2cfb0',.45],dough:['#fdeecb','#f0d49e','#c49a58',.15],beef:['#ea9384','#c9604f','#8a3128',.4],smoothie:['#ffdbe6','#ff9fbd','#dc5f8a',.6],
 chocolate:['#96603c','#5d3019','#32180b',.9],tomato:['#ff9169','#e64a2c','#a32311',.75],soup:['#ffcb80','#f1953c','#b45d14',.7],water:['#f4fcff','#cdedf8','#8ec8dd',.95],
 caramel:['#f4bd62','#ce812f','#86450f',.95],cocoa:['#c39070','#8f5a3a','#5a3119',.6],salad:['#d5f2a8','#93cf60','#5b9a34',.4],icing:['#ffffff','#fff1f6','#e3c6d1',.7],
 jam:['#ff7487','#d6213f','#8a0d24',.95],custard:['#fff2ae','#ffdc62','#dba528',.6],oil:['#ffefb0','#f6cb4e','#c08e18',.95],gravy:['#bd7a42','#824824','#4a240d',.85],
 syrup:['#f0ac4c','#c06f1e','#7a3c0a',.98],honey:['#ffd65c','#f2a51e','#b26c08',.98],ketchup:['#ff7a62','#dc2a20','#94130f',.8],mustard:['#ffe36c','#f4bd1c','#b98407',.6],
 mixedspice:['#d99a5e','#a9632c','#6b3a14',.2],pinkicing:['#ffe0ea','#ff9fc0','#dd6590',.7],mint:['#e6fbef','#a9e6c8','#66b693',.6],greencing:['#d8f5b8','#8ccf62','#4c9434',.7],redicing:['#ff8a86','#e0322f','#971818',.8]};
const lq=k=>LQ[k]||LQ.batter;
(()=>{
const RMo=()=>typeof RM==='function'&&RM();
const h01=(i,s)=>{const x=Math.sin(i*127.1+(s||0)*311.7)*43758.5453;return x-Math.floor(x);};

/* ---- puffs of steam ---- */
let puff=null;
function puffS(){if(puff)return puff;puff=document.createElement('canvas');puff.width=puff.height=96;const c=puff.getContext('2d');
  [[48,50,34,.5],[34,42,22,.34],[62,40,24,.34],[50,62,24,.3],[44,32,18,.26]].forEach(p=>{c.fillStyle=rg(c,p[0],p[1],1,p[2],[[0,`rgba(255,255,255,${p[3]})`],[.5,`rgba(255,255,255,${p[3]*.45})`],[1,'rgba(255,255,255,0)']]);c.fillRect(0,0,96,96);});return puff;}
ART.steam=function(c,x,y,s,t,a){a=a===undefined?.5:a;const p=puffS(),n=RMo()?3:7,g=c.globalAlpha;
  for(let i=0;i<n;i++){const k=(t*.22+i/n)%1,q=h01(i,Math.floor(t*.22+i/n)),sz=s*(.28+k*.62);
    c.globalAlpha=g*a*Math.sin(k*PI)*.8;c.save();c.translate(x+(q-.5)*s*.7+Math.sin(t*1.1+i*2.1)*s*.09*k,y-k*s*1.5);c.rotate(q*6+t*.25);c.drawImage(p,-sz/2,-sz/2,sz,sz);c.restore();}
  c.globalAlpha=g;};

/* ---- gas flames round a burner ---- */
ART.flame=function(c,x,y,r,lv,t){if(lv<=.01)return;const n=20;c.save();c.globalCompositeOperation='lighter';
  c.globalAlpha=.55*lv+.15;c.drawImage(glowSprite('#3d8bff',64),x-r*1.35,y-r*1.18,r*2.7,r*2.36);c.globalAlpha=1;
  for(let i=0;i<n;i++){const a=i/n*TAU,ca=Math.cos(a),sa=Math.sin(a),f=.8+.2*Math.sin(t*17+i*2.7)+.12*Math.sin(t*29+i*5.1),L=r*(.12+.2*lv)*f,wd=r*.052;
    const px=x+ca*r,py=y+sa*r*.88;c.save();c.translate(px,py);c.rotate(a+PI/2);
    c.fillStyle='rgba(58,130,255,.8)';c.beginPath();c.moveTo(-wd,0);c.quadraticCurveTo(-wd*1.1,-L*.5,0,-L);c.quadraticCurveTo(wd*1.1,-L*.5,wd,0);c.quadraticCurveTo(0,wd,-wd,0);c.fill();
    c.fillStyle='rgba(190,232,255,.85)';c.beginPath();c.moveTo(-wd*.5,0);c.quadraticCurveTo(-wd*.5,-L*.3,0,-L*.6);c.quadraticCurveTo(wd*.5,-L*.3,wd*.5,0);c.fill();
    if(lv>.7){c.fillStyle=`rgba(255,170,60,${(lv-.7)*1.6})`;c.beginPath();c.moveTo(-wd*.4,-L*.6);c.quadraticCurveTo(0,-L*1.15,wd*.4,-L*.6);c.fill();}
    c.restore();}
  c.restore();};

/* ---- bubbles on a simmering surface ---- */
ART.bubbles=function(c,x,y,rx,ry,lv,t,kind){const n=Math.round(4+lv*26),q=lq(kind||'soup');
  for(let i=0;i<n;i++){const per=.7+h01(i,1)*.9,ph=t/per+h01(i,2),k=ph%1,ep=Math.floor(ph),a=h01(i,ep+3)*TAU,d=Math.sqrt(h01(i,ep+7))*.86;
    const bx=x+Math.cos(a)*d*rx,by=y+Math.sin(a)*d*ry,s=rx*(.022+.05*h01(i,ep+11))*(.5+.5*lv)*Math.min(1,k*2.6);
    if(k<.8){c.fillStyle=rgba(q[2],.3);el(c,bx+s*.12,by+s*.2,s,s*.9);c.fill();c.fillStyle=rgba(q[0],.62);el(c,bx,by,s,s*.88);c.fill();c.fillStyle=rgba(q[1],.55);el(c,bx+s*.14,by+s*.16,s*.72,s*.6);c.fill();
      c.fillStyle='rgba(255,255,255,.85)';el(c,bx-s*.36,by-s*.36,s*.2,s*.15);c.fill();}
    else{const z=(k-.8)*5;c.strokeStyle=rgba(q[0],(1-z)*.8);c.lineWidth=Math.max(1,s*.18*(1-z));c.beginPath();c.ellipse(bx,by,s*(1+z*.8),s*(.88+z*.7),0,0,TAU);c.stroke();}}};

/* ---- little shine ---- */
ART.spark=function(c,x,y,s,t){const k=.5+.5*Math.sin(t*5+x*.05),r=s*(.55+.45*k);c.save();c.translate(x,y);c.rotate(t*.4);c.globalAlpha*=.4+.6*k;c.fillStyle='#fffdf0';
  c.beginPath();for(let i=0;i<8;i++){const q=i%2?.2:1,a=i*PI/4;c.lineTo(Math.cos(a)*r*q,Math.sin(a)*r*q);}c.closePath();c.fill();c.restore();};

/* ---- a surface of liquid ---- */
ART.liquid=function(c,kind,x,y,rx,ry,o){o=o||{};const q=lq(kind),lv=o.level===undefined?1:clamp(o.level,0,1);if(lv<=.01)return;
  const f=.35+.65*Math.sqrt(lv);rx*=f;ry*=f;const t=o.t||0,ang=o.ang||0,sm=o.smooth===undefined?1:o.smooth;
  c.save();el(c,x,y,rx,ry);c.clip();
  c.fillStyle=rg(c,x-rx*.35,y-ry*.5,rx*.05,rx*1.5,[[0,q[0]],[.42,q[1]],[1,q[2]]]);c.fillRect(x-rx,y-ry,rx*2,ry*2);
  const sc=ry/rx;c.save();c.translate(x,y);c.scale(1,sc);c.rotate(ang);c.lineCap='round';
  for(let k=0;k<3;k++){for(let pass=0;pass<2;pass++){c.strokeStyle=pass?rgba(q[0],.62):rgba(q[2],.3);c.lineWidth=rx*(pass?.03:.055);c.beginPath();
      for(let i=0;i<=30;i++){const u=i/30,a=u*TAU*1.15+k*TAU/3,d=rx*(.08+u*.84);const px=Math.cos(a)*d+(pass?-rx*.012:rx*.012),py=Math.sin(a)*d+(pass?-rx*.014:rx*.014);i?c.lineTo(px,py):c.moveTo(px,py);}c.stroke();}}
  if(sm<1)for(let i=0;i<26;i++){const a=h01(i,1)*TAU,d=Math.sqrt(h01(i,2))*rx*.84,s=rx*(.03+.06*h01(i,3))*(1-sm);if(s<.6)continue;
    c.fillStyle=rgba(q[2],.35);el(c,Math.cos(a)*d+s*.2,Math.sin(a)*d+s*.3,s,s);c.fill();c.fillStyle=mixc(q[0],'#ffffff',.5);el(c,Math.cos(a)*d,Math.sin(a)*d,s,s*.9);c.fill();}
  c.restore();
  rimShade(c,x,y,rx,ry,q);shine(c,x,y,rx,ry,q[3],t);c.restore();};
function rimShade(c,x,y,rx,ry,q){c.save();c.translate(x,y);c.scale(1,ry/rx);c.fillStyle=rg(c,rx*.05,rx*.07,rx*.72,rx*1.02,[[0,rgba(q[2],0)],[.62,rgba(q[2],.12)],[1,rgba(q[2],.62)]]);c.fillRect(-rx,-rx,rx*2,rx*2);c.restore();}
function shine(c,x,y,rx,ry,a,t){c.save();c.globalCompositeOperation='screen';c.globalAlpha=.75*a;const w=rx*.9,h=ry*.5;
  c.translate(x-rx*.36,y-ry*.5);c.rotate(-.5+Math.sin((t||0)*.7)*.02);c.fillStyle=rg(c,0,0,1,w*.5,[[0,'rgba(255,255,255,.8)'],[.35,'rgba(255,255,255,.34)'],[1,'rgba(255,255,255,0)']]);c.scale(1,h/w);c.beginPath();c.arc(0,0,w*.5,0,TAU);c.fill();c.restore();}

/* ---- something being poured ---- */
ART.stream=function(c,kind,x0,y0,x1,y1,w,t){const q=lq(kind),n=16,L=[],Rr=[];
  for(let i=0;i<=n;i++){const u=i/n,x=lerp(x0,x1,1-Math.pow(1-u,2.2)),y=lerp(y0,y1,u*u*.55+u*.45),wd=w*(.5+.5*(1-u*.42))*(1+.07*Math.sin(u*13-t*16)+.05*Math.sin(u*29-t*23))*.5;L.push([x-wd,y]);Rr.unshift([x+wd,y]);}
  const path=()=>{c.beginPath();L.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));Rr.forEach(p=>c.lineTo(p[0],p[1]));c.closePath();};
  c.save();path();c.fillStyle=lg(c,x1-w*.5,0,x1+w*.5,0,[[0,q[2]],[.22,q[1]],[.42,q[0]],[.62,q[1]],[1,q[2]]]);c.fill();
  c.strokeStyle='rgba(255,255,255,.55)';c.lineWidth=w*.1;c.lineCap='round';c.setLineDash([w*1.6,w*1.1]);c.lineDashOffset=-t*w*22;c.beginPath();L.forEach((p,i)=>{const X=p[0]+w*.26;i?c.lineTo(X,p[1]):c.moveTo(X,p[1]);});c.stroke();c.setLineDash([]);
  for(let i=0;i<3;i++){const k=(t*1.7+i/3)%1;c.strokeStyle=rgba(q[0],.7*(1-k));c.lineWidth=w*.13*(1-k)+.5;c.beginPath();c.ellipse(x1,y1,w*(.5+k*1.7),w*(.2+k*.72),0,0,TAU);c.stroke();}
  c.fillStyle=q[0];el(c,x1,y1,w*.62,w*.24);c.fill();c.restore();};

/* ---- glossy line: icing, sauce, honey, cream ---- */
const PIPE={icing:['icing',1],pinkicing:['pinkicing',1],greenicing:['greencing',1],redicing:['redicing',1],ketchup:['ketchup',.8],mustard:['mustard',.8],syrup:['syrup',.55],maple:['syrup',.55],honey:['honey',.55],chocolate:['chocolate',.8],caramel:['caramel',.6],cream:['cream',2],jam:['jam',.8],mayo:['cream',.9],custard:['custard',.8],oil:['oil',.4]};
ART.pipe=function(c,pts,w,kind){if(!pts||!pts.length)return;const k=PIPE[kind]||(LQ[kind]?[kind,.8]:['icing',1]),q=lq(k[0]),hi=k[1];
  const path=(dx,dy)=>{c.beginPath();c.moveTo(pts[0].x+dx,pts[0].y+dy);if(pts.length===1)c.lineTo(pts[0].x+dx+.01,pts[0].y+dy);
    for(let i=1;i<pts.length-1;i++)c.quadraticCurveTo(pts[i].x+dx,pts[i].y+dy,(pts[i].x+pts[i+1].x)/2+dx,(pts[i].y+pts[i+1].y)/2+dy);
    if(pts.length>1)c.lineTo(pts[pts.length-1].x+dx,pts[pts.length-1].y+dy);};
  c.save();c.lineCap='round';c.lineJoin='round';
  c.strokeStyle='rgba(80,34,12,.26)';c.lineWidth=w*1.12;path(w*.1*hi,w*.2*hi);c.stroke();
  c.strokeStyle=q[2];c.lineWidth=w*1.06;path(w*.02,w*.05);c.stroke();c.strokeStyle=q[1];c.lineWidth=w*.9;path(-w*.02,-w*.03);c.stroke();
  c.strokeStyle=rgba(q[0],.9);c.lineWidth=w*.46;path(-w*.1,-w*.13);c.stroke();
  if(kind==='cream'){let d=0,px=pts[0].x,py=pts[0].y;for(const p of pts){const L=Math.hypot(p.x-px,p.y-py);let u=w*.42-d;while(u<=L&&L>0){const X=px+(p.x-px)*u/L,Y=py+(p.y-py)*u/L,a=Math.atan2(p.y-py,p.x-px);
        c.strokeStyle=rgba(q[2],.55);c.lineWidth=w*.07;c.beginPath();c.ellipse(X,Y,w*.2,w*.5,a+.5,-1.3,1.3);c.stroke();u+=w*.42;}d=(L-u+w*.42);if(d<0)d=0;px=p.x;py=p.y;}}
  c.strokeStyle=`rgba(255,255,255,${.35+.5*q[3]})`;c.lineWidth=w*.14;path(-w*.17,-w*.23);c.stroke();c.restore();};

/* ---- one small topping ---- */
const BIT={seed:['#fff3cf','#ecd096','#b48a48',.6],chili:['#ff8a70','#dd3222','#94160e',.5],chive:['#a8e070','#53a531','#2b6a1c',.3],parsley:['#b0e678','#4f9f35','#2a661d',1],nut:['#f7d7a0','#cf9550','#8a5a26',.8],
  chip:['#8f5a38','#54290f','#2b1206',.95],raisin:['#8c5c78','#4d2438','#28101c',.8],crouton:['#ffe2a6','#dda24e','#9c6520',1],butter:['#fffbd6','#ffe98e','#dfb544',.86],icingdot:['#ffffff','#ffeaf2','#dcb2c2',.96],
  cheese:['#fff2ac','#ffcf50','#d9961c',.5]};
ART.bit=function(c,name,x,y,s,rot){rot=rot||0;const pic={berry:'strawberry.bit',blue:'blueberry',cherry:'cherry',strawberry:'strawberry.bit'}[name]||(ART.known('bit.'+name)?'bit.'+name:null);
  if(pic&&ART.known(pic)){ART.draw(c,pic,x,y,s,{rot,shadow:true});return;}
  if(name==='berry'||name==='strawberry'){ART.shadow(c,x+s*.05,y+s*.34,s*.5,s*.24,.35);berry(c,x,y,s*.5);return;}
  if(name==='cherry'||name==='blue'){const q=name==='blue'?['#a9b8f6','#5066cc','#26337c']:['#ff8f97','#d3213a','#7a0b1c'];ART.shadow(c,x+s*.05,y+s*.32,s*.5,s*.22,.35);
    c.fillStyle=rg(c,x-s*.15,y-s*.18,s*.02,s*.62,[[0,q[0]],[.4,q[1]],[1,q[2]]]);el(c,x,y,s*.46,s*.44);c.fill();c.fillStyle='rgba(255,255,255,.75)';el(c,x-s*.16,y-s*.18,s*.09,s*.06);c.fill();return;}
  if(name==='sprinkle'){const col=['#ff5d8f','#ffc23d','#6fd08c','#6fb4ff','#c58bf5','#ffffff'][Math.abs(Math.round(x*7+y*3))%6];c.save();c.translate(x,y);c.rotate(rot);c.fillStyle='rgba(80,34,12,.25)';rr(c,-s*.48,-s*.1,s,s*.3,s*.15);c.fill();
    c.fillStyle=mixc(col,'#000000',.2);rr(c,-s*.5,-s*.15,s,s*.3,s*.15);c.fill();c.fillStyle=col;rr(c,-s*.48,-s*.15,s*.96,s*.24,s*.12);c.fill();c.fillStyle='rgba(255,255,255,.6)';rr(c,-s*.36,-s*.1,s*.5,s*.07,s*.035);c.fill();c.restore();return;}
  if(name==='star'||name==='heart'){c.save();c.translate(x,y);c.rotate(rot);const p=(d,k)=>{c.beginPath();if(name==='star'){for(let i=0;i<10;i++){const r=(i%2?.24:.5)*s*k,a=-PI/2+i*PI/5;c.lineTo(Math.cos(a)*r+d,Math.sin(a)*r+d);}}
        else{const r=s*.5*k;c.moveTo(d,d+r*.9);c.bezierCurveTo(d-r*1.5,d-r*.1,d-r*.7,d-r*1.2,d,d-r*.4);c.bezierCurveTo(d+r*.7,d-r*1.2,d+r*1.5,d-r*.1,d,d+r*.9);}c.closePath();};
      c.lineJoin='round';c.fillStyle='rgba(80,34,12,.25)';p(s*.06,1);c.fill();const q=name==='star'?['#fff2a8','#ffc42e','#d98a08']:['#ffb3c8','#ff5a88','#c22a58'];c.fillStyle=q[2];c.strokeStyle=q[2];c.lineWidth=s*.08;p(0,1);c.stroke();c.fill();
      c.fillStyle=lg(c,-s*.4,-s*.4,s*.4,s*.4,[[0,q[0]],[.6,q[1]]]);p(-s*.02,.86);c.fill();c.restore();return;}
  const q=BIT[name]||BIT.seed,r=q[3];c.save();c.translate(x,y);c.rotate(rot);c.fillStyle='rgba(80,34,12,.28)';el(c,s*.06,s*.09*Math.max(.4,r),s*.5,s*.5*r);c.fill();
  if(name==='crouton'||name==='butter'){c.fillStyle=q[2];rr(c,-s*.5,-s*.38*r,s,s*.86*r,s*.14);c.fill();c.fillStyle=lg(c,-s*.4,-s*.4,s*.4,s*.4,[[0,q[0]],[1,q[1]]]);rr(c,-s*.5,-s*.5*r,s,s*.8*r,s*.14);c.fill();}
  else{c.fillStyle=rg(c,-s*.16,-s*.18*r,s*.02,s*.62,[[0,q[0]],[.45,q[1]],[1,q[2]]]);el(c,0,0,s*.5,s*.5*r);c.fill();}
  c.fillStyle='rgba(255,255,255,.5)';el(c,-s*.17,-s*.2*r,s*.12,s*.07*r);c.fill();c.restore();};

/* ---- an ingredient on the board, opened where the knife went ---- */
const CUT={tomato:['#ffc1ad','#f0604a','r'],cuke:['#f0fbd9','#b6dc86','r'],carrot:['#ffc27c','#f58a2a','r'],strawberry:['#ffe3e6','#ff8a96','r'],avocado:['#f6f8c8','#b9d272','r'],cheese:['#ffeaa0','#ffd368','b'],
  lettuce:['#effbd2','#b7e283','r'],sandwich:['#fff0cb','#ffc64a','b'],onion:['#fff7ee','#ecd6e6','r'],potato:['#fdf0c4','#f0d98c','r'],apple:['#fffbe6','#f3e6b4','r'],banana:['#fff8dc','#f5e3a4','r'],
  mushroom:['#fff8ee','#e9d8c2','r'],pepper:['#ffd2c4','#ee5a48','r'],lemon:['#fffbd0','#ffe768','r'],bread:['#fff2d4','#f0d29a','b'],loaf:['#fff2d4','#f0d29a','b'],sausage:['#f0b49a','#c9745a','r'],dough:['#fdf0d0','#efd6a2','r'],chicken:['#fff0dc','#f1cfa2','r'],ham:['#ffdadc','#f5a9b0','b'],butter:['#fffad2','#ffeb9a','b'],pancake:['#fbe6b4','#e6b768','r']};
const pick1=(n)=>{for(const s of['.whole','.peeled',''])if(ART.known(n+s))return n+s;return n;};
ART.cut=function(c,name,x,y,w,cuts,o){o=o||{};const base=name.split('.')[0],pic=ART.known(name)&&name.indexOf('.')>0?name:pick1(name),m=ART.size(pic),h=o.h||w*m.r,op=o.open===undefined?1:o.open,cs=[0,...cuts.slice().sort((a,b)=>a-b),1],n=cs.length-1;
  const key={berry:'strawberry',avo:'avocado'}[base]||base,q=CUT[key]||CUT.tomato,gap=Math.min(w*.05,w*.32/Math.max(1,n))*op,dn=clamp(o.done||0,0,1);
  const slice=ART.known(base+'.slice')?base+'.slice':null;
  for(let i=0;i<n;i++){const a=cs[i],b=cs[i+1],off=(i-(n-1)/2)*gap,mid=(a+b)/2,cx=x-w/2+mid*w+off,sw=(b-a)*w;
    const side=Math.sqrt(Math.max(.04,1-Math.pow(Math.abs(mid*2-1),2.6)));   /* thinner toward the ends */
    ART.shadow(c,cx+w*.012,y+h*.36*side,sw*.6,h*.2*side,.36*(1-dn));
    if(dn<1){c.save();c.globalAlpha=1-dn*dn;const tilt=(n>1?(i%2?1:-1)*.012*op:0);c.translate(cx,y);c.rotate(tilt);c.translate(-cx,-y);
      c.beginPath();c.rect(x-w/2+a*w+off-(i?0:w*.1),y-h*.8,sw+(i?0:w*.1)+(i<n-1?0:w*.1),h*1.6);c.clip();ART.draw(c,pic,x+off,y,w,{h});c.restore();
      const face=(fx,dir)=>{const u=clamp((fx-(x-w/2)-off)/w,0.02,.98),k=Math.sqrt(Math.max(.05,1-Math.pow(Math.abs(u*2-1),2.6)));const fw=Math.min(gap*.62+w*.006,sw*.5),fh=h*.47*k*(q[2]==='b'?1.0:1);c.save();c.globalAlpha=1-dn;
        c.fillStyle=lg(c,fx-fw,y-fh,fx+fw,y+fh,[[0,q[0]],[1,q[1]]]);if(q[2]==='b')rr(c,fx-fw/2,y-fh,fw,fh*2,fw*.3);else el(c,fx,y,fw,fh);c.fill();c.strokeStyle=rgba(q[1].charAt(0)==='#'?q[1]:'#ffffff',.6);c.lineWidth=1.2;c.stroke();c.restore();};
      if(i<n-1&&op>.05)face(cx+sw/2,1);}
    if(dn>0&&slice){const k=eo(dn),fx=lerp(cx,x+(i-(n-1)/2)*Math.min(w*.92/n,h*.62),k),s=Math.min(h*1.02,w*.5)*(.82+.18*side);ART.draw(c,slice,fx,y+Math.sin(i*2.1)*h*.03*k-Math.sin(dn*PI)*h*.1,s,{a:Math.min(1,dn*1.6),shadow:true,rot:(h01(i,5)-.5)*.5*k,sx:lerp(.25,1,k)});}}
  if(o.marks)o.marks.forEach((g,i)=>{const gx=x-w/2+g*w+((cuts.filter(v=>v<g).length)-(n-1)/2)*gap,on=o.next===i,t=o.t||0;c.save();c.lineCap='round';c.setLineDash([h*.07,h*.075]);c.lineDashOffset=-t*26;
    c.strokeStyle='rgba(90,34,12,.35)';c.lineWidth=on?6.5:4;c.beginPath();c.moveTo(gx,y-h*.6);c.lineTo(gx,y+h*.6);c.stroke();c.strokeStyle=on?'#ffffff':'rgba(255,255,255,.72)';c.lineWidth=on?4:2.4;c.stroke();c.setLineDash([]);
    if(on){const k=.5+.5*Math.sin(t*6);c.fillStyle='#ff4f86';el(c,gx,y-h*.6-9,6+k*2,6+k*2);c.fill();c.strokeStyle='#fff';c.lineWidth=2.5;c.stroke();}c.restore();});
  return h;};

/* ---- cooking: raw to golden to brown ---- */
const COOK={pancake:['#fff0c4','#e8ab55','#8a4a1c'],eggs:['#ffe67a','#ffd35c','#c98a32'],toast:['#fff0cf','#dfa04c','#7c4214'],sandwich:['#fdebc4','#e0a049','#80460f'],patty:['#dc7568','#8c4a2c','#40200f'],bun:['#ffedc6','#e3a653','#8a4e18'],
  cookies:['#fbe4b6','#dda052','#8a5220'],sausage:['#f0aa92','#b9583a','#5c2412'],chicken:['#ffdfc4','#dd9a4c','#8a4d18'],bacon:['#f7a69c','#b8432e','#5e1c10'],pie:['#fbe8c0','#e0a34e','#8c5018'],gingerbread:['#dca468','#b06c30','#6a3a12'],starbiscuit:['#fff0cc','#ecc07a','#a8692a'],pizza:['#ffeec8','#e9ae5c','#935416']};
function steps(n){const a=[];for(let i=0;i<5;i++)if(ART.known(n+'.c'+i))a.push(n+'.c'+i);return a;}
ART.cook=function(c,name,x,y,w,done,o){o=o||{};done=clamp(done,0,1);const st=steps(name),h=(o.h||0);
  if(st.length>1){const u=done*(st.length-1),i=Math.min(st.length-2,Math.floor(u)),k=u-i,a=o.a===undefined?1:o.a;ART.draw(c,st[i],x,y,w,o);
    if(k>.02)ART.draw(c,st[i+1],x,y,w,Object.assign({},o,{a:a*k,shadow:false}));return w*ART.size(st[0]).r;}
  const q=COOK[name]||COOK.pancake,H=h||w*.86,col=done<.5?mixc(q[0],q[1],done*2):mixc(q[1],q[2],(done-.5)*2),lt=done<.5?q[0]:mixc(q[1],q[0],.3);
  c.save();if(o.a!==undefined)c.globalAlpha=o.a;c.translate(x,y-(o.lift||0));if(o.rot)c.rotate(o.rot);c.scale(o.sx||1,o.sy===undefined?1:o.sy);
  if(o.shadow!==false)ART.shadow(c,w*.02,H*.1,w*.54,H*.52,.35);const box=/toast|sandwich|bacon/.test(name);
  c.fillStyle=mixc(q[2],q[1],.45);if(box)rr(c,-w/2,-H/2+w*.03,w,H,w*.12);else el(c,0,w*.03,w/2,H/2);c.fill();
  c.fillStyle=rg(c,-w*.15,-H*.18,w*.04,w*.66,[[0,lt],[.45,col],[1,mixc(q[2],q[1],1-done*.6)]]);if(box)rr(c,-w/2,-H/2,w,H,w*.12);else el(c,0,0,w/2,H/2);c.fill();c.restore();return H;};
ART.flip=function(c,name,x,y,w,k,a,b){const s=Math.cos(k*PI),up=Math.sin(k*PI),q=COOK[name]||COOK.pancake,H=w*(ART.known(name+'.c0')?ART.size(name+'.c0').r:.86);
  ART.shadow(c,x+up*w*.12,y+up*w*.18,w*.5*(1+up*.1),H*.46*(1+up*.1),.34*(1-up*.6));const yy=y-up*w*.95,sy=Math.max(.1,Math.abs(s));
  c.save();c.translate(x,yy);c.rotate(Math.sin(k*PI*2)*.12);c.fillStyle=mixc(q[1],q[2],.35);el(c,0,w*.05*(1-sy)+w*.012,w*.49,H*.5*sy+w*.035);c.fill();c.restore();
  ART.cook(c,name,x,yy,w,s>0?a:b,{sy,shadow:false,rot:Math.sin(k*PI*2)*.12});};

/* ---- an egg over the bowl ---- */
const E1=[[[-.2,-.28],[-.04,-.1],[-.16,.06]],[[.12,-.2],[.24,.02]]],E2=[[[-.46,-.02],[-.28,.06],[-.16,-.04],[-.02,.07],[.12,-.03],[.26,.06],[.46,-.02]],[[-.1,-.34],[-.02,-.18],[-.08,-.06]],[[.16,.1],[.24,.24]]];
ART.egg=function(c,x,y,w,o){o=o||{};const ck=o.crack||0,p=clamp(o.pull||0,0,1),wob=o.wob||0,h=w*1.24;x+=Math.sin(wob*22)*wob*w*.05;
  if(p<=.01){const n=ck>=2?'egg.crack2':ck>=1?'egg.crack1':'egg.whole';if(ART.known(n)){ART.draw(c,n,x,y,w,{rot:Math.sin(wob*22)*wob*.08});return;}
    c.save();c.translate(x,y);c.rotate(Math.sin(wob*22)*wob*.08);c.fillStyle=rg(c,-w*.18,-h*.22,w*.02,w*.9,[[0,'#fffaf2'],[.4,'#f7dfc4'],[1,'#c89a74']]);c.beginPath();c.moveTo(0,-h*.5);c.bezierCurveTo(w*.42,-h*.46,w*.5,h*.02,w*.48,h*.16);c.bezierCurveTo(w*.44,h*.42,w*.22,h*.5,0,h*.5);c.bezierCurveTo(-w*.22,h*.5,-w*.44,h*.42,-w*.48,h*.16);c.bezierCurveTo(-w*.5,h*.02,-w*.42,-h*.46,0,-h*.5);c.fill();
    if(ck>0){c.lineJoin='round';(ck>=2?E2:E1).forEach(a=>{c.strokeStyle='#8a5a3a';c.lineWidth=w*.022;c.beginPath();a.forEach((q,i)=>i?c.lineTo(q[0]*w,q[1]*h):c.moveTo(q[0]*w,q[1]*h));c.stroke();});}c.restore();return;}
  /* open: two half shells, the white stretching between them, the yolk sinking */
  const g=p*w*.62;c.save();c.fillStyle='rgba(255,252,240,.72)';c.beginPath();c.moveTo(x-g*.8,y-h*.05);c.quadraticCurveTo(x,y+h*(.02+p*.1),x+g*.8,y-h*.05);c.quadraticCurveTo(x+w*.2*(1-p*.4),y+h*.24,x+w*.1,y+h*(.3+p*.42));c.quadraticCurveTo(x,y+h*(.4+p*.5),x-w*.1,y+h*(.3+p*.42));c.quadraticCurveTo(x-w*.2*(1-p*.4),y+h*.24,x-g*.8,y-h*.05);c.fill();
  const yy=y+h*(.06+p*p*.34);if(ART.known('egg.yolk'))ART.draw(c,'egg.yolk',x,yy,w*.5);else{c.fillStyle=rg(c,x-w*.08,yy-w*.1,1,w*.3,[[0,'#fff0a0'],[.35,'#ffc42c'],[1,'#e8900c']]);el(c,x,yy,w*.24,w*.23*(1+p*.12));c.fill();c.fillStyle='rgba(255,255,255,.8)';el(c,x-w*.08,yy-w*.09,w*.05,w*.035);c.fill();}
  [-1,1].forEach(d=>{const n=d<0?'shell.left':'shell.right';if(ART.known(n)){ART.draw(c,n,x+d*(w*.1+g),y,w*.72,{rot:d*(.15+p*.45)});return;}
    c.save();c.translate(x+d*(w*.06+g),y);c.rotate(d*(PI/2-.2+p*.3));c.fillStyle='#fff8ec';el(c,0,0,w*.46,w*.2);c.fill();c.fillStyle=rg(c,-w*.1,-h*.1,w*.02,w*.7,[[0,'#fff6ea'],[.5,'#f3d8ba'],[1,'#c4966e']]);c.beginPath();c.moveTo(-w*.46,0);for(let i=0;i<=8;i++)c.lineTo(-w*.46+w*.92*i/8,(i%2?-1:1)*w*.045);c.bezierCurveTo(w*.44,-h*.3,w*.2,-h*.5,0,-h*.5);c.bezierCurveTo(-w*.2,-h*.5,-w*.44,-h*.3,-w*.46,0);c.fill();c.restore();});
  c.restore();};

/* ---- dough under the hands and the pin ---- */
ART.dough=function(c,x,y,w,flat,o){o=o||{};flat=clamp(flat,0,1);const H=w*.88,k=flat,W=w*lerp(.62,1,k),h=lerp(w*.6,H,k),th=lerp(w*.13,w*.018,k),q=lq(o.kind==='gingerbread'?'mixedspice':o.kind==='chocolate'?'cocoa':'dough');
  const pics=o.kind==='gingerbread'?'ginger':'dough',A=[pics+'.ball',pics+'.disc',pics+'.sheet'];
  if(A.every(n=>ART.known(n))){const u=k*2,i=u<1?0:1,f=u-i;if(o.rough>.02&&ART.known(pics+'.rough')&&k<.2)ART.draw(c,pics+'.rough',x,y,W,{shadow:true});
    ART.draw(c,A[i],x,y,W,{shadow:true,h,a:o.rough>.02&&k<.2?1-o.rough:1});if(f>.02)ART.draw(c,A[i+1],x,y,W,{h,a:f});}
  else{ART.shadow(c,x+w*.02,y+h*.1+th*.6,W*.55,h*.52,.34);const rough=o.rough||0,path=(dy,s)=>{c.beginPath();for(let i=0;i<=40;i++){const a=i/40*TAU,j=1+rough*.06*Math.sin(a*7+1)+rough*.05*Math.sin(a*13)+.012*Math.sin(a*3+.6);const X=x+Math.cos(a)*W*.5*j*s,Y=y+dy+Math.sin(a)*h*.5*j*s;i?c.lineTo(X,Y):c.moveTo(X,Y);}c.closePath();};
    path(th*.5,1);c.fillStyle=q[2];c.fill();path(-th*.5,1);c.fillStyle=rg(c,x-W*.16,y-h*.26,W*.03,W*.72,[[0,'#fffaf0'],[.35,q[0]],[.75,q[1]],[1,mixc(q[1],q[2],.55)]]);c.fill();
    if(rough>.05){c.save();path(-th*.5,1);c.clip();for(let i=0;i<30*rough;i++){const a=h01(i,4)*TAU,d=Math.sqrt(h01(i,5))*.45;c.fillStyle=i%2?rgba(q[2],.28):'rgba(255,255,255,.5)';el(c,x+Math.cos(a)*W*d,y+Math.sin(a)*h*d,W*.03*(.5+h01(i,6)),W*.018);c.fill();}c.restore();}}
  if(o.press)o.press.forEach(p=>{const r=p.r||w*.11,a=p.a===undefined?1:p.a;if(a<=.02)return;const g=c.globalAlpha;c.globalAlpha=g*a;c.fillStyle=rg(c,p.x+r*.16,p.y+r*.2,r*.1,r,[[0,rgba(q[2],.5)],[.55,rgba(q[2],.32)],[1,rgba(q[2],0)]]);el(c,p.x,p.y,r,r*.88);c.fill();
    c.strokeStyle='rgba(255,252,240,.7)';c.lineWidth=r*.16;c.beginPath();c.ellipse(p.x,p.y,r*.86,r*.76,0,.2,1.7);c.stroke();c.globalAlpha=g;});};

/* ---- see-through things that fill ---- */
/* inner profile: half-width at the foot and at the brim, y of inside floor and full line, in units of w (picture width), y up from the foot */
const VES={glass:{r:1.42,b:.3,t:.42,y0:.1,y1:1.22},jug:{r:1.1,b:.3,t:.34,y0:.1,y1:.86},mug:{r:.92,b:.3,t:.32,y0:.1,y1:.74},blender:{r:1.5,b:.24,t:.38,y0:.5,y1:1.36},measure:{r:1.02,b:.3,t:.36,y0:.08,y1:.84}};
ART.vessel=function(c,name,x,y,w,lv,kind,t){const v=VES[name]||VES.glass,q=lq(kind),Y=u=>y-u*w,hw=u=>w*lerp(v.b,v.t,clamp((u-v.y0)/(v.y1-v.y0),0,1.15)),E=.2;t=t||0;lv=clamp(lv||0,0,1.08);
  const back=ART.known(name+'.back')?name+'.back':null,front=ART.known(name+'.front')?name+'.front':null,H=w*v.r;ART.shadow(c,x+w*.04,y-w*.02,w*.52,w*.17,.4);
  if(back)ART.draw(c,back,x,y,w,{ay:1});else{c.fillStyle='rgba(225,242,248,.42)';c.beginPath();c.moveTo(x-hw(v.y0)-w*.03,Y(v.y0*.3));c.lineTo(x-hw(v.y1)-w*.04,Y(v.r-.06));c.lineTo(x+hw(v.y1)+w*.04,Y(v.r-.06));c.lineTo(x+hw(v.y0)+w*.03,Y(v.y0*.3));c.ellipse(x,Y(v.y0*.3),hw(v.y0)+w*.03,w*.07,0,0,PI);c.fill();}
  if(lv>.005){const u=lerp(v.y0,v.y1,lv),a=hw(u),b=hw(v.y0),yT=Y(u),yB=Y(v.y0),sl=Math.sin(t*5)*.006*w;c.save();c.beginPath();c.moveTo(x-a,yT);c.lineTo(x-b,yB);c.ellipse(x,yB,b,b*E,0,PI,0,true);c.lineTo(x+a,yT);c.ellipse(x,yT,a,a*E,0,0,PI);c.closePath();
    c.fillStyle=lg(c,x-a,0,x+a,0,[[0,q[2]],[.16,q[1]],[.4,q[0]],[.7,q[1]],[1,q[2]]]);c.fill();c.restore();
    c.fillStyle=rg(c,x-a*.3,yT-a*.06,a*.05,a*1.1,[[0,'#ffffff'],[.4,q[0]],[1,q[1]]]);el(c,x,yT+sl,a,a*E);c.fill();c.strokeStyle=rgba(q[2],.45);c.lineWidth=Math.max(1,w*.008);c.stroke();}
  if(front)ART.draw(c,front,x,y,w,{ay:1});else{c.strokeStyle='rgba(150,190,205,.75)';c.lineWidth=w*.022;c.beginPath();c.moveTo(x-hw(v.y0)-w*.03,Y(v.y0*.3));c.lineTo(x-hw(v.y1)-w*.045,Y(v.r-.06));c.moveTo(x+hw(v.y0)+w*.03,Y(v.y0*.3));c.lineTo(x+hw(v.y1)+w*.045,Y(v.r-.06));c.stroke();
    c.beginPath();c.ellipse(x,Y(v.r-.06),hw(v.y1)+w*.045,(hw(v.y1)+w*.045)*E,0,0,TAU);c.stroke();c.beginPath();c.ellipse(x,Y(v.y0*.3),hw(v.y0)+w*.03,w*.07,0,0,PI);c.stroke();
    c.fillStyle='rgba(255,255,255,.55)';rr(c,x-hw(v.y0)*.82,Y(v.r-.22),w*.07,w*(v.r-.45),w*.035);c.fill();c.fillStyle='rgba(255,255,255,.3)';rr(c,x+hw(v.y0)*.62,Y(v.r-.3),w*.035,w*(v.r-.6),w*.017);c.fill();
    if(name==='jug'||name==='mug'||name==='measure'){c.strokeStyle=name==='mug'?'#ff8fb0':'rgba(170,205,218,.8)';c.lineWidth=w*.07;c.beginPath();c.ellipse(x+w*.42,Y(v.r*.52),w*.14,w*.22,0,-PI/2,PI/2);c.stroke();}}
  return{y0:Y(v.y0),y1:Y(v.y1),top:Y(v.r-.06),rx:hw(v.y1)};};

/* ---- layers standing on each other, front view ---- */
/* thickness of a layer in units of the stack width, and its own width */
const LAY={plate:[.07,1.5],board:[.09,1.5],bowl:[.3,1.36],bread:[.15,1],toast:[.14,1],bunB:[.17,1],bunT:[.4,1.02],patty:[.15,1.06],cheese:[.045,1.1],lettuce:[.09,1.14],tomato:[.075,.94],onion:[.05,.9],avo:[.1,.94],eggs:[.2,.94],chive:[.02,.8],greens:[.22,1.1],cuke:[.07,.86],crouton:[.1,.8],ham:[.05,1.06],pancake:[.12,1],bacon:[.05,1.05],sandwich:[.3,1],pickle:[.05,.8]};
ART.LAYER=LAY;
ART.stack=function(c,items,x,base,w,o){o=o||{};let y=base;const n=items.length;items.forEach((it,i)=>{const l=LAY[it]||[.1,1],pic='layer.'+it,top=i===n-1,k=top&&o.k!==undefined?clamp(o.k,0,1):1;
    let dy=0,sx=1,sy=1;if(k<1){const f=Math.min(1,k/.55);dy=-(1-f*f)*w*.7;if(k>.55){const q=(k-.55)/.45;sy=1-.24*Math.sin(q*PI)*(1-q);sx=1+.12*Math.sin(q*PI)*(1-q);}}
    const lw=l[1]*w,th=l[0]*w,X=x+(o.dx&&o.dx[i]||0),ro=o.rot&&o.rot[i]||0;if(ART.known(pic)){const s=ART.size(pic),m=ART.meta(pic),H=lw*s.r;ART.draw(c,pic,X,y+dy,lw,{ay:m&&m[7]||.9,ax:.5,sx,sy,rot:ro});}
    else if(LAYPIC[it]){c.save();c.translate(X,y+dy);if(ro)c.rotate(ro);c.scale(sx,sy);if(!i)ART.shadow(c,0,0,lw*.56,lw*.22,.35);else ART.shadow(c,0,w*.02,lw*.46,lw*.17,.22);LAYPIC[it](c,lw,th);c.restore();}
    else{const q=def(it),ry=lw*.2;c.save();c.translate(X,y+dy);if(ro)c.rotate(ro);c.scale(sx,sy);if(!i)ART.shadow(c,0,0,lw*.56,ry*1.1,.35);c.fillStyle=q[2];el(c,0,-ry*.0,lw/2,ry);c.fill();c.fillRect(-lw/2,-th,lw,th);c.fillStyle=lg(c,-lw/2,0,lw/2,0,[[0,q[1]],[.35,q[0]],[1,q[2]]]);c.fillRect(-lw/2,-th,lw,th);el(c,0,0,lw/2,ry);c.fill();
      if(it==='bunT'){c.fillStyle=rg(c,-lw*.16,-th*.9,lw*.02,lw*.7,[[0,q[0]],[.5,q[1]],[1,q[2]]]);c.beginPath();c.moveTo(-lw/2,-th*.2);c.bezierCurveTo(-lw*.5,-th*1.35,lw*.5,-th*1.35,lw/2,-th*.2);c.ellipse(0,-th*.2,lw/2,ry,0,0,PI);c.fill();}
      else{c.fillStyle=rg(c,-lw*.15,-th-ry*.3,lw*.03,lw*.6,[[0,mixc(q[0],'#ffffff',.3)],[1,q[1]]]);el(c,0,-th,lw/2,ry);c.fill();}c.restore();}
    y-=th;});return y;};
function def(it){const T={plate:['#ffffff','#f6ead9','#cdb79c'],board:['#f6cf98','#dda25e','#a86c32'],bowl:['#ffffff','#ffdbe5','#dd8ba4'],bread:['#fff1d0','#eec68a','#b77f3c'],toast:['#ffd894','#dc9a45','#96591a'],bunB:['#ffdf9f','#dfa04a','#a5661e'],bunT:['#ffdc98','#dd9840','#a0601a'],patty:['#a8643f','#74401f','#42200d'],cheese:['#ffe88c','#ffc43c','#d99416'],lettuce:['#cdf29a','#7fcb55','#43872a'],
    tomato:['#ff9a84','#e8402f','#a81f14'],onion:['#fdf3ff','#e3c4e0','#a980aa'],avo:['#eaf6b8','#b4d56c','#6f9438'],eggs:['#fff0a0','#ffcf44','#d5961a'],greens:['#cdf29a','#7fcb55','#43872a'],cuke:['#e8f8c8','#9ccf6c','#4e8c36'],crouton:['#ffe0a4','#dba04c','#98611e'],ham:['#ffd5d8','#f4a4ac','#c06a76'],pancake:['#ffe2a6','#e0a552','#a2662a'],chive:['#a8e070','#53a531','#2b6a1c']};return T[it]||T.bread;}

ART.stackH=(it,w)=>Array.isArray(it)?it.reduce((a,b)=>a+ART.stackH(b,w),0):(LAY[it]||[.1])[0]*w;

/* ---- the helping hand ---- */
let hand0=null;
ART.hand=function(c,g,x,y,s,t,o){t=t||0;const p=g==='press'||g==='hold'?.5+.5*Math.sin(t*5):0;let dx=0,dy=0,rot=-.5,sc=1-p*.07,pic=g==='pinch'||g==='open'?'hand.pinch':g==='press'||g==='hold'?'hand.press':'hand.point';
  if(p>.3){c.strokeStyle=`rgba(255,255,255,${(p-.3)*1.2})`;c.lineWidth=s*.05;c.beginPath();c.ellipse(x,y,s*(.16+p*.22),s*(.14+p*.19),0,0,TAU);c.stroke();}
  if(ART.known(pic)){const m=ART.meta(pic);ART.draw(c,pic,x+dx,y+dy,s*sc,{ax:m[6]||.2,ay:m[7]||.1});return;}
  if(!hand0){hand0=document.createElement('canvas');hand0.width=hand0.height=160;const k=hand0.getContext('2d');k.translate(18,10);k.lineJoin='round';k.lineCap='round';const sk=lg(k,0,0,110,120,[[0,'#b97a50'],[1,'#7b4627']]);
    const P=[[8,10,26,58,17],[30,60,50,84,15],[48,56,66,84,15],[64,58,82,88,14]];k.strokeStyle='#fff';P.forEach(q=>{k.lineWidth=q[4]*1.7;k.beginPath();k.moveTo(q[0],q[1]);k.lineTo(q[2],q[3]);k.stroke();});k.lineWidth=74;k.beginPath();k.moveTo(58,92);k.lineTo(66,98);k.stroke();
    k.strokeStyle=sk;k.lineWidth=62;k.beginPath();k.moveTo(58,92);k.lineTo(66,98);k.stroke();P.forEach(q=>{k.lineWidth=q[4]*1.25;k.beginPath();k.moveTo(q[0],q[1]);k.lineTo(q[2],q[3]);k.stroke();});k.lineWidth=17;k.beginPath();k.moveTo(26,84);k.lineTo(12,66);k.stroke();k.fillStyle='#ffd7cf';el(k,9,11,6,7);k.fill();
    k.fillStyle='#ff7ea5';k.save();k.translate(92,122);k.rotate(-.75);rr(k,-36,-14,72,28,12);k.fill();k.restore();}
  c.drawImage(hand0,x-s*.16*sc,y-s*.12*sc,s*sc,s*sc);};
/* path of the hint for a gesture, k 0..1 round and round: gives the finger position */
ART.hintPath=function(g,k,x,y,w,h){const e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;if(g==='circle')return{x:x+Math.cos(k*TAU-PI/2)*w/2,y:y+Math.sin(k*TAU-PI/2)*h/2};if(g==='swipe')return{x:x,y:y-h/2+e*h};if(g==='drag')return{x:x-w/2+e*w,y:y+h*(e-.5)};if(g==='rub')return{x:x+Math.sin(k*TAU)*w/2,y:y+Math.sin(k*TAU*2)*h*.1};return{x,y};};

/* ============================================================================
   ART.Mix: real stirring on a small grid. Colours are carried round by the finger and slowly blend,
   the surface rises in ridges behind it and settles again.
============================================================================ */
const PART={flour:['#fffaf0',.34,1.5],sugar:['#ffffff',.24,1.2],egg:['#ffb41e',.2,.8],milk:['#fffdf8',.36,-.2],butter:['#ffe27e',.2,1.4],cocoa:['#6a3a20',.26,1.2],chocolate:['#4c2612',.26,.9],spice:['#b8652a',.18,1],salt:['#ffffff',.12,.7],oil:['#ffd95c',.2,.2],
  berry:['#e8304a',.22,1.2],yogurt:['#fff6f6',.3,.6],honey:['#f6a820',.2,.6],water:['#d9f1f8',.32,-.2],onion:['#f6e8ee',.2,1],herb:['#5aa53a',.14,.7],crumb:['#e0ad66',.22,1],mince:['#cf6a58',.6,1.2],potato:['#ffe9a6',.5,1.3],vanilla:['#8a5a34',.1,.1],treacle:['#3a1c0c',.22,.4],ginger:['#d99a4c',.18,.9]};
ART.Mix=function(kind,o){o=o||{};const N=o.n||112,NN=N*N,q=lq(kind).slice(0,3).map(hx);
  const parts=o.parts||['flour','egg','milk'];let r=new Float32Array(NN),g=new Float32Array(NN),b=new Float32Array(NN),raw=new Float32Array(NN),hh=new Float32Array(NN),vx=new Float32Array(NN),vy=new Float32Array(NN);
  let r2=new Float32Array(NN),g2=new Float32Array(NN),b2=new Float32Array(NN),w2=new Float32Array(NN),h2=new Float32Array(NN),x2=new Float32Array(NN),y2=new Float32Array(NN);
  const cv2=document.createElement('canvas');cv2.width=cv2.height=N;const cx=cv2.getContext('2d'),im=cx.createImageData(N,N),D=im.data,seed=o.seed||7;
  const nz=new Float32Array(NN);for(let i=0;i<NN;i++)nz[i]=h01(i,seed)-.5;
  const matte=!/^(egg|lemonade|water)$/.test(kind);
  const bs=o.base?hx(o.base):parts.length?hx(PART[parts[parts.length-1]]?PART[parts[parts.length-1]][0]:'#fff6dc'):q[1];
  function reset(){for(let i=0;i<NN;i++){r[i]=bs[0];g[i]=bs[1];b[i]=bs[2];raw[i]=1;hh[i]=0;vx[i]=vy[i]=0;}
    parts.forEach((p,k)=>add(p,parts.length<2?0:Math.cos(k*2.4+.5)*.42,parts.length<2?0:Math.sin(k*2.4+.5)*.4));}
  /* drop something in at u,v (-1..1): a mound, a pool or a yolk */
  function add(p,u,v,s){const d=PART[p]||[p.charAt(0)==='#'?p:'#ffffff',.24,1],c3=hx(d[0]),R=(s||d[1])*N*.5,X=(u*.5+.5)*N,Y=(v*.5+.5)*N;
    for(let j=Math.max(0,Y-R*1.4|0);j<Math.min(N,Y+R*1.4);j++)for(let i=Math.max(0,X-R*1.4|0);i<Math.min(N,X+R*1.4);i++){const n=j*N+i,a=Math.atan2(j-Y,i-X),e=Math.hypot(i-X,j-Y)/(R*(1+.1*Math.sin(a*3+k0)+.07*Math.sin(a*5+1)));
      if(e<1.25){const m=clamp((1.2-e)*5,0,1);r[n]=lerp(r[n],c3[0],m);g[n]=lerp(g[n],c3[1],m);b[n]=lerp(b[n],c3[2],m);raw[n]=Math.max(raw[n],m);hh[n]+=d[2]*Math.sqrt(Math.max(0,1-e*e*.72))*2.4+(d[2]>.9?nz[n]*.9*m:0);}}k0+=1.7;}
  let k0=1,act=0,mixd=0;
  function stir(u,v,du,dv,s){const R=(s||.2)*N*.5,X=(u*.5+.5)*N,Y=(v*.5+.5)*N,sp=Math.hypot(du,dv);if(sp<1e-5)return;const lim=Math.min(1,.16/sp),fx=du*lim*N*.5,fy=dv*lim*N*.5,F=Math.hypot(fx,fy)||1;act=1;
    for(let j=Math.max(1,Y-R*2.2|0);j<Math.min(N-1,Y+R*2.2);j++)for(let i=Math.max(1,X-R*2.2|0);i<Math.min(N-1,X+R*2.2);i++){const dx=i-X,dy=j-Y,d2=(dx*dx+dy*dy)/(R*R),w=Math.exp(-d2*1.6),n=j*N+i;
      vx[n]=lerp(vx[n],fx*1.15,w*.85);vy[n]=lerp(vy[n],fy*1.15,w*.85);const side=(dx*fy-dy*fx)/(F*R),al=(dx*fx+dy*fy)/(F*R);hh[n]+=(-1.5*Math.exp(-d2*3)+1.25*Math.exp(-Math.pow(Math.abs(side)-1,2)*5)*Math.exp(-al*al*1.2))*Math.min(1,F/3)*.55;
      raw[n]=Math.max(0,raw[n]-w*.055*Math.min(1.6,F/2.4));}}
  function adv(){const inv=.5*N;for(let j=0;j<N;j++)for(let i=0;i<N;i++){const n=j*N+i;let X=i-vx[n],Y=j-vy[n];X=X<0?0:X>N-1.01?N-1.01:X;Y=Y<0?0:Y>N-1.01?N-1.01:Y;const a=X|0,e=Y|0,p=X-a,s=Y-e,m=e*N+a,A=(1-p)*(1-s),B=p*(1-s),C=(1-p)*s,E=p*s;
      r2[n]=r[m]*A+r[m+1]*B+r[m+N]*C+r[m+N+1]*E;g2[n]=g[m]*A+g[m+1]*B+g[m+N]*C+g[m+N+1]*E;b2[n]=b[m]*A+b[m+1]*B+b[m+N]*C+b[m+N+1]*E;w2[n]=raw[m]*A+raw[m+1]*B+raw[m+N]*C+raw[m+N+1]*E;h2[n]=hh[m]*A+hh[m+1]*B+hh[m+N]*C+hh[m+N+1]*E;x2[n]=vx[m]*A+vx[m+1]*B+vx[m+N]*C+vx[m+N+1]*E;y2[n]=vy[m]*A+vy[m+1]*B+vy[m+N]*C+vy[m+N+1]*E;}
    let t;t=r;r=r2;r2=t;t=g;g=g2;g2=t;t=b;b=b2;b2=t;t=raw;raw=w2;w2=t;t=hh;hh=h2;h2=t;t=vx;vx=x2;x2=t;t=vy;vy=y2;y2=t;}
  let acc=0,vis=o.thick===undefined?.9:.8+.18*o.thick;
  function step(dt){acc+=Math.min(dt,.05);let did=0;while(acc>=1/60&&did<2){acc-=1/60;did++;if(act>.002){adv();act*=.97;}
      const q1=q[1],q0=q[0];let S=0,C=0;for(let j=1;j<N-1;j++)for(let i=1;i<N-1;i++){const n=j*N+i,dx=(i+.5)/N*2-1,dy=(j+.5)/N*2-1,d=dx*dx+dy*dy;if(d>1.06)continue;
        const sv=Math.abs(vx[n])+Math.abs(vy[n]),df=Math.min(.24,sv*.09);vx[n]*=vis;vy[n]*=vis;if(d>.86){const k=1-(d-.86)*3;vx[n]*=k;vy[n]*=k;}
        if(df>.004){r[n]+=((r[n-1]+r[n+1]+r[n-N]+r[n+N])*.25-r[n])*df;g[n]+=((g[n-1]+g[n+1]+g[n-N]+g[n+N])*.25-g[n])*df;b[n]+=((b[n-1]+b[n+1]+b[n-N]+b[n+N])*.25-b[n])*df;raw[n]+=((raw[n-1]+raw[n+1]+raw[n-N]+raw[n+N])*.25-raw[n])*df*.6;}
        const f=(1-raw[n])*.05*Math.min(1,.25+sv);r[n]+=(q1[0]-r[n])*f;g[n]+=(q1[1]-g[n])*f;b[n]+=(q1[2]-b[n])*f;
        hh[n]+=((hh[n-1]+hh[n+1]+hh[n-N]+hh[n+N])*.25-hh[n])*.1;hh[n]*=raw[n]>.6?.9975:.982;if(d<.9){S+=raw[n];C++;}}
      mixd=1-S/Math.max(1,C);}
    return mixd;}
  function paint(){for(let j=0;j<N;j++)for(let i=0;i<N;i++){const n=j*N+i,a=i?hh[n-1]:hh[n],e=i<N-1?hh[n+1]:hh[n],u=j?hh[n-N]:hh[n],d=j<N-1?hh[n+N]:hh[n],w=raw[n],nx=(a-e)*.62+nz[n]*.1*w,ny=(u-d)*.62+nz[NN-1-n]*.1*w,il=1/Math.sqrt(nx*nx+ny*ny+1),lit=(-nx*.5-ny*.62+.62)*il,sp=Math.max(0,(-nx*.3-ny*.38+.95)*il),k=.62+.6*lit,s=Math.pow(sp>1?1:sp,46)*70*(1-w*.55)*(nx*nx+ny*ny>.004?1:.25),m=n*4;
      if(matte){const l=clamp(lit-.62,-.34,.3);D[m]=Math.min(255,r[n]*(.985+.09*l));D[m+1]=Math.min(255,g[n]*(.955+.16*l));D[m+2]=Math.min(255,b[n]*(.875+.3*l));D[m+3]=255;continue;}
      D[m]=Math.min(255,r[n]*k+s);D[m+1]=Math.min(255,g[n]*k*(.985+.015*k)+s);D[m+2]=Math.min(255,b[n]*k*(.95+.05*k)+s*.92);D[m+3]=255;}cx.putImageData(im,0,0);}
  reset();
  return{kind,add,stir,step,reset,mixed:()=>clamp(mixd*1.08,0,1),canvas:cv2,
    draw(c,x,y,rx,ry,t){paint();const L=lq(kind);c.save();el(c,x,y,rx,ry);c.clip();c.imageSmoothingEnabled=true;try{c.imageSmoothingQuality='high';}catch(e){}c.drawImage(cv2,x-rx*1.02,y-ry*1.02,rx*2.04,ry*2.04);if(matte){c.fillStyle=rg(c,x,y,Math.min(rx,ry)*.6,Math.max(rx,ry)*1.02,[[0,rgba(L[2],0)],[1,rgba(L[2],.34)]]);c.fillRect(x-rx,y-ry,rx*2,ry*2);}else{rimShade(c,x,y,rx,ry,L);shine(c,x,y,rx,ry,L[3]*.5,t);}c.restore();}};};

/* ============================================================================
   ART.Rub: rub one picture away and see the other: peel, grate, spread, glaze, wash.
============================================================================ */
ART.Rub=function(top,under,w,o){o=o||{};const pic=n=>ART.known(n)?n:n.replace(/\.whole$/,''),T=pic(top),U=under?pic(under):null,r=ART.size(T).r,W=Math.min(720,Math.round((w||300)*1.6)),H=Math.max(8,Math.round(W*r)),v=document.createElement('canvas');v.width=W;v.height=H;
  const c0=v.getContext('2d'),GX=18,GY=Math.max(4,Math.round(18*Math.min(1.4,r))),cell=new Uint8Array(GX*GY),inn=new Uint8Array(GX*GY);let real=false,tot=0,hit=0,inv=!!o.reveal,log=[];
  function base(){c0.globalCompositeOperation='source-over';c0.clearRect(0,0,W,H);ART.draw(c0,T,W/2,H/2,W,{h:H});real=ART.has(T)||!ART.known(T);
    tot=0;let px=null;try{px=c0.getImageData(0,0,W,H).data;}catch(e){}
    for(let j=0;j<GY;j++)for(let i=0;i<GX;i++){const X=Math.floor((i+.5)/GX*W),Y=Math.floor((j+.5)/GY*H),k=j*GX+i;let on;if(px)on=px[(Y*W+X)*4+3]>140;else{const a=(i+.5)/GX*2-1,b=(j+.5)/GY*2-1;on=a*a+b*b<.86;}inn[k]=on?1:0;if(on)tot++;}
    hit=0;for(let k=0;k<GX*GY;k++)if(inn[k]&&cell[k])hit++;}
  base();if(inv){mask();}
  /* reveal: the top picture appears where you rub (spreading), instead of going away */
  let m0=null;function mask(){m0=document.createElement('canvas');m0.width=W;m0.height=H;}
  function stroke(c,x0,y0,x1,y1,s){c.lineCap='round';c.lineWidth=s*W;c.strokeStyle='#000';c.beginPath();c.moveTo(x0*W,y0*H);c.lineTo(x1*W+.01,y1*H);c.stroke();}
  function rub(x0,y0,x1,y1,s){s=s||.16;if(!real&&ART.has(T)){base();if(!inv){c0.globalCompositeOperation='destination-out';log.forEach(l=>stroke(c0,...l));}}
    if(log.length<900)log.push([x0,y0,x1,y1,s]);if(inv)stroke(m0.getContext('2d'),x0,y0,x1,y1,s);else{c0.globalCompositeOperation='destination-out';stroke(c0,x0,y0,x1,y1,s);}
    let nw=0;const n=Math.max(1,Math.ceil(Math.hypot(x1-x0,(y1-y0)*r)/(s*.4)));for(let q=0;q<=n;q++){const X=lerp(x0,x1,q/n),Y=lerp(y0,y1,q/n);for(let j=0;j<GY;j++)for(let i=0;i<GX;i++){const k=j*GX+i;if(!cell[k]&&inn[k]&&Math.hypot((i+.5)/GX-X,((j+.5)/GY-Y)*r)<s*.62){cell[k]=1;hit++;nw++;}}}
    return nw;}
  return{rub,done:()=>tot?hit/tot:0,r,all(){for(let k=0;k<cell.length;k++)if(inn[k])cell[k]=1;hit=tot;},
    left(){const a=[];for(let j=0;j<GY;j++)for(let i=0;i<GX;i++)if(inn[j*GX+i]&&!cell[j*GX+i])a.push({x:(i+.5)/GX,y:(j+.5)/GY});return a;},
    draw(c,x,y,w1,o1){o1=o1||{};const h=w1*r;if(U)ART.draw(c,U,x,y,w1,{shadow:o1.shadow,h:inv?undefined:h});
      if(inv){const f=document.createElement&&(this.f||(this.f=document.createElement('canvas')));if(f.width!==W){f.width=W;f.height=H;}const q=f.getContext('2d');q.globalCompositeOperation='source-over';q.clearRect(0,0,W,H);q.drawImage(m0,0,0);q.globalCompositeOperation='source-in';q.drawImage(v,0,0);c.drawImage(f,x-w1/2,y-h/2,w1,h);}
      else c.drawImage(v,x-w1/2,y-h/2,w1,h);return h;}};};
})();
