import json,re
R='/Users/Malevolent/Documents/Eight-Ways-to-Think-Public/pages/'
s=open(R+'Loom.html').read()
H=dict(Chemistry='#f2603d',Molecular='#45b7a8',Cellular='#a3c22f',Medicine='#f58cb8',Philosophy='#ae7ce4',Physics='#7b97f5',Music='#e0a0d8',Home='#f3b71c')
C,M,L,D,P,F,U,O='Chemistry Molecular Cellular Medicine Philosophy Physics Music Home'.split()
# name, rooms in the game code now, rooms proposed, what is known, next check
T=[
('Alchemy',[C,O],[],'Seven recipes run in the game code.','Play all seven. Note where it drags.'),
('Fermentation',[C],[L],'Glucose to acetaldehyde to ethanol. Yeast cells do this.','Check the combined equation.'),
('Biochemistry',[C],[M],'Bridge, both ways. Cells build DNA letters from small molecules. Genes make enzymes, and enzymes run the reactions.','Step 6: yeast brews the ethanol flask.'),
('Aether',[C],[],'Two ethanol join and lose one water.','Try the heat choice: ether or ethylene.'),
('Ethylene',[C],[L,O],'Ethanol loses water. Gives carbon in the game today. Ripens fruit in real plants.','Make one plant at home ripen.'),
('Silicon',[C],[],'Reduction. Carbon takes the oxygen from silicate rock.','Step 4: ask for quartz. Still Basin and The Long Road have it.'),
('Mineral names',[C],[],'The game calls most rock silicate.','Step 3: rename stone to mineral and convert old saves.'),
('Vanillin',[C],[],'Oxidation of lignin from wood.','Check the full equation.'),
('Photosynthesis',[],[C,L],'Reduction of carbon dioxide, driven by light.','Recipe waits for your yes.'),
('Lactate',[],[C,L],'Reduction of pyruvate in cells.','Recipe waits for your yes.'),
('Coniferyl alcohol',[],[C],'Reduction step on the way to lignin in wood.','Recipe waits for your yes.'),
('Breath',[],[C,L],'Oxygen in, carbon dioxide out. Flow between lung, blood and cells.','Decide what the player moves.'),
('DNA helix',[M],[],'You can become a strand. It twists left. Common DNA twists right.','Flip the twist.'),
('Letter change',[],[M],'One RNA letter: same protein, changed protein or cut short.','Offer it as a rare find on the strand.'),
('Plasmid',[],[M,L],'A small DNA circle. Can copy and spread a trait between cells.','Paper test: does a friend ask what if?'),
('Epigenetics',[],[M,L],'Same DNA letters. Switches turn a gene up or down.','Find one switch the player can feel.'),
('Word swap',[P],[M],'Change one word on the Long Road and the rules change. Cousin of a letter change.','Link one word to one gene.'),
('Virus [RNA]',[M,L],[D],'An RNA strand in a shell. Needs a cell to copy itself.','Rename from the current virus. Fix where the copy happens.'),
('Computer viruses',[],[M],'Code that can copy and spread.','Keep it clear that this is a rhyme with biology.'),
('Rebirth climb',[M,L],[],'Strand, cell, plant, then yourself.','Animal and human split off after level one of The Rise.'),
('Microbes that evolve',[],[L,D],'Random change, then survival. This is selection.','Show survivors, not a lesson learned.'),
('Immune memory',[L],[D],'Cells remember a virus they met.','Show long-lived cells moving to bone marrow.'),
('Live vaccine',[L],[D],'A weakened virus. It must copy itself to teach the body.','Show it copy gently.'),
('Fungus vaccine',[],[D],'An idea to explore. None licensed as of late 2025.','Label it future science.'),
('Microscope',[L],[],'Slide view of the lymph node.','You check the cell drawings.'),
('Placebo',[],[D,P],'Belief can change how sick feels.','Belief never clears a virus.'),
('Stoics vs Epicureans',[],[P],'Tension. Axis: give up, or enjoy.','Give each side a real strength.'),
("Plato's Cave",[],[P],'You see shadows and build from guesses.','Let a test reveal the shape.'),
('Hall of Wrong Ideas',[],[P,C],'Old theories work here, and only here.','Choose one old idea to break by a test.'),
('Test it first',[],[P,C,O],'Bridge, both ways. Exploration brings a question to test. The result becomes knowledge you can trust, with a limit.','Step 6: change the heat, see which product you get.'),
('Exploration',[O],[P],'You go somewhere and notice something odd.','Let one odd thing in the chemistry level raise a question.'),
('Knowledge',[],[P,O],'What you can trust so far, how you know, and where it stops.','Write one result with its limit.'),
('Field notes',[L],[O],'Cards you unlock. They work only in the lymph node today.','Later: a page for each test you run.'),
('Newton vs Einstein',[],[F],'Tension. Axis: speed and gravity. Both agree when things are slow and gravity is weak.','Build one place where clocks differ.'),
('Quantum',[],[F],'Outcomes come as odds until measured.','Find one rule a player can feel.'),
('String theory',[],[F,U],'Unproven. Beautiful math.','Keep the unproven label.'),
('Oppenheimer',[],[F,P],'True knowledge, heavy use. You answer for what you release.','Give one power a lasting cost.'),
('Euclid vs abstract',[],[U,F],'Tension. Axis: drawn, or only thought.','Try a room where parallel lines meet.'),
('Music building',[],[U,O],'Build in patterns and the land plays them back.','Try four notes at home.'),
('Chaos vs order',[],[F,M],'Tension, axis and element. An element is a smallest piece that can branch without end. Axis: how much a tiny change grows.','Let one small change cross a world.'),
('Evolution vs design',[],[L,M],'Tension. Axis: who chooses the trait.','Let the player do both and compare.'),
('Natural vs artificial',[],[C,D],'Tension. Axis: where it was made. Safety is a separate axis.','Make vanillin both ways.'),
('Memory vs forgetting',[],[L,O],'Tension. Axis: how often you return.','Let one unvisited place change.'),
('Romanticism, empiricism, industry',[],[P,O],'Element with three axes: wonder, testing, output. A place can be high in all three.','Let machines scare one wild visitor.'),
('Explore vs exploit',[],[C,P,O],'Tension and axis. Look for something new, or use what already works.','Notice when a player leaves a safe recipe to try a new one.'),
('Light vs dark',[O],[P],'Tension. Befriend or devour works in the game code.','Make dark a full path with its own power.'),
('Crew',[O],[],'Friends work while you explore.','Let the crew run one chemistry step.'),
('Combine powers',[O],[],'Pair two of eight powers.','Find the pair people love first.'),
('Characters',[O],[],'Five of ten can walk in The Rise.','Perfect these five first.'),
('Learned tricks',[O],[],'Enemies learn a trick you repeat. This is learning, separate from evolution.','Keep the word evolve out of it.'),
('Intro screen',[O],[P],'Three questions, then a character and rules.','Make light, dark and path clear at the start.'),
('Calm after a win',[],[O,P],'Idea from the friends-and-choice change: after a win the creature stays down and calm while the player chooses. Walking off uses the existing X ending.','Check the X ending exists in game code, and that the choice is not a menu.'),
('Helpers check, one builds',[],[O],'Idea from the 24 December speed review. Helpers plan, test copies and review science at the same time. One builder edits game.js, because levels, home and friends share the same lines.','Each helper hands over one exact change and one script that fails today. The builder adds one, runs all scripts, then takes the next.'),
('Fast level checks',[],[C,O],'With drawing off, one empty minute of play ran in under a second by script. Starting the game took about 16 seconds.','Write one short script per level: path, home, bond, then save and reload. A person still judges fun.'),
('Devour path to the end',[],[P,O],'Script-tested: a player who only devours is never given the first building goal. A player who spares one is.','Let devouring count for that goal, and give every level a bond goal devourers can finish.'),
('A reason to return',[],[O],'Read in the code: once the Gatekeeper is beaten, loading a level 5 home starts no new raid.','At level 5, start one existing raid some time after you return.'),
]
FI={'CHEMISTRY.md':['Alchemy','Fermentation','Aether','Ethylene','Silicon','Vanillin','Photosynthesis','Lactate','Coniferyl alcohol'],
'REALMS.md':['Placebo','Stoics vs Epicureans',"Plato's Cave",'Hall of Wrong Ideas','Evolution vs design','Memory vs forgetting','Romanticism, empiricism, industry','Chaos vs order','Music building'],
'Knowledge grid.pdf':['Test it first','Knowledge','String theory'],
'game.js':[t[0] for t in T if t[1]]}
n=[{'id':k,'kind':'hub'} for k in H];e=[]
for a,c,p,l,x in T:
    n.append(dict(id=a,kind='project',last=l,next=x))
    e+=[{'from':a,'to':r,'reason':f'Seen in The Rise code: {a} is part of {r}.','type':'recorded'} for r in c]
    e+=[{'from':a,'to':r,'reason':f'In your notes. {a} could live in {r}.','type':'staged'} for r in p]
