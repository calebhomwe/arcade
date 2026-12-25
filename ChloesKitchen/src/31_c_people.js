/* ============================================================================
   PEOPLE. Interface: src/ART_API.md, section 4. Owner: art.
============================================================================ */
const PERSON=(()=>{
/* painted stand-ins, used only until the rendered people have loaded */
const WHO={chloe:{sk:'#8d5638',sd:'#6c3d25',hr:'#2b1812',top:'#fff1e4',ap:'#ff5f8f',hat:1,puff:1,bow:'#ff7fb0'},micah:{sk:'#8d5638',sd:'#6c3d25',hr:'#241510',top:'#f2f8ff',ap:'#3f8fd6',hat:1,curl:1},claire:{sk:'#85502f',sd:'#653a22',hr:'#2b1812',top:'#ff8fbe',ap:'#ff8fbe',puff:1,gl:1,bow:'#ff7fb0'},
  grandma:{sk:'#8a5434',sd:'#683c24',hr:'#d9d2cf',top:'#b48ad8',ap:'#f7d7e4',gl:1,bun:1},grandad:{sk:'#7c4a2d',sd:'#5b341f',hr:'#d9d2cf',top:'#7fb98f',ap:'#7fb98f',beard:1},
  rose:{sk:'#f2c4a0',sd:'#d99f79',hr:'#b9572c',top:'#8fd0a5',ap:'#8fd0a5',bun:1},sam:{sk:'#c98d62',sd:'#a66e48',hr:'#2f2320',top:'#5a86cf',ap:'#5a86cf'},
  mia:{sk:'#f4cfa9',sd:'#dba981',hr:'#3a2520',top:'#ffc94d',ap:'#ffc94d',puff:1,bow:'#6fc7a1'},ben:{sk:'#e2b088',sd:'#c08a62',hr:'#8a5a34',top:'#ffffff',ap:'#f0e2cf',beard:1}};
const OUT={strawberry:'#ff5f8f',ocean:'#3f8fd6',vanilla:'#ffc95e',pistachio:'#7cc977',mint:'#7ed3b2',lavender:'#b58cf0',chocolate:'#9b6440',cocoa:'#9b6440',denim:'#6d93cf',rainbow:'#ff8f6b',xmas:'#d8343c'};
const cookOf=o=>(o&&o.cook)||(typeof S!=='undefined'&&S.cook)||'chloe',other=k=>k==='micah'?'chloe':'micah',COOK2={chloe:1,micah:1};
const al=(w,o)=>w==='player'?cookOf(o):w==='helper'?other(cookOf(o)):WHO[w]?w:({gran:'grandma',girl:'mia'}[w]||'chloe');
function svg(who,o){const w=al(who,o),p=WHO[w],a=COOK2[w]?(OUT[o.outfit]||p.ap):p.ap,f=o.face||'happy',hat=COOK2[w]&&o.hat!=='none',shut=f==='yum'||f==='proud'||f==='joy';
  const eye=x=>shut?`<path d="M${x-9} 110q9-11 18 0" stroke="#2a140c" stroke-width="4.4" fill="none" stroke-linecap="round"/>`:(f==='wink'&&x>100?`<path d="M${x-9} 108q9 8 18 0" stroke="#2a140c" stroke-width="4.4" fill="none" stroke-linecap="round"/>`:
    `<ellipse cx="${x}" cy="107" rx="9.5" ry="${f==='wow'?12.5:11}" fill="#fff"/><ellipse cx="${x+1}" cy="108" rx="6.6" ry="8" fill="#3a1c10"/><circle cx="${x+3.4}" cy="104" r="2.6" fill="#fff"/>`);
  const mouth={happy:'<path d="M97 126q13 13 26 0" stroke="#4a1c14" stroke-width="4" fill="none" stroke-linecap="round"/>',joy:'<path d="M95 124h30q-3 17-15 17t-15-17z" fill="#7c2320"/><path d="M98 125h24q-1 5-12 5t-12-5z" fill="#fff"/>',wow:'<ellipse cx="110" cy="131" rx="7" ry="9" fill="#7c2320"/>',
    think:'<path d="M102 129q10-5 18 0" stroke="#4a1c14" stroke-width="4" fill="none" stroke-linecap="round"/>',yum:'<path d="M97 126q13 13 26 0" stroke="#4a1c14" stroke-width="4" fill="none" stroke-linecap="round"/><ellipse cx="121" cy="132" rx="5" ry="4" fill="#f06f7e"/>',
    oops:'<path d="M100 131q5-5 10 0t10 0" stroke="#4a1c14" stroke-width="4" fill="none" stroke-linecap="round"/>',wink:'<path d="M97 125q13 14 26 0" stroke="#4a1c14" stroke-width="4" fill="none" stroke-linecap="round"/>',proud:'<path d="M97 126q13 12 26 0" stroke="#4a1c14" stroke-width="4" fill="none" stroke-linecap="round"/>'}[f]||'';
  const up=o.pose==='cheer'||o.pose==='hello';
  return`<svg class="pn" viewBox="0 0 220 262" xmlns="http://www.w3.org/2000/svg">${p.puff?`<circle cx="58" cy="74" r="27" fill="${p.hr}"/><circle cx="162" cy="74" r="27" fill="${p.hr}"/>`:''}${p.bun?`<circle cx="110" cy="46" r="21" fill="${p.hr}"/>`:''}
  <path d="M62 170q0-32 24-34h48q24 2 24 34l8 72q0 12-14 12H68q-14 0-14-12z" fill="${p.top}"/><path d="M74 160h72l12 72q0 14-12 14H74q-12 0-12-14z" fill="${a}"/><path d="M84 160h52l2 20H82z" fill="rgba(255,255,255,.3)"/><path d="M110 214c-7-9-19 0 0 13 19-13 7-22 0-13" fill="#fff" opacity=".85"/>
  <path d="M62 168Q44 ${up?'150 40 118':'190 58 206'}" stroke="${p.top}" stroke-width="19" fill="none" stroke-linecap="round"/><circle cx="${up?40:58}" cy="${up?112:210}" r="10" fill="${p.sk}"/><path d="M158 168Q176 ${up?'150 180 118':'190 162 206'}" stroke="${p.top}" stroke-width="19" fill="none" stroke-linecap="round"/><circle cx="${up?180:162}" cy="${up?112:210}" r="10" fill="${p.sk}"/>
  ${p.curl?[[66,72,17],[82,58,18],[104,50,19],[128,53,19],[148,64,18],[160,80,14],[58,90,13]].map(q=>`<circle cx="${q[0]}" cy="${q[1]}" r="${q[2]}" fill="${p.hr}"/>`).join(""):""}<circle cx="60" cy="110" r="10" fill="${p.sd}"/><circle cx="160" cy="110" r="10" fill="${p.sd}"/><ellipse cx="110" cy="106" rx="51" ry="49" fill="${p.sk}"/><path d="M59 102Q58 56 110 56t51 46q-8-24-26-27-25 9-50 0-18 3-26 27z" fill="${p.hr}"/>
  ${hat?`<path d="M74 66q-22-8-12-28 8-14 26-9 8-19 28-17 18 1 23 17 20-4 24 12 4 18-17 25z" fill="#fff"/><path d="M74 58h72l-2 16H76z" fill="#ffe3ec"/>`:''}
  ${eye(91)}${eye(129)}<path d="M82 90q9-6 18-1M120 89q9-5 18 1" stroke="${p.hr}" stroke-width="4.6" fill="none" stroke-linecap="round"/><ellipse cx="110" cy="118" rx="5.5" ry="4" fill="${p.sd}"/><ellipse cx="79" cy="124" rx="8" ry="5" fill="#ff7d86" opacity=".4"/><ellipse cx="141" cy="124" rx="8" ry="5" fill="#ff7d86" opacity=".4"/>${mouth}
  ${p.gl?'<g fill="rgba(255,255,255,.16)" stroke="#f5e6ec" stroke-width="3.4"><circle cx="90" cy="108" r="17"/><circle cx="130" cy="108" r="17"/><path d="M107 106q3-3 6 0"/></g>':''}${p.beard?`<path d="M80 126q4 32 30 32t30-32q-8 14-14 10-16-8-32 0-8 4-14-10z" fill="${p.hr}"/>`:''}
  ${p.bow?[52,168].map(x=>`<path d="M${x} 94l-15-10v20zM${x} 94l15-10v20z" fill="${p.bow}"/><circle cx="${x}" cy="94" r="5" fill="#fff" opacity=".6"/>`).join(''):''}</svg>`;}
const pics={};
function pic(who,o){const k=who+'|'+(o.face||'happy')+'|'+(o.pose||'')+'|'+(o.outfit||'')+'|'+(o.hat||'');let e=pics[k];if(!e){e=pics[k]=new Image();e.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg(who,o).replace('class="pn"','width="440" height="524"'));}return e;}
/* what the player wears comes from the save; the helper wears his or her own */
const opt=(o,who)=>{o=Object.assign({},o||{});const mine=who==='player'||al(who,o)===cookOf(o);if(o.outfit===undefined&&mine&&typeof S!=='undefined'&&S.apron&&!(al(who,o)==='micah'&&S.apron==='strawberry'))o.outfit=S.apron;if(o.hat===undefined&&typeof S!=='undefined')o.hat=S.hat===false?'none':typeof S.hat==='string'?S.hat:'chef';return o;};
/* ---------- the rendered people: a puppet of layers that all share one frame ----------
   frame 4.3 x 6.9 model units; feet, neck and waist below are fractions of it (from the top) */
const FR={r:6.9/4.3,foot:.9545,neck:.505,waist:.715,top:.035,fig:.92},COOKS={chloe:1,micah:1},OWN={chloe:'strawberry',micah:'ocean'};
/* face -> [eyes patch, mouth patch, head tilt, head lift]; 0 = as on the plain head */
const FACE={happy:[0,0,0,0],joy:['smile','open',-.03,.012],wow:['wide','oh',0,.018],think:['think','side',.05,.004],yum:['smile','yum',.04,.004],oops:['oops','wobble',.045,-.004],wink:['wink','smirk',-.05,.004],proud:['smile','smile',-.02,.014],rest:['shut','smile',.03,-.01]};
const NEAR={stand:'encourage',wave:'hello',helper:'encourage'},GNEAR={hello:'cheer',joy:'cheer'};
const nm2=(w,k)=>'p.'+w+'.'+k,real=w=>ART.known(nm2(w,'head'));
function poseOf(w,p){p=p||'hello';if(ART.known(nm2(w,p)))return p;const q=(COOKS[w]?NEAR:GNEAR)[p]||(COOKS[w]?'encourage':'stand');return ART.known(nm2(w,q))?q:null;}
const FILL={vanilla:'#ffd98a',mint:'#7fd8b4',pistachio:'#9fd68a',lavender:'#b99af2',cocoa:'#a06a48',chocolate:'#a06a48',denim:'#6f97d2',xmas:'#dd3340',strawberry:'#ff5f8f',ocean:'#2f86d6',rainbow:'*'};
const tint={};
function tinted(w,pose,outfit){const n=nm2(w,pose+'.a'),im=ART.img(n);if(!im)return null;const k=n+outfit;if(tint[k])return tint[k];const m=ART.meta(n),v=document.createElement('canvas');v.width=m[0];v.height=m[1];const c=v.getContext('2d'),f=FILL[outfit]||FILL.strawberry;
  c.drawImage(im,0,0,m[0],m[1]);c.globalCompositeOperation='multiply';if(f==='*'){const q=['#ff8a8f','#ffc06a','#ffe57e','#9fe0a0','#8fcbf5','#c3a4f2'],h=m[1]/12;for(let i=0;i<13;i++){c.fillStyle=q[i%6];c.fillRect(0,i*h,m[0],h+1);}}else{c.fillStyle=f;c.fillRect(0,0,m[0],m[1]);}
  if(outfit==='xmas'||outfit==='mint'){c.globalCompositeOperation='source-over';c.fillStyle='rgba(255,255,255,.85)';const s=m[0]/8;for(let j=0;j<20;j++)for(let i=0;i<10;i++){el(c,(i+(j%2?.5:0))*s,j*s*.8,s*.1,s*.1);c.fill();}}
  if(outfit==='denim'){c.globalCompositeOperation='source-over';c.strokeStyle='rgba(255,226,170,.7)';c.lineWidth=2;c.setLineDash([7,5]);c.beginPath();c.moveTo(m[0]*.5,0);c.lineTo(m[0]*.5,m[1]);c.stroke();}
  c.globalCompositeOperation='destination-in';c.drawImage(im,0,0,m[0],m[1]);c.globalCompositeOperation='source-over';return tint[k]=v;}
const asked={};
function ask(w,pose,hat){const k=w+pose+hat;if(asked[k])return;asked[k]=1;const a=[nm2(w,'head'),nm2(w,pose),nm2(w,pose+'.a'),nm2(w,pose+'.o'),nm2(w,'h.'+hat)].filter(ART.known);ART.need(...a).then(()=>ART.need(...ART.names().filter(n=>n.startsWith('p.'+w+'.e.')||n.startsWith('p.'+w+'.m.'))));}
/* one layer at the frame box X,Y,W,H */
function lay(c,n,X,Y,W,H,im){const m=ART.meta(n);if(!m)return false;im=im||ART.img(n);if(!im)return false;const s=W/m[2],q=H/m[3];c.drawImage(im,X+m[4]*s,Y+m[5]*q,m[0]*s,m[1]*q);return true;}
const hs=s=>{let h=7;for(let i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))%997;return h/997;};
/* draws into the frame box; t seconds. o: pose face outfit hat talk flip still */
function puppet(c,w,X,Y,W,o){const H=W*FR.r,pose=poseOf(w,o.pose),hat=COOKS[w]?(o.hat||'chef'):'none';if(!pose)return false;ask(w,pose,hat);if(!ART.has(nm2(w,'head'))||!ART.has(nm2(w,pose)))return false;
  const t=o.t||0,q=hs(w),still=o.still||RM(),br=still?0:Math.sin(t*2+q*6),f=FACE[o.face]||FACE[pose==='pray'?'rest':'happy'],fx=X+W/2,fy=Y+H*FR.foot;
  c.save();if(o.flip){c.translate(fx,0);c.scale(-1,1);c.translate(-fx,0);}
  c.save();c.translate(fx,fy);c.scale(1-br*.0022,1+br*.0055);c.translate(-fx,-fy);
  lay(c,nm2(w,pose),X,Y,W,H);if(COOKS[w]&&o.outfit&&o.outfit!==OWN[w]){const v=tinted(w,pose,o.outfit);if(v)lay(c,nm2(w,pose+'.a'),X,Y,W,H,v);}
  if(o.dish&&(pose==='give'||pose==='proud')){const m=ART.meta(nm2(w,pose));const dw=W*(pose==='give'?.25:.2);ART.draw(c,o.dish,X+W*m[6],Y+H*m[7]-dw*.16,dw,{});}
  c.save();const nx=fx,ny=Y+H*FR.neck,sw=still?0:Math.sin(t*1.25+q*9)*.016+Math.sin(t*.53+q*4)*.01,up=still?0:br*.0022*H;c.translate(nx,ny-up-f[3]*H);c.rotate(f[2]+sw+(o.talk&&!still?Math.sin(t*6.1)*.012:0));c.translate(-nx,-ny);
  lay(c,nm2(w,'head'),X,Y,W,H);let e=f[0],mo=f[1];const per=3.1+q*1.7,b=(t+q*5)%per,bl=!still&&(b<.13||(q>.4&&b>.3&&b<.41));if(bl&&e!=='smile'&&e!=='shut')e='shut';
  if(e)lay(c,nm2(w,'e.'+e),X,Y,W,H);if(o.talk&&!still){const k=Math.floor(t*8.5),r=hs(w+k);mo=r<.42?'talk':r<.62?'oh':r<.8?0:'open';}if(mo)lay(c,nm2(w,'m.'+mo),X,Y,W,H);
  if(hat!=='none')lay(c,nm2(w,'h.'+hat),X,Y,W,H);c.restore();
  const ov=nm2(w,pose+'.o');if(ART.known(ov))lay(c,ov,X,Y,W,H);c.restore();c.restore();return true;}
