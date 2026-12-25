/* ---------- recipes ----------
   need + tool  what finds the dish on the pantry table
   steps        m = kind of step (see STEPS); the rest are that step's own settings
   alt          the same moment, done another way: used on every second time, so a dish never plays the same twice running
   plus         an extra step in the Chef's way (opens with a gold medal)
*/
const RECIPES=[
/* ---- Sunny Mornings ---- */
{id:'pancakes',n:'Buttermilk Pancakes',d:1,rw:100,need:['egg','flour','milk'],tool:'pan',who:'grandma',desc:'A fluffy golden stack under a slow swirl of syrup.',steps:[
 {m:'crack',n:2,l:'Crack two eggs'},
 {m:'stir',c:'batter',parts:['flour','egg','milk'],l:'Stir the batter',alt:[{m:'whisk',c:'batter',l:'Whisk the batter'}]},
 {m:'pour',q:'batter',into:'pan',n:3,l:'Pour three pancakes'},
 {m:'fry',f:'pancake',n:3,sides:2,l:'Flip them when golden',alt:[{m:'toss',f:'pancake',n:3,l:'Toss the pancake'}]},
 {m:'top',on:'pancakes',bits:[['butter',1],['berry',4]],l:'Butter and berries',alt:[{m:'pipe',k:'syrup',path:'swirl',on:'pancakes',l:'Swirl the syrup'}]}],
 plus:[{at:5,m:'pipe',k:'syrup',path:'loops',on:'pancakes',l:'Loop the syrup'}]},
{id:'scramble',n:'Sunny Scrambled Eggs',d:1,rw:110,need:['egg','butter'],tool:'pan',who:'grandad',desc:'Soft creamy curds piled on buttered toast.',steps:[
 {m:'crack',n:3,l:'Crack three eggs'},
 {m:'whisk',c:'egg',l:'Whisk until airy'},
 {m:'stir',c:'egg',parts:['egg','butter','chive'],ves:'pan',l:'Fold the soft curds'},
 {m:'spread',s:'butter',on:'toast',l:'Butter the toast',alt:[{m:'fry',f:'toast',n:2,sides:2,l:'Toast the bread'}]},
 {m:'season',s:'chive',on:'eggs',l:'Snow on some chives',alt:[{m:'plate',set:'scramble',l:'Plate it up'}]}],
 plus:[{at:3,m:'slice',f:'tomato',n:4,l:'Slice a tomato for the side'}]},
{id:'berrycakes',n:'Strawberry Pancakes',d:1,rw:120,need:['egg','flour','strawberry'],tool:'pan',who:'claire',desc:'The house favourite: berries inside, berries on top.',steps:[
 {m:'wash',f:'strawberry',n:4,l:'Wash the strawberries'},
 {m:'slice',f:'strawberry',n:4,l:'Slice the strawberries'},
 {m:'stir',c:'batter',parts:['flour','egg','berry'],l:'Fold in the berries'},
 {m:'toss',f:'pancake',n:3,l:'Flick the pancake over',alt:[{m:'fry',f:'pancake',n:4,sides:2,l:'Fry four little ones'}]},
 {m:'pipe',k:'syrup',path:'zigzag',on:'pancakes',l:'Zigzag the syrup',alt:[{m:'pipe',k:'cream',path:'swirl',on:'pancakes',l:'Swirl on the cream'}]},
 {m:'top',on:'pancakes',bits:[['berry',5]],l:'Crown it with berries'}],
 plus:[{at:3,m:'crack',n:2,l:'Two more eggs'}]},
{id:'frenchtoast',n:'French Toast',d:2,rw:130,need:['egg','bread'],tool:'pan',who:'mia',desc:'Thick bread soaked in cinnamon egg, fried until it crackles.',steps:[
 {m:'crack',n:2,l:'Crack two eggs'},
 {m:'whisk',c:'eggwash',l:'Whisk in the cinnamon'},
 {m:'dip',f:'bread',c:'eggwash',n:2,l:'Dunk both slices'},
 {m:'fry',f:'toast',n:2,sides:2,l:'Fry both sides golden'},
 {m:'season',s:'sugar',on:'frenchtoast',l:'Snow on the sugar'},
 {m:'top',on:'frenchtoast',bits:[['blue',5],['berry',2]],l:'Berries on top',alt:[{m:'pipe',k:'syrup',path:'zigzag',on:'frenchtoast',l:'Zigzag the syrup'}]}],
 plus:[{at:4,m:'slice',f:'banana',n:6,l:'Slice a banana'}]},
{id:'porridge',n:'Honey Porridge',d:1,rw:120,need:['oats','milk'],tool:'pot',who:'grandma',desc:'A warm bowl for a cold morning, with a honey smile.',steps:[
 {m:'pour',q:'milk',into:'jug',n:1,l:'Measure the milk'},
 {m:'simmer',q:'milk',end:'cream',ev:[['add','oats'],['stir'],['down'],['stir']],l:'Simmer the oats'},
 {m:'slice',f:'banana',n:6,l:'Slice the banana'},
 {m:'ladle',q:'cream',n:3,l:'Ladle it into bowls'},
 {m:'top',on:'porridge',bits:[['blue',4],['berry',2],['nut',3]],l:'Make it a sunrise',alt:[{m:'pipe',k:'honey',path:'smile',on:'porridge',l:'Draw a honey smile'}]}],
 plus:[{at:3,m:'grate',f:'apple',l:'Grate in some apple'}]},
/* ---- Garden Lunch ---- */
{id:'avotoast',n:'Avocado Toast',d:2,rw:140,need:['avocado','bread'],tool:'board',who:'rose',desc:'Creamy avocado, tomato coins and toasted seeds.',steps:[
 {m:'fry',f:'toast',n:2,sides:2,l:'Toast the bread'},
 {m:'mash',f:'avocado',l:'Mash the avocado'},
 {m:'squeeze',f:'lemon',n:1,l:'A squeeze of lemon'},
 {m:'spread',s:'avo',on:'toast',l:'Spread it thick'},
 {m:'slice',f:'tomato',n:5,l:'Slice the tomato'},
 {m:'top',on:'avotoast',bits:[['chili',3],['seed',5]],l:'Seeds and chili flakes',alt:[{m:'season',s:'seed',on:'avotoast',l:'Shake on the seeds'}]}],
 plus:[{at:5,m:'slice',f:'cuke',n:7,pat:'beat',l:'Cucumber, on the beat'}]},
{id:'salad',n:'Garden Salad',d:2,rw:170,need:['lettuce','cuke','tomato'],tool:'bowl',who:'rose',desc:'Crisp and bright, tossed in honey and lemon.',steps:[
 {m:'wash',f:'lettuce',n:4,l:'Wash the lettuce'},
 {m:'slice',f:'cuke',n:7,l:'Slice the cucumber'},
 {m:'slice',f:'tomato',n:5,l:'Slice the tomato',alt:[{m:'grate',f:'carrot',l:'Grate a carrot'}]},
 {m:'squeeze',f:'lemon',n:2,l:'Squeeze the dressing'},
 {m:'stir',c:'salad',parts:['greens','cuke','tomato'],l:'Toss it all together'},
 {m:'top',on:'salad',bits:[['crouton',5],['seed',3]],l:'Croutons and seeds'}],
 plus:[{at:3,m:'slice',f:'onion',n:5,pat:'dice',l:'Dice an onion'}]},
{id:'grilledcheese',n:'Golden Grilled Cheese',d:2,rw:150,need:['bread','cheese'],tool:'pan',who:'mia',desc:'Crackling crust, molten middle, one clean cut.',steps:[
 {m:'slice',f:'cheese',n:4,l:'Slice the cheese',alt:[{m:'grate',f:'cheese',l:'Grate the cheese'}]},
 {m:'spread',s:'butter',on:'bread',l:'Butter the bread'},
 {m:'stack',items:['bread','cheese','bread'],on:'board',l:'Build the sandwich',alt:[{m:'stack',items:['bread','cheese','tomato','cheese','bread'],on:'board',l:'Build it tall'}]},
 {m:'fry',f:'sandwich',n:1,sides:2,l:'Grill until golden'},
 {m:'slice',f:'sandwich',n:2,l:'Cut it clean'}],
 plus:[{at:3,m:'spread',s:'jam',on:'bread',l:'A thin layer of chutney'}]},
{id:'lemonade',n:'Cloudy Lemonade',d:2,rw:150,need:['lemon','sugar'],tool:'jug',who:'sam',desc:'Sour, sweet, cold. Best on the front step.',steps:[
 {m:'wash',f:'lemon',n:3,l:'Wash the lemons'},
 {m:'squeeze',f:'lemon',n:3,l:'Squeeze every drop'},
 {m:'pour',q:'water',into:'jug',n:1,l:'Add cold water'},
 {m:'stir',c:'lemonade',parts:['sugar','lemon'],l:'Stir until the sugar is gone'},
 {m:'pour',q:'lemonade',into:'glass',n:3,l:'Fill three glasses'},
 {m:'top',on:'lemonade',bits:[['lemon',1],['mint',2]],l:'Lemon and mint',alt:[{m:'slice',f:'lemon',n:5,l:'Slice a lemon for the rim'}]}],
 plus:[{at:3,m:'mash',f:'strawberry',l:'Crush in some strawberries'}]},
{id:'soup',n:'Tomato Soup',d:2,rw:180,need:['tomato','onion'],tool:'pot',who:'grandad',desc:'Slow, red and silky, with a swirl of cream.',steps:[
 {m:'slice',f:'onion',n:5,pat:'dice',l:'Dice the onion'},
 {m:'slice',f:'tomato',n:5,l:'Slice the tomatoes'},
 {m:'simmer',q:'soup',ev:[['add','onion'],['add','tomato'],['stir'],['down'],['season','salt']],l:'Simmer the soup'},
 {m:'blend',c:'soup',l:'Blend it smooth'},
 {m:'ladle',q:'soup',n:3,l:'Fill the bowls'},
 {m:'pipe',k:'cream',path:'swirl',on:'soup',l:'A swirl of cream',alt:[{m:'top',on:'soup',bits:[['crouton',4],['parsley',3]],l:'Croutons and basil'}]}],
 plus:[{at:2,m:'peel',f:'carrot',l:'Peel a sweet carrot'}]},
/* ---- Baking Day ---- */
{id:'cookies',n:'Choc-Chip Cookies',d:2,rw:160,need:['flour','butter','chocolate'],tool:'tray',who:'mia',desc:'Chewy in the middle, crisp at the edge.',steps:[
 {m:'crack',n:1,l:'Crack the egg'},
 {m:'stir',c:'dough',parts:['flour','butter','sugar'],l:'Mix the cookie dough'},
 {m:'shape',f:'cookie',n:4,l:'Roll it into balls',alt:[{m:'roll',shape:'round',l:'Roll the dough flat'}]},
 {m:'top',on:'cookies',bits:[['chip',8]],l:'Press in the chocolate'},
 {m:'bake',f:'cookies',n:6,deg:180,l:'Bake to golden'}],
 plus:[{at:3,m:'slice',f:'chocolate',n:6,pat:'dice',l:'Chop extra chocolate'}]},
{id:'milkshake',n:'Strawberry Milkshake',d:2,rw:150,need:['strawberry','milk'],tool:'blender',who:'claire',desc:'Thick, blushing pink, crowned with cream.',steps:[
 {m:'slice',f:'strawberry',n:4,l:'Slice the strawberries'},
 {m:'pour',q:'milk',into:'blender',n:1,l:'Pour the milk'},
 {m:'blend',c:'smoothie',l:'Blend it smooth'},
 {m:'pour',q:'smoothie',into:'glass',n:3,l:'Fill the glasses'},
 {m:'pipe',k:'cream',path:'swirl',on:'milkshake',l:'Swirl the cream'},
 {m:'top',on:'milkshake',bits:[['cherry',1],['sprinkle',4]],l:'Cherry on top'}],
 plus:[{at:1,m:'wash',f:'strawberry',n:4,l:'Wash the berries'}]},
{id:'cupcakes',n:'Vanilla Cupcakes',d:2,rw:180,need:['flour','egg','sugar'],tool:'tray',who:'claire',desc:'Little cakes with big swirly hats.',steps:[
 {m:'crack',n:2,l:'Crack two eggs'},
 {m:'whisk',c:'batter',l:'Whisk butter and sugar'},
 {m:'pour',q:'batter',into:'cases',n:4,l:'Fill the paper cases'},
 {m:'bake',f:'cupcake',n:4,deg:170,l:'Bake until they rise'},
 {m:'pipe',k:'icing',path:'swirl',on:'cupcake',l:'Pipe a tall swirl',alt:[{m:'pipe',k:'icing',path:'petals',on:'cupcake',l:'Pipe a flower'}]},
 {m:'top',on:'cupcakes',bits:[['sprinkle',5],['heart',1]],l:'Sprinkles!'}],
 plus:[{at:5,m:'pipe',k:'icing',path:'petals',on:'cupcake',l:'And one flower'}]},
{id:'breadrolls',n:'Honey Bread Rolls',d:2,rw:170,need:['flour','honey'],tool:'tray',who:'ben',desc:'Soft, shiny and still warm in the basket.',steps:[
 {m:'stir',c:'dough',parts:['flour','honey','milk'],l:'Bring the dough together'},
 {m:'knead',n:9,l:'Knead it soft'},
 {m:'shape',f:'roll',n:4,l:'Shape the rolls'},
 {m:'spread',s:'egg',on:'rolls',l:'Brush them shiny'},
 {m:'bake',f:'breadroll',n:6,deg:200,l:'Bake until they sing'}],
 plus:[{at:4,m:'season',s:'seed',on:'rolls',l:'Shake on some seeds'}]},
{id:'applepie',n:'Grandma’s Apple Pie',d:3,rw:220,need:['apple','flour'],tool:'tray',who:'grandma',desc:'A lattice of butter pastry over cinnamon apples.',steps:[
 {m:'peel',f:'apple',l:'Peel the apples'},
 {m:'slice',f:'apple',n:6,l:'Slice them thin'},
 {m:'season',s:'cinnamon',on:'apples',l:'Cinnamon all over'},
 {m:'roll',shape:'round',l:'Roll the pastry'},
 {m:'fold',k:'pie',n:1,l:'Fill it and crimp the edge'},
 {m:'spread',s:'egg',on:'pie',l:'Brush the lid'},
 {m:'bake',f:'pie',n:1,deg:190,l:'Bake it golden'}],
 plus:[{at:5,m:'cut',s:'heart',n:4,food:'pastry',l:'Cut pastry hearts'}]},
/* ---- Street Fair ---- */
{id:'burger',n:'Classic Cheeseburger',d:2,rw:170,need:['mince','bun','cheese'],tool:'pan',who:'sam',desc:'Juicy patty, melted cheese, toasted buns.',steps:[
 {m:'slice',f:'tomato',n:5,l:'Slice the tomato'},
 {m:'slice',f:'lettuce',n:4,l:'Shred the lettuce',alt:[{m:'slice',f:'onion',n:5,l:'Slice the onion'}]},
 {m:'shape',f:'patty',n:2,l:'Shape the patties'},
 {m:'season',s:'pepper',on:'patty',l:'Season the patties'},
 {m:'fry',f:'patty',n:2,sides:2,on:'griddle',l:'Grill the patties'},
 {m:'fry',f:'bun',n:2,sides:1,l:'Toast the buns'},
 {m:'stack',items:['bunB','patty','cheese','lettuce','tomato','bunT'],on:'plate',l:'Stack the burger'}],
 plus:[{at:6,m:'pipe',k:'ketchup',path:'zigzag',on:'patty',l:'Sauce, zigzag'}]},
{id:'fruitsalad',n:'Rainbow Fruit Salad',d:2,rw:170,need:['apple','banana','orange'],tool:'bowl',who:'mia',desc:'Every colour in one bowl.',steps:[
 {m:'wash',f:'apple',n:3,l:'Wash the fruit'},
 {m:'peel',f:'orange',l:'Peel the orange'},
 {m:'slice',f:'banana',n:6,l:'Slice the banana'},
 {m:'slice',f:'apple',n:5,pat:'beat',l:'Slice the apple on the beat'},
 {m:'squeeze',f:'orange',n:2,l:'Squeeze some juice'},
 {m:'stir',c:'fruit',parts:['berry','blue','cherry'],l:'Turn it gently'},
 {m:'top',on:'fruitsalad',bits:[['mint',3],['cherry',2]],l:'Mint and cherries'}],
 plus:[{at:4,m:'skewer',order:['strawberry','banana','blueberry','orange'],n:1,l:'One on a stick for Mia'}]},
{id:'kebabs',n:'Rainbow Kebabs',d:2,rw:190,need:['chicken','pepper'],tool:'pan',who:'sam',desc:'Colourful sticks, smoky edges.',steps:[
 {m:'slice',f:'pepper',n:5,l:'Slice the peppers'},
 {m:'slice',f:'onion',n:4,l:'Slice the onion'},
 {m:'skewer',order:['chicken','pepper','onion','chicken','mushroom'],n:2,l:'Load the skewers'},
 {m:'spread',s:'marinade',on:'skewers',l:'Brush on the marinade'},
 {m:'fry',f:'skewer',n:3,sides:2,on:'griddle',l:'Grill and turn'},
 {m:'plate',set:'kebabs',l:'Plate it up'}],
 plus:[{at:5,m:'squeeze',f:'lemon',n:2,l:'Lemon over the top'}]},
{id:'taco',n:'Crunchy Tacos',d:2,rw:200,need:['tortilla','mince'],tool:'pan',who:'claire',desc:'Fold, fill, crunch, repeat.',steps:[
 {m:'slice',f:'onion',n:5,pat:'dice',l:'Dice the onion'},
 {m:'stir',c:'beef',parts:['beef','onion','chili'],ves:'pan',l:'Brown the mince'},
 {m:'mash',f:'avocado',l:'Mash the guacamole'},
 {m:'fry',f:'tortilla',n:3,sides:2,l:'Warm the tortillas'},
 {m:'fold',k:'taco',n:3,l:'Fill and fold'},
 {m:'grate',f:'cheese',l:'A snow of cheese'}],
 plus:[{at:3,m:'slice',f:'tomato',n:5,pat:'beat',l:'Tomato, on the beat'}]},
{id:'pizza',n:'Margherita Pizza',d:3,rw:230,need:['flour','tomato','cheese'],tool:'tray',who:'ben',desc:'Stretchy dough, sweet tomato, bubbling cheese.',steps:[
 {m:'knead',n:10,l:'Knead the dough'},
 {m:'roll',shape:'round',l:'Roll it round'},
 {m:'spread',s:'tomato',on:'pizza',l:'Spread the sauce'},
 {m:'grate',f:'cheese',l:'Grate the cheese'},
 {m:'top',on:'pizza',bits:[['tomato',4],['basil',4]],l:'Tomato and basil',alt:[{m:'top',on:'pizza',bits:[['mushroom',4],['olive',4]],l:'Mushrooms and olives'}]},
 {m:'bake',f:'pizza',n:1,deg:240,l:'Bake it bubbling'},
 {m:'slice',f:'pizza',n:4,pat:'wheel',l:'Cut it into slices'}],
 plus:[{at:4,m:'slice',f:'mushroom',n:5,l:'Slice some mushrooms'}]},
/* ---- The Family Table ---- */
{id:'friedrice',n:'Lucky Fried Rice',d:3,rw:230,need:['rice','egg'],tool:'pan',who:'sam',desc:'Every grain jumps. Every colour shows.',steps:[
 {m:'wash',f:'rice',l:'Rinse the rice clear'},
 {m:'slice',f:'carrot',n:6,pat:'dice',l:'Dice the carrot'},
 {m:'crack',n:2,l:'Crack two eggs'},
 {m:'toss',f:'rice',n:4,l:'Make the rice jump'},
 {m:'season',s:'pepper',on:'friedrice',l:'Season it well'},
 {m:'ladle',q:'rice',n:3,l:'Fill the bowls',alt:[{m:'plate',set:'friedrice',l:'Plate it up'}]}],
 plus:[{at:3,m:'slice',f:'pepper',n:6,pat:'beat',l:'Pepper, on the beat'}]},
{id:'spaghetti',n:'Spaghetti and Meatballs',d:3,rw:240,need:['pasta','tomato','mince'],tool:'pot',who:'grandad',desc:'A mountain of noodles. Bibs recommended.',steps:[
 {m:'slice',f:'onion',n:5,pat:'dice',l:'Dice the onion'},
 {m:'shape',f:'meatball',n:4,l:'Roll the meatballs'},
 {m:'fry',f:'meatball',n:5,sides:2,l:'Brown them all over'},
 {m:'simmer',q:'tomato',ev:[['add','tomato'],['stir'],['season','salt'],['down'],['stir']],l:'Simmer the sauce'},
 {m:'simmer',q:'water',ev:[['season','salt'],['add','pasta'],['stir'],['skim'],['down']],l:'Boil the pasta'},
 {m:'plate',set:'spaghetti',l:'Plate it up'},
 {m:'grate',f:'cheese',l:'Cheese, plenty of it'}],
 plus:[{at:4,m:'stir',c:'tomato',parts:['onion','parsley'],ves:'pot',l:'One slow stir more'}]},
{id:'dumplings',n:'Garden Dumplings',d:3,rw:240,need:['flour','carrot','mushroom'],tool:'pot',who:'rose',desc:'Little parcels, pinched shut by hand.',steps:[
 {m:'grate',f:'carrot',l:'Grate the carrot'},
 {m:'slice',f:'mushroom',n:6,pat:'dice',l:'Chop the mushrooms'},
 {m:'knead',n:9,l:'Knead the dough'},
 {m:'cut',s:'round',n:6,food:'pastry',l:'Cut out the rounds'},
 {m:'fold',k:'dumpling',n:3,l:'Fill, fold and pinch'},
 {m:'fry',f:'dumpling',n:5,sides:2,l:'Fry them crisp',alt:[{m:'simmer',q:'water',ev:[['add','dumpling'],['stir'],['skim'],['down']],l:'Simmer the dumplings'}]},
 {m:'plate',set:'dumplings',l:'Plate them up'}],
 plus:[{at:2,m:'wash',f:'lettuce',n:4,l:'Wash some leaves'}]},
{id:'jollof',n:'Party Jollof Rice',d:3,rw:260,need:['rice','tomato','pepper'],tool:'pot',who:'grandma',desc:'Red, smoky and loud. One pot feeds the street.',steps:[
 {m:'wash',f:'rice',l:'Rinse the rice clear'},
 {m:'slice',f:'pepper',n:6,l:'Slice the peppers'},
 {m:'slice',f:'onion',n:5,pat:'dice',l:'Dice the onion'},
 {m:'blend',c:'tomato',l:'Blend the red sauce'},
 {m:'simmer',q:'tomato',end:'jollof',ev:[['add','onion'],['add','rice'],['stir'],['down'],['season','salt']],l:'Simmer it low'},
 {m:'fry',f:'chicken',n:4,sides:2,l:'Fry the chicken'},
 {m:'plate',set:'jollof',l:'Plate it up'}],
 plus:[{at:6,m:'slice',f:'tomato',n:5,l:'Fresh tomato on the side'}]},
/* ---- Christmas Kitchen ---- */
{id:'gingerbread',n:'Gingerbread Friends',d:2,rw:200,season:'xmas',need:['flour','ginger'],tool:'tray',who:'mia',desc:'Each one gets a face, a name and a scarf.',steps:[
 {m:'stir',c:'ginger',parts:['flour','honey','cinnamon'],l:'Mix the spiced dough'},
 {m:'roll',shape:'wide',l:'Roll it out'},
 {m:'cut',s:'man',n:5,food:'gingerbread',l:'Cut out the friends'},
 {m:'bake',f:'gingerbread',n:5,deg:180,l:'Bake until they smell of Christmas'},
 {m:'pipe',k:'icing',path:'man',on:'gingerbread',l:'Ice the edges'},
 {m:'top',on:'gingerbread',bits:[['button',3],['eye',2]],l:'Buttons and eyes'}],
 plus:[{at:1,m:'knead',n:8,l:'Knead it smooth'}]},
{id:'hotchocolate',n:'Hot Chocolate',d:2,rw:180,season:'xmas',need:['milk','chocolate'],tool:'pot',who:'claire',desc:'Thick enough to hold a marshmallow up.',steps:[
 {m:'slice',f:'chocolate',n:6,pat:'dice',l:'Chop the chocolate'},
 {m:'simmer',q:'milk',end:'chocolate',ev:[['add','chocolate'],['stir'],['down'],['stir']],l:'Melt it slowly'},
 {m:'whisk',c:'chocolate',l:'Whisk it frothy'},
 {m:'pour',q:'chocolate',into:'mug',n:3,l:'Fill the mugs'},
 {m:'pipe',k:'cream',path:'swirl',on:'hotchocolate',l:'Swirl the cream'},
 {m:'top',on:'hotchocolate',bits:[['marsh',5],['chip',3]],l:'Marshmallows!',alt:[{m:'season',s:'cocoa',on:'hotchocolate',l:'Dust with cocoa'}]}],
 plus:[{at:5,m:'grate',f:'chocolate',l:'Grate some on top'}]},
{id:'starbiscuits',n:'Jam Star Biscuits',d:2,rw:210,season:'xmas',need:['flour','butter','jam'],tool:'tray',who:'ben',desc:'Butter stars with a jam window.',steps:[
 {m:'stir',c:'dough',parts:['flour','butter','sugar'],l:'Mix the butter dough'},
 {m:'knead',n:8,l:'Knead it gently'},
 {m:'roll',shape:'wide',l:'Roll it out'},
 {m:'cut',s:'star',n:6,food:'starbiscuit',l:'Cut out the stars'},
 {m:'bake',f:'starbiscuit',n:6,deg:170,l:'Bake them pale gold'},
 {m:'spread',s:'jam',on:'star',l:'Spread the jam'},
 {m:'season',s:'sugar',on:'starbiscuits',l:'Let it snow'}],
 plus:[{at:6,m:'pipe',k:'icing',path:'star',on:'starbiscuit',l:'Ice one more star'}]},
{id:'mincepies',n:'Little Mince Pies',d:3,rw:230,season:'xmas',need:['flour','raisins'],tool:'tray',who:'grandad',desc:'Sweet, spiced fruit under a pastry star.',steps:[
 {m:'stir',c:'mincemeat',parts:['raisin','cherry','cinnamon'],l:'Stir the spiced fruit'},
 {m:'squeeze',f:'orange',n:1,l:'A squeeze of orange'},
 {m:'roll',shape:'wide',l:'Roll the pastry'},
 {m:'cut',s:'star',n:6,food:'pastry',l:'Cut the star lids'},
 {m:'fold',k:'mince',n:4,l:'Fill them and pop on the lids'},
 {m:'bake',f:'mincepie',n:6,deg:200,l:'Bake them golden'},
 {m:'season',s:'sugar',on:'mincepies',l:'Snow on the sugar'}],
 plus:[{at:5,m:'spread',s:'egg',on:'pie',l:'Brush on a shine'}]},
{id:'roast',n:'Christmas Roast',d:3,rw:300,season:'xmas',need:['chicken','potato','carrot'],tool:'tray',who:'grandma',desc:'Everybody’s favourite smell, all day long.',steps:[
 {m:'peel',f:'potato',l:'Peel the potatoes'},
 {m:'slice',f:'carrot',n:6,l:'Cut the carrots'},
 {m:'season',s:'herbs',on:'roast',l:'Herbs all over'},
 {m:'bake',f:'roastchicken',n:1,deg:200,l:'Roast it slowly'},
 {m:'spread',s:'glaze',on:'roast',l:'Brush on the glaze'},
 {m:'simmer',q:'gravy',ev:[['add','onion'],['stir'],['season','salt'],['down'],['skim']],l:'Simmer the gravy'},
 {m:'plate',set:'roast',l:'Plate up the feast'}],
 plus:[{at:2,m:'mash',f:'potato',l:'Mash some potatoes too'}]},
{id:'gingerhouse',n:'Gingerbread House',d:3,rw:320,season:'xmas',after:['gingerbread','starbiscuits'],need:['flour','ginger','sugar'],tool:'tray',who:'claire',desc:'Four walls, one roof, no rules about the sweets.',steps:[
 {m:'roll',shape:'wide',l:'Roll the big sheet'},
 {m:'bake',f:'gingerbread',n:4,deg:180,l:'Bake the walls'},
 {m:'pipe',k:'icing',path:'house',on:'house',l:'Ice the front'},
 {m:'plate',set:'gingerhouse',l:'Put it together'},
 {m:'pipe',k:'icing',path:'scallop',on:'roof',l:'Snow along the roof'},
 {m:'top',on:'gingerhouse',bits:[['button',5],['star',2],['heart',2]],l:'Now the sweets!'},
 {m:'season',s:'sugar',on:'gingerhouse',l:'Let it snow'}],
 plus:[{at:3,m:'cut',s:'tree',n:4,food:'gingerbread',l:'Cut some trees'}]}
];
const R=id=>RECIPES.find(r=>r.id===id);
const chapterOf=id=>CHAPTERS.find(c=>c.dishes.includes(id))||SEASONS.find(s=>s.dishes.includes(id))||null;
const chOpen=c=>c.need!==undefined?medals(1)>=c.need:!!(seasonNow()&&seasonNow().id===c.id);
/* a dish on the map can be cooked when its chapter is open; one found on the pantry table can be cooked any time */
const canCook=r=>{if(r.after&&!r.after.every(d=>mOf(d)))return false;const c=chapterOf(r.id);return !!S.found[r.id]||mOf(r.id)>0||(c&&chOpen(c));};
/* what the pantry may hide: everything in open chapters, the next chapter, and the season */
function reachable(){const out=[];let ahead=1;
  for(const c of CHAPTERS){if(chOpen(c))out.push(...c.dishes);else if(ahead-->0)out.push(...c.dishes);}
  const s=seasonNow();if(s)out.push(...s.dishes);
  return out.map(R).filter(r=>!r.after||r.after.every(d=>mOf(d)));}
