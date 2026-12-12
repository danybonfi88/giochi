# Categorie de "Il Pavimento": foto da Wikipedia (titolo inglese), bandiere da flagcdn.
# Formato voce: "RISPOSTA|Titolo Wikipedia|altre risposte accettate (separate da /)"
import json
C = {}
def cat(id, nome, emoji, righe, tipo='wiki'):
    voci = []
    for r in righe.strip().split('\n'):
        p = [x.strip() for x in r.split('|')]
        v = {'r': p[0].upper()}
        if tipo == 'wiki': v['w'] = p[1]
        else: v['f'] = p[1]
        if len(p) > 2 and p[2]: v['alt'] = [a.strip().upper() for a in p[2].split('/')]
        voci.append(v)
    C[id] = {'id': id, 'nome': nome, 'emoji': emoji, 'tipo': tipo, 'voci': voci}

cat('bandiere', 'Bandiere', '🏳️', '''
Italia|it
Francia|fr
Germania|de
Spagna|es
Portogallo|pt
Regno Unito|gb|Inghilterra
Irlanda|ie
Belgio|be
Paesi Bassi|nl|Olanda
Svizzera|ch
Austria|at
Grecia|gr
Svezia|se
Norvegia|no
Finlandia|fi
Danimarca|dk
Polonia|pl
Croazia|hr
Ucraina|ua
Russia|ru
Turchia|tr
Stati Uniti|us|America/USA
Canada|ca
Messico|mx
Brasile|br
Argentina|ar
Cile|cl
Colombia|co
Giappone|jp
Cina|cn
Corea del Sud|kr
India|in
Australia|au
Nuova Zelanda|nz
Sudafrica|za
Egitto|eg
Marocco|ma
Nigeria|ng
Kenya|ke
Giamaica|jm
Cuba|cu
Israele|il
Arabia Saudita|sa
Ungheria|hu
Romania|ro
Albania|al
Islanda|is
Scozia|gb-sct
Galles|gb-wls
Vietnam|vn
Thailandia|th
Perù|pe
Uruguay|uy
Senegal|sn
Ghana|gh
''', tipo='flag')

cat('monumenti', 'Monumenti', '🏛️', '''
Colosseo|Colosseum
Torre Eiffel|Eiffel Tower
Statua della Libertà|Statue of Liberty
Big Ben|Big Ben
Torre di Pisa|Leaning Tower of Pisa|Torre pendente
Taj Mahal|Taj Mahal
Grande Muraglia|Great Wall of China|Muraglia cinese
Piramidi di Giza|Giza pyramid complex|Piramidi
Sfinge|Great Sphinx of Giza
Machu Picchu|Machu Picchu
Cristo Redentore|Christ the Redeemer (statue)
Sagrada Família|Sagrada Família
Opera di Sydney|Sydney Opera House
Golden Gate|Golden Gate Bridge
Partenone|Parthenon
Stonehenge|Stonehenge
Arco di Trionfo|Arc de Triomphe
Burj Khalifa|Burj Khalifa
Empire State Building|Empire State Building
Petra|Petra
Chichén Itzá|Chichen Itza
Angkor Wat|Angkor Wat
Tower Bridge|Tower Bridge
Duomo di Milano|Milan Cathedral
Basilica di San Pietro|St. Peter's Basilica|San Pietro
Fontana di Trevi|Trevi Fountain
Ponte Vecchio|Ponte Vecchio
Notre-Dame|Notre-Dame de Paris
Cremlino|Moscow Kremlin
Moai|Moai|Isola di Pasqua
Porta di Brandeburgo|Brandenburg Gate
Atomium|Atomium
Alhambra|Alhambra
Mont-Saint-Michel|Mont-Saint-Michel
Castello di Neuschwanstein|Neuschwanstein Castle
Space Needle|Space Needle
CN Tower|CN Tower
Mole Antonelliana|Mole Antonelliana
Pantheon|Pantheon, Rome
Arena di Verona|Verona Arena
''')

