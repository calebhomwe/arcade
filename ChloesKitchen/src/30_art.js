/* ---------- paint ---------- */
function rr(c,x,y,w,h,r){r=Math.min(r,Math.abs(w)/2,Math.abs(h)/2);c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath();}
function el(c,x,y,rx,ry){c.beginPath();c.ellipse(x,y,Math.abs(rx),Math.abs(ry),0,0,TAU);c.closePath();}
function sh(c,x,y,rx,ry,a){c.fillStyle=`rgba(90,42,20,${a||.15})`;el(c,x,y,rx,ry);c.fill();}
function gl(c,x,y,rx,ry,a){c.fillStyle=`rgba(255,255,255,${a||.34})`;el(c,x,y,rx,ry);c.fill();}
function lg(c,x0,y0,x1,y1,st){const g=c.createLinearGradient(x0,y0,x1,y1);st.forEach(s=>g.addColorStop(s[0],s[1]));return g;}
function rg(c,x,y,r0,r1,st){const g=c.createRadialGradient(x,y,r0,x,y,r1);st.forEach(s=>g.addColorStop(s[0],s[1]));return g;}
function txt(c,s,x,y,size,col,align,font){c.font=`800 ${Math.round(size)}px ${font||"'Nunito',sans-serif"}`;c.textAlign=align||'center';c.textBaseline='middle';c.fillStyle=col;c.fillText(s,x,y);}
/* pre-baked glow sprites (perf) */
const spriteCache={};
function glowSprite(col,size){const k=col+'|'+size;if(spriteCache[k])return spriteCache[k];
  const cv2=document.createElement('canvas');cv2.width=cv2.height=size*2;const c=cv2.getContext('2d');
  c.fillStyle=rg(c,size,size,1,size,[[0,rgba(col,.55)],[.45,rgba(col,.22)],[1,rgba(col,0)]]);c.fillRect(0,0,size*2,size*2);
  spriteCache[k]=cv2;return cv2;}
/* ---------- kitchen ---------- */
const TH=()=>{const cs=getComputedStyle(document.body);const g=k=>cs.getPropertyValue(k).trim();
  return{acc:g('--acc'),acc2:g('--acc2'),w1:g('--wall1'),w2:g('--wall2'),tile:g('--tile'),wd1:g('--wood1'),wd2:g('--wood2'),s1:g('--sky1'),s2:g('--sky2'),line:g('--line')};};
