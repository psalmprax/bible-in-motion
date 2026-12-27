/* The director: reads a chapter and stages it, verse by verse.
   1. STORIES gives famous passages a hand-chosen place, hour and cast.
   2. Every other chapter starts from its book's usual setting.
   3. Then the words of each verse bring in what they mention: a lamb, a throne, a storm. */
const PLACES={
 meadow:{x:{mtn:.8,ground:1,bloom:.7}},
 desert:{x:{mtn:.42,ground:1,inl:1,dry:1,land:'#cfa56c',mt:'#a67f59',fog:.25}},
 mount:{x:{mtn:1.15,ground:1,inl:1,dry:1,valley:.42,land:'#9c8462',mt:'#77685c'}},
 shore:{x:{mtn:.5,ground:.95,dry:.8,land:'#b99b6b',bloom:.05}},
 sea:{x:{mtn:.22,ground:0,wave:.12}},
 river:{x:{mtn:.55,ground:.93,bloom:1.1}},
 city:{x:{mtn:.35,ground:1,inl:1,dry:.85,land:'#b5986b',mt:'#8d7d6b'},far:'city'},
 temple:{x:{mtn:.25,ground:1,inl:1,dry:.95,land:'#bba47c',mt:'#8d7d6b'},far:'temple'},
 village:{x:{mtn:.7,ground:1,bloom:.6,path:.7},far:'house'},
 camp:{x:{mtn:.5,ground:1,inl:1,dry:1,land:'#c79f69',mt:'#a07a56'},far:'tent'},
 garden:{x:{mtn:.6,ground:1,inl:1,bloom:1.6}},
 field:{x:{mtn:.55,ground:1,inl:1,bloom:.5,land:'#94993f'}},
 calvary:{x:{mtn:.25,ground:1,inl:1,dry:1,land:'#8a7358',mt:'#6d6058'},far:'crosses'},
 grave:{x:{mtn:.45,ground:1,inl:1,bloom:1.1},far:'tomb'},
 cavern:{x:{mtn:.8,ground:1,inl:1,dry:.7,land:'#8d7c5c'},far:'cave'},
 room:{x:{room:1,mt:'#9a8060',ground:0,mtn:0}},
 palace:{x:{room:1,gold:1,mt:'#ab8f6b',ground:0,mtn:0}},
 prison:{x:{room:1,mt:'#56524f',ground:0,mtn:0}},
 heaven:{x:{skyT:'#6f83c4',skyH:'#ffe7bd',sunC:'#ffe0a0',amb:'#fff3dc',land:'#f3e6cf',disk:0,glow:1.15,cloud:.95,fog:.9,ground:.9,inl:1,dry:1,sunX:0,sunY:.10,mtn:0,stars:.3,moon:0},far:'glory'},
 deep:{m:'deep',x:{}},void:{m:'dark',x:{}}};