cat('animali', 'Animali', '🦁', '''
Leone|Lion
Tigre|Tiger
Elefante|Elephant
Giraffa|Giraffe
Zebra|Zebra
Ippopotamo|Hippopotamus
Rinoceronte|Rhinoceros
Gorilla|Gorilla
Canguro|Kangaroo
Koala|Koala
Panda|Giant panda
Orso polare|Polar bear
Pinguino|Penguin
Delfino|Dolphin
Squalo|Shark
Polpo|Octopus
Tartaruga|Turtle
Coccodrillo|Crocodile
Camaleonte|Chameleon
Fenicottero|Flamingo
Gufo|Owl|Civetta
Aquila|Eagle
Pavone|Peafowl
Pappagallo|Parrot
Lupo|Wolf
Volpe|Fox
Riccio|Hedgehog
Scoiattolo|Squirrel
Castoro|Beaver
Procione|Raccoon
Lama|Llama|Alpaca
Cammello|Camel|Dromedario
Ghepardo|Cheetah
Bradipo|Sloth
Lontra|Otter
Medusa|Jellyfish
Cavalluccio marino|Seahorse
Tucano|Toucan
Suricato|Meerkat
''')

cat('frutta', 'Frutta e verdura', '🍎', '''
Mela|Apple
Banana|Banana
Arancia|Orange (fruit)
Limone|Lemon
Fragola|Strawberry
Ciliegia|Cherry
Anguria|Watermelon|Cocomero
Melone|Melon
Ananas|Pineapple
Kiwi|Kiwifruit
Mango|Mango
Uva|Grape
Pera|Pear
Pesca|Peach
Albicocca|Apricot
Fico|Common fig
Melograno|Pomegranate
Mirtillo|Blueberry
Lampone|Raspberry
Cocco|Coconut|Noce di cocco
Avocado|Avocado
Pomodoro|Tomato
Carota|Carrot
Patata|Potato
Melanzana|Eggplant
Zucchina|Zucchini
Peperone|Bell pepper
Broccoli|Broccoli
Cavolfiore|Cauliflower
Carciofo|Artichoke
Asparago|Asparagus
Cipolla|Onion
Aglio|Garlic
Zucca|Pumpkin
Mais|Maize|Pannocchia
Funghi|Edible mushroom|Fungo
Cetriolo|Cucumber
Lattuga|Lettuce|Insalata
Ravanello|Radish
Papaya|Papaya
''')

cat('piatti', 'Piatti italiani', '🍝', '''
Pizza|Pizza
Lasagne|Lasagna
Carbonara|Carbonara
Tiramisù|Tiramisu
Risotto|Risotto
Arancini|Arancini|Arancine
Cannoli|Cannoli|Cannolo
Gelato|Gelato
Pesto|Pesto
Bruschetta|Bruschetta
Focaccia|Focaccia
Panettone|Panettone
Gnocchi|Gnocchi
Ossobuco|Ossobuco
Parmigiana|Parmigiana
Polenta|Polenta
Piadina|Piadina
Supplì|Supplì
Caprese|Caprese salad
Ravioli|Ravioli
Tortellini|Tortellini
Prosciutto|Prosciutto
Mozzarella|Mozzarella
Burrata|Burrata
Panna cotta|Panna cotta
Maritozzo|Maritozzo
Sfogliatella|Sfogliatella
Babà|Rum baba
Cantucci|Biscotti|Biscotti di Prato
Amatriciana|Amatriciana sauce
Cacio e pepe|Cacio e pepe
Minestrone|Minestrone
Espresso|Espresso|Caffè
Cappuccino|Cappuccino
Pandoro|Pandoro
Calzone|Calzone
Cassata|Cassata
Zabaione|Zabaglione
Parmigiano|Parmigiano Reggiano
Spaghetti|Spaghetti
''')