/* ---------- the pantry of the day ---------- */
function pantryToday(){const d=dayKey();
  const pool=reachable(),fresh=pool.filter(r=>!mOf(r.id)&&!S.found[r.id]);
  if(S.pantry.d===d&&S.pantry.ing.length&&(S.pantry.left0===0||fresh.length===0||dishesIn(S.pantry).some(r=>!mOf(r.id))))return S.pantry;
  const again=S.pantry.d===d?(S.pantry.no||0)+1:0,rn=rng(d+'|'+again+'|'+(again?medals(1):0)),se=seasonNow();
  /* 3 new dishes if there are any (one of the season first), then old friends */
  let want=[];const add=r=>{if(r&&!want.includes(r))want.push(r);};
  if(se)add(shuf(fresh.filter(r=>r.season===se.id),rn)[0]);
  const open=fresh.filter(r=>{const c=chapterOf(r.id);return c&&chOpen(c)&&!r.season;}),next=fresh.filter(r=>!open.includes(r)&&!r.season);
  shuf(open,rn).slice(0,2).forEach(add);shuf(next,rn).slice(0,1).forEach(add);
  shuf(fresh,rn).slice(0,4).forEach(r=>{if(want.length<4)add(r);});
  const ing=[],tools=[],room=r=>r.need.filter(i=>!ing.includes(i)).length+ing.length<=9&&(tools.includes(r.tool)||tools.length<4);
  const put=r=>{r.need.forEach(i=>{if(!ing.includes(i))ing.push(i);});if(!tools.includes(r.tool))tools.push(r.tool);};
  want.filter(Boolean).forEach(r=>{if(room(r))put(r);});
  shuf(pool,rn).forEach(r=>{if(ing.length<9&&room(r))put(r);});
  shuf(['pan','pot','tray','bowl','board','jug'],rn).forEach(t=>{if(tools.length<4&&!tools.includes(t))tools.push(t);});
  shuf(['egg','flour','milk','tomato','cheese','butter','honey','apple','onion'],rn).forEach(i=>{if(ing.length<8&&!ing.includes(i))ing.push(i);});
  S.pantry={d,no:again,ing:shuf(ing,rn),tools:shuf(tools,rn)};S.pantry.left0=dishesIn(S.pantry).filter(r=>!mOf(r.id)).length;
  return S.pantry;}