let kCache=null,kKey='';
function kitchenStatic(w,h){
  w=Math.max(40,Math.round(w));h=Math.max(40,Math.round(h));
  const key=`${w}x${h}|${S.theme}|${JSON.stringify(S.decor)}`;
  if(kCache&&kKey===key)return kCache;
  const dpr=Math.min(devicePixelRatio||1,2),cv2=document.createElement('canvas');
  cv2.width=Math.round(w*dpr);cv2.height=Math.round(h*dpr);
  const c=cv2.getContext('2d');c.setTransform(dpr,0,0,dpr,0,0);
  const t=TH(),D=S.decor,ctY=h*.74;
  c.fillStyle=lg(c,0,0,0,h,[[0,t.w1],[.6,t.w2],[1,t.tile]]);c.fillRect(0,0,w,h);
  const tw2=Math.max(38,w*.13),th2=Math.max(19,h*.045);
  for(let row=0,y=h*.44;y<ctY;row++,y+=th2){const off=row%2?tw2/2:0;
    for(let x=-tw2+off;x<w+tw2;x+=tw2){c.fillStyle=rgba('#ffffff',.34+((row*7+Math.floor(x))%5)*.03);
      rr(c,x+1.5,y+1.5,tw2-3,th2-3,3);c.fill();c.fillStyle=rgba('#ffffff',.5);rr(c,x+2.5,y+2.5,tw2-5,2,1);c.fill();}}
  c.fillStyle=rgba(t.acc,.05);c.fillRect(0,h*.44,w,ctY-h*.44);
  const wx=w*.06,wy=h*.07,ww=w*.36,wh=h*.26;
  sh(c,wx+ww/2,wy+wh+8,ww*.52,9,.18);
  c.fillStyle='#fff';rr(c,wx-7,wy-7,ww+14,wh+14,16);c.fill();
  c.save();rr(c,wx,wy,ww,wh,10);c.clip();
  c.fillStyle=lg(c,0,wy,0,wy+wh,[[0,t.s1],[1,t.s2]]);c.fillRect(wx,wy,ww,wh);
  const sx=wx+ww*.74,sy=wy+wh*.28;
  c.drawImage(glowSprite('#ffce5e',Math.round(ww*.34)),sx-ww*.34,sy-ww*.34);
  c.fillStyle='#fff3b0';el(c,sx,sy,ww*.09,ww*.09);c.fill();
  c.fillStyle=rgba('#8fd48a',.55);c.beginPath();c.moveTo(wx,wy+wh);c.quadraticCurveTo(wx+ww*.3,wy+wh*.72,wx+ww*.6,wy+wh);c.fill();
  c.fillStyle=rgba('#6dc46a',.5);c.beginPath();c.moveTo(wx+ww*.4,wy+wh);c.quadraticCurveTo(wx+ww*.75,wy+wh*.66,wx+ww*1.05,wy+wh);c.fill();
  c.restore();
  c.strokeStyle='#fff';c.lineWidth=5;c.beginPath();c.moveTo(wx+ww/2,wy);c.lineTo(wx+ww/2,wy+wh);c.moveTo(wx,wy+wh/2);c.lineTo(wx+ww,wy+wh/2);c.stroke();
  if(D.curtain)[0,1].forEach(i=>{const cx2=i?wx+ww-ww*.16:wx;
    c.fillStyle=lg(c,cx2,wy,cx2+ww*.18,wy,[[0,t.acc],[1,t.acc2]]);
    c.beginPath();c.moveTo(cx2,wy-6);c.lineTo(cx2+ww*.18,wy-6);c.lineTo(cx2+ww*.18,wy+wh*.82);
    c.quadraticCurveTo(cx2+ww*.09,wy+wh*1.02,cx2,wy+wh*.82);c.fill();});
  const shX=w*.56,shY=h*.13,shW=w*.38;
  sh(c,shX+shW/2,shY+30,shW*.5,7,.16);
  const jar=(x,y,jw,jh,fill)=>{c.fillStyle=rgba('#dff0f5',.72);rr(c,x,y,jw,jh,5);c.fill();
    c.fillStyle=fill;rr(c,x+2,y+jh*.3,jw-4,jh*.7-2,4);c.fill();
    c.fillStyle=rgba('#ffffff',.5);rr(c,x+2.5,y+3,jw*.22,jh*.6,2);c.fill();
    c.strokeStyle=rgba('#8fb0bb',.7);c.lineWidth=1.6;rr(c,x,y,jw,jh,5);c.stroke();
    c.fillStyle=t.wd2;rr(c,x-1.5,y-5,jw+3,6,2.5);c.fill();};
  const jw=shW*.19,jh=h*.075;
  jar(shX+shW*.04,shY-jh,jw,jh,'#f7ecd8');jar(shX+shW*.29,shY-jh*1.12,jw,jh*1.12,'#ffc95e');
  if(D.plant){const px=shX+shW*.62,py=shY;
    c.fillStyle='#d98b5a';rr(c,px-jw*.45,py-jh*.6,jw*.9,jh*.6,3);c.fill();
    c.fillStyle='#3d9412';for(let i=0;i<5;i++){const a=-PI/2+(i-2)*.42;
      c.save();c.translate(px,py-jh*.55);c.rotate(a);el(c,0,-jh*.42,jw*.16,jh*.42);c.fill();c.restore();}
    c.fillStyle='#6dd400';el(c,px,py-jh*.95,jw*.14,jh*.3);c.fill();}
  else jar(shX+shW*.56,shY-jh*.86,jw,jh*.86,'#e5b7c4');
  c.fillStyle=lg(c,0,shY,0,shY+9,[[0,t.wd1],[1,t.wd2]]);rr(c,shX-4,shY,shW+8,9,4);c.fill();
  c.fillStyle=rgba('#ffffff',.3);rr(c,shX-4,shY,shW+8,2.5,2);c.fill();
  const railY=h*.42;
  c.strokeStyle=rgba('#9a7a5a',.75);c.lineWidth=3.5;c.beginPath();c.moveTo(w*.1,railY);c.lineTo(w*.44,railY);c.stroke();
  const ut=(x,kind)=>{c.save();c.translate(x,railY);c.strokeStyle='#9a8a7a';c.lineWidth=2.6;c.lineCap='round';
    c.beginPath();c.moveTo(0,0);c.lineTo(0,h*.035);c.stroke();const y0=h*.035,uh=h*.062;
    if(kind===0){c.strokeStyle='#c2c8d0';c.lineWidth=2;
      for(let i=-1;i<=1;i++){c.beginPath();c.ellipse(i*3,y0+uh*.6,5,uh*.5,i*.18,0,TAU);c.stroke();}
      c.fillStyle='#8a5a3b';rr(c,-2.6,y0-2,5.2,uh*.24,2.6);c.fill();}
    else if(kind===1){c.fillStyle='#c9ced6';rr(c,-7,y0+uh*.24,14,uh*.72,3.5);c.fill();
      c.strokeStyle='#9aa0a8';c.lineWidth=1.4;for(let i=0;i<3;i++){c.beginPath();c.moveTo(-4+i*4,y0+uh*.34);c.lineTo(-4+i*4,y0+uh*.86);c.stroke();}}
    else{c.fillStyle=t.wd1;el(c,0,y0+uh*.62,7.5,uh*.42);c.fill();c.strokeStyle=t.wd2;c.lineWidth=1.4;c.stroke();}
    c.restore();};
  ut(w*.16,0);ut(w*.27,1);ut(w*.38,2);
  if(D.lamp){const lx=w*.5,ly=h*.02;
    c.strokeStyle='#8a7a6a';c.lineWidth=2.4;c.beginPath();c.moveTo(lx,0);c.lineTo(lx,ly+h*.05);c.stroke();
    c.fillStyle=t.acc2;c.beginPath();c.moveTo(lx-w*.055,ly+h*.11);c.lineTo(lx+w*.055,ly+h*.11);c.lineTo(lx+w*.03,ly+h*.05);c.lineTo(lx-w*.03,ly+h*.05);c.fill();
    c.fillStyle='#ffe9a8';el(c,lx,ly+h*.11,w*.05,4);c.fill();
    c.fillStyle=rg(c,lx,ly+h*.12,4,h*.4,[[0,'rgba(255,224,150,.3)'],[1,'rgba(255,224,150,0)']]);
    c.beginPath();c.moveTo(lx-w*.055,ly+h*.11);c.lineTo(lx+w*.055,ly+h*.11);c.lineTo(lx+w*.3,ctY);c.lineTo(lx-w*.3,ctY);c.fill();}
  const nl=9;for(let i=0;i<nl-1;i++){const x=w*(i+.5)/nl,y=h*.028+Math.sin(i*.9)*4;
    c.strokeStyle=rgba('#8a7a6a',.4);c.lineWidth=1.4;c.beginPath();c.moveTo(x,y);
    c.quadraticCurveTo((x+w*(i+1.5)/nl)/2,y+9,w*(i+1.5)/nl,h*.028+Math.sin((i+1)*.9)*4);c.stroke();}
  if(D.runner){for(let x=0;x<w;x+=26){c.fillStyle=(x/26)%2?t.acc:'#fff8ec';c.fillRect(x,ctY-11,26,11);}
    c.fillStyle=rgba('#000000',.08);c.fillRect(0,ctY-2,w,2);}
  c.fillStyle=lg(c,0,ctY,0,h,[[0,t.wd1],[.14,mixc(t.wd1,'#ffffff',.22)],[1,t.wd2]]);c.fillRect(0,ctY,w,h-ctY);
  c.fillStyle=rgba('#ffffff',.32);c.fillRect(0,ctY,w,4);
  c.strokeStyle=rgba('#7a4a20',.18);c.lineWidth=1.4;
  for(let i=0;i<14;i++){const y=ctY+8+i*(h-ctY)/13;c.beginPath();c.moveTo(0,y);
    for(let x=0;x<=w;x+=w/6)c.lineTo(x,y+Math.sin(x*.03+i)*2.2);c.stroke();}
  for(let i=0;i<4;i++){const x=w*(.12+i*.26),y=ctY+(h-ctY)*(.3+(i%2)*.34);
    c.strokeStyle=rgba('#7a4a20',.16);c.lineWidth=1.6;el(c,x,y,13,5);c.stroke();}
  c.fillStyle=rg(c,w*.5,h*.42,Math.min(w,h)*.28,Math.max(w,h)*.78,[[0,'rgba(120,55,35,0)'],[1,'rgba(90,40,20,.2)']]);c.fillRect(0,0,w,h);
  kCache=cv2;kKey=key;return cv2;
}
function kitchenLive(c,w,h,t){
  const D=S.decor,wx=w*.06,wy=h*.07,ww=w*.36,wh=h*.26,tt=RM()?0:t;
  c.save();rr(c,wx,wy,ww,wh,10);c.clip();
  for(let i=0;i<2;i++){const sp=i?17:26,ph=(tt/sp+i*.4)%1.4-.2,x=wx+ww*ph,y=wy+wh*(i?.55:.24),cw=ww*(i?.26:.34);
    c.fillStyle=rgba('#ffffff',.82);el(c,x,y,cw*.5,wh*.075);c.fill();el(c,x-cw*.24,y+wh*.02,cw*.3,wh*.055);c.fill();el(c,x+cw*.26,y+wh*.015,cw*.26,wh*.05);c.fill();}
  c.restore();
  const t2=TH(),nl=9;
  for(let i=0;i<nl;i++){const x=w*(i+.5)/nl,y=h*.028+Math.sin(i*.9)*4,p=RM()?.8:.55+.45*Math.sin(tt*2.2+i*1.1),col=i%2?'#ffb020':t2.acc;
    c.globalAlpha=p;c.drawImage(glowSprite(col,13),x-13,y-13);c.globalAlpha=1;
    c.fillStyle=rgba(col,.55+.45*p);el(c,x,y,3.6,3.6);c.fill();}
  if(D.cat){const cx2=w*.56+w*.38*.86,cy2=h*.13,bo=RM()?0:Math.sin(tt*1.7)*2.2;
    c.save();c.translate(cx2,cy2+bo);
    c.fillStyle='#6b5544';el(c,0,-9,13,9);c.fill();
    c.beginPath();c.moveTo(-9,-15);c.lineTo(-6,-22);c.lineTo(-2,-16);c.fill();
    c.beginPath();c.moveTo(9,-15);c.lineTo(6,-22);c.lineTo(2,-16);c.fill();
    c.fillStyle='#8a7060';el(c,0,-17,9,8);c.fill();
    c.fillStyle='#3d2f24';el(c,-3.4,-18,1.5,2);c.fill();el(c,3.4,-18,1.5,2);c.fill();
    c.fillStyle='#ffb0b8';el(c,0,-14.5,1.6,1.2);c.fill();
    c.strokeStyle='#6b5544';c.lineWidth=3.4;c.lineCap='round';c.beginPath();
    c.moveTo(11,-6);c.quadraticCurveTo(20+(RM()?0:Math.sin(tt*2.4)*4),-10,17,-18+(RM()?0:Math.sin(tt*2.4)*3));c.stroke();c.restore();}
  c.save();c.globalCompositeOperation='screen';
  c.fillStyle=rg(c,w*.24,h*.2,10,Math.max(w,h)*.55,[[0,'rgba(255,232,170,.15)'],[1,'rgba(255,232,170,0)']]);
  c.beginPath();c.moveTo(wx,wy+wh*.1);c.lineTo(wx+ww,wy);c.lineTo(w*.86,h*.98);c.lineTo(w*.1,h*.98);c.fill();c.restore();
  if(!RM())for(let i=0;i<14;i++){const sd=i*97.3,x=(w*.1+((sd*13)%Math.max(1,Math.floor(w*.8)))+Math.sin(tt*.35+i)*12)%w,
    y=((h*.18+((sd*29)%Math.max(1,Math.floor(h*.7)))-tt*7)%h+h)%h;
    c.fillStyle=`rgba(255,240,200,${.1+.16*Math.abs(Math.sin(tt*.8+i))})`;el(c,x,y,1.5,1.5);c.fill();}
}
/* ---------- food ---------- */
const FLESH={berry:'#ffd6de',tomato:'#ffb8a6',cuke:'#e2f5cc',avo:'#f0f8c4',cheese:'#ffeaa8',lettuce:'#e6f7cc',sandwich:'#f8e6c4'};
function berry(c,x,y,r){
  c.fillStyle=rg(c,x-r*.3,y-r*.3,r*.1,r*1.5,[[0,'#ff6b7a'],[1,'#c9182f']]);
  c.beginPath();c.moveTo(x,y+r);c.bezierCurveTo(x-r*1.28,y+r*.1,x-r*.96,y-r*.96,x,y-r*.6);
  c.bezierCurveTo(x+r*.96,y-r*.96,x+r*1.28,y+r*.1,x,y+r);c.fill();
  c.fillStyle='#ffe6a0';for(let i=0;i<7;i++){const a=i*2.39996,k=(i%3+1)/4;
    c.save();c.translate(x+Math.sin(a)*r*.5*k,y-r*.1+Math.cos(a)*r*.46*k);c.rotate(a);el(c,0,0,r*.06,r*.1);c.fill();c.restore();}
  c.fillStyle='#3d9412';for(let i=-2;i<=2;i++){c.save();c.translate(x+i*r*.2,y-r*.62);c.rotate(i*.3);el(c,0,0,r*.2,r*.11);c.fill();c.restore();}
  gl(c,x-r*.34,y-r*.2,r*.16,r*.26,.34);}
