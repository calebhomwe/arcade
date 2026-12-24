/* ---- how they move ---- every function only writes numbers into a pose. t seconds, u 0..1 through the move */
const bump=(a,b,c,d,u)=>sm(a,b,u)*(1-sm(c,d,u)),ez=u=>u*u*(3-2*u),back_=u=>{const c=1.6;u-=1;return 1+(c+1)*u*u*u+c*u*u;};
/* one foot over a stride: on the ground for the share d, then swinging forward */
function step(P,i,u,d,S,L,H){u-=floor(u);const k=i*3;if(u<d){const q=u/d;P.f[k+2]=S*(.5-q);P.f[k+1]=0;P.fr[i]=H*sm(.62,1,q)*.8;}else{const q=(u-d)/(1-d),e=ez(q);P.f[k+2]=S*(e-.5);P.f[k+1]=L*sin(PI*pow(q,.85));P.fr[i]=H*(.8*(1-sm(0,.55,q))+.35*sin(PI*q))-.25*H*sm(.7,1,q);}}
const GAITS={
  /* puppy: rocking-horse bounce, ears flying */
  bounce(P,u,o){const h=o.TY+o.TR,w=TAU*u,S=h*.62;step(P,2,u,.48,S,h*.20,.9);step(P,3,u+.07,.48,S,h*.20,.9);step(P,0,u+.50,.46,S,h*.22,.9);step(P,1,u+.58,.46,S,h*.22,.9);P.y=h*(.045+.085*sin(w*1-.6));P.pitch=.17*sin(w+.9);P.sp=-.13*sin(w+.9);P.hp=-.10*sin(w+.6);P.elr=-.55-.45*sin(w-.8);P.err=P.elr;P.elt=P.ert=-.3-.3*sin(w-1.4);P.tp=.25+.2*sin(w);P.ts=w*2;P.ty=.5;P.roll=.05*sin(w);},
  /* gallop: gather and stretch */
  gallop(P,u,o,k){k=k||1;const h=o.TY+o.TR,w=TAU*u,S=h*.95*k;step(P,2,u,.36,S,h*.17,1);step(P,3,u+.10,.36,S,h*.17,1);step(P,0,u+.46,.34,S,h*.21,1);step(P,1,u+.58,.34,S,h*.21,1);const a=sin(w+1.1);P.y=h*(.02+.055*sin(w*1-.5));P.pitch=.13*a;P.sp=-.24*k*sin(w+.5);P.np=.22-.10*a;P.hp=-.20-.05*a;P.elp=-.5-.25*a;P.erp=P.elp;P.elr=-.25-.25*a;P.err=P.elr;P.tp=-.25+.18*sin(w-.7);P.ty=.12;P.ts=w;P.jaw=.22;},
  /* the cheetah: longer, lower, the back bends like a bow */
  stretch(P,u,o){GAITS.gallop(P,u,o,1.32);const w=TAU*u;P.sp=-.44*sin(w+.5);P.y-=o.TY*.05;P.np=.55;P.hp=-.48;P.tp=-.10+.22*sin(w-.8);},
  /* heavy and proud: a big trot, shoulders rolling */
  trot(P,u,o){const h=o.TY+o.TR,w=TAU*u,S=h*.66;step(P,0,u,.54,S,h*.17,.95);step(P,3,u+.03,.54,S,h*.13,.95);step(P,1,u+.50,.54,S,h*.17,.95);step(P,2,u+.53,.54,S,h*.13,.95);P.y=h*.022*sin(w*2-.7);P.roll=.045*sin(w);P.pitch=.015*sin(w*2);P.sy=.07*sin(w);P.hy=-.05*sin(w);P.np=.03*sin(w*2+.4);P.hp=-.03*sin(w*2);P.elr=-.10-.12*sin(w*2-1);P.err=P.elr;P.tp=.10+.05*sin(w*2);P.ty=.26;P.ts=w;},
  plod(P,u,o){const h=o.TY+o.TR,w=TAU*u,S=h*.42;step(P,0,u,.70,S,h*.10,.5);step(P,3,u+.25,.70,S,h*.08,.5);step(P,1,u+.50,.70,S,h*.10,.5);step(P,2,u+.75,.70,S,h*.08,.5);P.roll=.06*sin(w);P.y=h*.012*sin(w*2);P.pitch=.02*sin(w*2+1);P.hy=.06*sin(w);P.np=.06+.05*sin(w*2);P.ty=.3;P.ts=w;},
  skip(P,u,o){GAITS.bounce(P,u,o);P.elr*=.4;P.err*=.4;P.elt*=.3;P.ert*=.3;P.y*=1.15;},
  fly(P,u,o){const w=TAU*u,h=o.TY+o.TR;P.wing=1;P.fold=0;P.flap=w;P.y=h*(.42-.09*cos(w-.5));P.pitch=.50;P.hp=-.42;P.elr=P.err=-.1;P.tp=-.25+.10*sin(w);for(let i=2;i<4;i++){P.f[i*3+1]=P.y+h*.04;P.f[i*3+2]=-h*.16;P.fr[i]=.8;}}
};
const GDUR={bounce:.42,gallop:.46,stretch:.44,trot:.62,plod:1.25,skip:.46,fly:.42};
/* pseudo-random but repeatable little habits */
const tick=(t,p,s)=>{const k=floor(t/p);return [t/p-k,h3(k,s,7)];};
function blink(t,s){let [u,r]=tick(t,2.9,s);u=(u-.15-r*.6)*2.9;let b=u>0&&u<.17?sin(u/.17*PI):0;if(r>.72){u-=.26;if(u>0&&u<.17)b=max(b,sin(u/.17*PI));}return b;}
function idle(P,t,o,id){const br=sin(t*2.3),z=o.HR/.234;P.bre=.0065*z*(.5+.5*br);P.y=-.004*z*(1-br);P.np=.012*br;const s=IDS_.indexOf(id)+1;P.ul=P.ur=blink(t,s);
  const [a,ra]=tick(t,4.3,s+20);const lk=bump(.10,.22,.62,.75,a)*(ra-.5)*.55;P.hy=lk;P.gx=lk*.55;P.hr=bump(.15,.3,.6,.8,a)*(ra>.7?.22:ra<.2?-.18:0);
  const [e,re]=tick(t,1.9,s+40),fl=e<.16?sin(e/.16*TAU*1.5)*(1-e/.16):0;if(re<.35)P.elp=fl*.30;else if(re>.68)P.erp=fl*.30;
  const wg=o.wag===undefined?1:o.wag;P.ts=t*(wg>.6?8.5:2.2);P.ty=(wg>.6?.34:.30)*wg*(.65+.35*sin(t*.9));P.tp=.05*sin(t*1.3);if(o.pant){P.jaw=o.rest.jaw+.05*sin(t*11)*(.6+.4*sin(t*.7));P.tg=.55+.12*sin(t*11);}else P.jaw=0;P.smile=o.smile||.12;}
