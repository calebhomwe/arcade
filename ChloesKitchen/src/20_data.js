/* ---------- data: what a step is called, who lives here, what there is to find ---------- */
/* v verb · t how, in a few words · i icon · T seconds a calm player needs (the limit is longer) */
const STEPS={
 slice:{v:'Slice',t:'Swipe through the marks',i:'slice',T:10},
 peel:{v:'Peel',t:'Long strokes, end to end',i:'peel',T:12},
 grate:{v:'Grate',t:'Rub up and down the grater',i:'grate',T:10},
 wash:{v:'Wash',t:'Rub until it sparkles',i:'wash',T:11},
 crack:{v:'Crack',t:'Tap, tap, then pull apart',i:'crack',T:11},
 squeeze:{v:'Squeeze',t:'Press and twist left and right',i:'squeeze',T:12},
 mash:{v:'Mash',t:'Press every lump flat',i:'mash',T:10},
 stir:{v:'Stir',t:'Round and round, everywhere',i:'mix',T:11},
 whisk:{v:'Whisk',t:'Stay with the glowing spot',i:'whisk',T:11},
 blend:{v:'Blend',t:'Hold and let go, keep it in the green',i:'blend',T:10},
 knead:{v:'Knead',t:'Press the glow, fold with the arrow',i:'knead',T:12},
 shape:{v:'Shape',t:'Rub in little circles',i:'shape',T:12},
 roll:{v:'Roll out',t:'Push the pin until it fills the line',i:'roll',T:11},
 cut:{v:'Cut out',t:'Press the cutter on each shape',i:'cut',T:11},
 fold:{v:'Fill and fold',t:'Hold to fill, fold over, pinch along',i:'fold',T:15},
 skewer:{v:'Skewer',t:'Slide them on in the right order',i:'skewer',T:13},
 dip:{v:'Dip',t:'Dunk it, wait, lift it out',i:'dip',T:12},
 pour:{v:'Pour',t:'Hold, and let go at the line',i:'pour',T:11},
 ladle:{v:'Ladle',t:'Scoop, carry it level, tip',i:'ladle',T:14},
 fry:{v:'Fry',t:'Tap each one when it turns golden',i:'fry',T:16},
 toss:{v:'Flip',t:'Flick it up, then catch it',i:'flip',T:14},
 simmer:{v:'Simmer',t:'Do what the bar shows, when it glows',i:'pot',T:18},
 bake:{v:'Bake',t:'Turn the dial, then watch the colour',i:'bake',T:15},
 season:{v:'Season',t:'Shake it evenly all over',i:'shake',T:9},
 spread:{v:'Spread',t:'Cover it right to the edge',i:'spread',T:10},
 pipe:{v:'Pipe',t:'Follow the line, nice and steady',i:'pipe',T:11},
 top:{v:'Decorate',t:'Pop each one in its place',i:'decor',T:9},
 stack:{v:'Stack',t:'Drag it over and drop it straight',i:'stack',T:13},
 plate:{v:'Plate up',t:'Drag each part to its place',i:'serve',T:12}
};
/* what the helper says the first time */
const TIPS={slice:'Follow the dots, chef!',peel:'One long ribbon each!',grate:'All the way up, all the way down.',wash:'Get the mud off!',crack:'Gently on the pink ring.',squeeze:'Left, right, left, right!',mash:'Squash the big ones!',
 stir:'Around the whole bowl.',whisk:'Chase the glow!',blend:'Little presses work best.',knead:'Feel the beat!',shape:'Tiny circles, like this.',roll:'Up and down, side to side.',cut:'Press right on the shape.',fold:'Hold to fill, then fold!',
 skewer:'Look at the card on top.',dip:'Count to one, then lift.',pour:'Stop right at the line!',ladle:'Slowly does it.',fry:'Wait for the golden ring!',toss:'Flick straight up!',simmer:'Watch the bar!',bake:'I love this smell.',
 season:'A little everywhere.',spread:'Right to the edge!',pipe:'Slow hands, pretty lines.',top:'That is the best part!',stack:'Let go above the plate.',plate:'Make it pretty!'};
const INGR={egg:'Eggs',flour:'Flour',milk:'Milk',butter:'Butter',strawberry:'Strawberries',bread:'Bread',oats:'Oats',avocado:'Avocado',
 lettuce:'Lettuce',cuke:'Cucumber',tomato:'Tomatoes',onion:'Onion',cheese:'Cheese',lemon:'Lemons',sugar:'Sugar',chocolate:'Chocolate',
 apple:'Apples',honey:'Honey',mince:'Mince',bun:'Buns',chicken:'Chicken',pepper:'Pepper',tortilla:'Tortillas',banana:'Banana',orange:'Orange',
 pasta:'Pasta',carrot:'Carrots',mushroom:'Mushrooms',rice:'Rice',ginger:'Ginger',raisins:'Raisins',potato:'Potatoes',cinnamon:'Cinnamon',jam:'Jam'};