for f,ts in FI.items():
    n.append(dict(id=f,kind='file')); e+=[{'from':f,'to':t,'reason':f'{f} covers {t}.','type':'recorded'} for t in ts]
def g(a,b,r,t='staged'): e.append({'from':a,'to':b,'reason':r,'type':t})
g('Word swap','Letter change','One word or one letter can change the whole.','suggested')
g('Chaos vs order','Explore vs exploit','Creative play can end in beauty or in chaos.','suggested')
g('Plasmid','Virus [RNA]','Both carry instructions into a cell. One is DNA, one is RNA.','suggested')
g('Plasmid','Combine powers','A power you can hand to someone else.','suggested')
g('Biochemistry','DNA helix','Chemistry to DNA: cells build DNA letters from small molecules.')
g('Biochemistry','Fermentation','DNA to chemistry: genes make enzymes, and enzymes run the reactions.')
g('Exploration','Test it first','Exploration to test: something odd becomes a question.')
g('Test it first','Knowledge','Test to knowledge: a result you can repeat earns more trust.')
g('Knowledge','Exploration','Knowledge to exploration: its limit shows where to look next.')
g('Knowledge','Field notes','Notes hold what you know and how you know it.')
g('Biochemistry','Test it first','One flask holds both bridges: yeast makes it, heat tests it.','suggested')
g('Ethylene','Aether','Same flask. Heat favors one or the other.')
g('Plasmid','Microbes that evolve','A shared trait can help a microbe survive.')
g('Placebo','Test it first','A fair test separates belief from effect.')
g('DNA helix','Rebirth climb','The strand is your first shape.')
g('Computer viruses','Virus [RNA]','Both need a host to copy.','suggested')
names={x['id'] for x in n}; assert all(q['from'] in names and q['to'] in names for q in e) and len(names)==len(n)
i=s.index('const SNAP=');j=s.index('};',i)+2
s=s[:i]+'const SNAP='+json.dumps({'source':'The Rise ideas, 24 December 2026','nodes':n,'edges':e},ensure_ascii=False)+';'+s[j:]
def r(a,b,c=1):
    global s; assert s.count(a)==c,(a[:50],s.count(a)); s=s.replace(a,b)