const callD=o=>o.roar?o.roar+.30:.95,durOf=(n,o)=>n==='call'?callD(o):ACTS[n]||1;
const ACTS={chew:1.6,gulp:.8,happy:1.35,flex:2.9,call:.95,sit:2.8,sleep:4.2,sniff:1.4,no:1.0,spin:1.1,lick:1.3,shake:.7};
function act(P,n,u,o,t){const h=o.TY+o.TR,R=o.HR;switch(n){
  case'chew':{const k=bump(0,.08,.88,1,u),w=u*ACTS.chew*TAU*2.6,s=sin(w);P.jaw=mix(P.jaw,.14+.24*max(0,s),k);P.chk=.030*R/.234*k*(.5+.5*sin(w*.5));P.hr=.07*sin(w*.5)*k;P.hp+=.05*s*k;P.smile=max(P.smile,.75*k);P.ul=P.ur=max(P.ul,.18*k);P.tg*=1-k;P.gx*=1-k;P.hy*=1-k;P.ts=t*13;P.ty=max(P.ty,.4*(o.wag===undefined?1:o.wag));break;}
  case'gulp':{const k=bump(0,.25,.7,1,u);P.jaw*=1-k;P.tg*=1-k;P.np-=.18*k;P.hp-=.28*k;P.gul=.035*R/.234*sin(PI*clamp((u-.25)/.5,0,1));P.ul=P.ur=max(P.ul,.75*k);P.smile=.5*k;break;}
  case'lick':{const k=bump(0,.15,.85,1,u),w=u*TAU*2.2;P.jaw=.42*k;P.tg=mix(P.tg,.10+.5*max(0,-sin(w)),k);P.tcu=k*(.55+.45*sin(w));P.tgx=.55*k*sin(w*.5);P.hp-=.10*k;P.smile=.7*k;P.hr=.08*sin(w*.5)*k;break;}
  case'happy':{if(o.bird){const k=bump(0,.1,.85,1,u);GAITS.fly(P,u*4,o);P.wing=k;P.y*=.55*k;P.pitch*=k*.4;P.hp*=k*.3;for(let i=0;i<12;i++)P.f[i]*=.55*k;P.fr[2]*=k;P.fr[3]*=k;P.jaw=.6*k;P.smile=.8*k;break;}const w=u*2,q=w-floor(w),k=bump(0,.05,.9,1,u),j=sin(PI*clamp((q-.14)/.72,0,1)),c=q<.14?sin(q/.14*PI):q>.86?sin((q-.86)/.14*PI):0;P.y+=h*.20*j*k;for(let i=0;i<4;i++){P.f[i*3+1]=h*(.20*j)*k;P.f[i*3+2]=(i<2?.10:-.12)*h*j*k;P.fr[i]=.9*j*k;}P.sq=1-.13*c*k+.05*j*k;P.pitch=-.12*sin(TAU*q)*k;P.elr-=.7*j*k;P.err-=.7*j*k;P.elt-=.4*j*k;P.ert-=.4*j*k;P.ts=t*17;P.ty=.6*k;P.tp+=.3*k;P.jaw=mix(P.jaw,.62,k);P.smile=.85*k;P.ul=P.ur=max(P.ul,.45*j*k);P.tg=mix(P.tg,.5,k);break;}
  case'call':{const D=callD(o),s=u*D,a=bump(.02,.20,D-.42,D-.17,s),b=bump(0,.10,.14,.3,s);if(o.roar){P.sr+=.02*sin(s*46)*a;P.bre+=.006*a;}P.hp+=.12*b-.36*a;P.np-=.14*a;P.jaw=max(P.jaw*(1-a),a);P.sp-=.06*a;P.bre+=.012*b;P.y-=h*.02*b;P.tg*=1-a*.5;P.ul=P.ur=max(P.ul,.35*a);P.elp-=.3*a;P.erp-=.3*a;P.hr*=1-a;P.hy*=1-a;P.puff+=.12*a;break;}
  case'sit':{const k=bump(0,.16,.84,1,u);sitP(P,k,o,h);break;}
  case'sleep':{const k=bump(0,.14,.88,1,u);lieP(P,k,o,h,t);break;}
  case'sniff':{const k=bump(0,.2,.82,1,u),w=t*24;P.np+=.50*k;P.hp+=.06*k+.03*sin(w)*k;P.y-=h*.05*k;P.pitch+=.08*k;P.f[2]=P.f[5]=h*.05*k;P.gy=-.25*k;P.hy=.22*sin(u*TAU)*k;P.chk=.006*sin(w)*k;P.jaw*=1-k;P.tg*=1-k;break;}
  case'no':{const k=bump(0,.1,.75,1,u);P.hy=.48*sin(u*TAU*2.5)*k;P.hp+=.08*k;P.ul=P.ur=max(P.ul,.55*k);P.jaw*=1-k;P.tg*=1-k;P.elr-=.25*abs(cos(u*TAU*2.5))*k;P.err-=.25*abs(cos(u*TAU*2.5))*k;P.smile=0;break;}
  case'spin':{const e=ez(clamp(u/.86,0,1));P.spin=e*TAU;const j=bump(0,.12,.80,.95,u);(o.bird?GAITS.fly:GAITS.bounce)(P,o.bird?u*4:u*2.6,o);P.y*=j;P.pitch*=j;P.hp*=j;P.wing*=j;for(let i=0;i<12;i++)P.f[i]*=.55*j;for(let i=0;i<4;i++)P.fr[i]*=j;P.sy=-.32*j;P.hy=.45*j;P.jaw=.5*j;P.ty=.6;P.ts=t*14;P.smile=.8*j;break;}
  case'shake':{const k=bump(0,.12,.6,1,u),w=u*TAU*4.5;P.roll+=.16*sin(w)*k;P.sr=.34*sin(w-.7)*k;P.hr=.42*sin(w+.7)*k;P.puff+=.45*k;P.elr-=.9*k*(.5+.5*sin(w+1));P.err-=.9*k*(.5-.5*sin(w+1));P.ul=P.ur=max(P.ul,.9*k);P.lagx=.8*cos(w)*k;break;}
  case'flex':flexP(P,u*ACTS.flex,o,h,t);break;}}
