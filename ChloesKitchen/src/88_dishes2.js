/* ---------- six more dishes, made with the steps that had little to do ---------- */
RECIPES.push(
{id:'smoothiebowl',n:'Berry Banana Bowl',d:1,rw:120,need:['banana','strawberry'],tool:'blender',who:'mia',desc:'A thick pink bowl with fruit lined up on top.',steps:[
 {m:'wash',f:'strawberry',n:4,l:'Wash the strawberries'},{m:'slice',f:'banana',n:6,l:'Slice the banana'},{m:'blend',c:'smoothie',l:'Blend it thick'},{m:'ladle',q:'smoothie',n:2,l:'Fill two bowls'},{m:'top',on:'porridge',bits:[['blue',4],['berry',3],['seed',3]],l:'Decorate the bowl'}]},
{id:'wraps',n:'Rainbow Wraps',d:2,rw:140,need:['tortilla','carrot'],tool:'board',who:'sam',desc:'Every colour of the garden, rolled up to go.',steps:[
 {m:'grate',f:'carrot',l:'Grate the carrot'},{m:'slice',f:'tomato',n:5,l:'Slice the tomato'},{m:'mash',f:'avocado',l:'Mash the avocado'},{m:'squeeze',f:'lemon',n:1,l:'A squeeze of lemon'},{m:'fold',k:'taco',n:2,l:'Fill and fold the wraps'}]},
{id:'meatballsoup',n:'Little Meatball Soup',d:2,rw:170,need:['mince','carrot'],tool:'pot',who:'grandad',desc:'Tiny meatballs bobbing in golden broth.',steps:[
 {m:'slice',f:'carrot',n:6,l:'Slice the carrot'},{m:'shape',f:'meatball',n:3,l:'Roll little meatballs'},{m:'simmer',q:'soup',ev:[['add','onion'],['add','carrot'],['stir'],['down'],['season','salt']],l:'Simmer them gently'},{m:'ladle',q:'soup',n:3,l:'Fill the bowls'}]},
{id:'chocberries',n:'Chocolate Strawberries',d:2,rw:150,need:['strawberry','chocolate'],tool:'tray',who:'claire',desc:'Red berries in glossy chocolate coats.',steps:[
 {m:'wash',f:'strawberry',n:4,l:'Wash the strawberries'},{m:'stir',c:'chocolate',parts:['chocolate','butter'],l:'Melt the chocolate'},{m:'dip',f:'strawberry',c:'chocolate',n:2,l:'Dip the berries'},{m:'skewer',order:['strawberry','banana','strawberry','banana','strawberry'],n:2,l:'Thread a fruit stick'}]},
{id:'potatocakes',n:'Golden Potato Cakes',d:2,rw:160,need:['potato','butter'],tool:'pan',who:'rose',desc:'Crisp outside, fluffy inside, with herbs on top.',steps:[
 {m:'peel',f:'potato',l:'Peel the potatoes'},{m:'mash',f:'potato',l:'Mash them fluffy'},{m:'shape',f:'roll',n:3,l:'Pat out three cakes'},{m:'fry',f:'pancake',n:3,sides:2,l:'Fry both sides golden'},{m:'top',on:'pancakes',bits:[['greens',4],['tomato',3]],l:'Herbs and tomato'}]},
{id:'crepes',n:'Strawberry Jam Crepes',d:2,rw:170,need:['egg','milk','jam'],tool:'pan',who:'grandma',desc:'Thin, soft and rolled round a spoon of jam.',steps:[
 {m:'whisk',c:'batter',l:'Whisk a thin batter'},{m:'pour',q:'batter',into:'pan',n:2,l:'Pour two crepes'},{m:'toss',f:'pancake',n:3,l:'Toss them high'},{m:'spread',s:'jam',on:'pancakes',l:'Spread the jam'},{m:'slice',f:'strawberry',n:4,l:'Slice strawberries for the side'}]});
for(const[c,ids]of[['morning',['smoothiebowl']],['garden',['wraps','meatballsoup']],['baking',['chocberries']],['fair',['potatocakes']],['family',['crepes']]])CHAPTERS.find(x=>x.id===c).dishes.push(...ids);