const TOOLS={pan:'Frying pan',pot:'Pot',tray:'Oven tray',bowl:'Bowl',blender:'Blender',board:'Chopping board',jug:'Jug'};
const PEOPLE={
 grandma:{n:'Grandma',who:'loves a breakfast tray',say:['Made with love, I can taste it.','Warm and lovely, just like you.','Oh, {n}. That tastes like home.']},
 grandad:{n:'Grandad',who:'always asks for seconds',say:['That hits the spot, little chef.','Now that is a proper plate.','I will remember this one for a long time.']},
 claire:{n:'Claire',who:'Chloe’s big sister, always the first taster',say:['You did it! Can I have the big one?','Yum! Will you teach me that?','Best. One. Ever. High five, {n}!']},
 rose:{n:'Miss Rose',who:'grows the flowers on the corner',say:['How kind of you to think of me.','It is as pretty as a bouquet.','I would put this in my window!']},
 sam:{n:'Sam',who:'brings the post, rain or shine',say:['Just what I needed on my round.','That will carry me up the hill!','First class delivery, {n}!']},
 mia:{n:'Mia',who:'lives next door',say:['Can we eat it on the step?','Mmm! Save some for later? No chance.','Will you make it for my birthday?']},
 ben:{n:'Ben',who:'the baker down the road',say:['A baker is happy when somebody else cooks.','Good colour, good smell, good job.','You will have my shop one day!']}
};
const CHAPTERS=[
 {id:'morning',n:'Sunny Mornings',t:'Breakfast at home',i:'world.home',need:0,c:'#ff8a5c',dishes:['pancakes','scramble','berrycakes','frenchtoast','porridge']},
 {id:'garden',n:'Garden Lunch',t:'Fresh from the back garden',i:'world.cafe',need:3,c:'#5fae4b',dishes:['avotoast','salad','grilledcheese','lemonade','soup']},
 {id:'baking',n:'Baking Day',t:'Flour on every nose',i:'world.bakery',need:7,c:'#e0619a',dishes:['cookies','milkshake','cupcakes','breadrolls','applepie']},
 {id:'fair',n:'Street Fair',t:'Hot, quick and smiling',i:'world.burger',need:11,c:'#e8932c',dishes:['burger','fruitsalad','kebabs','taco','pizza']},
 {id:'family',n:'The Family Table',t:'Sunday, everybody comes',i:'world.grand',need:15,c:'#8a63d2',dishes:['friedrice','spaghetti','dumplings','jollof']}
];
/* seasons are switched on by the date: from and to are month*100+day */
const SEASONS=[
 {id:'xmas',n:'Christmas Kitchen',t:'Only while the lights are up',i:'gift',from:1201,to:106,c:'#c8413b',back:'December',music:'xmas',
  dishes:['gingerbread','hotchocolate','starbiscuits','mincepies','roast','gingerhouse']}
];
const seasonNow=()=>{const d=today(),k=(d.getMonth()+1)*100+d.getDate();return SEASONS.find(s=>s.from<=s.to?(k>=s.from&&k<=s.to):(k>=s.from||k<=s.to))||null;};
const MENUS=[
 {id:'bed',n:'Breakfast in bed',d:['pancakes','scramble','porridge'],who:'grandma',rw:150,gift:['hat','bandana']},
 {id:'picnic',n:'The church picnic',d:['salad','lemonade','avotoast'],who:'rose',rw:200,gift:['decor','plant'],scene:'picnic'},
 {id:'sale',n:'The bake sale',d:['cookies','cupcakes','breadrolls'],who:'ben',rw:250,gift:['hat','berryhat']},
 {id:'stall',n:'A stall at the fair',d:['burger','kebabs','milkshake'],who:'sam',rw:300,gift:['hat','party']},
 {id:'sunday',n:'Sunday lunch',d:['jollof','spaghetti','applepie'],who:'grandad',rw:400,gift:['outfit','rainbow']},
 {id:'xmas',n:'Christmas dinner',d:['roast','mincepies','hotchocolate'],who:'claire',rw:350,gift:['outfit','xmas'],season:'xmas'}
];
const GRACES=['Thank you, Lord, for this food and for the hands that share it. Amen.',
 'For what we are about to share, we are thankful. Amen.',
 'Bless this food, bless this table, and everyone around it. Amen.'];