/* x = middle, y = feet (or waist for a bust), h = height of the figure */
function draw(c,who,x,y,h,o){const w=al(who,o);o=opt(o,who);if(real(w)){const bust=o.view==='bust',Hf=bust?h/(FR.waist-FR.top):h/FR.fig,W=Hf/FR.r;if(!bust)ART.shadow(c,x,y,W*.27,W*.05,.42);else{c.save();c.beginPath();c.rect(x-W,y-h*1.3,W*2,h*1.3);c.clip();}
    const ok=puppet(c,w,x-W/2,y-Hf*(bust?FR.waist:FR.foot),W,o);if(bust)c.restore();if(ok)return;}
  const e=pic(w,o),t=o.t||0,b=RM()?0:Math.sin(t*2.1);if(!e.complete||!e.naturalWidth)return;const ww=h*440/524,sy=1+b*.008;ART.shadow(c,x,y-h*.02,ww*.32,h*.035,.35);c.save();c.translate(x,y);c.scale(o.flip?-1:1,sy);c.drawImage(e,-ww/2,-h,ww,h);c.restore();}
/* ---------- in the page: a small canvas that keeps itself alive ---------- */
const enc=o=>JSON.stringify(o||{}).replace(/&/g,'&amp;').replace(/'/g,'&#39;').replace(/</g,'&lt;');
const html=(who,o)=>`<div class="person" data-who="${who}" data-o='${enc(o)}' style="position:relative;width:100%;height:100%"><canvas style="position:absolute;inset:0;width:100%;height:100%"></canvas></div>`;
const head=(who,face,px,o)=>`<span class="person phead" data-who="${who}" data-o='${enc(Object.assign({},o,{face:face||'happy',portrait:1}))}' style="display:inline-block;position:relative;width:${px||44}px;height:${px||44}px;border-radius:50%;overflow:hidden;background:radial-gradient(circle at 35% 25%,#fff6ea,#ffd6e2);vertical-align:middle"><canvas style="position:absolute;inset:0;width:100%;height:100%"></canvas></span>`;
function set(el0,o){if(!el0)return;const p=el0.classList&&el0.classList.contains('person')?el0:el0.querySelector('.person');if(!p)return;p._o=Object.assign(p._o||JSON.parse(p.dataset.o||'{}'),o);p._d=1;}
const live=document.getElementsByClassName('person');let last=0,fr=0;
function paintEl(p,t){const cv2=p.lastElementChild;if(!cv2||cv2.tagName!=='CANVAS')return;const w=p.clientWidth,h=p.clientHeight;if(w<8||h<8)return;const dp=Math.min(devicePixelRatio||1,2.5),W=Math.round(w*dp),H=Math.round(h*dp);if(cv2.width!==W||cv2.height!==H){cv2.width=W;cv2.height=H;}
  const o=p._o||(p._o=JSON.parse(p.dataset.o||'{}')),c=cv2.getContext('2d');c.setTransform(dp,0,0,dp,0,0);c.clearRect(0,0,w,h);o.t=t;const who=p.dataset.who,wn=al(who,o);
  if(o.portrait){const q=opt(o,who);if(real(wn)){const fw=w*(COOKS[wn]&&q.hat!=='none'?1.72:1.92);if(puppet(c,wn,w/2-fw/2,h*(COOKS[wn]&&q.hat!=='none'?.60:.56)-fw*FR.r*.36,fw,Object.assign(q,{pose:COOKS[wn]?'encourage':'stand'})))return;}draw(c,who,w/2,h*1.62,h*1.75,Object.assign({},o,{portrait:0}));return;}
  if(o.view==='bust')draw(c,who,w/2,h,Math.min(h,w*1.12),o);else draw(c,who,w/2,h*.985,Math.min(h*.97,w*1.5),o);}
function tick(n){requestAnimationFrame(tick);if(n-last<31)return;last=n;fr++;const t=n/1000;for(let i=0;i<live.length;i++){const p=live[i];if(p.offsetParent===null&&getComputedStyle(p).position!=='fixed')continue;if(p.classList.contains('phead')&&!p._d&&(fr+i)%4)continue;if(RM()&&p._r&&!p._d&&fr%15)continue;p._d=0;p._r=1;paintEl(p,t);}}
requestAnimationFrame(tick);
return{html,set,draw,head,other,cook:cookOf,who:Object.keys(WHO),outfits:Object.keys(OUT),hats:['chef','beret','bandana','cap','berryhat','party','santa','none'],puppet,FR};
})();