/* book | place | hour | cast, used where no story is listed. Several settings, split by /, take turns by chapter. */
const BOOKSET={gen:'camp|day|shepherd,flock/meadow|dawn|family,tree/desert|evening|camel,shepherd',exo:'camp|day|teacher,crowd/mount|day|teacher,altar',lev:'camp|day|altar,teacher,lamb/temple|dawn|altar,crowd',num:'camp|day|crowd,teacher/desert|evening|crowd,camel',deu:'mount|day|teacher,crowd/camp|evening|teacher,tablets',jos:'city|day|soldiers,teacher/camp|dawn|soldiers,crowd',jdg:'field|day|soldiers/village|evening|crowd,tree',rut:'field|day|woman,wheat',
'1sa':'camp|day|soldiers,king/village|evening|teacher,family','2sa':'palace|day|king,soldiers/city|evening|king,crowd','1ki':'palace|day|king,teacher/temple|day|king,crowd','2ki':'city|day|king,soldiers/village|day|elijah,crowd','1ch':'temple|day|crowd,scroll/palace|day|king,scroll','2ch':'temple|day|king,crowd/palace|evening|king,teacher',ezr:'temple|day|scroll,crowd/city|day|crowd,teacher',neh:'city|day|crowd,teacher/city|evening|soldiers,family',est:'palace|night|king,woman/palace|day|king,crowd',
job:'desert|evening|kneel,crowd/mount|night|kneel/camp|dusk|family',psa:'meadow|dawn|shepherd,flock/river|day|tree,kneel/mount|night|kneel/temple|day|crowd/village|evening|family/meadow|night|kneel,tree',pro:'room|day|scroll/village|day|family/city|day|teacher,crowd/field|dawn|wheat/garden|day|tree,teacher',ecc:'garden|evening|king,tree/palace|evening|king,table/field|day|wheat',sng:'vineyard|dawn|vine,woman/garden|evening|woman,tree/meadow|day|flock,woman',
isa:'city|evening|teacher,crowd/mount|dawn|teacher/heaven|day|throne/desert|day|teacher,bush/garden|day|lamb,lion',jer:'city|evening|teacher,crowd/temple|day|teacher,crowd/room|night|scroll,teacher',lam:'city|night|kneel,woman',ezk:'river|day|teacher/city|evening|teacher,crowd/temple|day|teacher',dan:'palace|night|king,teacher/river|evening|teacher',hos:'village|evening|woman,teacher/vineyard|day|vine',jol:'field|evening|crowd,teacher',amo:'field|day|shepherd,flock/city|evening|teacher,crowd',oba:'mount|evening|teacher',jon:'sea|day|ship',mic:'mount|day|teacher,crowd',nam:'city|storm|soldiers,chariot',hab:'mount|dawn|teacher',zep:'city|evening|teacher,crowd',hag:'temple|dawn|teacher,crowd',zec:'city|night|angel,teacher/mount|day|horse,teacher',mal:'temple|day|altar,teacher',
mat:'shore|day|teacher,crowd/village|day|teacher,crowd/mount|day|teacher,crowd',mrk:'shore|day|teacher,crowd/village|evening|teacher,crowd',luk:'village|day|teacher,crowd/meadow|day|teacher,crowd',jhn:'temple|day|teacher,crowd/village|evening|teacher,family',act:'city|day|teacher,crowd/room|day|teacher,crowd/sea|day|ship',
rom:'room|day|scroll/city|day|teacher,crowd','1co':'room|evening|scroll/city|day|teacher,crowd','2co':'room|night|scroll/village|day|teacher,family',gal:'room|day|scroll/city|day|teacher,crowd',eph:'prison|night|scroll/room|day|family,teacher',php:'prison|dawn|scroll/village|day|family',col:'prison|evening|scroll/heaven|day|crowd','1th':'room|day|scroll,crowd/heaven|day|angel','2th':'room|evening|scroll','1ti':'room|day|scroll,teacher','2ti':'prison|night|scroll',tit:'room|day|scroll,crowd',phm:'prison|day|scroll',heb:'temple|day|altar,teacher/heaven|day|throne/desert|evening|family,tent',jas:'village|day|teacher,crowd/room|day|scroll','1pe':'room|night|scroll/meadow|day|flock,shepherd','2pe':'mount|dawn|scroll','1jn':'garden|dawn|family/room|day|scroll','2jn':'room|day|scroll,woman','3jn':'room|day|scroll',jud:'room|night|scroll',rev:'heaven|day|throne,crowd/heaven|day|angel/sea|storm|/city|night|angel'};
const STORIES=[['In the beginning',`
gen 1:1-25|The world is made|make|day|
gen 1:26-2:3|People and rest|garden|dawn|pair,tree
gen 2:4-25|The garden|garden|day|pair,tree
gen 3|The snake and the fruit|garden|evening|pair,tree,snake
gen 4:1-16|Cain and Abel|field|evening|altar,shepherd,lamb
gen 6:9-22|Noah builds the ark|meadow|day|animals,teacher
gen 7|The flood|sea|storm|ark
gen 8|The dove returns|sea|dawn|ark,dove
gen 9:1-17|The rainbow|mount|day|altar,family
gen 11:1-9|The tower of Babel|city|day|tower,crowd
gen 12:1-9|Abram leaves home|desert|dawn|camel,shepherd,woman
gen 15|Count the stars|camp|night|kneel
gen 18:1-15|Three visitors|camp|day|tree,table,woman
gen 22:1-18|Abraham and Isaac|mount|dawn|altar,family
gen 24:10-28|Rebekah at the well|village|evening|well,woman,camel
gen 28:10-22|Jacob's ladder|mount|night|ladder,lying,angel
gen 32:22-32|Jacob wrestles|river|night|man2,angel
gen 37:1-36|Joseph's coat|field|day|shepherd,crowd,well
gen 39|Joseph in Egypt|palace|day|king,woman
gen 41:1-40|Pharaoh's dreams|palace|night|king,teacher
gen 45:1-15|Joseph forgives|palace|day|king,crowd`],
['Out of Egypt',`
exo 2:1-10|The baby in the basket|river|dawn|basket,woman
exo 3|The burning bush|mount|day|bush,shepherd
exo 7:14-25|The river turns|river|evening|teacher,king
exo 12:1-30|The Passover|room|night|table,family,lamb
exo 14|Through the Red Sea|redsea|dawn|crowd,teacher
exo 16|Bread from heaven|camp|dawn|loaves,crowd,family
exo 17:1-7|Water from the rock|mount|day|teacher,crowd
exo 19|The mountain on fire|mount|storm|crowd,teacher
exo 20:1-21|Ten commandments|mount|evening|tablets,teacher
exo 32|The golden calf|camp|evening|calf,crowd,fire
exo 40|The tent of meeting|camp|night|pillar,altar
num 13|The spies|vineyard|day|vine,teacher,crowd
num 21:4-9|The bronze snake|desert|day|snake,crowd
num 22:21-35|Balaam's donkey|vineyard|day|donkey,angel,shepherd
deu 34|Moses sees the land|mount|evening|teacher`],
['Judges and heroes',`
jos 1:1-9|Be strong|river|dawn|teacher,soldiers
jos 2|Rahab hides the spies|city|night|woman
jos 3|Crossing the Jordan|redsea|day|covenant,crowd
jos 6:1-21|The walls of Jericho|city|dawn|horn,covenant,soldiers
jdg 4|Deborah|mount|day|woman,tree,soldiers
jdg 6:11-24|Gideon and the angel|field|day|wheat,angel,kneel
jdg 7|Three hundred men|camp|night|horn,soldiers,fire
jdg 14:5-9|Samson and the lion|vineyard|day|lion,vine
jdg 16:23-31|Samson's last day|temple|day|crowd
rut 1|Ruth stays|desert|evening|woman,family
rut 2|Ruth in the fields|field|day|wheat,woman
1sa 1:9-20|Hannah prays|temple|dawn|kneel
1sa 3|Samuel hears his name|room|night|lying,lampstand`],
['Kings and prophets',`
1sa 16:1-13|David is chosen|village|day|shepherd,flock,teacher
1sa 17:32-51|David and Goliath|mount|day|goliath,shepherd,soldiers
1sa 24|David spares Saul|cavern|evening|king,soldiers
2sa 6:12-23|David dances|city|day|covenant,king,harp
1ki 3:5-15|Solomon asks for wisdom|palace|night|king,kneel
1ki 3:16-28|The two mothers|palace|day|king,woman
1ki 6|The temple is built|temple|day|crowd,oxen
1ki 10:1-13|The queen of Sheba|palace|evening|king,woman,coins
1ki 17:1-16|Elijah and the ravens|river|evening|elijah
1ki 18:20-39|Fire on Carmel|mount|evening|altar,elijah,crowd
1ki 19:1-18|The quiet voice|cavern|night|elijah
2ki 2:1-14|The chariot of fire|river|evening|chariot,fire,elijah
2ki 4:1-7|The widow's oil|room|evening|pots,woman,family
2ki 5:1-14|Naaman washes|river|day|soldier,teacher
2ki 22|The lost book|temple|day|scroll,king
neh 2:11-20|Nehemiah's ride|city|night|donkey,teacher
neh 4|The wall rises|city|day|crowd,soldiers
est 4|For such a time as this|palace|evening|woman,kneel
est 5:1-8|Esther before the king|palace|day|king,woman
est 7|The feast|palace|night|king,woman,table`],
['Songs and wisdom',`
job 1|Job loses everything|camp|evening|kneel,family
job 38|Out of the storm|sea|storm|
psa 1|Like a tree by water|river|day|tree
psa 8|The work of your fingers|meadow|night|family
psa 19|The heavens declare|desert|dawn|kneel
psa 23|The Lord is my shepherd|meadow|dawn|shepherd,flock,tree
psa 42|As the deer longs|river|evening|deer,kneel
psa 46|Be still|sea|storm|
psa 51|A clean heart|room|night|kneel,table
psa 91|Under his wings|mount|evening|kneel,tree
psa 100|Come with joy|temple|day|crowd
psa 121|I lift my eyes|mount|dawn|shepherd
psa 139|You know me|sea|night|
psa 150|Everything that breathes|meadow|day|crowd,harp,animals
pro 3:1-18|Trust with all your heart|garden|dawn|family,tree
pro 31:10-31|A woman of worth|village|dawn|woman,vine
ecc 3:1-15|A time for everything|field|evening|wheat,tree
sng 2|Winter is past|vineyard|dawn|vine,dove,woman`],
['Exile and hope',`
isa 6:1-8|Here I am, send me|palace|evening|throne,angel,kneel
isa 9:1-7|A light has dawned|desert|dawn|family
isa 11:1-9|The wolf and the lamb|garden|day|wolf,lamb,lion
isa 40|Comfort my people|desert|dawn|teacher
isa 53|The suffering servant|desert|evening|lamb
isa 55|Come to the waters|river|day|crowd
jer 1|Before you were born|field|dawn|teacher
jer 18:1-10|The potter's house|room|day|potter,teacher
jer 29:4-14|Plans for hope|city|evening|scroll,family
ezk 1|The wheels|river|storm|kneel
ezk 37:1-14|The valley of bones|valley|dusk|bones,teacher
dan 2|The king's dream|palace|night|statue,king,teacher
dan 3|The fiery furnace|palace|night|statue,fire,king
dan 5|Writing on the wall|palace|night|king,table,scales
dan 6|The lions' den|prison|night|lion,kneel
jon 1|Jonah runs|sea|evening|ship
jon 2|Inside the fish|deep|day|fish
jon 3|Nineveh listens|city|day|teacher,crowd,king
jon 4|The plant|desert|day|bush,man2
mic 6:6-8|What is good|mount|dawn|kneel,altar`],
['Jesus is born',`
luk 1:26-38|Mary and the angel|room|dawn|angel,woman
luk 1:39-56|Mary's song|village|day|woman
mat 1:18-25|Joseph's dream|room|night|lying,angel
luk 2:1-7|No room|stable|night|manger,woman,donkey
luk 2:8-20|The shepherds|meadow|night|shepherd,flock,angel
mat 2:1-12|Wise men follow a star|desert|night|camel,crowd,star
mat 2:13-23|Escape to Egypt|desert|night|donkey,family
luk 2:41-52|The boy in the temple|temple|day|family,crowd
mat 3|John baptises|river|day|teacher,crowd,dove
mat 4:1-11|Tempted in the desert|desert|evening|kneel`],
['What Jesus did',`
mrk 1:14-20|Follow me|shore|dawn|teacher,boat
luk 5:1-11|The great catch|sea|dawn|boat
jhn 2:1-11|Water into wine|room|evening|pots,table,woman
jhn 3:1-21|Nicodemus by night|village|night|teacher,man2
jhn 4:1-42|The woman at the well|village|day|well,woman,teacher
mrk 2:1-12|Through the roof|room|day|lying,teacher,crowd
mrk 4:35-41|He calms the storm|sea|storm|boat
mrk 5:21-43|Get up, little girl|room|evening|lying,teacher,family
jhn 6:1-15|Five loaves and two fish|meadow|day|loaves,teacher,crowd
mat 14:22-33|Walking on water|sea|night|boat
jhn 9:1-12|The man born blind|city|day|heal
luk 10:38-42|Martha and Mary|room|day|woman,table,teacher
luk 17:11-19|One said thank you|village|day|heal,crowd
luk 18:15-17|Let the children come|meadow|day|family,teacher,tree
luk 19:1-10|Zacchaeus|city|day|tree,crowd,teacher
jhn 8:1-11|The first stone|temple|dawn|woman,stones,teacher
mat 17:1-9|Shining on the mountain|mount|dawn|glory,teacher,kneel
jhn 11:1-44|Lazarus, come out|grave|day|teacher,woman`],
['What Jesus said',`
mat 5:1-16|Blessed are|mount|day|teacher,crowd
mat 6:5-15|How to pray|room|night|kneel,table
mat 6:25-34|Do not worry|garden|day|teacher,crowd
mat 7:24-29|House on the rock|village|storm|
mat 13:1-23|The sower|field|day|wheat,teacher
mat 13:44-46|Treasure in a field|field|dawn|kneel,tree
luk 10:25-37|The good Samaritan|desert|day|donkey,lying
luk 15:1-7|The lost sheep|meadow|evening|carry,flock
luk 15:11-32|The son who came home|village|evening|heal,family
mat 25:1-13|Ten lamps|village|night|crowd,woman
mat 25:31-46|I was hungry|heaven|day|throne,crowd
jhn 10:1-18|The good shepherd|meadow|day|shepherd,flock,wolf
jhn 15:1-17|The vine|vineyard|dawn|vine,teacher`],
['The cross and the empty tomb',`
mat 21:1-11|Into Jerusalem|city|day|donkey,crowd
mat 21:12-17|Tables overturned|temple|day|table,teacher,crowd
jhn 13:1-17|He washes their feet|room|night|kneel,table,teacher
mat 26:17-30|The last supper|room|night|table,crowd
mat 26:36-56|In the garden|garden|night|kneel,tree
luk 22:54-62|Peter by the fire|city|night|fire,woman,man2
jhn 18:28-19:16|Before Pilate|palace|dawn|soldiers,king
luk 23:26-49|The cross|calvary|storm|woman
jhn 19:38-42|Laid in the tomb|grave|evening|woman
jhn 20:1-18|She turned around|grave|dawn|woman,angel
luk 24:13-35|The road to Emmaus|village|evening|teacher,man2
jhn 20:24-31|Thomas|room|evening|teacher,kneel
jhn 21:1-14|Breakfast on the shore|shore|dawn|fire,net,teacher
mat 28:1-10|The stone is rolled away|grave|dawn|mary,angel
mat 28:16-20|Go to all nations|mount|day|teacher,crowd
act 1:6-11|Taken up|mount|day|crowd,angel`],
['The church begins',`
act 2:1-13|Wind and fire|room|dawn|crowd
act 2:41-47|All things in common|room|evening|table,crowd
act 3:1-10|Silver and gold|temple|day|heal
act 7:54-60|Stephen|city|evening|kneel,crowd
act 8:26-40|The chariot on the road|desert|day|chariot,scroll
act 9:1-19|Light on the road|desert|day|kneel,horse
act 10:9-23|Peter's vision|city|day|kneel
act 12:1-17|The prison opens|prison|night|angel,lying
act 16:11-15|Lydia by the river|river|dawn|woman,crowd
act 16:22-34|Songs at midnight|prison|night|kneel,soldier
act 17:16-34|In Athens|temple|day|teacher,crowd
act 27:13-44|Shipwreck|sea|storm|ship
act 28:1-10|The fire and the snake|shore|night|fire,snake,crowd`],
['Letters and the end',`
rom 8:18-39|Nothing can separate us|sea|dawn|
1co 13|Love is|garden|evening|family,tree
eph 6:10-20|The armour|prison|evening|soldier,sword,scroll
php 4:4-9|Do not be anxious|prison|dawn|kneel,scroll
heb 11|By faith|desert|night|family,tent
jas 3:1-12|A small rudder|sea|day|ship
rev 1:9-20|On Patmos|shore|dawn|kneel,lampstand
rev 4|The throne in heaven|heaven|day|throne
rev 5|The lamb|heaven|day|lamb,throne,crowd
rev 7:9-17|Every nation|heaven|day|crowd,lamb
rev 12|The woman and the dragon|heaven|night|dragon,woman
rev 19:11-16|The white horse|heaven|day|horse,crown
rev 21:1-14|No more tears|heaven|dawn|city
rev 22:1-7|The river of life|river|dawn|tree,glory`]];
const parseRef=(r,len)=>{const m=/^(\S+) (\d+)(?::(\d+)(?:-(?:(\d+):)?(\d+))?)?$/.exec(r);const b=m[1],c=+m[2],v=m[3]?+m[3]:1,C=m[4]?+m[4]:c;return{b,c,v,C,V:m[3]?(m[5]?+m[5]:v):0}};
const ALL=STORIES.flatMap(([g,t])=>t.trim().split('\n').map(l=>{const[r,title,place,hour,cast]=l.split('|');return{...parseRef(r),ref:r,g,title,place,hour,cast:cast?cast.split(','):[]}}));
/* what a word brings on stage. Order matters: the first rules win the space. */
const NT=new Set('mat mrk luk jhn act rom 1co 2co gal eph php col 1th 2th 1ti 2ti tit phm heb jas 1pe 2pe 1jn 2jn 3jn jud rev'.split(' ')),GOSP=new Set(['mat','mrk','luk','jhn']);
/* songs and prophets name mountains, seas and fields in every line; the chapter keeps its own place */
const FIXED=new Set('job psa sng isa jer lam ezk hos jol amo oba mic nam hab zep hag zec mal rev lev deu'.split(' '));
const TALK=new Set('pro ecc rom 1co 2co gal eph php col 1th 2th 1ti 2ti tit phm jas 1pe 2pe 1jn 2jn 3jn jud'.split(' '));
const RULES=[
 [/\b(golden|molten) (calf|calves)\b/i,{add:'calf'}],[/\b(Goliath|giants?|Anakim|Rephaim)\b/i,{add:'goliath'},b=>/^(1sa|2sa|1ch|num|deu|jos)$/.test(b)],[/\bark of (the covenant|Yahweh|God|the testimony|the Lord)|the ark\b/i,{add:'covenant'},b=>!/^(gen|mat|luk|1pe|heb)$/.test(b)],[/\blampstands?\b/i,{add:'lampstand'}],[/\bdragon\b/i,{add:'dragon'},b=>b=='rev'],
 [/\b(idols?|graven|carved images?|molten images?|Baals?|Asherah|Dagon)\b/i,{add:'statue'}],[/\b(harps?|lyres?|stringed instruments?)\b/i,{add:'harp'}],[/\b(trumpets?|ram.s horns?)\b/i,{add:'horn'}],[/\b(wol(f|ves))\b/i,{add:'wolf'}],[/\b(deer|gazelles?|does?(?= of the)|stag|hart|hinds?)\b/i,{add:'deer'}],[/\beagles?\b/i,{add:'eagle'}],[/\b(pigs?|swine)\b/i,{add:'pigs'}],[/\bfrogs?\b/i,{add:'frogs'}],
 [/\b(balances?|scales|plumb line)\b/i,{add:'scales'}],[/\bcrowns?\b(?! of thorns)/i,{add:'crown'}],[/\b(dry bones|bones (came|were))\b/i,{add:'bones'}],[/\b(potter|on the wheels)\b/i,{add:'potter'}],[/\b(heap of stones|cornerstone|twelve stones|living stones?|pile of stones)\b/i,{add:'stones'}],[/\b(nets?|catch of fish)\b/i,{add:'net'},b=>NT.has(b)||/^(ezk|hab|ecc)$/.test(b)],[/\b(oxen|ox|yokes?|plow\w*|plough\w*|bulls?)\b/i,{add:'oxen'}],[/\b(loaves|unleavened|manna|bread)\b/i,{add:'loaves'}],
 [/\b(shekels?|pieces of silver|denari\w*|drachmas?|coins?|money|tithes?|treasures?|minas?|talents? of (gold|silver))\b/i,{add:'coins'}],[/\b(jars?|pitchers?|water pots?|clay pots?|flask|earthen vessels?|clay vessels?)\b/i,{add:'pots'}],
 [/\bcrucif|\bcross\b|Golgotha|Calvary/i,{place:'calvary'},b=>NT.has(b)],[/\b(tomb|tombs|sepulchre)\b/i,{place:'grave'},b=>GOSP.has(b)],
 [/\b(lions?|lioness|cubs?)\b/i,{add:'lion'}],[/\b(donkeys?|colt|foal)\b/i,{add:'donkey'}],[/\bcamels?\b/i,{add:'camel'}],[/\bchariots?\b/i,{add:'chariot'}],[/\b(horses?|horsemen|rider)\b/i,{add:'horse'}],[/\b(serpents?|snakes?|vipers?)\b/i,{add:'snake'}],[/\b(doves?|pigeons?|turtledoves?)\b/i,{add:'dove'}],
 [/\blambs?\b/i,{add:'lamb'}],[/\b(sheep|flocks?|rams?|goats?|ewes?)\b/i,{add:'flock'}],[/\bshepherds?\b/i,{add:'shepherd'}],[/\b(cattle|livestock|animals|beasts?|herds?)\b/i,{add:'animals'},b=>/^(gen|psa|job)$/.test(b)],[/\b(cattle|livestock|animals|beasts?|herds?)\b/i,{add:'flock'},b=>!/^(gen|psa|job)$/.test(b)],[/\b(birds?|eagles?|sparrows?|ravens?|swallow)\b/i,{x:{birds:1},air:1}],
 [/\bthrones?\b/i,{add:'throne'}],[/\b(altars?|burnt offerings?|sacrific\w*)\b/i,{add:'altar'}],[/\b(on fire|fire|flames?|burning|burnt offering)\b/i,{add:'fire'}],
 [/\b(tables? of|two tablets|tablets|stone tablets)\b/i,{add:'tablets'}],[/\b(scroll|book|written|writing|letter|wrote|Scriptures?)\b/i,{add:'scroll'}],[/\b(supper|feast|banquet|dined?|table|feasted)\b/i,{add:'table'}],
 [/\bangels?\b|\bcherub/i,{add:'angel'}],[/\b(kings?|queen|Pharaoh|Caesar|Herod|prince|governor|Pilate)\b/i,{add:'king'}],[/\b(soldiers?|army|(?<!of )armies|swords?|spears?|battle|war|warriors?|troops|centurion|besieged?)\b/i,{add:'soldiers'}],
 [/\b(healed|lame|leper|lepers|leprosy|blind|crippled|touched him)\b/i,{add:'heal'},b=>NT.has(b)],[/\b(sick|paralytic|mat|dead man|died|sleep|slept|dream|bed)\b/i,{add:'lying'}],[/\b(pray(ed|er|ers|ing)?|knel[lt]|bow(ed)? down|worship(p?ed)?|fell on (his|their) face|prostrate|cried out|wept|mourn\w*|repent)\b/i,{add:'kneel'}],
 [/\b(woman|women|wife|mother|daughters?|widow|bride|maiden|Mary|Sarah|Rachel|Leah|Rebekah|Ruth|Esther|Hannah|Naomi|Miriam|Martha|Elizabeth)\b/i,{add:'woman'}],[/\b(baby|infant|little child|children|sons|family|household|father|parents)\b/i,{add:'family'}],
 [/\b(multitudes?|crowds?|congregation|assembly|all the people|people of Israel|children of Israel|nations|disciples|peoples)\b/i,{add:'crowd'}],[/\b(teach(ing)?|taught|preach\w*|prophet|prophesy|Jesus said|Jesus answered|Moses said|proclaim\w*|says the Lord|Yahweh says)\b/i,{add:'teacher'}],
 [/\b(vineyards?|vines?|grapes?)\b/i,{add:'vine'}],[/\b(wheat|barley|harvest|grain|sow(er|ed|ing)?|reap\w*|gleaned?)\b/i,{add:'wheat'}],[/\b(trees?|fig|olive|cedars?|oaks?|palm|branches)\b/i,{add:'tree'}],[/\b(bush|thorns?|brambles?)\b/i,{add:'bush'}],[/\b(wells?|cistern)\b(?! (done|pleased|known|as))/i,{add:'well'},b=>/^(gen|exo|num|jhn|2sa|1sa|jer|pro)$/.test(b)],
 [/\b(tents?|tabernacle|camp(ed)?|encamped)\b/i,{far:'tent'}],[/\b(temple|sanctuary|house of (Yahweh|God|the Lord)|Yahweh.s house)\b/i,{far:'temple'}],[/\b(cave|caves|den)\b/i,{far:'cave'}],[/\b(Jerusalem|Zion|Babylon|Nineveh|Jericho|Samaria|city|cities|gates?|walls?|towers?)\b/i,{far:'city'}],[/\b(house|home|dwelling)\b/i,{far:'house'}],
 [/\b(glory of (Yahweh|God|the Lord)|heavens? (was |were )?opened|shone|radian\w*|Holy Spirit (came|fell|descended))\b/i,{far:'glory'}],[/\bpillar of (fire|cloud)\b/i,{far:'pillar'}],[/\bthe star\b|\bhis star\b/i,{far:'star',time:'night'},b=>b=='mat'],
 [/\b(ship|ships|boat|boats|sail(ed|ing)?|rowed|rowing)\b/i,{sail:1}],[/\b(fish|fishes|fishing|great fish|nets?)\b/i,{fish:1}],
 [/\b(storm|tempest|whirlwind|thunder\w*|lightnings?|hail|mighty wind)\b/i,{time:'storm'}],[/(?<!all )\b(midnight|at night|by night|that night|in the night|night|darkness|dark|moon)\b/i,{time:'night'}],[/\bstars?\b/i,{x:{stars:1},time:'night'}],[/\b(early in the morning|when day had|was day|dawn|daybreak|sunrise|in the morning|rose early|sun had risen)\b/i,{time:'dawn'}],[/\b(evening|sunset|sun (was|had) (going down|set|gone down))\b/i,{time:'evening'}],[/\b(noon|midday|heat of the day)\b/i,{time:'day'}],
 [/\b(earthquake|earth (shook|quaked|trembled)|mountains (shook|quaked|tremble))\b/i,{x:{quake:1}},b=>!/^(amo|zec)$/.test(b)],[/\b(rain|rained|showers)\b/i,{x:{rain:.8,storm:.45,cloud:.85}}],[/\b(rainbow|my bow in the cloud)\b/i,{x:{bow:1,storm:.15}}],
 [/\b(wilderness|desert)\b/i,{place:'desert'}],[/\b(prison|dungeon|chains|jail)\b/i,{place:'prison'}],[/\b(mount|mountain|hill of)\b/i,{place:'mount'}],[/\b(Jordan|river|rivers|streams?|brook)\b/i,{place:'river'}],[/\b(palace|court of the king|king.s house)\b/i,{place:'palace'}],[/\b(garden)\b/i,{place:'garden'}],[/\b(field|fields)\b/i,{place:'field'}],[/\b(upper room|synagogue|inner room|chamber)\b/i,{place:'room'}]];
