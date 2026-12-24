/*==CORE==*/
/*BUILDS-V1: the players grow too. Five builds, from Rookie to Champion, by player level; every hero, every look and every outfit has them.
  The walking pictures and the big portrait are reshaped when they are tinted: between hips and neck each row is stretched sideways around the middle of the
  body (what sticks out further, like a gun or wings, moves along but keeps its size), the body gets a little taller, the head stays as it is.*/
const BUILD={
  AT:[1,5,12,22,35],N:['Rookie','Fit','Strong','Powerhouse','Champion'],
  W:[1,1.24,1.46,1.68,1.92],H:[1,1.05,1.1,1.15,1.2],
  of(l){let n=0;for(let i=0;i<5;i++)if(l>=this.AT[i])n=i;return n;},
  n(){return this.force===undefined?this.of(HD.d.lv):this.force;},
  /* a slimmer, athletic shape under these heads */
  LEAN:new Set(['long','straight','wavy','ponytail','lowpony','bigbun','buns','puffs','highpuff','pigtails','girlcap']),
  b(L){return L.bd===undefined?this.n():L.bd;},
  f(L){const n=this.b(L),s=this.LEAN.has(L.h)&&L.b==='none'?.78:1;return [1+(this.W[n]-1)*s,this.H[n]];},
  /* A: tinted pixels, n pictures of c x c side by side; at(i): how far the neck is from its usual place and how wide half the body is. Returns pictures cw wide */
  warp(A,n,c,cw,dy,F,G,at){const W=n*c,O=new ImageData(n*cw,c),S=A.data,D=O.data,W2=n*cw,pd=(cw-c)/2,ss=(a,b,x)=>{x=(x-a)/(b-a);return x<=0?0:x>=1?1:x*x*(3-2*x);};
    for(let i=0;i<n;i++){const q=at(i),neck=G.neck+q.y,hip=G.hip+q.y*.35,hw=q.w;
      for(let Y=0;Y<c;Y++){const ys=G.feet-(G.feet+dy-Y)/F[1];if(ys<0||ys>=c-1)continue;const y0=ys|0,fy=ys-y0,t=(ys-neck)/(hip-neck),f=1+(F[0]-1)*q.s*(ss(-.36,.2,t)*(1-ss(.34,.86,t))-.1*ss(.6,.85,t)*(1-ss(.92,1.15,t))+.1*ss(1,1.3,t)),x0=G.ax+q.x*(1-Math.max(0,Math.min(1,t))),lim=hw*f,a0=hw*.42,fc=f>1?1+(f-1)*q.m:f,lc=a0*fc,fo=(lim-lc)/(hw-a0),o=(Y*W2+i*cw)*4,r0=(y0*W+i*c)*4,r1=r0+W*4;
        for(let X=0;X<cw;X++){const d=X-pd-x0,g=d<0?-d:d,h=g<lc?g/fc:g<lim?a0+(g-lc)/fo:g-lim+hw,xs=d<0?x0-h:x0+h;if(xs<0||xs>=c-1)continue;const x1=xs|0,fx=xs-x1,a=r0+x1*4,b=r1+x1*4,wa=(1-fx)*(1-fy)*S[a+3],wb=fx*(1-fy)*S[a+7],wc=(1-fx)*fy*S[b+3],wd=fx*fy*S[b+7],s=wa+wb+wc+wd;if(s<2)continue;const e=o+X*4;
          D[e]=(S[a]*wa+S[a+4]*wb+S[b]*wc+S[b+4]*wd)/s;D[e+1]=(S[a+1]*wa+S[a+5]*wb+S[b+1]*wc+S[b+5]*wd)/s;D[e+2]=(S[a+2]*wa+S[a+6]*wb+S[b+2]*wc+S[b+6]*wd)/s;D[e+3]=s;}}}
    return O;},
  /* the walking sheet: k is its scale, r the row, o and h the head places from LOOK.OFF */
  row(A,k,r,F,o,h){return this.warp(A,9,192*k,this.cw(k),this.dy(k),F,{ax:96*k,feet:162*k,neck:82*k,hip:134*k},d=>{const a=o[r*9+d]||[0,0],b=h[d]||[0,0],s=Math.abs(Math.cos(d*.3927));return {x:(a[0]-b[0])*k,y:(a[1]-b[1])*k,w:(19+4*s)*k,s:.5+.5*s,m:.95-.6*s};});},
  cw(k){return 224*k;},dy(k){return Math.round(17*k);},
  up(F,k,y){return Math.round((80*k-y)*(F[1]-1));},
  PAD:40,
  /* a run starts: your build makes you a little stronger, and inside the run you grow a little with every level */
  start(){this.force=undefined;const n=this.n();player.metaAtk*=1+.03*n;player.maxHp=Math.round(player.maxHp*(1+.03*n));player.hp=player.maxHp;player.grow=1;this.mile=5;this.pop=0;},
  update(dt){if(!player)return;const to=1+.004*Math.min(20,Math.max(0,player.level-1));player.grow=(player.grow||1)+(to-(player.grow||1))*Math.min(1,dt*2.2);if(this.pop>0)this.pop-=dt;
    if(player.level>=this.mile&&this.mile<=20&&state==='play'){while(this.mile<=player.level)this.mile+=5;this.pop=.7;addFloater(player.x,player.y-78,'STRONGER!','#ffd23f',1.3,27);PETS.G_('ring',player.x,player.y,.6,{r:92,c:'#ffd23f'});PETS.G_('dust',player.x,player.y,.5,{r:54});sfx('levelup');buzz(25);}},
  /* how big the player is drawn right now; the size for hits never changes */
  size(){const p=this.pop>0?Math.sin(Math.min(1,(.7-this.pop)/.7)*3.1416):0;return (player.grow||1)*(1+p*.16);},
  /* a new build: old and new side by side, once */
  boot(){const D=HD.d;if(D.bd===undefined){D.bd=this.of(D.lv);HD.save();}},
  due(){return !LAB.on&&this.of(HD.d.lv)>(HD.d.bd||0);},
  check(ms){setTimeout(()=>{if(!this.due()||document.getElementById('bdOv')||!['over','win','ready'].includes(state)||document.getElementById('whoOv'))return;const o=HD.d.bd||0;HD.d.bd=this.of(HD.d.lv);HD.save();for(const k in heroPortraitCache)delete heroPortraitCache[k];this.show(o,HD.d.bd);},ms||0);},
  pics(id,n){return LOOK.portrait(id,Object.assign({},LOOK.get(id),{bd:n}));},
  show(o,n){let e=document.getElementById('bdOv');if(e)e.remove();e=document.createElement('div');e.id='bdOv';const id=selectedHero,up=n-o;
    e.innerHTML='<div class="bdR"></div><div class="bdB"><h2>'+this.N[n].toUpperCase()+'!</h2><p>'+(n>3?'Nobody is stronger than you.':'All that training pays off.')+'</p><div class="bdV"><span><canvas width="310" height="460"></canvas><small>'+this.N[o]+'</small></span><i>\u203a</i><span class="nw"><canvas width="310" height="460"></canvas><small>'+this.N[n]+'</small></span></div><div class="bdU"><div>Damage<b>+'+3*up+'%</b></div><div>Health<b>+'+3*up+'%</b></div></div><button class="btn green" id="bdGo">Hooray!</button></div>';
    document.body.append(e);const C=[...e.querySelectorAll('canvas')],t0=performance.now();let hit=0;sfx('win');buzz(60);
    const f=()=>{if(!e.isConnected)return;setTimeout(f,40);const t=(performance.now()-t0)/1000;if(t>.55&&!hit){hit=1;e.classList.add('go');sfx('fuse');}
      C.forEach((c,i)=>{const im=this.pics(id,i?n:o);if(!im)return;const g=c.getContext('2d'),q=i?Math.max(0,1-Math.max(0,t-.55)/.5):0,z=(i?1.1:1.04)*(1+Math.sin(t*2.4+i)*.007);g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,310,460);if(i&&t<.55)return;g.save();g.translate(150,440);g.scale(z*(1+q*.25),z*(1+q*.25));g.imageSmoothingQuality='high';g.drawImage(im,-205,-373-this.PAD);if(q>0){g.globalCompositeOperation='source-atop';g.globalAlpha=q;g.fillStyle='#fff';g.fillRect(-260,-460,520,520);}g.restore();});};f();
    e.querySelector('#bdGo').onclick=ev=>{ev.stopPropagation();if(performance.now()-t0<900)return;sfx('tick');e.remove();if(state==='ready'){renderHeroes();if(HUB.pg!=='home')HUB.draw();}};},
  /* the five builds as a row on the hero page: what you were, are and will be */
  strip(id){const n=this.n();return '<div class="crd bdS" data-id="'+id+'">'+this.N.map((x,i)=>'<span class="'+(i===n?'on':i>n?'lk':'')+'"><canvas width="116" height="190" data-bd="'+i+'"></canvas><b>'+x+'</b><small>'+(i>n?'Level '+this.AT[i]:i===n?'You now':'')+'</small></span>').join('')+'</div>';},
  fill(){for(const c of document.querySelectorAll('.bdS canvas')){const go=()=>{if(!c.isConnected)return true;const im=this.pics(c.closest('.bdS').dataset.id,+c.dataset.bd);if(!im)return false;const g=c.getContext('2d');g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,116,190);g.imageSmoothingQuality='high';g.translate(57,182);g.scale(.5,.5);g.drawImage(im,-205,-373-this.PAD);if(c.parentNode.className==='lk'){g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-atop';g.fillStyle='rgba(22,34,74,.9)';g.fillRect(0,0,116,190);}return true;};if(!go())LOOK.when(go);}},
  port(A,F){return this.warp(A,1,420,420,0,F,{ax:207,feet:378,neck:198,hip:318},()=>({x:0,y:0,w:50,s:.9,m:.5}));}
};
/*==LAB==*/
function BUILDS_LAB(A,F){const B=BUILD;for(let n=0;n<5;n++)A('Player builds',B.N[n],'Player level '+B.AT[n]+' and up. Taller, wider shoulders, thicker arms, same head.',()=>{F();B.force=n;LOOK.warm();player.weapons=[{id:'kunai',lvl:3,evo:false,cd:.2,orbA:0}];});
  A('Player builds','Stronger inside a run','Levels 5, 10, 15 and 20: a short STRONGER! and up to 8% bigger.',()=>{F();player.level=4;let n=0;const f=()=>{if(state!=='play'||n>3)return;player.level=[5,10,15,20][n++];setTimeout(f,1800);};setTimeout(f,900);});
  A('Player builds','A new build','Old and new side by side, over the whole screen.',()=>{F({foes:null});state='ready';showEl('start');HOME.ui();B.force=4;B.show(2,4);});
  A('Player builds','The row of builds','On the Survivors page: what you were, are and will be.',()=>{F({foes:null});state='ready';showEl('start');HOME.ui();B.force=2;HUB.open('gear','surv');});
}