function sitP(P,k,o,h){if(k<=0)return;if(o.bird){P.y-=(o.J[B.hip][1]-o.TR*.55)*.55*k;P.puff+=.35*k;P.smile=.6*k;P.hr+=.15*k;return;}const a=.62*k;P.pitch-=a;P.y-=(o.J[B.hip][1]-o.TR*1.02)*k*.86;P.z-=o.TL*.06*k;P.f[8]+=o.TL*.30*k;P.f[11]+=o.TL*.30*k;P.f[2]-=o.TL*.05*k;P.f[5]-=o.TL*.05*k;P.sp+=.10*k;P.np+=a*.45;P.hp+=a*.50;P.tp+=a*1.0;P.f[6]+=o.hx*.25*k;P.f[9]-=o.hx*.25*k;P.smile=max(P.smile,.5*k);}
function lieP(P,k,o,h,t){if(k<=0)return;if(o.bird){P.y-=(o.J[B.hip][1]-o.TR*.55)*.70*k+.004*sin(t*1.5)*k;P.puff+=.5*k;P.ul=P.ur=max(P.ul,k);P.hp+=.30*k;P.nup=-o.HR*.14*k;P.hy=.2*k;P.jaw=0;return;}const dy=(o.TY-o.TR*1.0)*.94*k,br=sin(t*1.5);P.y-=dy;P.f[2]+=o.EL*.75*k;P.f[5]+=o.EL*.75*k;P.f[8]+=o.TL*.26*k;P.f[11]+=o.TL*.26*k;P.f[6]+=o.hx*.45*k;P.f[9]-=o.hx*.45*k;P.np+=.78*k;P.hp-=.50*k;P.y+=.004*br*k;P.bre+=.010*(.5+.5*br)*k;P.ul=P.ur=max(P.ul,k);P.jaw*=1-k;P.tg*=1-k;P.ty*=1-k*.9;P.tp-=.4*k;P.hr=.14*k;P.hy=.25*k;P.smile=.4*k;P.gx*=1-k;}
/* the star of the show: up on the hind legs, both arms flexed, chest out, two pumps and a wink */
function flexP(P,s,o,h,t){const D=ACTS.flex,dip=bump(0,.20,.22,.42,s),r=s<.62?back_(clamp((s-.22)/.40,0,1)):1,w=max(0,r)*(1-ez(clamp((s-(D-.45))/.45,0,1))),c=min(1,w),J=o.J,a=(o.rear===undefined?1.04:o.rear)*w;
  P.y-=h*.10*dip;P.pitch=mix(P.pitch,0,c)-a;const L=o.hipUp===undefined?.05:o.hipUp;P.y+=h*L*c;P.z+=(J[B.hl4][2]-J[B.hip][2]+o.TL*.02)*c;P.f[8]+=o.TL*.05*c;P.f[11]+=o.TL*.05*c;P.f[6]+=o.hx*.35*c;P.f[9]-=o.hx*.35*c;P.sp-=.14*c;P.np+=a*.42;P.hp+=a*.56-.04*c;P.nup=(o.nup===undefined?.30:o.nup)*o.HR*c;P.arm=c;P.tp+=a*.95;if(o.bird){P.hr=0;P.y+=h*.03*c;}
  const p=c>.6?(bump(.70,.86,1.02,1.18,s)+bump(1.30,1.46,1.72,1.94,s)*1.1):0;P.pump=p;P.bic=(.012+.034*p)*(o.LR/.075)*c*(.55+.45*(o.mus===undefined?1:o.mus)*min(1.4,o.m0+.35));P.bre=mix(P.bre,.014*o.HR/.234*(1+p*.6),c);P.hr+=.10*sin(s*2.4)*c;P.hy+=.24*sin((s-.6)*2.1)*c;P.jaw=mix(P.jaw,.38,c);P.tg=mix(P.tg,.25,c);P.smile=max(P.smile,.65*c);
  const wk=bump(1.12,1.20,1.42,1.52,s);P.ur=max(P.ur,wk);P.ul*=1-c;P.brow=.05*c;P.elr-=.12*p;P.err-=.12*p;P.ts=t*10;P.ty=.4;P.gx*=1-c;}