const AIR=new Set(['dove','eagle']);
const INSIDE=new Set(['room','palace','prison','stable']),WET=new Set(['sea','deep']);
/* figures that cannot stand somewhere: no camels in a palace, no thrones in a field */
const OUT=new Set(['camel','chariot','horse','wheat','vine','tree','bush','well','flock','animals','altar','city','house','tent','temple','cave','crosses','tomb','pillar','star','ladder','tower','oxen','deer','wolf','dragon','pigs','eagle','stones','basket','frogs','bones']);
const WIDE={calf:.92,goliath:.42,statue:.60,basket:.98,covenant:1.0,oxen:1.0,lampstand:.95,bones:1.0,harp:.75,pots:1.0,loaves:1.0,coins:1.0,frogs:1.0,pigs:1.0,scales:.95,crown:1.0,anchor:.85,potter:1.0,stones:1.0,net:1.0,deer:.6,wolf:1.0,dragon:1.0,horn:1.0,sword:.95,crowd:1.0,soldiers:.95,animals:.92,throne:.62,chariot:.75,wheat:.75,vine:.75,heal:.7,table:1.1,lying:1.0,scroll:.9,tree:1.1,flock:1.0,camel:.95,donkey:.95,lion:1.0,horse:.9,altar:.95,family:.75,tablets:.85,bush:1.0,well:.95,manger:.98,fire:.8,snake:.9,lamb:1.0,kneel:.7,king:.5,woman:.36,shepherd:.44,teacher:.55,angel:.5,elijah:.48,soldier:.45,carry:.54,pair:.7};
const HRS={day:'day',dawn:'dawn',evening:'evening',night:'night',storm:'storm',dusk:'evening'};
/* spread the ground figures so nobody hides anybody, and shrink a full stage to fit a phone */
function block(list,FIG,seed,indoor){const N=Object.keys(FIG),g=list.filter(n=>FIG[n][0]==2&&!AIR.has(n)).sort((a,b)=>N.indexOf(a)-N.indexOf(b));let w=g.map(n=>FIG[n][4]*(WIDE[n]||.8)),tot=w.reduce((a,b)=>a+b,0)+.018*(g.length-1),k=Math.min(1,.445/tot,g.length>2?.9:1);const flip=seed%2,ord=g.map((n,i)=>i);
 const heavy=ord.slice().sort((a,b)=>w[b]-w[a]);let seq=g.length>2?[heavy[1],heavy[2],heavy[0],...heavy.slice(3)].filter(i=>i!==undefined):ord;if(flip)seq.reverse();let x=-tot*k/2;const s={};
 seq.forEach(i=>{const n=g[i],f=FIG[n],z=f[4]*k;x+=w[i]*k/2;s[n]=[+x.toFixed(3),+(f[3]-(1-k)*.02-(indoor?.028:0)).toFixed(3),+z.toFixed(3)];x+=w[i]*k/2+.018*k});return s}