function drawIng(c,ty,x,y,w,h){
  if(ty==='berry'){c.fillStyle=lg(c,x,y-h/2,x,y+h/2,[[0,'#ff6b7a'],[1,'#c9182f']]);
    c.beginPath();c.moveTo(x,y+h*.5);c.bezierCurveTo(x-w*.62,y+h*.06,x-w*.5,y-h*.44,x,y-h*.28);
    c.bezierCurveTo(x+w*.5,y-h*.44,x+w*.62,y+h*.06,x,y+h*.5);c.fill();
    c.fillStyle='#ffe6a0';for(let i=0;i<18;i++){const a=i*2.39996,k=(i%4+1)/5;
      c.save();c.translate(x+Math.sin(a)*w*.34*k,y-h*.04+Math.cos(a)*h*.32*k);c.rotate(a);el(c,0,0,w*.016,h*.024);c.fill();c.restore();}
    c.fillStyle='#3d9412';for(let i=-2;i<=2;i++){c.save();c.translate(x+i*w*.1,y-h*.3);c.rotate(i*.28);el(c,0,0,w*.075,h*.085);c.fill();c.restore();}
    gl(c,x-w*.22,y-h*.12,w*.09,h*.14,.36);}
  else if(ty==='tomato'){c.fillStyle=rg(c,x-w*.16,y-h*.18,w*.04,w*.54,[[0,'#ff9a86'],[.55,'#f04a3a'],[1,'#c92a1e']]);
    el(c,x,y,w*.48,h*.48);c.fill();c.fillStyle=rgba('#8a1a10',.16);el(c,x+w*.14,y+h*.16,w*.3,h*.26);c.fill();
    c.fillStyle='#3d9412';for(let i=0;i<6;i++){const a=i/6*TAU;c.save();c.translate(x,y-h*.36);c.rotate(a);
      c.beginPath();c.moveTo(0,0);c.lineTo(w*.11,h*.03);c.lineTo(0,h*.09);c.fill();c.restore();}
    c.fillStyle='#2f7a10';el(c,x,y-h*.38,w*.04,h*.035);c.fill();gl(c,x-w*.2,y-h*.18,w*.1,h*.075,.44);}
  else if(ty==='cuke'){c.fillStyle=lg(c,x,y-h/2,x,y+h/2,[[0,'#5cae4a'],[.42,'#7ccb60'],[1,'#357a2c']]);
    rr(c,x-w/2,y-h/2,w,h,h/2);c.fill();c.strokeStyle=rgba('#dcf5b8',.42);c.lineWidth=h*.075;
    for(let i=-2;i<=2;i++){c.beginPath();c.moveTo(x-w*.42,y+i*h*.17);c.lineTo(x+w*.42,y+i*h*.17);c.stroke();}
    c.fillStyle='#2f6e2a';el(c,x-w*.47,y,h*.13,h*.3);c.fill();el(c,x+w*.47,y,h*.13,h*.3);c.fill();gl(c,x-w*.18,y-h*.22,w*.18,h*.08,.28);}
  else if(ty==='avo'){c.fillStyle='#4a6a2a';el(c,x,y,w*.48,h*.48);c.fill();
    c.fillStyle=rg(c,x,y,w*.1,w*.44,[[0,'#f2f9c8'],[.7,'#cfe89a'],[1,'#a8cc72']]);el(c,x,y,w*.42,h*.42);c.fill();
    c.fillStyle='#f4fad0';el(c,x,y,w*.3,h*.3);c.fill();
    c.fillStyle=rg(c,x-w*.04,y-h*.05,2,w*.17,[[0,'#b07a44'],[1,'#6a4520']]);el(c,x,y,w*.15,h*.17);c.fill();gl(c,x-w*.05,y-h*.06,w*.045,h*.05,.42);}
  else if(ty==='cheese'){c.fillStyle=lg(c,x,y-h/2,x,y+h/2,[[0,'#ffdf82'],[.5,'#ffc95e'],[1,'#eda82e']]);
    rr(c,x-w/2,y-h/2,w,h,h*.18);c.fill();
    [[-.28,-.12,.085],[.06,.15,.11],[.3,-.1,.065],[-.06,-.22,.05],[.21,.22,.055]].forEach(p=>{
      c.fillStyle='#dd9422';el(c,x+p[0]*w,y+p[1]*h,p[2]*w,p[2]*w*.82);c.fill();});gl(c,x-w*.3,y-h*.34,w*.3,h*.07,.36);}
  else if(ty==='lettuce'){for(let i=0;i<12;i++){const a=i/12*TAU;c.fillStyle=i%2?'#6dc44a':'#8ed86a';
      el(c,x+Math.cos(a)*w*.36,y+Math.sin(a)*h*.32,w*.15,h*.19);c.fill();}
    c.fillStyle=rg(c,x,y,2,w*.42,[[0,'#c4ee9c'],[1,'#8ed86a']]);el(c,x,y,w*.4,h*.36);c.fill();
    c.strokeStyle=rgba('#4a9a2a',.5);c.lineWidth=h*.035;
    for(let i=-1;i<=1;i++){c.beginPath();c.moveTo(x,y+h*.2);c.quadraticCurveTo(x+i*w*.2,y,x+i*w*.28,y-h*.22);c.stroke();}gl(c,x-w*.16,y-h*.14,w*.12,h*.08,.32);}
  else if(ty==='sandwich'){c.fillStyle=lg(c,x,y-h/2,x,y+h/2,[[0,'#f0c078'],[1,'#cf9448']]);rr(c,x-w/2,y-h/2,w,h,h*.16);c.fill();
    c.fillStyle='#f8dda0';rr(c,x-w*.46,y-h*.46,w*.92,h*.4,h*.12);c.fill();
    c.fillStyle='#ffb020';c.beginPath();c.moveTo(x-w*.5,y+h*.04);
    for(let i=0;i<5;i++){c.lineTo(x-w*.5+w*(i+.5)/5,y+h*.22);c.lineTo(x-w*.5+w*(i+1)/5,y+h*.04);}
    c.lineTo(x+w*.5,y-h*.02);c.lineTo(x-w*.5,y-h*.02);c.fill();
    c.strokeStyle=rgba('#a86a28',.55);c.lineWidth=h*.05;
    for(let i=-1;i<=1;i++){c.beginPath();c.moveTo(x+i*w*.22-w*.06,y-h*.4);c.lineTo(x+i*w*.22+w*.06,y-h*.14);c.stroke();}gl(c,x-w*.28,y-h*.36,w*.2,h*.06,.3);}
}
function plate(c,x,y,r){sh(c,x,y+r*.24,r*1.06,r*.3,.18);
  c.fillStyle=rg(c,x-r*.3,y-r*.2,r*.1,r*1.3,[[0,'#ffffff'],[1,'#efe2d0']]);el(c,x,y,r,r*.42);c.fill();
  c.fillStyle='#e8d9c4';el(c,x,y,r*.8,r*.32);c.fill();c.fillStyle='#fffdf8';el(c,x,y-r*.02,r*.74,r*.29);c.fill();
  c.strokeStyle=rgba('#ffffff',.7);c.lineWidth=r*.03;c.beginPath();c.ellipse(x,y,r*.94,r*.39,0,PI*1.1,PI*1.9);c.stroke();}