/* any pose by name, for pictures: "run@.25" "flex@1.1" (seconds for acts, share of the stride for run) */
function poseAt(F,P,s){const [n,x]=s.split('@'),o=F.o,v=+(x||0);P.reset();P.spin=0;o.rest=o.rest||{};if(n==='rest'){idle(P,.62,o,F.id);P.ul=P.ur=0;P.hy=P.gx=P.hr=0;P.elp=P.erp=0;return P;}if(n==='run'){P.smile=.4;(GAITS[o.gait]||GAITS.gallop)(P,v,o);if(o.pant)P.tg=.8;return P;}idle(P,.62,o,F.id);if(n==='idle'){P.reset();P.spin=0;idle(P,v,o,F.id);return P;}P.ul=P.ur=0;P.hy=P.gx=P.hr=0;act(P,n,v/durOf(n,o),o,v);return P;}
/* where the light cannot reach: under the body and under each paw */
const SHAD={p:new Float32Array(32),a:new Float32Array(32),n:5};
function shadow(F,rig,P,G){const o=F.o,p=SHAD.p,a=SHAD.a,s=G?G.s:1,q=SQ;rig.at(B.mid,F.J[B.mid],q);const lift=clamp(1-(q[1]/s-F.J[B.mid][1])*.6,.35,1.2),yaw=(G?G.yaw:0);const up=P.arm||0;p[0]=q[0];p[1]=q[2];p[2]=o.TW*1.75*s;p[3]=mix(o.TL*.95,o.TW*1.6,up)*s;a[0]=.42*lift;a[1]=yaw;
  for(let i=0;i<4;i++){const b=i<2?BF[i]+3:BH[i-2]+3,w=i<2?o.PW:o.PH;rig.at(b,F.J[b],q);const y=max(0,q[1]-F.J[b][1]*s)/s,k=i+1;p[k*4]=q[0]+sin(yaw)*w*.3*s;p[k*4+1]=q[2]+cos(yaw)*w*.3*s;p[k*4+2]=w*1.7*s;p[k*4+3]=w*1.95*s;a[k*4]=.62*clamp(1-y*4.5,0,1);a[k*4+1]=yaw;}SHAD.n=5;return SHAD;}
const SQ=[0,0,0];
