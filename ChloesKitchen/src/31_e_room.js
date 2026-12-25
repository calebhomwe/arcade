/* ============================================================================
   THE ROOM behind the menus: the rendered kitchen, what has been bought for it, and its gentle life
   (weather in the window, fairy lights, the warm oven, steam, the cat). Owner: art.
============================================================================ */
{
const OLD={s:kitchenStatic,l:kitchenLive};
/* the camera of scene.kitchen (assets/blender/scenes.py): model point -> 0..1 in the square picture */
const E=9*Math.PI/180,T=Math.tan(11*Math.PI/180),DIST=3.3/T;
const KP=(x,y,z)=>{const qy=y,qz=z-2,depth=DIST-(-qy*Math.cos(E)+qz*Math.sin(E)),up=qy*Math.sin(E)+qz*Math.cos(E);return[.5+x/depth/(2*T),.5-up/depth/(2*T)];};
const NEED=['scene.kitchen','decor.cabinets','decor.cat','decor.cat.blink','decor.cat.tail','decor.curtain','decor.plant','decor.lamp','decor.runner'];
let asked='',cache=null,key='',R=null,tintC=null,tintK='';
const xmas=()=>{const s=seasonNow();return!!s&&s.id==='xmas';};
const sceneName=()=>xmas()&&ART.known('scene.kitchen.xmas')?'scene.kitchen.xmas':'scene.kitchen';
/* where the square picture sits on this screen */
function place(w,h){const home=scr==='home',land=w>h,S0=Math.max(w,h*(home&&!land?1.04:1));
  const x=clamp(w/2-S0*(land?.5:.43),w-S0,0);let y=land?h*(home?.66:.74)-S0*.56:home?-h*.085:h-S0;
  return{x,y:clamp(y,h-S0,0),s:S0};}
const at=(x,y,z)=>{const p=KP(x,y,z);return[R.x+p[0]*R.s,R.y+p[1]*R.s];};
/* a layer rendered in the same frame as the backdrop */
function layer(c,n,img){const m=ART.meta(n),im=img||ART.img(n);if(!m||!im)return false;const k=R.s/m[2];c.drawImage(im,R.x+m[4]*k,R.y+m[5]*k,m[0]*k,m[1]*k);return true;}
function cabinets(){const n='decor.cabinets',im=ART.img(n);if(!im||S.theme==='strawberry')return null;if(tintK===S.theme)return tintC;const t=THEMES.find(q=>q.id===S.theme);if(!t)return null;
  const m=ART.meta(n),v=document.createElement('canvas');v.width=m[0];v.height=m[1];const c=v.getContext('2d');c.drawImage(im,0,0,m[0],m[1]);c.globalCompositeOperation='multiply';c.fillStyle=mixc(t.c,'#ffffff',.45);c.fillRect(0,0,m[0],m[1]);c.globalCompositeOperation='destination-in';c.drawImage(im,0,0,m[0],m[1]);tintK=S.theme;return tintC=v;}
kitchenStatic=function(w,h){w=Math.max(40,Math.round(w));h=Math.max(40,Math.round(h));
  const n=sceneName();if(asked!==n){asked=n;ART.need(n,...NEED.slice(1).filter(ART.known));}
  if(!ART.known(n)||!ART.has(n))return OLD.s(w,h);
  const d=Math.min(devicePixelRatio||1,2),D=S.decor;
  const k=[w,h,S.theme,JSON.stringify(D),n,scr==='home',NEED.map(q=>ART.has(q)?1:0).join('')].join('|');R=place(w,h);
  if(cache&&key===k)return cache;
  const v=cache||document.createElement('canvas');v.width=Math.round(w*d);v.height=Math.round(h*d);const c=v.getContext('2d');c.setTransform(d,0,0,d,0,0);
  c.fillStyle='#ffe3ea';c.fillRect(0,0,w,h);const im=ART.img(n);c.drawImage(im,R.x,R.y,R.s,R.s);
  const t=cabinets();if(t)layer(c,'decor.cabinets',t);
  for(const q of['runner','curtain','plant','lamp'])if(D[q])layer(c,'decor.'+q);
  cache=v;key=k;return v;};
/* ---- what moves ---- */
const FALL={snow:['#ffffff',14,26],petal:['#ff9dbb',22,8],leaf:['#e8903a',26,9],rain:['#d8ecff',150,16]};
function weather(){if(xmas())return'snow';const m=new Date().getMonth();return m>=2&&m<=4?'leaf':m>=5&&m<=7?'rain':m>=8&&m<=10?'petal':'sun';}
function sky(c,w,t){const a=at(-1.9,2.13,4.0),b=at(-.2,2.13,2.3),x=a[0],y=a[1],W=b[0]-a[0],H=b[1]-a[1];if(x+W<0||x>w)return;const k=weather(),sc=W/100;
  c.save();c.beginPath();c.rect(x,y,W,H);c.clip();
  if(k==='sun'){for(let i=0;i<2;i++){const px=x+((t*(3+i*2)*sc+i*W*.6)%(W*1.5))-W*.25,py=y+H*(.18+i*.2);c.fillStyle='rgba(255,255,255,.85)';el(c,px,py,13*sc,4.5*sc);c.fill();el(c,px-8*sc,py+1.5*sc,8*sc,3.2*sc);c.fill();el(c,px+9*sc,py+1*sc,7*sc,3*sc);c.fill();}
    const bx=x+W*(.5+.42*Math.sin(t*.31)),by=y+H*(.62+.2*Math.sin(t*.83)),f=Math.abs(Math.sin(t*9));c.fillStyle='#ffb13b';el(c,bx-2.6*sc*f,by,2.8*sc*f,3.4*sc);c.fill();el(c,bx+2.6*sc*f,by,2.8*sc*f,3.4*sc);c.fill();}
  else{const[col,v,n]=FALL[k];for(let i=0;i<n;i++){const h0=(i*97.31)%1*1+((i*13.7)%10)/10,px=x+((h0*W*3.1+i*31*sc+Math.sin(t*.9+i)*5*sc)%W+W)%W,py=y+((t*v*sc*(.7+(i%5)*.13)+i*H*.37)%(H+6*sc))-3*sc;c.fillStyle=col;
      if(k==='rain'){c.fillRect(px,py,.8*sc,5*sc);}else if(k==='snow'){el(c,px,py,(1+(i%3)*.5)*sc,(1+(i%3)*.5)*sc);c.fill();}else{c.save();c.translate(px,py);c.rotate(t*1.4+i);el(c,0,0,2.8*sc,1.5*sc);c.fill();c.restore();}}}
  c.restore();
  /* the bars of the window stay in front of the weather */
  const m=at(-1.05,2.07,3.15),g=Math.max(1.5,W*.03);c.fillStyle='#fffaf5';c.fillRect(m[0]-g,y,g*2,H);c.fillRect(x,m[1]-g,W,g*2);}
function lights(c,t){if(!xmas())return;const cols=['#ffd24a','#ff6f7f','#8fd6ff','#9be08a'],r=R.s*.014;
  for(let i=0;i<27;i++){const px=-3.6+7.2*Math.floor(i*1.48)/39,p=at(px,1.93,4.62+.16*Math.cos((px+4)*Math.PI/1.3)-.07);c.globalAlpha=RM()?.5:.25+.7*Math.max(0,Math.sin(t*1.6+i*2.1));c.drawImage(glowSprite(cols[i%4],16),p[0]-r*1.6,p[1]-r*1.6,r*3.2,r*3.2);}
  for(let i=0;i<34;i+=1){const u=(i+.5)/34,z=(.4+u*2)*1.12,rr_=(.96*Math.pow(1-u,.9)+.08)*1.12,a=i*3.9,y=.55+rr_*Math.sin(a);if(y>.55)continue;const p=at(-2.75+rr_*Math.cos(a),y,z);c.globalAlpha=RM()?.5:.2+.8*Math.max(0,Math.sin(t*2.3+i*1.7));c.drawImage(glowSprite('#ffe08a',16),p[0]-r,p[1]-r,r*2,r*2);}
  c.globalAlpha=1;}
kitchenLive=function(c,w,h,t){const n=sceneName();if(!ART.known(n)||!ART.has(n)||!R)return OLD.l(c,w,h,t);const still=RM(),tt=still?0:t;
  sky(c,w,tt);lights(c,tt);
  let p=at(.18,1.14,.54);const gr=R.s*.09;c.globalAlpha=.5+(still?0:.22*Math.sin(tt*3.1)+.1*Math.sin(tt*7.7));c.drawImage(glowSprite('#ffb040',48),p[0]-gr,p[1]-gr*.6,gr*2,gr*1.2);c.globalAlpha=1;
  p=at(-.12,1.75,1.72);ART.steam(c,p[0],p[1],R.s*.055,tt,.7);
  if(S.decor.cat&&ART.has('decor.cat')&&ART.has('decor.cat.tail')){const b=at(-1.42+.24*.56,1.84,2.41);c.save();c.translate(b[0],b[1]);c.rotate(still?0:Math.sin(tt*1.7)*.17+Math.sin(tt*.6)*.08);c.translate(-b[0],-b[1]);layer(c,'decor.cat.tail');c.restore();
    const blink=!still&&(tt%4.3<.16||(tt%11>6&&tt%11<7.2));layer(c,blink&&ART.has('decor.cat.blink')?'decor.cat.blink':'decor.cat');}
};
}