function compose(place,hour,cast,extra,FIG,seed,b){let P=PLACES[place]||PLACES.meadow,m=P.m||(place=='heaven'?'light':HRS[hour]||'day');const inside=INSIDE.has(place),x={seed:(seed*.73)%11,...(P.x||{})};let L=[...cast];
 if(!WET.has(place)&&place!='heaven'&&P.far)L.unshift(P.far);if(place=='heaven')L.unshift('glory');
 if(inside)L=L.filter(n=>!OUT.has(n));if(WET.has(place))L=L.filter(n=>FIG[n]&&(FIG[n][0]==1||AIR.has(n)||n=='glory'));L=[...new Set(L)].filter(n=>FIG[n]);
 const far=L.filter(n=>FIG[n][0]==0).slice(-1),gl=L.includes('glory')&&!far.includes('glory')?['glory']:[],sea=WET.has(place)?L.filter(n=>FIG[n][0]==1).slice(0,2):[],gr=L.filter(n=>FIG[n][0]==2&&!AIR.has(n)).slice(0,far.length&&far[0]!='glory'?3:4);
 /* a stage too full for a phone sends its least important guest home */
 while(gr.length>2&&gr.reduce((a,n)=>a+FIG[n][4]*(WIDE[n]||.8),0)>.78)gr.pop();
 if(m=='storm'&&!WET.has(place)){x.wave=0;x.rain=x.rain??.8}if(m=='night'&&!inside)x.disk=0;
 if(hour=='night'){if(/desert|camp|city|temple/.test(place))x.land='#6f6250';if(place=='mount')x.land='#5a5348';if(place=='field')x.land='#4c5636';if(/room|palace|prison|stable/.test(place))x.amb=place=='prison'?'#a9b6d2':'#b0aebb'}
 if(inside)x.rain=0;const s=block(gr,FIG,seed,inside);for(const n of[...far,...gl,...sea]){const f=FIG[n];s[n]=[f[2],f[3],f[4]]}if(far[0]=='pillar')s.pillar[3]=hour=='night'?1:0;
 if(sea.length&&place=='deep')s[sea[0]]=[.0,-.10,.44];if(L.includes('eagle')){const f=FIG.eagle;s.eagle=[seed%2?.08:-.08,.19,f[4]]}if(L.includes('dove')){const f=FIG.dove;s.dove=[seed%2?-.07:.07,.17,f[4]]}
 return{m,x:{...x,...extra},s}}