i=s.index('const COL={');j=s.index('};',i)+2; s=s[:i]+'const COL='+json.dumps(H)+';'+s[j:]
for a,b in zip(['Street','Sky','Garden','Stage','Studio','Music','Water'],['Home','Molecular','Chemistry','Physics','Cellular','Medicine','Philosophy']):
    i=s.index('const DRAFT={');j=s.index('const cells',i);s=s[:i]+re.sub(r'(?<=[{,])'+a+r'(?=:\()','@'+b,s[i:j])+s[j:]
i=s.index('const DRAFT={');j=s.index('const cells',i);s=s[:i]+s[i:j].replace('@','').replace('const DRAFT={','const DRAFT={Music:(x,y)=>x%4===0||y%4===0,')+s[j:]
r("PRE='festival-loom:'","PRE='rise-loom1:'")
r('Festival Loom backup','Rise Loom backup',3)
r("'. 99 records and 278 connections. This page never changes them.'","`. ${SNAP.nodes.length} records and ${SNAP.edges.length} connections. This page never changes them.`")
i=s.index("h('p',{cls:'k',style:'margin-top:8px'},'173 of those");j=s.index("')",i)+2; s=s[:i]+"h('p',{cls:'k',style:'margin-top:8px'},'Recorded means it is in the game code. Proposed means it is in your notes.')"+s[j:]
r('<title>Loom · Eight Ways to Think</title>','<title>Rise Loom</title>'); r('Fictional festival records.','Ideas for The Rise.')
r('</a><b>Loom</b>','</a><b>Rise Loom</b>'); r('href="../index.html"','href="../index.html"')
r("recorded:'In your records'","recorded:'On record'");r("staged:'Proposed, not confirmed'","staged:'In your notes, waiting'")
r("new Set('the and for","new Set('ask build make show find choose check let give call need work works run today run here away back give keep join take place one level others only when own until needs drawn full already each across lost true turn turns try waits yes recipe the and for")
r("a:'Lantern Walk',b:'Kite School',t:'apart'","a:'Word swap',b:'Letter change',t:'with'")
i=s.index("save('l:told-2'");j=s.index("rawSet('seeded'",i);s=s[:i]+s[j:]
r("l.removeAttribute('clip-path');cp","l?.removeAttribute('clip-path');cp")
assert not re.search('Lantern Walk|Kite School|Wind Flags',s)
open(R+'Rise Loom.html','w').write(s); print(len(T),len(n),len(e)); print(re.findall(r'(?i).{60}festival.{40}',s)[:8]); 
k=s.index('SAY='); print(s[k:k+900])

