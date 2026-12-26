/*PROPS-V1: 3D-rendered scenery. Low things are painted into the ground; tall things are sorted with the crowd, so you walk behind trees.*/
const PROPS={A:/*ATLAS*/{}/*END*/,im:null,ok:false,CS:1,n:0,
  load(){const i=new Image();i.onload=()=>{const go=()=>{this.ok=true;this.im=i;chunkCache.clear();_mapThumbs.clear();if(typeof HOME!=='undefined'){HOME.mk=null;HOME.ui();}};i.decode?i.decode().then(go,go):go();};i.onerror=()=>setTimeout(()=>{if(this.n++<5)this.load();},3000);i.src='assets/looks/scenery.webp';},
  /* draw prop n with its foot at x,y; false = picture not here yet, use the old painter */
  put(g,n,x,y,s,flip){const a=this.A[n];if(!this.ok||!a)return false;const k=.5*s,w=a[2]*k,h=a[3]*k,top=a[5]*k,T=g.canvas._tall;
    g.save();g.fillStyle='rgba(16,26,34,.24)';const sw=Math.min(w,a[6]*k);g.beginPath();g.ellipse(x+sw*.16,y+sw*.03,sw*.56,sw*.24,0,0,6.283);g.fill();g.fillStyle='rgba(16,26,34,.2)';g.beginPath();g.ellipse(x+sw*.06,y,sw*.36,sw*.15,0,0,6.283);g.fill();g.restore();
    if(T&&top>24){const m=g.getTransform(),c=this.CS;T.push({p:n,x:(m.a*x+m.c*y+m.e)/c,y:(m.b*x+m.d*y+m.f)/c,s,f:flip?1:0});return true;}
    this.blit(g,a,x,y,k,flip);return true;},
  blit(g,a,x,y,k,flip){if(flip){g.save();g.translate(x,y);g.scale(-1,1);g.drawImage(this.im,a[0],a[1],a[2],a[3],-a[4]*k,-a[5]*k,a[2]*k,a[3]*k);g.restore();}else g.drawImage(this.im,a[0],a[1],a[2],a[3],x-a[4]*k,y-a[5]*k,a[2]*k,a[3]*k);},
  /* one sorted prop in the live scene; it goes see-through when it would hide you */
  draw(o){const a=this.A[o.p],k=.5*o.s,w=a[2]*k,h=a[5]*k,near=player.y<o.y&&player.y>o.y-h-6&&Math.abs(player.x-o.x)<w*.5+6;o.al=o.al===undefined?1:o.al+((near?.38:1)-o.al)*.14;if(o.al<.99){ctx.globalAlpha=o.al;}this.blit(ctx,a,o.x,o.y,k,o.f);ctx.globalAlpha=1;},
  /* pictures of a map have no crowd to sort with, so bake them */
  bake(ch,g,ox,oy,k){if(!ch.tall)return;g.save();g.scale(k,k);for(const o of ch.tall.slice().sort((a,b)=>a.y-b.y))this.blit(g,this.A[o.p],o.x-ox,o.y-oy,.5*o.s,o.f);g.restore();},
  /* old painter name -> which picture, size, variety from the spot itself */
  tree(g,x,y,s,P){const i=P?TREE_PALS.green.indexOf(P):0,j=P?TREE_PALS.autumn.indexOf(P):-1,v=Math.floor(hash2(x*3.1,y*1.7)*3)%3;return this.put(g,'tree'+v+'_'+(j>=0?'a'+j%4:'g'+Math.max(0,i)%3),x,y+10*s,s*.80,hash2(y,x)<.5);},
  bush(g,x,y,s,P){const i=TREE_PALS.green.indexOf(P),j=TREE_PALS.autumn.indexOf(P);return this.put(g,'bush_'+(j>=0?'a'+j%4:'g'+Math.max(0,i)%3),x,y+7*s,s*.72,hash2(y,x)<.5);},
  rock(g,x,y,s){const t=themeFor().id,p=t==='desert'||t==='jericho'||t==='elah'||t==='coast'?'s':t==='tundra'?'i':t==='ember'?'l':'k';return this.put(g,'rock'+Math.floor(hash2(x*2.3,y*1.9)*3)%3+'_'+p,x,y+7*s,s*.92,hash2(y,x)<.5);},
  two(g,n,x,y,s,k){return this.put(g,n+(hash2(x*1.3,y*2.1)<.5?0:1),x,y,s*k,hash2(y,x)<.5);},
  car(g,x,y,r){const c='bry'[Math.floor(hash2(x*1.1,y*3.3)*3)%3],i=((Math.round(r/.7854)%8)+8)%8;return this.put(g,'car_'+c+i,x,y+14,1,0);}
};