/* Genesis 1 has no cast to follow, only a world arriving */
function making(FIG){const mk=(m,x,...l)=>({m,x:{seed:2.35,...x},s:Object.fromEntries(l.map(n=>[n,FIG[n].slice(2,5)]))}),N={disk:0,sunY:.3,glow:.45},L={mtn:1,ground:1,bloom:.8},W={skyH:'#0c1626',sea:'#040a14',hover:1,wave:.22,cloud:.2};
 return[mk('dark',{stars:.35}),mk('dark',W),mk('light'),mk('light',{skyT:'#3a3f66',skyH:'#ffd79c',sunX:.12}),mk('evening',{disk:0,stars:.6,sunX:.16,sunY:.02}),mk('day',{...N,cloud:.25,fog:.7}),mk('day',{...N,cloud:.8}),mk('day',{...N,cloud:.6}),mk('day',{...N,mtn:1.1,ground:.75,dry:1,land:'#8d7a5c',mt:'#76685c',fog:.5}),mk('day',{...N,mtn:1.15,ground:1,dry:1,land:'#927d5a',mt:'#6f665e'}),mk('day',{...N,...L,bloom:.4}),mk('day',{...N,...L},'tree'),mk('evening',{...L,disk:0},'tree'),
 mk('evening',{...L,stars:.6,sunY:.03},'tree'),mk('dawn',L,'tree'),mk('night',L,'tree'),mk('day',L,'tree'),mk('night',{...L,cloud:.1},'tree'),mk('evening',{...L,stars:.5},'tree'),mk('day',{mtn:.5,birds:1}),mk('deep',{},'fish'),mk('deep',{under:1.05},'fish'),mk('evening',{mtn:.5,birds:1,wave:.15}),mk('day',L,'animals'),mk('dawn',L,'animals')]}
