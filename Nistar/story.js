/* The Road as a story, the companions, the first lesson and the things you earn. Verses: World English Bible. */
'use strict';
const STORY=(()=>{
const WHO={zone:['Asher','A young knight who set out with a worn sword and a song.',0,'Steady start: the first ten notes are easier to catch.'],
sky:['Micah','He carries the Book and asks the best questions.',2,'Lifted: a little life back every fifty in a row.'],
glass:['Selah','Keeper of the cathedral windows. She mends what breaks.',3,'Patient heart: your first miss is covered.'],
night:['Shiloh','The night watchman. He stays awake so others can rest.',4,'Quiet watch: misses hurt a little less.'],
cross:['Levi','He has crossed deep water and remembers who parted it.',6,'Rise again: you get back up with more life.'],
burst:['Judah','Loud, warm, and first to give thanks.',8,'Loud praise: Grace fills a little faster.'],
lamp:['Ezra','Lamp bearer. He reads the road one step ahead.',9,'Lamp light: holds forgive a little more.'],
dnb:['Mira','She hears a dance in every footstep.',10,'Light step: flicks are easier to catch.']};
/* per step: picture, who, [before cards], verse, [after cards], verse */
const SC=[
['zone','zone',['Far off, on a hill, there is a city that never goes dark. Asher has seen its light from his window all his life.','This morning he laces his boots. He does not feel ready, and he goes anyway.'],'Joshua 1:9',['The first mile is behind him. His hands are still shaking, but his feet know the way a little better now.','Someone on the road ahead is singing.'],'Psalm 121:8'],
['sky','sky',['The singer is Micah, sitting on a wall with a book open on his knees. "Look up," he says, before he says hello.','The clouds are parting one layer at a time.'],'Psalm 19:1',['"I ask a lot of questions," Micah admits. "Asking is how I found the road."','He closes the book, hops down, and walks beside Asher.'],'Matthew 7:7'],
['glass','glass',['A cathedral stands across the path, its great window cracked from side to side. Selah kneels below it, sorting coloured pieces.','"Play," she says. "Every true note puts one back."'],'1 Corinthians 13:12',['Light pours through the mended glass. Selah looks at the seams, still visible, and smiles.','"It is stronger where it was joined," she says, and takes up her cloak.'],'Psalm 51:10'],
['night','night',['Night falls early in the valley. Shiloh keeps the watchfire, hood drawn, facing east.','"Sleep if you like," he says. "Or stay and keep me company until morning."'],'Psalm 130:6',['Grey turns to gold along the ridge. Shiloh lets out a long breath.','"Every night I wonder if it will come," he says. "Every time, it does."'],'Psalm 30:5'],
['sky','sky',['A still lake lies flat as a mirror, and the path runs backwards in it. Left is right here.','Micah grins. "Go slowly. Look twice."'],'1 Samuel 16:7',['On the far shore Asher sees his own face in the water: tired, sunburnt, glad.','He is not the boy who left home.'],'Psalm 139:23'],
['cross','cross',['The road ends at the sea. Levi stands at the edge with his staff, watching the waves.','"I have seen this before," he says. "Stand still a moment. Then walk."'],'Exodus 14:14',['The water stands on either side and the ground is firm. Halfway over, the sky fills with morning.','"Third day," says Levi quietly. "It changes everything."'],'Luke 24:6'],
['night','night',['Fog swallows the path. Each light ahead fades just before you reach it.','Shiloh takes the lead. "You saw where it was," he says. "Trust that."'],'2 Corinthians 5:7',['The fog thins and they are all still together. Nobody is sure how.','Selah laughs first, and then everyone does.'],'Isaiah 41:10'],
['burst','burst',['A mountain glows ahead, and up it runs Judah, shouting for joy before he reaches the top.','"Come on!" he calls. "You cannot whisper this one."'],'Psalm 150:6',['They reach the summit hoarse and happy. From here the city is close enough to count its towers.','Judah has already started another song.'],'Psalm 100:2'],
['lamp','lamp',['The last valley is dark and narrow. Ezra waits at its mouth with a small lamp.','"It will not show you the whole way," he says. "It shows you the next step, and that is enough."'],'Psalm 119:105',['Step by step the valley ends. Ezra turns the wick down; he does not need it here.','"Keep it," he says, and places the lamp in Asher\'s hands.'],'John 8:12'],
['dnb','dnb',['A village is throwing a feast, and Mira is dancing on the fountain steps. She pulls Micah in before he can object.','"Nobody walks past a party," she says.'],'Psalm 98:4',['When the drums stop, Mira shoulders her pack. "I have always wanted to see the city," she says.','Now there are eight on the road.'],'Nehemiah 8:10'],
['glass','glass',['The gate is narrow, and Selah\'s window stands above it. It will only open to a steady hand.','Seven friends stand behind you. "Take your time," says Ezra.'],'Matthew 7:14',['The gate swings wide. It turns out there was room for all of them, one at a time.','Nobody is left outside.'],'Philippians 4:13'],
['zone','zone',['One hill remains. Asher looks back down the long road, then at the faces beside him.','"Together," he says, and they climb.'],'Philippians 3:14',['The gates are already open. Someone has been watching the road for them the whole time.','Asher came looking for a city, and found he had been walked home.'],'Revelation 21:5']];
const VERSES={"Joshua 1:9":"Be strong and courageous. Don’t be afraid. Don’t be dismayed, for Yahweh your God is with you wherever you go.","Psalm 121:8":"Yahweh will keep your going out and your coming in, from this time forward, and forever more.","Psalm 19:1":"The heavens declare the glory of God. The expanse shows his handiwork.","Matthew 7:7":"Ask, and it will be given you. Seek, and you will find. Knock, and it will be opened for you.","1 Corinthians 13:12":"For now we see in a mirror, dimly, but then face to face.","Psalm 51:10":"Create in me a clean heart, O God. Renew a right spirit within me.","Psalm 130:6":"My soul longs for the Lord more than watchmen long for the morning, more than watchmen for the morning.","Psalm 30:5":"Weeping may stay for the night, but joy comes in the morning.","1 Samuel 16:7":"For man looks at the outward appearance, but Yahweh looks at the heart.","Psalm 139:23":"Search me, God, and know my heart. Try me, and know my thoughts.","Exodus 14:14":"Yahweh will fight for you, and you shall be still.","Luke 24:6":"He isn’t here, but is risen.","2 Corinthians 5:7":"For we walk by faith, not by sight.","Isaiah 41:10":"Don’t you be afraid, for I am with you. Don’t be dismayed, for I am your God.","Psalm 150:6":"Let everything that has breath praise Yah! Praise Yah!","Psalm 100:2":"Serve Yahweh with gladness. Come before his presence with singing.","Psalm 119:105":"Your word is a lamp to my feet, and a light for my path.","John 8:12":"I am the light of the world. He who follows me will not walk in the darkness, but will have the light of life.","Psalm 98:4":"Make a joyful noise to Yahweh, all the earth! Burst out and sing for joy, yes, sing praises!","Nehemiah 8:10":"Don’t be grieved, for the joy of Yahweh is your strength.","Matthew 7:14":"How narrow is the gate, and restricted is the way that leads to life!","Philippians 4:13":"I can do all things through Christ, who strengthens me.","Philippians 3:14":"I press on toward the goal for the prize of the high calling of God in Christ Jesus.","Revelation 21:5":"Behold, I am making all things new."};
const NOTE=[['Glass','Where you begin.',null],['Gold','Finish five different songs.',s=>s.songs>=5],['Rose','Get a Full Combo.',s=>s.fc>0],['Emerald','Reach step 6 of the Road.',s=>SV.road>=6]];
const ROADS=[['Night glass','Where you begin.',null],['Golden way','Reach step 4 of the Road.',s=>SV.road>=4],['Sea of glass','Play the daily song on 3 days.',s=>(SV.light||0)>=3],['Stained glass','Reach rank S on any song.',s=>s.s>0]];
const stats=()=>{let songs=0,fc=0,s=0;for(const id in SV.best){const o=SV.best[id];let any=0;for(const d in o){if(!o[d])continue;any=1;if(o[d].fc)fc++;if(o[d].a>=.94)s++;}songs+=any;}return {songs,fc,s};};
const open=(list,i)=>i===0||list[i][2](stats());
const have=k=>SV.road>=WHO[k][2];
/* ---- story cards ---- */
let cards=[],ci=0,done=null;
function card(){const c=cards[ci],e=$('#story');e.querySelector('.pic').style.backgroundImage='url(art/s_'+c.k+'_'+c.ab+'.webp)';const f=e.querySelector('.fig');f.src='art/p_'+c.who+'.webp';
 $('#sN').textContent=c.title;$('#sT').textContent=c.text;const v=$('#sV');v.innerHTML=c.verse?esc('"'+VERSES[c.verse]+'"')+'<br><small>'+c.verse+'</small>':'';$('#sGo').textContent=ci<cards.length-1?'NEXT':c.go;const t=e.querySelector('.txt');t.classList.remove('in');void t.offsetWidth;t.classList.add('in');}
function scene(i,after,then){const s=SC[i],t=s[after?4:2],v=s[after?5:3];cards=t.map((text,j)=>({k:s[0],ab:after?'b':'a',who:j&&!after?'zone':s[1],title:ROAD[i][1],text,verse:j===t.length-1?v:null,go:after?'CONTINUE':'PLAY'}));
 if(after){const u=Object.keys(WHO).find(k=>WHO[k][2]===i+1);if(u)cards.push({k:u,ab:'b',who:u,title:WHO[u][0]+' walks with you',text:WHO[u][1]+' '+WHO[u][3]+' Choose your companion on the Road.',verse:null,go:'CONTINUE'});}
 ci=0;done=then;card();UI.open('story');}
function next(){AU.sfx('tick');if(++ci<cards.length){card();return;}end();}
function end(){UI.open('story',false);const d=done;done=null;if(d)d();}
/* ---- the painted path ---- */
const STEP=148;
function paint(cv,w,h,pts){const d=Math.min(2,devicePixelRatio||1);cv.width=w*d;cv.height=h*d;cv.style.width=w+'px';cv.style.height=h+'px';const g=cv.getContext('2d');g.scale(d,d);
 let seed=5;const r=()=>(seed=(seed*16807)%2147483647)/2147483647;
 /* washes of colour for each land */
 pts.forEach((p,i)=>{const c=['255,214,140','140,196,255','120,150,255','190,130,255','140,220,255','90,220,200','170,140,255','255,160,80','255,110,110','200,150,255','110,170,255','255,224,150'][i],q=g.createRadialGradient(p[0],p[1],0,p[0],p[1],170);q.addColorStop(0,'rgba('+c+',.34)');q.addColorStop(1,'rgba('+c+',0)');g.fillStyle=q;g.fillRect(p[0]-170,p[1]-170,340,340);});
 const path=()=>{g.beginPath();g.moveTo(w/2,h+20);let a=[w/2,h+20];for(const p of pts){const my=(a[1]+p[1])/2;g.bezierCurveTo(a[0],my,p[0],my,p[0],p[1]);a=p;}g.bezierCurveTo(a[0],a[1]-60,w/2,a[1]-70,w/2,30);};
 g.lineCap='round';g.lineJoin='round';for(const [lw,col] of [[52,'rgba(255,220,140,.10)'],[36,'rgba(12,16,52,.55)'],[30,'rgba(190,150,80,.85)'],[23,'rgba(246,222,160,.92)']]){path();g.lineWidth=lw;g.strokeStyle=col;g.stroke();}
 /* cobbles and brush marks */
 g.setLineDash([9,8]);for(const [off,col] of [[0,'rgba(150,108,50,.55)'],[6,'rgba(255,250,220,.75)']]){g.save();g.translate(off-3,0);path();g.lineWidth=off?3:12;g.strokeStyle=col;g.stroke();g.restore();}g.setLineDash([]);
 for(let i=0;i<w*h/1500;i++){const x=r()*w,y=r()*h,s=r();g.fillStyle='rgba(255,250,230,'+(.15+s*.5)+')';g.beginPath();g.arc(x,y,.5+s*s*1.8,0,7);g.fill();}
 /* little pines beside the way */
 for(const p of pts)for(let i=0;i<4;i++){const x=p[0]<w/2?w-12-r()*w*.2:12+r()*w*.2,y=p[1]+34+r()*44,k=8+r()*9;for(let j=0;j<3;j++){const yy=y-k*.55*j,ww=k*(.62-.13*j);g.beginPath();g.moveTo(x-ww,yy);g.lineTo(x,yy-k*.9);g.lineTo(x+ww,yy);g.closePath();g.fillStyle=j%2?'rgba(24,56,84,.9)':'rgba(18,42,70,.9)';g.fill();g.strokeStyle='rgba(170,220,235,.28)';g.lineWidth=1;g.stroke();}}
 /* the city on the hill */
 const cx=w/2,cy=58,q=g.createRadialGradient(cx,cy-12,2,cx,cy-12,110);q.addColorStop(0,'rgba(255,244,200,.95)');q.addColorStop(1,'rgba(255,220,140,0)');g.fillStyle=q;g.fillRect(cx-120,0,240,170);g.fillStyle='#fff3cc';for(const [dx,hh,ww] of [[-44,22,12],[-28,36,13],[-11,52,16],[10,40,14],[28,30,13],[43,18,11]]){g.fillRect(cx+dx-ww/2,cy-hh,ww,hh);g.beginPath();g.moveTo(cx+dx-ww/2,cy-hh);g.lineTo(cx+dx,cy-hh-14);g.lineTo(cx+dx+ww/2,cy-hh);g.fill();}g.fillRect(cx-60,cy-6,120,8);}
function map(){const J=$('#jl'),w=Math.min(560,J.clientWidth-8),h=ROAD.length*STEP+190,pts=ROAD.map((_,i)=>[w/2+(i%2?1:-1)*w*.27,h-90-i*STEP]);
 J.innerHTML='<div id="map" style="width:'+w+'px;height:'+h+'px"><canvas></canvas></div>';const M=$('#map');paint(M.firstChild,w,h,pts);
 ROAD.forEach((r,i)=>{const d=SV.road>i,now=SV.road===i,b=document.createElement('button'),left=!(i%2);b.className='st '+(d?'done':now?'now':'lock')+(left?' l':' r');b.dataset.i=i;b.style.top=pts[i][1]+'px';b.style.left=pts[i][0]+'px';
  b.innerHTML='<img src="art/c_'+SC[i][0].replace(/^/,'')+'.webp" alt=""><span><h3>'+esc(r[1])+'</h3><p>'+esc(d?'Done. Tap to walk it again.':now?r[2]:'Finish the step before this one.')+'</p></span>';M.appendChild(b);
  b.onclick=()=>{AU.on();if(i>SV.road){UI.toast('Finish the step before this one.');return;}AU.sfx('tick');scene(i,false,()=>UI.walk(i));};});
 const n=M.querySelector('.st[data-i="'+Math.min(SV.road,ROAD.length-1)+'"]');J.scrollTop=Math.max(0,n.offsetTop-J.clientHeight*.55);
 const c=SV.who&&have(SV.who)?SV.who:null;$('#jW').innerHTML='<img src="art/c_'+(c||'zone')+'.webp" alt=""><span>'+(c?WHO[c][0]:'Companions')+'</span>';}
/* ---- companions and skins ---- */
function who(){const L=$('#whoL'),cur=SV.who&&have(SV.who)?SV.who:'';const row=(k,img,name,line,help,ok,on)=>'<button class="who'+(on?' on':'')+(ok?'':' lock')+'" data-k="'+k+'"><img src="art/c_'+img+'.webp" alt=""><span><h3>'+name+'</h3><p>'+line+'</p>'+(help?'<p class="h">'+help+'</p>':'')+'</span></button>';
 L.innerHTML=row('','sky','Each song\'s own','Every song keeps its own singer. No extra help.','',true,!cur)+Object.keys(WHO).map(k=>{const w=WHO[k],ok=have(k);return row(k,k,ok?w[0]:'Not met yet',ok?w[1]:'Finish step '+w[2]+' of the Road.',ok?w[3]:'',ok,cur===k);}).join('');
 for(const b of L.children)b.onclick=()=>{const k=b.dataset.k;if(k&&!have(k))return;SV.who=k||null;save();AU.sfx('tick');who();if(UI.screen==='journey')map();};UI.open('who');}
function wear(){const row=(list,key,i)=>{const ok=open(list,i),on=(SV[key]||0)===i;return '<button class="skin'+(on?' on':'')+(ok?'':' lock')+'" data-k="'+key+'" data-i="'+i+'"><i class="sw_'+key+i+'"></i><b>'+list[i][0]+'</b><small>'+(ok?on?'Using':'Tap to use':list[i][1])+'</small></button>';};
 $('#wearN').innerHTML=NOTE.map((_,i)=>row(NOTE,'note_skin',i)).join('');$('#wearR').innerHTML=ROADS.map((_,i)=>row(ROADS,'road_skin',i)).join('');
 for(const b of $$('#wear .skin'))b.onclick=()=>{const k=b.dataset.k,i=+b.dataset.i,list=k==='note_skin'?NOTE:ROADS;if(!open(list,i)){UI.toast(list[i][1]);return;}SV[k]=i;save();AU.sfx('tick');if(k==='note_skin')UI.atlas();wear();};UI.open('wear');}
/* what you own right now, to notice new things after a song */
const owned=()=>NOTE.map((_,i)=>open(NOTE,i)?NOTE[i][0]+' notes':0).concat(ROADS.map((_,i)=>open(ROADS,i)?ROADS[i][0]+' road':0)).filter(Boolean);
function nextGoal(){const s=stats();if(s.songs<5)return 'Gold notes: finish '+(5-s.songs)+' more different '+(5-s.songs===1?'song.':'songs.');for(const [l,n] of [[NOTE,' notes'],[ROADS,' road']])for(let i=1;i<4;i++)if(!open(l,i))return l[i][0]+n+': '+l[i][1].charAt(0).toLowerCase()+l[i][1].slice(1);return 'Every skin is yours. Try a harder chart.';}
return {WHO,SC,VERSES,scene,next,end,map,who,wear,have,owned,nextGoal};})();