/* the prototype's painted dishes: only a stand-in while the rendered one loads */
function drawDishOld(c,id,x,y,s){
  const Q=90*s;
  if(id==='milkshake'){sh(c,x,y+Q*.88,Q*.56,Q*.16,.2);
    c.fillStyle=rgba('#eaf4f8',.6);rr(c,x-Q*.42,y-Q*.55,Q*.84,Q*1.36,Q*.16);c.fill();
    c.fillStyle=lg(c,x-Q*.36,y,x+Q*.36,y,[[0,'#ff9fb8'],[.4,'#ffc2d2'],[1,'#ff85a8']]);rr(c,x-Q*.36,y-Q*.3,Q*.72,Q*1.05,Q*.12);c.fill();
    c.fillStyle=rgba('#ffffff',.3);rr(c,x-Q*.3,y-Q*.26,Q*.12,Q*.94,Q*.06);c.fill();
    [[-.55,.4,.22],[-.72,.29,.17],[-.86,.16,.11]].forEach(p=>{c.fillStyle='#fffdf6';el(c,x,y+p[0]*Q,Q*p[1],Q*p[2]);c.fill();});
    gl(c,x-Q*.1,y-Q*.62,Q*.1,Q*.05,.6);
    c.fillStyle='#e5484d';el(c,x,y-Q*.99,Q*.09,Q*.09);c.fill();gl(c,x-Q*.03,y-Q*1.02,Q*.03,Q*.025,.6);
    c.strokeStyle='#3d9412';c.lineWidth=2.6*s;c.beginPath();c.moveTo(x,y-Q*1.06);c.quadraticCurveTo(x+Q*.1,y-Q*1.22,x+Q*.17,y-Q*1.16);c.stroke();
    c.strokeStyle='#ff3d71';c.lineWidth=7*s;c.lineCap='round';c.beginPath();c.moveTo(x+Q*.2,y-Q*.4);c.lineTo(x+Q*.44,y-Q*1.06);c.stroke();return;}
  if(id==='cookies'){plate(c,x,y+Q*.2,Q);
    [[-.4,-.08],[.36,-.04],[0,.26]].forEach((p,k)=>{const cx=x+p[0]*Q,cy=y+p[1]*Q*.6;
      sh(c,cx,cy+Q*.14,Q*.32,Q*.09,.14);
      c.fillStyle=rg(c,cx-Q*.1,cy-Q*.08,2,Q*.36,[[0,'#f8dda0'],[.6,'#e0aa62'],[1,'#c98a44']]);el(c,cx,cy,Q*.34,Q*.22);c.fill();
      for(let i=0;i<5;i++){const chx=cx+Math.sin(i*2.7+k)*Q*.19,chy=cy-Q*.02+Math.cos(i*1.9)*Q*.1;
        c.fillStyle='#4a2511';el(c,chx,chy,Q*.05,Q*.04);c.fill();gl(c,chx-Q*.014,chy-Q*.012,Q*.016,Q*.012,.4);}});return;}
  plate(c,x,y+Q*.25,Q);const py=y+Q*.1;
  if(id==='pancakes'||id==='berrycakes'){
    for(let i=2;i>=0;i--){const yy=py-i*Q*.145;
      c.fillStyle='#c98a44';el(c,x,yy+Q*.03,Q*.62,Q*.2);c.fill();
      c.fillStyle=rg(c,x-Q*.2,yy-Q*.1,Q*.05,Q*.8,[[0,'#f8dda0'],[.6,'#e8b464'],[1,'#cf9448']]);el(c,x,yy,Q*.62,Q*.2);c.fill();
      c.fillStyle='#f8e2b0';el(c,x,yy-Q*.05,Q*.55,Q*.15);c.fill();}
    c.fillStyle=rgba('#a85a10',.5);el(c,x,py-Q*.34,Q*.42,Q*.12);c.fill();
    c.fillStyle='#c97b2d';el(c,x,py-Q*.35,Q*.39,Q*.105);c.fill();gl(c,x-Q*.12,py-Q*.38,Q*.13,Q*.035,.5);
    c.fillStyle='#ffe6a0';rr(c,x-Q*.1,py-Q*.48,Q*.2,Q*.13,3*s);c.fill();
    c.fillStyle='#fff3cc';rr(c,x-Q*.1,py-Q*.48,Q*.2,Q*.05,2*s);c.fill();
    if(id==='berrycakes'){berry(c,x-Q*.42,py-Q*.32,Q*.14);berry(c,x+Q*.4,py-Q*.3,Q*.14);berry(c,x+Q*.06,py-Q*.54,Q*.12);}
    else berry(c,x+Q*.46,py+Q*.06,Q*.12);}
  else if(id==='scramble'){sh(c,x-Q*.26,py+Q*.2,Q*.34,Q*.1,.14);
    c.fillStyle='#cf9448';rr(c,x-Q*.56,py-Q*.26,Q*.62,Q*.46,8*s);c.fill();
    c.fillStyle='#f0c078';rr(c,x-Q*.52,py-Q*.22,Q*.54,Q*.38,6*s);c.fill();
    c.fillStyle='#f8dda0';rr(c,x-Q*.48,py-Q*.18,Q*.46,Q*.3,5*s);c.fill();
    [[-.04,-.16],[.26,-.06],[.1,.14],[.42,.1],[-.1,.08]].forEach((p,i)=>{c.fillStyle=i%2?'#ffd23e':'#ffdf72';el(c,x+Q*.16+p[0]*Q,py+p[1]*Q*.6,Q*.2,Q*.135);c.fill();});
    gl(c,x+Q*.12,py-Q*.12,Q*.13,Q*.05,.45);
    c.fillStyle='#3d9412';for(let i=0;i<8;i++){c.save();c.translate(x+Q*.12+Math.sin(i*2.3)*Q*.32,py+Math.cos(i*1.7)*Q*.16);c.rotate(i);rr(c,-Q*.03,-Q*.011,Q*.06,Q*.022,Q*.011);c.fill();c.restore();}}
  else if(id==='frenchtoast'){[[-.26,-.04,-.16],[.26,.1,.16]].forEach(p=>{c.save();c.translate(x+p[0]*Q,py+p[1]*Q*.5);c.rotate(p[2]);
      c.fillStyle='#c98a44';rr(c,-Q*.36,-Q*.29,Q*.72,Q*.58,10*s);c.fill();
      c.fillStyle=rg(c,-Q*.1,-Q*.1,2,Q*.6,[[0,'#f8dda0'],[1,'#e0aa62']]);rr(c,-Q*.31,-Q*.24,Q*.62,Q*.48,8*s);c.fill();c.restore();});
    c.strokeStyle=rgba('#a85a10',.5);c.lineWidth=5*s;c.lineCap='round';c.beginPath();c.moveTo(x-Q*.5,py-Q*.2);
    for(let i=0;i<5;i++)c.lineTo(x-Q*.5+Q*(i+1)/5,py-Q*.2+(i%2?Q*.17:0));c.stroke();
    c.strokeStyle='#c97b2d';c.lineWidth=3.6*s;c.stroke();berry(c,x+Q*.42,py-Q*.26,Q*.12);
    [[-.4,.2],[-.28,.26],[-.5,.12]].forEach(p=>{c.fillStyle='#4a5ad0';el(c,x+p[0]*Q,py+p[1]*Q,Q*.07,Q*.068);c.fill();});}
  else if(id==='avotoast'){sh(c,x,py+Q*.24,Q*.56,Q*.1,.14);
    c.fillStyle='#cf9448';rr(c,x-Q*.56,py-Q*.31,Q*1.12,Q*.62,12*s);c.fill();
    c.fillStyle='#f0c078';rr(c,x-Q*.51,py-Q*.26,Q*1.02,Q*.52,10*s);c.fill();
    c.fillStyle='#f8dda0';rr(c,x-Q*.46,py-Q*.22,Q*.92,Q*.44,8*s);c.fill();
    for(let i=0;i<5;i++){c.save();c.translate(x-Q*.32+i*Q*.16,py-Q*.04);c.rotate(-.34);c.fillStyle=i%2?'#a8d878':'#cfe89a';el(c,0,0,Q*.135,Q*.25);c.fill();c.restore();}
    [[.32,.12],[.1,.17]].forEach(p=>{c.fillStyle='#e5484d';el(c,x+p[0]*Q,py+p[1]*Q,Q*.13,Q*.1);c.fill();
      c.fillStyle='#ff9a86';el(c,x+p[0]*Q,py+p[1]*Q,Q*.085,Q*.062);c.fill();});
    c.fillStyle='#8a5a3b';for(let i=0;i<7;i++){c.save();c.translate(x-Q*.32+i*Q*.11,py-Q*.1+Math.sin(i)*Q*.06);c.rotate(i);el(c,0,0,Q*.02,Q*.032);c.fill();c.restore();}}
  else if(id==='grilledcheese'){sh(c,x,py+Q*.26,Q*.56,Q*.1,.16);
    c.fillStyle='#c98a44';c.beginPath();c.moveTo(x-Q*.56,py+Q*.26);c.lineTo(x+Q*.1,py+Q*.26);c.lineTo(x-Q*.23,py-Q*.3);c.fill();
    c.fillStyle='#f0c078';c.beginPath();c.moveTo(x-Q*.49,py+Q*.19);c.lineTo(x+Q*.02,py+Q*.19);c.lineTo(x-Q*.23,py-Q*.22);c.fill();
    c.fillStyle='#cf9448';c.beginPath();c.moveTo(x-Q*.05,py+Q*.29);c.lineTo(x+Q*.61,py+Q*.29);c.lineTo(x+Q*.28,py-Q*.28);c.fill();
    c.fillStyle='#f8dda0';c.beginPath();c.moveTo(x+Q*.02,py+Q*.22);c.lineTo(x+Q*.54,py+Q*.22);c.lineTo(x+Q*.28,py-Q*.2);c.fill();
    c.fillStyle='#ffb020';c.beginPath();c.moveTo(x-Q*.06,py+Q*.28);c.quadraticCurveTo(x+Q*.1,py+Q*.46,x+Q*.22,py+Q*.28);c.fill();}
  else if(id==='burger'){sh(c,x,py+Q*.3,Q*.56,Q*.1,.18);
    c.fillStyle='#cf9448';rr(c,x-Q*.5,py+Q*.14,Q,Q*.17,8*s);c.fill();
    c.fillStyle='#f0c078';rr(c,x-Q*.5,py+Q*.14,Q,Q*.07,4*s);c.fill();
    c.fillStyle=rg(c,x-Q*.15,py,Q*.05,Q*.7,[[0,'#8a5230'],[1,'#5c3318']]);rr(c,x-Q*.53,py-Q*.02,Q*1.06,Q*.19,9*s);c.fill();
    c.strokeStyle=rgba('#2a1508',.45);c.lineWidth=3*s;for(let i=0;i<3;i++){c.beginPath();c.moveTo(x-Q*.4,py+Q*.02+i*Q*.05);c.lineTo(x+Q*.4,py+Q*.02+i*Q*.05);c.stroke();}
    c.fillStyle='#ffb020';c.beginPath();c.moveTo(x-Q*.56,py-Q*.02);c.lineTo(x+Q*.56,py-Q*.02);
    c.lineTo(x+Q*.46,py+Q*.1);c.lineTo(x+Q*.16,py+Q*.04);c.lineTo(x-Q*.2,py+Q*.11);c.lineTo(x-Q*.46,py+Q*.04);c.fill();
    for(let i=0;i<7;i++){c.fillStyle=i%2?'#6dc44a':'#8ed86a';el(c,x-Q*.46+i*Q*.155,py-Q*.1,Q*.1,Q*.062);c.fill();}
    c.fillStyle='#e5484d';rr(c,x-Q*.46,py-Q*.21,Q*.92,Q*.09,4*s);c.fill();
    c.fillStyle=rg(c,x-Q*.16,py-Q*.4,Q*.05,Q*.75,[[0,'#f8dda0'],[.6,'#e8b464'],[1,'#cf9448']]);
    c.beginPath();c.moveTo(x-Q*.51,py-Q*.21);c.quadraticCurveTo(x,py-Q*.66,x+Q*.51,py-Q*.21);c.fill();
    c.fillStyle='#ffe6a0';for(let i=0;i<7;i++){c.save();c.translate(x-Q*.32+i*Q*.11,py-Q*.33-Math.sin(i*1.15)*Q*.1);c.rotate(i*.4);el(c,0,0,Q*.022,Q*.036);c.fill();c.restore();}
    gl(c,x-Q*.18,py-Q*.42,Q*.14,Q*.055,.32);}
  else if(id==='salad'){sh(c,x,py+Q*.24,Q*.62,Q*.1,.16);
    c.fillStyle='#fff';el(c,x,py,Q*.66,Q*.31);c.fill();c.fillStyle='#f0e4d2';el(c,x,py,Q*.58,Q*.26);c.fill();
    for(let i=0;i<10;i++){const a=i*2.3996;c.fillStyle=i%2?'#6dc44a':'#8ed86a';
      c.save();c.translate(x+Math.sin(a)*Q*.4,py-Q*.06+Math.cos(a)*Q*.15);c.rotate(a);el(c,0,0,Q*.16,Q*.1);c.fill();c.restore();}
    [[-.26,-.12],[.3,.02]].forEach(p=>{c.fillStyle='#e5484d';el(c,x+p[0]*Q,py+p[1]*Q,Q*.115,Q*.092);c.fill();
      c.fillStyle='#ff9a86';el(c,x+p[0]*Q,py+p[1]*Q,Q*.075,Q*.058);c.fill();});
    c.fillStyle='#5cae4a';el(c,x+Q*.05,py-Q*.2,Q*.1,Q*.08);c.fill();c.fillStyle='#e2f5cc';el(c,x+Q*.05,py-Q*.2,Q*.07,Q*.055);c.fill();
    [[-.1,.06],[.2,-.15]].forEach(p=>{c.save();c.translate(x+p[0]*Q,py+p[1]*Q);c.rotate(.4);c.fillStyle='#e0aa62';rr(c,-Q*.05,-Q*.04,Q*.1,Q*.08,2*s);c.fill();c.restore();});}
}
function drawDish(c,id,x,y,s){ART.draw(c,id,x,y,200*s);}
function dishURL(id){return ART.url(id);}
/* the prototype asked for chloe(apron, hat): now the new Chloe */
function chloe(ap,hat,cook){return PERSON.html('player',{cook,outfit:ap,hat:hat===false?'none':hat===true||hat===undefined?'chef':hat,pose:'hello'});}