const THEMES=[{id:'strawberry',n:'Strawberry',c:'#ff4f7b',cost:0},{id:'vanilla',n:'Vanilla',c:'#e59a1c',cost:300},
 {id:'pistachio',n:'Pistachio',c:'#58a83a',cost:400},{id:'lavender',n:'Lavender',c:'#8f5bd6',cost:500},{id:'chocolate',n:'Chocolate',c:'#a4632f',cost:600}];
const OUTFITS=[{id:'strawberry',n:'Strawberry pink',cost:0},{id:'ocean',n:'Ocean blue',cost:0},{id:'vanilla',n:'Vanilla',cost:250},{id:'mint',n:'Mint',cost:350},{id:'lavender',n:'Lavender',cost:450},
 {id:'denim',n:'Denim',cost:550},{id:'cocoa',n:'Cocoa',cost:650},{id:'rainbow',n:'Rainbow',cost:0,menu:'sunday'},{id:'xmas',n:'Christmas knit',cost:0,menu:'xmas'}];
const HATS=[{id:'chef',n:'Chef hat',cost:0},{id:'none',n:'No hat',cost:0},{id:'bow',n:'Bow',cost:200},{id:'beret',n:'Beret',cost:400},
 {id:'santa',n:'Christmas hat',cost:300,season:'xmas'},{id:'bandana',n:'Bandana',cost:0,menu:'bed'},{id:'berryhat',n:'Strawberry hat',cost:0,menu:'sale'},{id:'party',n:'Party hat',cost:0,menu:'stall'}];
const DEC=[{id:'curtain',n:'Café curtains',cost:400,d:'Soft drapes around the window'},{id:'runner',n:'Striped runner',cost:500,d:'Woven cloth along the counter'},
 {id:'lamp',n:'Pendant lamp',cost:700,d:'A warm pool of light'},{id:'cat',n:'Mochi the cat',cost:900,d:'Sleeps on the shelf, likes milk'},
 {id:'plant',n:'Herb pot',cost:0,menu:'picnic',d:'Basil from Miss Rose'}];
const UPG=[{id:'knife',n:'Chef’s knife',cost:600,d:'Wider marks when you slice, peel and cut out'},{id:'pan',n:'Copper pan',cost:750,d:'Food stays golden for longer'},
 {id:'blender',n:'Strong mixer',cost:900,d:'Stirring and blending go quicker'},{id:'oven',n:'Even oven',cost:1100,d:'Baking stays golden for longer'}];
/* small goals; the reward has to be picked up */
const MILE=[{id:'first',n:'First dish',i:'serve',d:'Finish your first dish',rw:50,t:()=>S.st.meals,g:1},
 {id:'p10',n:'Ten gold steps',i:'medal.gold',d:'Do ten steps perfectly',rw:80,t:()=>S.st.perfect,g:10},
 {id:'five',n:'Five in the book',i:'book',d:'Earn a medal for five dishes',rw:120,t:()=>medals(1),g:5},
 {id:'g3',n:'Golden three',i:'medal.gold',d:'Gold for three dishes',rw:150,t:()=>medals(3),g:3},
 {id:'skill12',n:'Busy hands',i:'skills',d:'Try twelve kinds of step',rw:150,t:()=>Object.keys(S.skill).length,g:12},
 {id:'give7',n:'Good neighbour',i:'heart',d:'Give food to all seven people',rw:180,t:()=>Object.keys(PEOPLE).filter(k=>S.loyal[k]>0).length,g:7},
 {id:'pair',n:'Two chefs',i:'two',d:'Finish a dish together',rw:100,t:()=>S.st.pair,g:1},
 {id:'cat',n:'Hello, Mochi',i:'cat',d:'Bring the cat home',rw:75,t:()=>S.own.cat?1:0,g:1},
 {id:'g10',n:'Golden ten',i:'trophy',d:'Gold for ten dishes',rw:300,t:()=>medals(3),g:10},
 {id:'all',n:'The whole book',i:'crown',d:'Earn a medal for twenty dishes',rw:400,t:()=>medals(1),g:20}];
const WORDS={3:['Perfect!','Beautiful!','Spot on!','Wonderful!','A real chef!'],2:['Lovely!','Nicely done!','Very good!','That looks tasty!'],1:['Good try!','That will do nicely!','Getting there!','Still delicious!']};