const dishesIn=p=>reachable().filter(r=>r.need.every(i=>p.ing.includes(i))&&p.tools.includes(r.tool));
/* what do these things make? -> {r} a dish, {near:r} one thing short, {} nothing */
function combo(ings,tool){const has=a=>a.length===ings.length&&a.every(i=>ings.includes(i));
  const pool=reachable().concat(RECIPES.filter(r=>S.found[r.id]||mOf(r.id)));
  const hit=pool.find(r=>r.tool===tool&&has(r.need));if(hit)return{r:hit};
  const near=pool.find(r=>(!tool||r.tool===tool)&&ings.every(i=>r.need.includes(i))&&(ings.length<r.need.length||!tool));
  return near?{near}:{};}
const todaysDish=()=>{const p=RECIPES.filter(r=>canCook(r));return p.length?p[hash(dayKey()+'dod')%p.length]:RECIPES[0];};
/* ---------- the plan: which steps, in which flavour, this time ---------- */
function planFor(r,o){o=o||{};const n=o.n!==undefined?o.n:playsOf(r.id),chef=!!o.chef,ci=Math.max(0,CHAPTERS.findIndex(c=>c.dishes.includes(r.id)));
  let st=r.steps.map(s=>{if(s.alt&&n%2===1){const a=s.alt[(n>>1)%s.alt.length];return{...a};}const c={...s};delete c.alt;return c;});
  if(chef&&r.plus)r.plus.forEach((p,i)=>{const c={...p};delete c.at;st.splice(Math.min(p.at+i,st.length),0,c);});
  const hard=clamp(ci*.1+(r.season?.15:0)+Math.min(n,5)*.05+(chef?.4:0),0,1);
  st.forEach((c,i)=>{c.hard=hard;c.v=n+i*0;c.chef=chef;
    if(c.m==='slice'&&!c.pat&&n%3===2&&c.n>3)c.pat='beat';
    if(chef&&c.m==='slice'&&c.n)c.n=Math.min(c.n+1,8);});
  return st;}