const near=(st,c,v,len)=>(c>st.c||v>=st.v)&&(c<st.C||(st.V?v<=st.V:true))&&c>=st.c&&c<=st.C;
/* returns one entry per verse: a list of [fraction of the verse, scene] */
/* Who is who. The staging speaks of a king, a teacher, a woman, a city; this gives each its own face for the book and chapter. */
const within=(c,a,z)=>c>=a&&c<=z;
function known(b,c,v,t){const m={},O=x=>b==x;
 if(!/^(1ki|2ki|mal)$/.test(b))m.elijah=O('gen')||O('dan')?'joseph':O('job')?'abraham':NT.has(b)?'peter':'prophet';
 if(O('gen')){if(within(c,12,25))m.shepherd=m.teacher='abraham';if(within(c,37,50)){m.teacher='joseph';m.king='pharaoh'}m.woman=within(c,12,23)||within(c,24,35)?'ruth':'woman';if(within(c,6,10))m.teacher='abraham';if(within(c,12,13)||within(c,37,50))m.city='egypt'}
 if(/^(exo|lev|num|deu)$/.test(b)){m.teacher='moses';m.king='pharaoh';if(O('exo')&&c<15)m.city=m.house='egypt';if((O('exo')&&within(c,28,31))||(O('lev')&&c!=26)||(O('num')&&within(c,17,19)))m.teacher='priest';if(O('exo')&&within(c,2,4))m.shepherd='moses';if(O('num')&&within(c,22,24)){m.teacher='prophet';m.king='persian'}}
 if(O('jos')){m.teacher='joshua';m.city=null}if(O('jdg')||O('rut')){m.teacher='prophet';m.woman=O('rut')||c==16?'ruth':'woman'}
 if(O('1sa')){m.teacher='prophet';m.woman=c<3?'ruth':'woman'}if(O('2sa')||O('1ch')){m.king='david';m.teacher='prophet'}
 if((O('1ki')&&c<12)||(O('2ch')&&c<10)||/^(pro|ecc|sng)$/.test(b)){m.king='solomon';m.teacher=O('pro')||O('ecc')?'solomon':'prophet';if(O('1ki')&&c==10||O('2ch')&&c==9)m.woman='queen'}
 if(O('1ki')&&c>11||O('2ki')||O('2ch')&&c>9){m.teacher='prophet';if(/\b(Jezebel|Athaliah|queen)\b/.test(t))m.woman='queen';if(/Nebuchadnezzar|Babylon|Chaldean/i.test(t))m.king='babking'}
 if(O('2ki')&&c==25||O('2ch')&&c==36||O('jer')&&/^(39|52)$/.test(c)||O('lam')||O('neh')&&c<3||O('isa')&&c==64)m.city='ruins';
 if(O('ezr')||O('neh')){m.teacher=O('ezr')?'priest':'joseph';m.king='persian'}if(O('est')){m.king='persian';m.woman='queen';m.city='babylon'}
 if(O('psa'))m.king=m.teacher='david';if(/^(isa|jer|lam|ezk|hos|jol|amo|oba|mic|nam|hab|zep|hag|zec|mal)$/.test(b))m.teacher=m.teacher||'prophet';if(O('hag')||O('zec')||O('mal'))m.teacher=O('zec')&&c==3?'priest':'prophet';
 if(O('dan')){m.teacher='joseph';m.king=c<6?'babking':'persian';m.city='babylon'}if(/^(isa|jer|ezk)$/.test(b)){if(/\b(Babylon|Chaldea)/.test(t)||O('isa')&&/^(13|14|21|47)$/.test(c)||O('jer')&&/^(50|51)$/.test(c)){m.city='babylon';m.king='babking'}if(/\bEgypt\b/.test(t)&&(O('isa')&&within(c,18,20)||O('jer')&&within(c,43,46)||O('ezk')&&within(c,29,32))){m.city='egypt';m.king='pharaoh'}}
 if(O('jon')||O('nam')){m.city='nineveh';m.king='babking';if(O('jon'))m.teacher='prophet'}
 if(GOSP.has(b)){m.teacher='jesus';m.king='herod';m.woman=(O('luk')&&c<3)||(O('mat')&&c<3)||(O('jhn')&&(c==19||c==2))?'mary':c%3==0?'ruth':'woman';if(O('mat')&&(c<3||c==3&&v<13)||O('mrk')&&c==1&&v<9||O('luk')&&(c==1||c==3&&v<21)||O('jhn')&&c==1&&within(v,6,28))m.teacher='elijah';if(O('mat')&&c==2)m.teacher='persian'}
 if(O('act')){m.king='herod';m.teacher=c<13?'peter':'paul';if(/^(6|7)$/.test(c))m.teacher='joseph';if(c==1&&v<10)m.teacher='jesus';if(c>26||/\bRome\b/.test(t))m.city='rome';if(within(c,13,20))m.city='rome';m.woman=c==1?'mary':'ruth'}
 if(/^(rom|1co|2co|gal|eph|php|col|1th|2th|1ti|2ti|tit|phm)$/.test(b)){m.teacher='paul';m.city=/^(rom|1co|2co|eph|php)$/.test(b)?'rome':null;if(O('gal')&&c==2&&within(v,11,14))m.teacher='peter';m.woman='ruth'}
 if(O('heb'))m.teacher=within(c,5,10)?'priest':'paul';if(/^(1pe|2pe|jas|jud)$/.test(b))m.teacher='peter';if(/^(1jn|2jn|3jn|rev)$/.test(b))m.teacher='joseph';
 if(O('rev')){if(/^(17|18)$/.test(c))m.city='rome';if(c==12)m.woman='queen';if(c==17)m.woman='queen'}
 if(!('city' in m)&&(/^(2sa|1ki|2ki|1ch|2ch|ezr|neh|psa|isa|jer|lam|ezk|jol|mic|zep|hag|zec|mal|mat|mrk|luk|jhn|act|heb)$/.test(b)))m.city='jerusalem';for(const k in m)if(!m[k])delete m[k];return m}