cat('strumenti', 'Strumenti musicali', '🎸', '''
Chitarra|Guitar
Chitarra elettrica|Electric guitar
Pianoforte|Piano
Violino|Violin
Violoncello|Cello
Contrabbasso|Double bass
Arpa|Harp
Batteria|Drum kit
Tromba|Trumpet
Trombone|Trombone
Sassofono|Saxophone|Sax
Clarinetto|Clarinet
Flauto traverso|Western concert flute|Flauto
Oboe|Oboe
Fagotto|Bassoon
Fisarmonica|Accordion
Armonica|Harmonica|Armonica a bocca
Ukulele|Ukulele
Banjo|Banjo
Mandolino|Mandolin
Organo|Pipe organ
Xilofono|Xylophone
Tamburello|Tambourine
Maracas|Maracas
Triangolo|Triangle (musical instrument)
Cornamusa|Bagpipes
Tuba|Tuba
Corno|French horn
Sitar|Sitar
Didgeridoo|Didgeridoo
Bongo|Bongo drum|Bonghi
Timpano|Timpani|Timpani
Campane tubolari|Tubular bells
Theremin|Theremin
Sintetizzatore|Synthesizer
Nacchere|Castanets
''')

cat('trasporti', 'Mezzi di trasporto', '🚂', '''
Bicicletta|Bicycle|Bici
Monopattino|Kick scooter
Motocicletta|Motorcycle|Moto
Scooter|Scooter (motorcycle)|Vespa
Autobus|Bus|Pullman
Tram|Tram
Treno|Train
Metropolitana|Rapid transit|Metro
Aereo|Airplane
Elicottero|Helicopter
Mongolfiera|Hot air balloon
Dirigibile|Airship|Zeppelin
Nave da crociera|Cruise ship|Nave
Barca a vela|Sailboat|Veliero
Gondola|Gondola
Sottomarino|Submarine
Canoa|Canoe|Kayak
Trattore|Tractor
Ruspa|Excavator|Escavatore
Camion|Truck
Ambulanza|Ambulance
Camper|Recreational vehicle
Funivia|Aerial lift|Cabinovia
Risciò|Rickshaw
Segway|Segway
Hovercraft|Hovercraft
Razzo|Rocket
Space Shuttle|Space Shuttle|Navetta spaziale
Taxi|Taxicab
Limousine|Limousine
Go-kart|Kart racing|Kart
Slitta|Sled
Skateboard|Skateboard
Pattini a rotelle|Roller skates
Carrozza|Carriage
Jet ski|Personal water craft|Moto d'acqua
''')

cat('spazio', 'Spazio', '🪐', '''
Luna|Moon
Sole|Sun
Mercurio|Mercury (planet)
Venere|Venus
Terra|Earth
Marte|Mars
Giove|Jupiter
Saturno|Saturn
Urano|Uranus
Nettuno|Neptune
Plutone|Pluto
Cometa|Comet
Asteroide|Asteroid
Galassia|Galaxy
Via Lattea|Milky Way
Nebulosa|Nebula
Buco nero|Black hole
Stazione spaziale|International Space Station|ISS
Telescopio Hubble|Hubble Space Telescope|Hubble
Aurora boreale|Aurora|Aurora
Eclissi solare|Solar eclipse|Eclissi
Meteorite|Meteorite
Astronauta|Astronaut
Razzo Saturn V|Saturn V|Saturn V
Rover su Marte|Curiosity (rover)|Curiosity
Satellite|Satellite
Costellazione di Orione|Orion (constellation)|Orione
Stella cadente|Meteoroid|Meteora
Cratere|Impact crater
Anelli di Saturno|Rings of Saturn
''')

