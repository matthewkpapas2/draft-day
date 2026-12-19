import json,re
d=json.load(open('data.json'))
DROP={'Takis','Pachycephalosaurus','Archaeopteryx','Allosaurus','Saber-toothed cat','Betelgeuse','Titan (moon)','Europa (moon)',"Halley's Comet",'Banshee','Griffin','Google Classroom','BeReal','Connor McDavid'}
REN={'Smilodon':'Saber-toothed tiger','Pterodactylus':'Pterodactyl','Pitaya':'Dragon fruit','Twitter':'Twitter / X','Tutankhamun':'King Tut','Kiwifruit':'Kiwi','The Legend of Zelda: Breath of the Wild':'Zelda: Breath of the Wild','Animal Crossing: New Horizons':'Animal Crossing','Chipotle Mexican Grill':'Chipotle','SpongeBob SquarePants (character)':'SpongeBob','International Space Station':'Space Station','Tyrannosaurus':'T. rex','Grand Theft Auto V':'GTA V','Sonic the Hedgehog (character)':'Sonic','Loki (Marvel Comics)':'Loki'}
KIND={'Animals':('Animal',145),'Snacks & Food':('Food',55),'Video Games':('Video game',300),'Musicians':('Musician',350),'Superheroes & Villains':('Character',25),'Dinosaurs & Prehistoric':('Prehistoric',120),'Fast Food Chains':('Restaurant',85),'Space':('Space',265),'Athletes':('Athlete',190),'Historical Legends':('History',70),'Mythical Creatures':('Myth',320),'Fruits':('Fruit',10),'Apps & Websites':('App',230),'Cartoon Characters':('Cartoon',100)}
cats=[]
for c,v in d.items():
    items=[[re.sub(r' \([^)]*\)$','',REN.get(t,t)),n] for t,e,n in v['items'] if n and n>50000 and t not in DROP]
    if len(items)>=12: cats.append({"name":c,"kind":KIND[c][0],"hue":KIND[c][1],"items":items})
import sys
T=sys.argv[1] if len(sys.argv)>1 else 'template.html'; O=sys.argv[2] if len(sys.argv)>2 else 'index.html'
s=open(T).read().replace('__DATA__',json.dumps(cats,ensure_ascii=False).replace('<','\\u003c'))
open(O,'w').write(s); print(len(cats),'categories',sum(len(c['items']) for c in cats),'items')