/* chapters that would open on the same picture as another get their own weather, light and lie of the land */
let TWIN=null;const twins=()=>{if(TWIN)return TWIN;TWIN={};const C=typeof CHAPTERS!='undefined'?CHAPTERS:require('./chapters.js'),n={};for(const b in C)C[b].forEach((x,i)=>{const k=x.place+x.hour+[...x.cast].sort();TWIN[b+(i+1)]=n[k]=(n[k]??-1)+1});return TWIN};
const SKY=[{},{cloud:.15,mtn:1.15},{cloud:.85,glow:.7,fog:.45},{cloud:.5,birds:1,mtn:.3},{cloud:.7,storm:.22,wave:.35},{cloud:.05,fog:.05,glow:1.1,mtn:.75},{fog:.7,cloud:.4},{sunX:.02,cloud:.6,birds:1},{sunX:-.17,cloud:.3},{sunX:.19,cloud:.78,mtn:1.3},{cloud:.9,storm:.35,fog:.6},{sunX:-.05,fog:.3,cloud:.2,mtn:.5}];
function direct(b,c,V,FIG){const seed=[...b].reduce((a,x)=>a*7+x.charCodeAt(0),0)%97+c,sets=(BOOKSET[b]||'meadow|day|').split('/'),D=sets[(c-1)%sets.length].split('|');let hold=[],hour0=null,place0=null,far0=null,t0=0,h0=0,lastSt=null;const out=[],mkd=b=='gen'&&c==1?making(FIG):null;
 V.forEach((t,i)=>{const v=i+1;if(mkd&&mkd[i]){out.push([[0,mkd[i]]]);return}
  let st=null;for(const s of ALL)if(s.b==b&&near(s,c,v))st=s;if(st!==lastSt){hold=[];hour0=place0=far0=null;lastSt=st}
  const ch=(typeof CHAPTERS!='undefined'?CHAPTERS:require('./chapters.js'))[b]?.[c-1];let base=st?{place:st.place,hour:st.hour,cast:st.cast}:ch||{place:D[0],hour:D[1]||'day',cast:D[2]?D[2].split(','):[]};
  const add=[],x={};let place=null,hour=null,far=null,sail=0,fish=0;
  for(const[re,a,ok]of RULES){if(ok&&!ok(b))continue;if(!re.test(t))continue;if(a.add)add.push(a.add);if(a.x)Object.assign(x,a.x);if(a.place&&!place)place=a.place;if(a.time&&!hour)hour=a.time;if(a.far&&!(a.far=='house'&&far))far=a.far=='house'&&/^(2ch|ezr|hag)$/.test(b)?'temple':a.far;if(a.sail)sail=1;if(a.fish)fish=1}
  /* letters and sayings speak in pictures: let them colour the cast, not move the whole scene every line */
  if(TALK.has(b)||(ch&&!st&&FIXED.has(b))){place=null;if(hour!='night')hour=null}
  {const st=base;if(WET.has(st.place)||INSIDE.has(st.place)||/calvary|grave|redsea|heaven|valley|city|temple/.test(st.place))place=null;if(st.hour=='storm'&&/\b(be still|calm|ceased|abated|stopped)\b/i.test(t))hour='dawn'}
  if(sail&&(GOSP.has(b)||b=='act'||b=='jon'||b=='psa'))place='sea';else if(sail)sail=0;
  if(place){place0=place;t0=i}else if(place0&&i-t0>5){place0=null}if(hour){hour0=hour;h0=i}else if(hour0&&i-h0>(hour0=='storm'||FIXED.has(b)?1:8))hour0=null;if(far){far0=far;}else if(far0&&i-t0>4)far0=null;
  hold=hold.map(([n,k])=>[n,k-1]).filter(h=>h[1]>0&&!add.includes(h[0]));add.slice(0,3).reverse().forEach(n=>hold.unshift([n,st?1:3]));
  let pl=place0||base.place,hr=hour0||base.hour,now=add.slice(0,base.cast.length>2?1:2),cast=[...new Set([...now,...base.cast,...hold.map(h=>h[0])])].slice(0,5);if(base.birds&&!INSIDE.has(pl)&&!WET.has(pl)&&i%6<4)x.birds=1;
  if(b=='luk'&&c==3&&v>20){pl='river';hr='day'} /* the baptism, told just after John's arrest */
  if(b=='luk'&&c==3)cast=cast.filter(n=>v<21?n!='dove':n!='king'&&n!='woman');
  if(b=='mat'&&c==3||b=='mrk'&&c==1&&v<12)far0=null; /* the city came out to the Jordan; the Jordan is not in the city */
  if(b=='mat'&&c==24||b=='mrk'&&c==13||b=='luk'&&c==21)delete x.quake; /* foretold, not happening */
  if(b=='amo'&&c==1&&v==1)cast=cast.filter(n=>n!='lion');
  if(b=='mat'&&c==3&&v<16)cast=cast.filter(n=>n!='dove');
  if(x.rain&&cast.includes('fire'))delete x.rain,delete x.storm;
  const y={};if(pl=='redsea'){pl='desert';far0=null;Object.assign(y,{part:/\b(returned|covered|came back)\b/i.test(t)?0:1,inl:0,dry:1,ground:.96,mtn:.2})}
  if(pl=='stable'){pl='room';y.mt='#7a5f42'}if(pl=='valley'){pl='mount';y.valley=1}
  if(pl=='vineyard'){pl='field';cast.push('vine')}if(pl=='make')pl='sea';
  cast=cast.map(n=>n=='man2'?'elijah':n);if(far0&&/city|temple|calvary|grave|cavern|camp|village/.test(base.place)&&PLACES[pl]?.far)far0=null;
  if(pl=='mount'&&/house|temple/.test(far0||''))far0=null;if(far0&&!INSIDE.has(pl)&&!WET.has(pl)&&pl!='heaven')cast=[...cast.filter(n=>FIG[n]?.[0]!=0||n=='star'),far0];
  if(pl=='sea'){if(sail||cast.every(n=>FIG[n]?.[0]!=1))if(sail||GOSP.has(b)||b=='act')cast.unshift(b=='act'||b=='jon'?'ship':'boat');Object.assign(y,hr=='storm'?{}:{wave:.10})}
  if(fish&&b=='jon'&&c<3)pl='deep',cast=['fish'];
  /* avoid two of nearly the same thing */
  cast=[...new Set(cast.flatMap(n=>n=='heal'?['kneel','teacher']:[n]))];
  const drop=(a,bb)=>{if(cast.includes(a)&&cast.includes(bb))cast=cast.filter(n=>n!=bb)};drop('goliath','soldier');drop('dragon','flock');drop('dragon','horse');drop('statue','calf');drop('covenant','table');drop('loaves','table');drop('horn','harp');drop('oxen','animals');drop('oxen','flock');drop('sword','soldiers');drop('carry','shepherd');drop('heal','teacher');drop('heal','kneel');drop('soldiers','soldier');drop('chariot','horse');drop('crowd','family');drop('pair','family');drop('pair','woman');if(!base.cast.includes('man2'))drop('elijah','teacher');if(!base.cast.includes('man2'))drop('elijah','shepherd');drop('flock','lamb');drop('animals','flock');drop('altar','table');drop('throne','king');
  if(cast.includes('altar'))cast=cast.map(n=>n=='animals'||n=='pigs'?'flock':n);
  let zz=compose(pl,hr,cast,{...y,...x},FIG,seed+(st?st.v:0),b);if(b=='exo'&&st?.v==1&&c==3&&zz.s.bush){const q=zz.s.bush;zz.s.fire=[q[0],q[1]-.004,q[2]*.92,0]}else if(zz.s.fire&&zz.s.altar){const q=zz.s.altar;zz.s.fire=[q[0],q[1]+q[2]*.72,q[2]*.95]}
  /* swap in the known people, keep each one's place on the stage */
  const who=known(b,c,v,t),s2={};for(const n in zz.s){let k=who[n]||n;if(k!=n&&(!FIG[k]||zz.s[k]||s2[k]))k=n;const q=zz.s[n];s2[k]=k==n||FIG[k][0]!=FIG[n][0]?q:FIG[n][0]==0?[FIG[k][2],FIG[k][3],FIG[k][4]]:[q[0],q[1],q[2]*FIG[k][4]/FIG[n][4],...q.slice(3)]}zz.s=s2;
  const tw=st?0:twins()[b+c]%SKY.length;if(tw&&!INSIDE.has(pl)&&pl!='heaven'&&pl!='deep')zz.x={...SKY[tw],...(hr=='night'||hr=='storm'?{glow:undefined,sunX:undefined,storm:zz.x.storm}:{}),...zz.x,seed:zz.x.seed+tw*1.7,...('mtn' in SKY[tw]&&zz.x.mtn>.05?{mtn:zz.x.mtn*(.6+SKY[tw].mtn*.6)}:{})};
  /* a long chapter does not stand still: the light and the wind keep changing */
  if(!INSIDE.has(pl)&&pl!='deep'&&pl!='heaven'){const w=Math.floor(i/7)%4;if(w){zz.x.cloud=(zz.x.cloud??.45)*[1,.55,1.35,.85][w];if(w==2&&hr=='day')zz.x.birds=1}}
  for(const k in zz.x)if(zz.x[k]===undefined)delete zz.x[k];
  out.push([[0,zz]])});
 const X=(typeof ACTS!='undefined'?ACTS:require('./acts.js'))[b+'.'+c];if(X)for(const v in X)out[v-1]=X[v];
 /* join lines whose stage is the same, so a scene holds instead of flickering */
 for(let i=1;i<out.length;i++)if(JSON.stringify(out[i][0][1])==JSON.stringify(out[i-1][0][1]))out[i]=out[i-1];return out}
if(typeof module!='undefined')module.exports={direct,ALL,STORIES,PLACES,BOOKSET,RULES};