cat('cani', 'Razze di cani', '🐕', '''
Labrador|Labrador Retriever
Golden Retriever|Golden Retriever
Pastore tedesco|German Shepherd
Bulldog|Bulldog|Bulldog inglese
Bulldog francese|French Bulldog
Barboncino|Poodle
Beagle|Beagle
Chihuahua|Chihuahua (dog)
Carlino|Pug
Bassotto|Dachshund
Husky|Siberian Husky
Dalmata|Dalmatian dog
Border Collie|Border Collie
Boxer|Boxer (dog)
Dobermann|Dobermann
Rottweiler|Rottweiler
Alano|Great Dane
San Bernardo|St. Bernard (dog)
Chow Chow|Chow Chow
Shih Tzu|Shih Tzu
Yorkshire|Yorkshire Terrier
Jack Russell|Jack Russell Terrier
Corgi|Pembroke Welsh Corgi
Levriero|Greyhound
Shiba|Shiba Inu
Akita|Akita (dog)
Maltese|Maltese dog
Cocker|English Cocker Spaniel
Bovaro del Bernese|Bernese Mountain Dog
Pastore australiano|Australian Shepherd
Samoiedo|Samoyed dog
Volpino di Pomerania|Pomeranian dog|Pomerania
''')

cat('fiori', 'Fiori e piante', '🌻', '''
Girasole|Common sunflower
Rosa|Rose
Tulipano|Tulip
Margherita|Bellis perennis
Orchidea|Orchid
Lavanda|Lavandula
Papavero|Papaver rhoeas
Giglio|Lilium
Ortensia|Hydrangea
Cactus|Cactus
Ciliegio in fiore|Cherry blossom|Sakura
Ninfea|Nymphaeaceae
Loto|Nelumbo nucifera
Dente di leone|Taraxacum|Tarassaco/Soffione
Stella di Natale|Poinsettia
Bonsai|Bonsai
Palma|Arecaceae
Quercia|Oak
Abete|Fir
Bambù|Bamboo
Felce|Fern
Edera|Hedera
Aloe|Aloe vera
Venere acchiappamosche|Venus flytrap|Dionea
Glicine|Wisteria
Narciso|Narcissus (plant)
Iris|Iris (plant)
Peonia|Peony
Camelia|Camellia
Baobab|Adansonia
Olivo|Olive|Ulivo
Mimosa|Acacia dealbata
''')

cat('dinosauri', 'Dinosauri e preistoria', '🦖', '''
Tirannosauro|Tyrannosaurus|T-Rex
Triceratopo|Triceratops
Stegosauro|Stegosaurus
Velociraptor|Velociraptor
Brachiosauro|Brachiosaurus
Diplodoco|Diplodocus
Pterodattilo|Pterodactylus|Pteranodonte
Anchilosauro|Ankylosaurus
Spinosauro|Spinosaurus
Parasaurolofo|Parasaurolophus
Mammut|Woolly mammoth
Tigre dai denti a sciabola|Smilodon|Smilodonte
Ammonite|Ammonoidea
Trilobite|Trilobite
Archaeopteryx|Archaeopteryx
Plesiosauro|Plesiosauria
Allosauro|Allosaurus
Iguanodonte|Iguanodon
Pachicefalosauro|Pachycephalosaurus
Dimetrodonte|Dimetrodon
Megalodonte|Megalodon
Ittiosauro|Ichthyosaurus
Mosasauro|Mosasaurus
Carnotauro|Carnotaurus
Dodo|Dodo
''')

cat('citta', 'Città italiane', '🇮🇹', '''
Roma|Rome
Milano|Milan
Napoli|Naples
Venezia|Venice
Firenze|Florence
Torino|Turin
Bologna|Bologna
Genova|Genoa
Palermo|Palermo
Pisa|Pisa
Verona|Verona
Siena|Siena
Bari|Bari
Matera|Matera
Catania|Catania
Trieste|Trieste
Como|Como
Bergamo|Bergamo
Assisi|Assisi
Cagliari|Cagliari
Lecce|Lecce
Perugia|Perugia
Positano|Positano
Portofino|Portofino
Taormina|Taormina
Alberobello|Alberobello
Cinque Terre|Cinque Terre
San Gimignano|San Gimignano
Amalfi|Amalfi
Capri|Capri
Pompei|Pompeii
Padova|Padua
''')