# Dot map: same list as Loom, written for people and future agents
CH={'Alchemy':'1','Fermentation':'1, 7','Aether':'1, 2, 5','Ethylene':'1, 5','Silicon':'1, 13','Mineral names':'1, 13','DNA helix':'1','Plasmid':'10','Biochemistry':'7','Test it first':'15','Exploration':'15','Knowledge':'15','Crew':'11','Light vs dark':'12','Characters':'11','Intro screen':'3','Devour path to the end':'12'}
rows=sorted(T,key=lambda t:(-len(t[1]+t[2]),t[0]))
o=['# Dot map','','**● in the game code. ○ open idea.** Code was read from the 24 December, 4:03 PM copy.','',
'Rows that cross the most rooms come first. Those are the overlaps. **Change** points to [STORY_AND_CHANGES.md](STORY_AND_CHANGES.md).','',
'| Thread | '+' | '.join(H)+' | Change |','|---|'+'---|'*(len(H)+1)]
for a,c,p,l,x in rows: o.append(f'| {a} | '+' | '.join('●' if k in c else '○' if k in p else '' for k in H)+f' | {CH.get(a,"")} |')
o+=['| *next idea* |'+' |'*(len(H)+1),'','## Rules for future agents','',
'1. **This map stays open.** Only the version 1 change list is closed.',
'2. Add a thread or a dot freely. Ask the person before removing one.',
'3. A dot is a proposal about where an idea belongs. It is a place to look, and a claim still needs its own source.',
'4. A dot turns from ○ to ● only after someone sees it in the game code.',
'5. The reason for a link lives in Loom. Click the thread there.',
'6. Edit the list in `review/build_rise_loom.py`, then run it. It rebuilds this file, Rise Loom and the dot plan in GOAL.md together.','',
'The first dot map, with side voices, is section 4 of [THREADS_AND_ROOMS.md](THREADS_AND_ROOMS.md). Keep it as history.','']
open(R+'../DOT_MAP.md','w').write('\n'.join(o))

# Detailed dot plan inside GOAL.md, between the two markers
G=R+'../GOAL.md';g=open(G).read();A='<!-- DOTS START: built by review/build_rise_loom.py -->';Z='<!-- DOTS END -->'
assert g.count(A)==1 and g.count(Z)==1
d=['','## Dot plan: every idea, its rooms and its next step','','**● in the game code. ○ open idea.** Always open: add ideas any time. Rows crossing the most rooms come first. **Change** is the number in [STORY_AND_CHANGES.md](STORY_AND_CHANGES.md).','','| Thread | '+' | '.join(H)+' | What we know | Next step | Change |','|---|'+'---|'*(len(H)+3)]
for a,c,p,l,x in rows: d.append(f'| **{a}** | '+' | '.join('●' if k in c else '○' if k in p else '' for k in H)+f' | {l} | {x} | {CH.get(a,"")} |')
d+=['','Rules for changing dots: [DOT_MAP.md](DOT_MAP.md). The first dots, with side voices: [FIRST_PLAN.md](FIRST_PLAN.md).','']
open(G,'w').write(g[:g.index(A)+len(A)]+'\n'.join(d)+g[g.index(Z):])