/* ---- the first lesson: forty seconds on the intro of your first song, and nobody can fail it ---- */
const LESSON={then:null,i:-1,
 /* notes are placed on the song's own beats; this is separate from the measured charts */
 chart(s){const B=s.beats,k=s.bpm>160?2:1,at=b=>B[Math.min(B.length-1,b)],len=(a,n)=>at(a+n)-at(a),out=[],add=(b,l,ty,d,path)=>out.push([at(b),l,ty,d||0,0,path]);
  const m=k===2?1.25:1,x=b=>Math.round(b*m);
  for(const [b,l] of [[8,1],[12,2],[16,1],[18,2],[20,0],[22,3]])add(x(b),l,0);
  add(x(28),1,1,len(x(28),4));add(x(36),2,1,len(x(36),4));
  for(const [b,l] of [[44,1],[48,2],[52,1]])add(x(b),l,2);
  add(x(58),0,3,len(x(58),8),[[0,0],[len(x(58),4),2],[len(x(58),8),2]]);add(x(70),3,3,len(x(70),8),[[0,3],[len(x(70),4),1],[len(x(70),8),1]]);
  add(x(82),1,0);add(x(84),2,0);add(x(86),1,2);add(x(88),2,0);
  this.marks=[[0,'Watch the light come down the road.'],[at(x(6))-.6,'TAP when it meets the line.'],[at(x(24)),'PRESS AND HOLD until the beam ends.'],[at(x(40)),'FLICK: touch it and swipe up.'],[at(x(54)),'FOLLOW THE LIGHT with your finger.'],[at(x(80)),'All together now.'],[at(x(89)),'Well done. You are ready.']];return out;},
 start(then){this.then=then;this.i=-1;$('#coach').classList.add('on');},
 step(T,G){let i=this.i;while(i+1<this.marks.length&&T>=this.marks[i+1][0])i++;if(i!==this.i){this.i=i;const e=$('#coachT');e.textContent=this.marks[i][1];e.classList.remove('in');void e.offsetWidth;e.classList.add('in');G.life=1000;}},
 stop(){$('#coach').classList.remove('on');},
 done(){const f=this.then;this.then=null;this.stop();SV.lesson=1;save();if(f)f();}};