cat('casa', 'Oggetti di casa', '🏠', '''
Frigorifero|Refrigerator|Frigo
Lavatrice|Washing machine
Tostapane|Toaster
Forno a microonde|Microwave oven|Microonde
Frullatore|Blender
Moka|Moka pot|Caffettiera
Bollitore|Kettle
Ferro da stiro|Clothes iron
Aspirapolvere|Vacuum cleaner
Phon|Hair dryer|Asciugacapelli
Lavastoviglie|Dishwasher
Divano|Couch
Sedia a dondolo|Rocking chair
Lampadina|Incandescent light bulb
Ombrello|Umbrella
Forbici|Scissors
Grattugia|Grater
Mestolo|Ladle (spoon)
Cavatappi|Corkscrew
Apriscatole|Can opener
Tagliere|Cutting board
Mattarello|Rolling pin
Scopa|Broom
Secchio|Bucket
Appendiabiti|Clothes hanger|Gruccia
Sveglia|Alarm clock
Termometro|Thermometer
Chiave inglese|Wrench
Martello|Hammer
Cacciavite|Screwdriver
Lucchetto|Padlock
Candela|Candle
Clessidra|Hourglass
Specchio|Mirror
Spazzolino|Toothbrush
Ventilatore|Mechanical fan
''')

cat('sport', 'Attrezzi sportivi', '⚽', '''
Pallone da calcio|Ball (association football)
Pallone da basket|Basketball (ball)
Pallina da tennis|Tennis ball
Racchetta da tennis|Racket (sports equipment)|Racchetta
Mazza da baseball|Baseball bat
Mazza da golf|Golf club
Pallina da golf|Golf ball
Volano|Shuttlecock
Bilanciere|Barbell
Manubrio|Dumbbell|Pesi
Guantoni da boxe|Boxing glove
Sci|Ski
Snowboard|Snowboard
Tavola da surf|Surfboard
Pattini da ghiaccio|Ice skate
Disco da hockey|Hockey puck
Mazza da hockey|Ice hockey stick
Freccette|Darts
Arco|Bow and arrow
Scacchiera|Chessboard|Scacchi
Biliardo|Pool (cue sports)
Ping pong|Table tennis
Canestro|Backboard (basketball)
Porta da calcio|Goal (sport)
Kettlebell|Kettlebell
Fioretto|Foil (fencing)|Scherma
Pallone da rugby|Rugby ball
Bocce|Bocce
Frisbee|Frisbee
Trampolino|Trampoline
''')

cat('insetti', 'Insetti e animaletti', '🐞', '''
Coccinella|Coccinellidae
Ape|Honey bee
Vespa|Wasp
Farfalla|Butterfly
Formica|Ant
Libellula|Dragonfly
Mantide religiosa|Mantis religiosa|Mantide
Cavalletta|Grasshopper
Scarabeo|Beetle
Lucciola|Firefly
Ragno|Spider
Scorpione|Scorpion
Lumaca|Snail|Chiocciola
Lombrico|Earthworm
Zanzara|Mosquito
Mosca|Housefly
Scarafaggio|Cockroach
Bruco|Caterpillar
Millepiedi|Millipede
Cicala|Cicada
Granchio|Crab
Stella marina|Starfish
Riccio di mare|Sea urchin
Rana|Frog
Geco|Gecko
Pipistrello|Bat
Criceto|Hamster
Talpa|Mole (animal)
''')

json.dump({'_nota': 'Ogni voce: r = risposta (MAIUSCOLO), w = titolo di Wikipedia inglese (la foto è quella della voce), f = codice bandiera flagcdn, alt = altre risposte accettate. Le voci senza foto vengono saltate da sole.', 'categorie': list(C.values())}, open('/home/claude/giochi/giochi/pavimento/categorie.json', 'w'), ensure_ascii=False, indent=1)
print({k: len(v['voci']) for k, v in C.items()})
