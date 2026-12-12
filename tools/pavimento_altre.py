# Il Pavimento — seconda ondata (dicembre 2026, Marco: 'le finiamo facilmente'):
# raddoppia le voci delle categorie esistenti e aggiunge 15 categorie nuove.
# Uso: python3 tools/pavimento_categorie.py && python3 tools/pavimento_altre.py
import json, os
P = os.path.join(os.path.dirname(__file__), '..', 'giochi', 'pavimento', 'categorie.json')
D = json.load(open(P))
CAT = {c['id']: c for c in D['categorie']}

def voci(righe, tipo='wiki'):
    out = []
    for r in righe.strip().split('\n'):
        p = [x.strip() for x in r.split('|')]
        v = {'r': p[0].upper()}
        if tipo == 'wiki': v['w'] = p[1]
        else: v['f'] = p[1]
        if len(p) > 2 and p[2]: v['alt'] = [a.strip().upper() for a in p[2].split('/')]
        out.append(v)
    return out

def aggiungi(id, righe, tipo='wiki'):
    c = CAT[id]; chiave = 'w' if tipo == 'wiki' else 'f'
    gia = {v[chiave] for v in c['voci']} | {v['r'] for v in c['voci']}
    for v in voci(righe, tipo):
        if v[chiave] not in gia and v['r'] not in gia: c['voci'].append(v); gia |= {v[chiave], v['r']}

def nuova(id, nome, emoji, righe):
    assert id not in CAT, id
    c = {'id': id, 'nome': nome, 'emoji': emoji, 'tipo': 'wiki', 'voci': []}
    CAT[id] = c; D['categorie'].append(c); aggiungi(id, righe)

# ------------------------------------------------------------ esistenti
aggiungi('bandiere', '''
Svezia|se
Lussemburgo|lu
Monaco|mc
San Marino|sm
Vaticano|va
Malta|mt
Cipro|cy
Slovenia|si
Slovacchia|sk
Repubblica Ceca|cz|Cechia
Serbia|rs
Bosnia|ba|Bosnia ed Erzegovina
Montenegro|me
Macedonia del Nord|mk
Bulgaria|bg
Moldavia|md
Bielorussia|by
Lituania|lt
Lettonia|lv
Estonia|ee
Georgia|ge
Armenia|am
Azerbaigian|az
Kazakistan|kz
Uzbekistan|uz
Mongolia|mn
Corea del Nord|kp
Taiwan|tw
Filippine|ph
Indonesia|id
Malesia|my
Singapore|sg
Cambogia|kh
Laos|la
Myanmar|mm|Birmania
Bangladesh|bd
Nepal|np
Bhutan|bt
Sri Lanka|lk
Pakistan|pk
Afghanistan|af
Iran|ir
Iraq|iq
Siria|sy
Libano|lb
Giordania|jo
Emirati Arabi|ae|Emirati Arabi Uniti
Qatar|qa
Kuwait|kw
Oman|om
Yemen|ye
Tunisia|tn
Algeria|dz
Libia|ly
Etiopia|et
Somalia|so
Tanzania|tz
Uganda|ug
Ruanda|rw
Congo|cd|Repubblica Democratica del Congo
Camerun|cm
Costa d'Avorio|ci
Mali|ml
Niger|ne
Ciad|td
Sudan|sd
Angola|ao
Mozambico|mz
Zimbabwe|zw
Zambia|zm
Botswana|bw
Namibia|na
Madagascar|mg
Mauritius|mu
Capo Verde|cv
Venezuela|ve
Ecuador|ec
Bolivia|bo
Paraguay|py
Panama|pa
Costa Rica|cr
Guatemala|gt
Honduras|hn
Nicaragua|ni
El Salvador|sv
Repubblica Dominicana|do
Haiti|ht
Bahamas|bs
Trinidad e Tobago|tt
Groenlandia|gl
Fiji|fj
Papua Nuova Guinea|pg
Samoa|ws
Irlanda del Nord|gb-nir
Unione Europea|eu|UE/Europa
''', tipo='flag')

aggiungi('monumenti', '''
Torre di Londra|Tower of London
Buckingham Palace|Buckingham Palace
London Eye|London Eye
Louvre|Louvre
Reggia di Versailles|Palace of Versailles|Versailles
Sacré-Cœur|Sacré-Cœur, Paris
Torre di Belém|Belém Tower
Acropoli|Acropolis of Athens
Colonna di Traiano|Trajan's Column
Foro Romano|Roman Forum
Castel Sant'Angelo|Castel Sant'Angelo
Basilica di San Marco|St Mark's Basilica|San Marco
Ponte di Rialto|Rialto Bridge|Rialto
Duomo di Firenze|Florence Cathedral|Santa Maria del Fiore
Reggia di Caserta|Royal Palace of Caserta
Trulli|Trullo
Valle dei Templi|Valle dei Templi
Torre di Hercules|Tower of Hercules
Muro di Berlino|Berlin Wall
Reichstag|Reichstag building
Cattedrale di Colonia|Cologne Cathedral|Duomo di Colonia
Ponte Carlo|Charles Bridge
Castello di Praga|Prague Castle
Parlamento di Budapest|Hungarian Parliament Building
Piazza Rossa|Red Square
Cattedrale di San Basilio|Saint Basil's Cathedral|San Basilio
Hagia Sophia|Hagia Sophia|Santa Sofia
Moschea Blu|Blue Mosque, Istanbul
Città Proibita|Forbidden City
Tempio del Cielo|Temple of Heaven
Esercito di terracotta|Terracotta Army|Guerrieri di terracotta
Tokyo Tower|Tokyo Tower
Tokyo Skytree|Tokyo Skytree
Monte Rushmore|Mount Rushmore
Casa Bianca|White House
Campidoglio di Washington|United States Capitol|Capitol
Lincoln Memorial|Lincoln Memorial
Gateway Arch|Gateway Arch
Hollywood Sign|Hollywood Sign|Scritta Hollywood
Brooklyn Bridge|Brooklyn Bridge|Ponte di Brooklyn
One World Trade Center|One World Trade Center
Chrysler Building|Chrysler Building
Teotihuacan|Teotihuacan
Torri Petronas|Petronas Towers
Marina Bay Sands|Marina Bay Sands
Burj al Arab|Burj Al Arab
Abu Simbel|Abu Simbel
Kremlino|Moscow Kremlin
Castello di Edimburgo|Edinburgh Castle
Big Ben|Big Ben
Statua della Sirenetta|The Little Mermaid (statue)|Sirenetta
Manneken Pis|Manneken Pis
Fontana di Nettuno|Fountain of Neptune, Bologna|Nettuno
Torre degli Asinelli|Two Towers, Bologna|Due Torri
Palazzo Ducale|Doge's Palace
Ponte dei Sospiri|Bridge of Sighs
Cupola di San Pietro|St. Peter's Square|Piazza San Pietro
''')

aggiungi('animali', '''
Gatto|Cat
Cane|Dog
Cavallo|Horse
Mucca|Cattle|Vacca
Maiale|Pig
Pecora|Sheep
Capra|Goat
Gallina|Chicken
Anatra|Duck
Oca|Goose
Coniglio|Rabbit
Asino|Donkey
Cervo|Deer
Alce|Moose
Bisonte|Bison
Orso bruno|Brown bear|Orso
Lince|Lynx
Leopardo|Leopard
Giaguaro|Jaguar
Puma|Cougar
Iena|Hyena
Facocero|Common warthog
Gnu|Wildebeest
Antilope|Antelope
Orango|Orangutan
Scimpanzé|Chimpanzee
Babbuino|Baboon
Lemure|Lemur
Ornitorinco|Platypus
Armadillo|Armadillo
Formichiere|Anteater
Tasso|Badger
Puzzola|Skunk
Panda rosso|Red panda
Foca|Seal|Pinniped
Tricheco|Walrus
Balena|Whale
Orca|Orca
Struzzo|Ostrich
Cigno|Swan
Pellicano|Pelican
Avvoltoio|Vulture
Ermellino|Stoat
Tapiro|Tapir
Capibara|Capybara
''')

aggiungi('frutta', '''
Mandarino|Mandarin orange
Pompelmo|Grapefruit
Lime|Lime (fruit)
Prugna|Plum|Susina
Cachi|Persimmon
Ribes|Redcurrant
Mora|Blackberry
Castagna|Chestnut
Noce|Walnut
Nocciola|Hazelnut
Mandorla|Almond
Pistacchio|Pistachio
Arachide|Peanut|Nocciolina
Dattero|Date palm
Litchi|Lychee
Frutto della passione|Passion fruit|Maracuja
Pitaya|Pitaya|Frutto del drago
Carambola|Carambola
Nespola|Loquat
Mela cotogna|Quince
Uva spina|Gooseberry
Fava|Vicia faba
Pisello|Pea
Fagiolino|Green bean
Ceci|Chickpea
Lenticchie|Lentil
Spinaci|Spinach
Rucola|Eruca vesicaria|Rucola
Cavolo|Cabbage
Cavolini di Bruxelles|Brussels sprout
Finocchio|Fennel
Sedano|Celery
Porro|Leek
Barbabietola|Beetroot|Rapa rossa
Radicchio|Radicchio
Peperoncino|Chili pepper
Zenzero|Ginger
Patata dolce|Sweet potato|Patata americana
Olive|Olive
Cocomero giallo|Canary melon
''')

aggiungi('piatti', '''
Pasta alla Norma|Pasta alla Norma|Norma
Pizza margherita|Pizza Margherita|Margherita
Pasta e fagioli|Pasta e fagioli
Fettuccine Alfredo|Fettuccine Alfredo
Tagliatelle al ragù|Bolognese sauce|Ragù/Bolognese
Orecchiette|Orecchiette
Trofie al pesto|Trofie|Trofie
Pici|Pici
Spaghetti alle vongole|Spaghetti alle vongole|Vongole
Risotto alla milanese|Risotto alla milanese
Cotoletta alla milanese|Cotoletta|Cotoletta
Vitello tonnato|Vitello tonnato
Saltimbocca|Saltimbocca
Bistecca alla fiorentina|Bistecca alla fiorentina|Fiorentina
Porchetta|Porchetta
Lampredotto|Lampredotto
Arrosticini|Arrosticini
Frittata|Frittata
Crostini|Crostini
Ribollita|Ribollita
Panzanella|Panzanella
Pappa al pomodoro|Pappa al pomodoro
Fritto misto|Fritto misto
Baccalà|Bacalhau|Stoccafisso
Caponata|Caponata
Pasta con le sarde|Pasta con le sarde
Panelle|Panelle
Granita|Granita
Brioche col tuppo|Brioche|Brioche
Pastiera|Pastiera
Struffoli|Struffoli
Zeppole|Zeppole
Torrone|Torrone
Amaretti|Amaretti di Saronno
Baci di dama|Baci di dama
Seadas|Seada|Sebadas
Culurgiones|Culurgiones
Pane carasau|Pane carasau|Carasau
Grissini|Grissini
Tigelle|Tigella
Gnocco fritto|Gnocco fritto
Passatelli|Passatelli
Cappelletti|Cappelletti
Agnolotti|Agnolotti
Bagna càuda|Bagna càuda
Taralli|Taralli
Pizzoccheri|Pizzoccheri
Canederli|Knödel|Knödel
Strudel|Strudel
Mortadella|Mortadella
Salame|Salami
Nduja|Nduja
Pecorino|Pecorino Romano
Gorgonzola|Gorgonzola
Ricotta|Ricotta
Limoncello|Limoncello
Spritz|Spritz Veneziano
Negroni|Negroni
Bellini|Bellini (cocktail)
Ciabatta|Ciabatta
''')

aggiungi('strumenti', '''
Clavicembalo|Harpsichord
Celesta|Celesta
Viola|Viola
Ottavino|Piccolo|Flauto ottavino
Flauto dolce|Recorder (musical instrument)
Corno inglese|Cor anglais
Cornetta|Cornet
Flicorno|Flugelhorn
Basso elettrico|Bass guitar
Chitarra classica|Classical guitar
Arpa celtica|Celtic harp
Lira|Lyre
Liuto|Lute
Balalaika|Balalaika
Bouzouki|Bouzouki
Koto|Koto (instrument)
Shamisen|Shamisen
Erhu|Erhu
Kalimba|Mbira|Mbira
Steel drum|Steelpan|Steelpan
Djembe|Djembe
Cajón|Cajón|Cajon
Gong|Gong
Glockenspiel|Glockenspiel
Vibrafono|Vibraphone
Marimba|Marimba
Campanaccio|Cowbell (instrument)
Piatti|Cymbal
Tamburo|Snare drum|Rullante
Grancassa|Bass drum
Washboard|Washboard (musical instrument)|Asse per lavare
Scacciapensieri|Jew's harp
Ocarina|Ocarina
Zampogna|Zampogna
Organetto|Diatonic button accordion
Bandoneón|Bandoneon
Mellotron|Mellotron
Giradischi|Phonograph|Grammofono
Metronomo|Metronome
Diapason|Tuning fork
''')

aggiungi('trasporti', '''
Treno a vapore|Steam locomotive|Locomotiva a vapore
Treno ad alta velocità|High-speed rail|Frecciarossa
Monorotaia|Monorail
Filobus|Trolleybus
Autobus a due piani|Double-decker bus
Scuolabus|School bus
Furgone|Van
Pick-up|Pickup truck
Camion dei pompieri|Fire engine|Autopompa
Auto della polizia|Police car|Volante
Carro attrezzi|Tow truck
Betoniera|Concrete mixer
Gru|Crane (machine)
Muletto|Forklift
Mietitrebbia|Combine harvester
Quad|All-terrain vehicle
Motoslitta|Snowmobile
Gatto delle nevi|Snowcat
Bob|Bobsleigh
Tandem|Tandem bicycle
Monociclo|Unicycle
Triciclo|Tricycle
Hoverboard|Self-balancing scooter
Paracadute|Parachute
Deltaplano|Hang gliding
Aliante|Glider (sailplane)
Idrovolante|Floatplane
Jet privato|Business jet
Aereo di linea|Airliner
Caccia|Fighter aircraft
Drone|Unmanned aerial vehicle
Traghetto|Ferry
Rimorchiatore|Tugboat
Petroliera|Oil tanker
Nave portacontainer|Container ship
Yacht|Yacht
Catamarano|Catamaran
Motoscafo|Motorboat
Pedalò|Pedalo
Zattera|Raft
Galeone|Galleon
Rompighiaccio|Icebreaker
Portaerei|Aircraft carrier
Vaporetto|Vaporetto
Funicolare|Funicular
Scala mobile|Escalator
Ascensore|Elevator
Carrozzina|Baby transport|Passeggino
''')

aggiungi('spazio', '''
Sistema solare|Solar System
Cerere|Ceres (dwarf planet)
Ganimede|Ganymede (moon)
Io|Io (moon)
Europa|Europa (moon)
Titano|Titan (moon)
Encelado|Enceladus
Phobos|Phobos (moon)
Caronte|Charon (moon)
Cometa di Halley|Halley's Comet
Nebulosa del Granchio|Crab Nebula
Nebulosa di Orione|Orion Nebula
Pilastri della creazione|Pillars of Creation
Galassia di Andromeda|Andromeda Galaxy|Andromeda
Grande Nube di Magellano|Large Magellanic Cloud
Pleiadi|Pleiades
Orsa Maggiore|Ursa Major|Grande Carro
Grande Macchia Rossa|Great Red Spot
Macchie solari|Sunspot
Eclissi lunare|Lunar eclipse
Luna piena|Full moon
Allunaggio|Apollo 11
Tuta spaziale|Space suit
Sputnik|Sputnik 1
Laika|Laika
Voyager|Voyager 1
James Webb|James Webb Space Telescope
Radiotelescopio|Radio telescope
Osservatorio|Observatory
Planetario|Planetarium
Falcon 9|Falcon 9
Starship|SpaceX Starship
Rover Perseverance|Perseverance (rover)|Perseverance
Lander lunare|Apollo Lunar Module|Modulo lunare
Stazione Mir|Mir
Cratere Meteor|Meteor Crater
Supernova|Supernova
Nana bianca|White dwarf
Quasar|Quasar
Via Lattea dalla Terra|Zodiacal light
''')

aggiungi('cani', '''
Barboncino toy|Toy Poodle
Schnauzer|Miniature Schnauzer
Terranova|Newfoundland dog
Leonberger|Leonberger
Mastino napoletano|Neapolitan Mastiff
Cane corso|Cane Corso
Bracco italiano|Bracco Italiano
Spinone|Spinone Italiano
Lagotto|Lagotto Romagnolo
Volpino italiano|Volpino Italiano
Maremmano|Maremmano-Abruzzese Sheepdog|Pastore maremmano
Bulldog inglese|English Bulldog
Bull terrier|Bull Terrier
Pitbull|American Pit Bull Terrier
Staffordshire|Staffordshire Bull Terrier
Weimaraner|Weimaraner
Setter irlandese|Irish Setter
Bloodhound|Bloodhound|Segugio
Basset hound|Basset Hound
Whippet|Whippet
Levriero afgano|Afghan Hound
Saluki|Saluki
Borzoi|Borzoi
Pastore belga|Belgian Shepherd|Malinois
Collie|Rough Collie|Lassie
Shetland|Shetland Sheepdog
Old English Sheepdog|Old English Sheepdog|Bobtail
Pechinese|Pekingese
Lhasa Apso|Lhasa Apso
Papillon|Papillon dog
Cavalier King Charles|Cavalier King Charles Spaniel
Bichon frisé|Bichon Frise
West Highland|West Highland White Terrier|Westie
Scottish terrier|Scottish Terrier
Airedale|Airedale Terrier
Fox terrier|Smooth Fox Terrier
Alaskan Malamute|Alaskan Malamute
Akita americano|American Akita
Sharpei|Shar Pei
Dogo argentino|Dogo Argentino
Xoloitzcuintle|Xoloitzcuintle|Cane nudo messicano
Basenji|Basenji
Dalmata cucciolo|Dalmatian dog
''')

aggiungi('fiori', '''
Gerbera|Gerbera
Crisantemo|Chrysanthemum
Garofano|Dianthus caryophyllus
Fiordaliso|Centaurea cyanus
Viola del pensiero|Pansy
Begonia|Begonia
Geranio|Pelargonium
Azalea|Azalea
Rododendro|Rhododendron
Magnolia|Magnolia
Gelsomino|Jasminum
Gardenia|Gardenia
Calla|Zantedeschia
Anemone|Anemone
Ranuncolo|Ranunculus
Giacinto|Hyacinth (plant)
Mughetto|Lily of the valley
Bucaneve|Galanthus
Stella alpina|Edelweiss
Genziana|Gentiana
Bougainvillea|Bougainvillea
Ibisco|Hibiscus
Strelitzia|Strelitzia|Uccello del paradiso
Protea|Protea
Fiore di loto|Nelumbo nucifera
Rafflesia|Rafflesia arnoldii
Agave|Agave
Fico d'India|Opuntia
Sequoia|Sequoioideae
Salice piangente|Salix babylonica|Salice
Betulla|Birch
Acero|Maple
Ginkgo|Ginkgo biloba
Pino|Pine
Cipresso|Cupressus sempervirens
Muschio|Moss
Trifoglio|Clover
Quadrifoglio|Four-leaf clover
Vischio|Viscum album
Agrifoglio|Ilex aquifolium
Ortica|Urtica dioica
Basilico|Basil
''')

aggiungi('dinosauri', '''
Apatosauro|Apatosaurus
Brontosauro|Brontosaurus
Gallimimo|Gallimimus
Dilofosauro|Dilophosaurus
Baryonyx|Baryonyx
Giganotosauro|Giganotosaurus
Argentinosauro|Argentinosaurus
Protoceratopo|Protoceratops
Oviraptor|Oviraptor
Deinonico|Deinonychus
Compsognato|Compsognathus
Quetzalcoatlo|Quetzalcoatlus
Elasmosauro|Elasmosaurus
Stiracosauro|Styracosaurus
Edmontosauro|Edmontosaurus
Maiasaura|Maiasaura
Therizinosauro|Therizinosaurus
Microraptor|Microraptor
Ceratosauro|Ceratosaurus
Kentrosauro|Kentrosaurus
Ornitomimo|Ornithomimus
Rinoceronte lanoso|Woolly rhinoceros
Megaterio|Megatherium|Bradipo gigante
Glyptodon|Glyptodon
Alce irlandese|Irish elk
Uomo di Neanderthal|Neanderthal
Meganeura|Meganeura|Libellula gigante
Dunkleosteus|Dunkleosteus
Celacanto|Coelacanth
Uovo di dinosauro|Dinosaur egg
Fossile|Fossil
Ambra|Amber
''')

aggiungi('citta', '''
Ravenna|Ravenna
Parma|Parma
Modena|Modena
Ferrara|Ferrara
Mantova|Mantua
Cremona|Cremona
Brescia|Brescia
Trento|Trento
Bolzano|Bolzano
Udine|Udine
Aosta|Aosta
Cortina d'Ampezzo|Cortina d'Ampezzo|Cortina
Sanremo|Sanremo
Lucca|Lucca
Arezzo|Arezzo
Pienza|Pienza
Montepulciano|Montepulciano
Orvieto|Orvieto
Spoleto|Spoleto
Urbino|Urbino
Ancona|Ancona
Pescara|Pescara
L'Aquila|L'Aquila
Sorrento|Sorrento
Ravello|Ravello
Ischia|Ischia
Procida|Procida
Polignano a Mare|Polignano a Mare
Ostuni|Ostuni
Gallipoli|Gallipoli, Apulia
Tropea|Tropea
Reggio Calabria|Reggio Calabria
Cefalù|Cefalù
Siracusa|Syracuse, Sicily
Agrigento|Agrigento
Noto|Noto, Sicily
Ragusa|Ragusa, Sicily
Alghero|Alghero
Burano|Burano
Bellagio|Bellagio, Lombardy
Sirmione|Sirmione
Civita di Bagnoregio|Civita di Bagnoregio
''')

aggiungi('casa', '''
Lavello|Sink
Vasca da bagno|Bathtub
Doccia|Shower
Water|Toilet|WC
Bidet|Bidet
Cuscino|Pillow
Coperta|Blanket
Letto a castello|Bunk bed
Armadio|Wardrobe
Comodino|Nightstand
Libreria|Bookcase
Scrivania|Desk
Poltrona|Armchair
Amaca|Hammock
Tappeto|Carpet
Tenda|Curtain
Persiana|Window shutter
Lampadario|Chandelier
Abat-jour|Lampshade
Interruttore|Light switch
Presa elettrica|AC power plugs and sockets|Spina
Termosifone|Radiator (heating)
Camino|Fireplace
Stufa|Stove
Pentola a pressione|Pressure cooker
Padella|Frying pan
Colino|Colander|Scolapasta
Teiera|Teapot
Tazza|Mug
Bicchiere|Glass
Forchetta|Fork
Cucchiaio|Spoon
Coltello|Kitchen knife
Bacchette|Chopsticks
Spremiagrumi|Juicer
Bilancia|Weighing scale
Asciugamano|Towel
Spazzola|Hairbrush
Pettine|Comb
Rasoio|Razor
Mollette|Clothespin
Stendibiancheria|Clothes horse
Cesto|Basket
Pattumiera|Waste container|Cestino
Zerbino|Doormat
Campanello|Doorbell
Chiave|Key (lock)
Serratura|Lock and key
Cassaforte|Safe
''')

aggiungi('sport', '''
Pallone da pallavolo|Volleyball (ball)
Pallone da football|American football (ball)
Casco da football|Football helmet
Guantone da baseball|Baseball glove
Mazza da cricket|Cricket bat
Racchetta da padel|Padel (sport)|Padel
Racchetta da badminton|Badminton
Bastone da hockey prato|Field hockey
Pallanuoto|Water polo
Cuffia da nuoto|Swim cap
Occhialini|Goggles
Pinne|Swimfin
Boccaglio|Snorkeling
Canna da pesca|Fishing rod
Bocce da bowling|Bowling ball
Birilli|Bowling pin
Mazza da croquet|Croquet
Sacco da boxe|Punching bag
Ring|Boxing ring
Tatami|Tatami
Cintura nera|Black belt (martial arts)
Parastinchi|Shin guard
Tacchetti|Football boot|Scarpe da calcio
Fischietto|Whistle
Cronometro|Stopwatch
Medaglia d'oro|Gold medal
Coppa|Trophy
Podio|Podium
Bandierina|Corner flag
Ostacoli|Hurdling
Giavellotto|Javelin
Disco|Discus throw
Martello|Hammer throw
Asta|Pole vault
Pesi|Weightlifting
Parallele|Parallel bars
Anelli|Rings (gymnastics)
Cavallo con maniglie|Pommel horse
Trave|Balance beam
Clava|Indian club
Cerchio|Hoop rolling|Hula hoop
Corda per saltare|Skipping rope
Tavola da snowboard|Snowboard
Scarponi da sci|Ski boot
Casco da ciclismo|Bicycle helmet
''')

aggiungi('insetti', '''
Calabrone|Hornet
Bombo|Bumblebee
Cimice|Pentatomidae
Pulce|Flea
Pidocchio|Louse
Zecca|Tick
Acaro|Mite
Tarlo|Woodworm
Termite|Termite
Grillo|Cricket (insect)
Cervo volante|Lucanus cervus
Scarabeo stercorario|Dung beetle
Maggiolino|Cockchafer
Insetto stecco|Phasmatodea
Falena|Moth
Baco da seta|Bombyx mori
Bruco processionaria|Thaumetopoea pityocampa|Processionaria
Tarantola|Tarantula
Vedova nera|Latrodectus
Tarantola lupo|Wolf spider
Ape regina|Queen bee
Formica rossa|Red imported fire ant
Pesciolino d'argento|Silverfish
Forbicina|Earwig
Centopiedi|Centipede
Sanguisuga|Leech
Paguro|Hermit crab
Gambero|Shrimp
Aragosta|Lobster
Chiocciola di mare|Sea snail
Salamandra|Salamander
Tritone|Newt
Rospo|Toad
Topo|Mouse
Ratto|Rat
Scoiattolo volante|Flying squirrel
''')

# ------------------------------------------------------------ nuove
nuova('mondo', 'Città del mondo', '🌍', '''
Parigi|Paris
Londra|London
New York|New York City
Tokyo|Tokyo
Barcellona|Barcelona
Madrid|Madrid
Lisbona|Lisbon
Amsterdam|Amsterdam
Berlino|Berlin
Vienna|Vienna
Praga|Prague
Budapest|Budapest
Atene|Athens
Istanbul|Istanbul
Mosca|Moscow
San Pietroburgo|Saint Petersburg
Dubai|Dubai
Il Cairo|Cairo
Marrakech|Marrakesh
Città del Capo|Cape Town
Rio de Janeiro|Rio de Janeiro
Buenos Aires|Buenos Aires
Città del Messico|Mexico City
Los Angeles|Los Angeles
San Francisco|San Francisco
Las Vegas|Las Vegas
Chicago|Chicago
Miami|Miami
Toronto|Toronto
Vancouver|Vancouver
Sydney|Sydney
Melbourne|Melbourne
Singapore|Singapore
Hong Kong|Hong Kong
Shanghai|Shanghai
Pechino|Beijing
Seul|Seoul
Bangkok|Bangkok
Mumbai|Mumbai
Gerusalemme|Jerusalem
Copenaghen|Copenhagen
Stoccolma|Stockholm
Oslo|Oslo
Helsinki|Helsinki
Reykjavík|Reykjavík
Dublino|Dublin
Edimburgo|Edinburgh
Bruxelles|Brussels
Zurigo|Zürich
Monaco di Baviera|Munich
Siviglia|Seville
Dubrovnik|Dubrovnik
Santorini|Santorini
Kyoto|Kyoto
Havana|Havana|L'Avana
Cusco|Cusco
Petra|Petra
Mykonos|Mykonos
''')

nuova('mare', 'Pesci e mare', '🐠', '''
Pesce pagliaccio|Amphiprioninae|Nemo
Pesce palla|Tetraodontidae
Pesce spada|Swordfish
Pesce martello|Hammerhead shark|Squalo martello
Squalo bianco|Great white shark
Squalo balena|Whale shark
Manta|Manta ray
Razza|Batoidea
Pesce rosso|Goldfish
Salmone|Salmon
Tonno|Tuna
Sardina|Sardine
Merluzzo|Cod
Trota|Trout
Carpa|Carp
Koi|Koi
Piranha|Piranha
Anguilla|Eel
Murena|Moray eel
Barracuda|Barracuda
Pesce scorpione|Pterois|Pesce leone
Pesce chirurgo|Paracanthurus|Dory
Pesce volante|Flying fish
Rana pescatrice|Anglerfish
Pesce luna|Ocean sunfish
Storione|Sturgeon
Sogliola|Sole (fish)
Branzino|European seabass|Spigola
Orata|Gilt-head bream
Calamaro|Squid
Seppia|Cuttlefish
Nautilus|Nautilus
Cozze|Mussel
Vongole|Clam
Ostrica|Oyster
Capasanta|Scallop|Conchiglia
Corallo|Coral
Anemone di mare|Sea anemone
Spugna|Sponge
Cetriolo di mare|Sea cucumber
Lamantino|Manatee
Dugongo|Dugong
Narvalo|Narwhal
Beluga|Beluga whale
Megattera|Humpback whale
Leone marino|Sea lion
Lontra marina|Sea otter
Tartaruga marina|Sea turtle
Barriera corallina|Coral reef
Plancton|Plankton
''')

nuova('uccelli', 'Uccelli', '🦜', '''
Passero|House sparrow
Pettirosso|European robin
Merlo|Common blackbird
Rondine|Barn swallow
Piccione|Rock dove
Gabbiano|Gull
Corvo|Common raven
Gazza|Eurasian magpie
Picchio|Woodpecker
Colibrì|Hummingbird
Cardellino|European goldfinch
Canarino|Atlantic canary
Cocorita|Budgerigar|Pappagallino
Ara|Macaw
Cacatua|Cockatoo
Kiwi|Kiwi (bird)
Emù|Emu
Casuario|Cassowary
Nandù|Rhea (bird)
Cicogna|White stork
Airone|Grey heron
Gru|Crane (bird)
Ibis|Ibis
Spatola|Spoonbill
Martin pescatore|Kingfisher
Upupa|Hoopoe
Gufo reale|Eurasian eagle-owl
Barbagianni|Barn owl
Civetta delle nevi|Snowy owl
Falco|Falcon
Poiana|Common buzzard
Aquila calva|Bald eagle
Condor|Andean condor
Fagiano|Common pheasant
Tacchino|Turkey (bird)
Quaglia|Common quail
Pulcinella di mare|Atlantic puffin
Albatros|Albatross
Cormorano|Cormorant
Pinguino imperatore|Emperor penguin
Uccello del paradiso|Bird-of-paradise
Fenicottero|American flamingo
Tucano toco|Toco toucan
Cuculo|Common cuckoo
Storno|Common starling
Usignolo|Common nightingale
Cigno nero|Black swan
Germano reale|Mallard
''')

nuova('cibimondo', 'Cibi dal mondo', '🌮', '''
Sushi|Sushi
Ramen|Ramen
Tempura|Tempura
Takoyaki|Takoyaki
Onigiri|Onigiri
Dim sum|Dim sum
Involtini primavera|Spring roll
Anatra alla pechinese|Peking duck
Pad thai|Pad thai
Curry|Curry
Naan|Naan
Samosa|Samosa
Kebab|Kebab
Falafel|Falafel
Hummus|Hummus
Shawarma|Shawarma
Cous cous|Couscous
Tajine|Tajine
Paella|Paella
Tortilla spagnola|Spanish omelette
Gazpacho|Gazpacho
Churros|Churro
Croissant|Croissant
Baguette|Baguette
Crêpe|Crêpe
Quiche|Quiche
Ratatouille|Ratatouille
Fonduta|Fondue
Bretzel|Pretzel
Würstel|Sausage
Wiener Schnitzel|Wiener schnitzel
Goulash|Goulash
Fish and chips|Fish and chips
English breakfast|Full breakfast|Colazione inglese
Hamburger|Hamburger
Hot dog|Hot dog
Pancake|Pancake
Bagel|Bagel
Donut|Doughnut|Ciambella
Popcorn|Popcorn
Patatine fritte|French fries
Nachos|Nachos
Tacos|Taco
Burrito|Burrito
Quesadilla|Quesadilla
Guacamole|Guacamole
Ceviche|Ceviche
Feijoada|Feijoada
Pierogi|Pierogi
Borsch|Borscht
Moussaka|Moussaka
Gyros|Gyros
Baklava|Baklava
Kimchi|Kimchi
Bibimbap|Bibimbap
Pho|Pho
Banh mi|Bánh mì
''')

nuova('vestiti', 'Vestiti e accessori', '👗', '''
Cravatta|Necktie
Papillon|Bow tie
Cappello a cilindro|Top hat|Cilindro
Bombetta|Bowler hat
Berretto|Beret|Basco
Cappellino|Baseball cap
Sombrero|Sombrero
Cappello da cowboy|Cowboy hat
Turbante|Turban
Kimono|Kimono
Sari|Sari
Kilt|Kilt
Tutù|Tutu (clothing)
Smoking|Tuxedo
Abito da sposa|Wedding dress
Felpa|Hoodie
Maglione|Sweater
Giacca di jeans|Jean jacket
Impermeabile|Raincoat
Piumino|Down jacket
Pigiama|Pajamas
Accappatoio|Bathrobe
Grembiule|Apron
Salopette|Overall
Jeans|Jeans
Gonna|Skirt
Calze|Sock
Collant|Pantyhose
Guanti|Glove
Sciarpa|Scarf
Cintura|Belt (clothing)
Bretelle|Suspenders
Infradito|Flip-flops
Stivali|Boot
Scarpe col tacco|High-heeled shoe|Tacchi
Sneakers|Sneakers|Scarpe da ginnastica
Zoccoli|Clog
Pantofole|Slipper
Occhiali da sole|Sunglasses
Orologio da polso|Watch
Collana|Necklace
Orecchini|Earring
Anello|Ring (jewellery)
Braccialetto|Bracelet
Spilla|Brooch
Corona|Crown
Ventaglio|Hand fan
Borsetta|Handbag
Zaino|Backpack
Valigia|Suitcase
''')

nuova('attrezzi', 'Attrezzi da lavoro', '🛠️', '''
Trapano|Drill
Sega|Saw
Motosega|Chainsaw
Pinza|Pliers
Tenaglia|Pincers (tool)
Chiave a pappagallo|Tongue-and-groove pliers
Livella|Spirit level
Metro a nastro|Tape measure|Metro
Squadra|Set square
Pialla|Hand plane
Scalpello|Chisel
Lima|File (tool)
Carta vetrata|Sandpaper
Smerigliatrice|Angle grinder|Flessibile
Saldatrice|Welding
Morsa|Vise
Incudine|Anvil
Piccone|Pickaxe
Pala|Shovel
Rastrello|Rake (tool)
Zappa|Hoe (tool)
Forcone|Pitchfork
Falce|Sickle
Ascia|Axe
Cesoie|Pruning shears
Carriola|Wheelbarrow
Annaffiatoio|Watering can
Tosaerba|Lawn mower
Cazzuola|Trowel
Pennello|Paintbrush
Rullo|Paint roller
Scala|Ladder
Cassetta degli attrezzi|Toolbox
Chiodi|Nail (fastener)
Viti|Screw
Bulloni|Bolt (fastener)
Nastro adesivo|Adhesive tape|Scotch
Colla a caldo|Hot-melt adhesive
Torcia|Flashlight
Caschetto|Hard hat|Elmetto
Martello pneumatico|Jackhammer
Betoniera|Concrete mixer
Compasso|Compass (drawing tool)
Calibro|Calipers
Lente d'ingrandimento|Magnifying glass
''')

nuova('dolci', 'Dolci dal mondo', '🍰', '''
Cheesecake|Cheesecake
Brownie|Chocolate brownie
Muffin|Muffin
Cupcake|Cupcake
Macaron|Macaron
Éclair|Éclair
Profiterole|Profiterole
Mille-feuille|Mille-feuille|Millefoglie
Crème brûlée|Crème brûlée
Tarte tatin|Tarte Tatin
Sacher|Sachertorte
Foresta nera|Black Forest gateau
Apfelstrudel|Apple strudel
Pastel de nata|Pastel de nata
Waffle|Waffle
Mochi|Mochi
Dorayaki|Dorayaki
Lecca-lecca|Lollipop
Zucchero filato|Cotton candy
Marshmallow|Marshmallow
Caramelle gommose|Gummy bear|Orsetti gommosi
Liquirizia|Liquorice
Cioccolato|Chocolate
Pralina|Praline (nut confection)
Torta di mele|Apple pie
Crostata|Crostata
Ciambellone|Bundt cake
Plumcake|Pound cake
Torta Margherita|Sponge cake|Pan di Spagna
Biscotti con gocce di cioccolato|Chocolate chip cookie|Cookies
Pan di zenzero|Gingerbread
Tronchetto di Natale|Yule log (cake)
Colomba|Colomba di Pasqua
Uovo di Pasqua|Easter egg
Ghiacciolo|Ice pop
Cono gelato|Ice cream cone
Sundae|Sundae
Banana split|Banana split
Budino|Pudding
Gelatina|Gelatin dessert
Meringa|Meringue
Pavlova|Pavlova (cake)
Tiramisù|Tiramisu
Panna montata|Whipped cream
Nutella|Nutella
Croccante|Brittle (food)
Churros con cioccolato|Churro
Brigadeiro|Brigadeiro
''')

nuova('bevande', 'Bevande', '🍹', '''
Caffè|Coffee
Tè|Tea
Tè matcha|Matcha
Cioccolata calda|Hot chocolate
Latte|Milk
Frullato|Smoothie
Milkshake|Milkshake
Spremuta d'arancia|Orange juice
Limonata|Lemonade
Acqua frizzante|Carbonated water
Tè freddo|Iced tea
Bubble tea|Bubble tea
Kombucha|Kombucha
Vino rosso|Red wine
Vino bianco|White wine
Champagne|Champagne
Prosecco|Prosecco
Birra|Beer
Sidro|Cider
Sangria|Sangria
Mojito|Mojito
Margarita|Margarita
Piña colada|Piña colada
Cuba libre|Rum and Coke
Martini|Martini (cocktail)
Daiquiri|Daiquiri
Caipirinha|Caipirinha
Sake|Sake
Whisky|Whisky
Rum|Rum
Tequila|Tequila
Vodka|Vodka
Gin tonic|Gin and tonic
Grappa|Grappa
Amaro|Amaro (liqueur)
Vin brulé|Mulled wine
Eggnog|Eggnog
Latte di cocco|Coconut water|Acqua di cocco
Caffè latte|Caffè latte
Macchiato|Caffè macchiato
Affogato|Affogato
Frappuccino|Frappé coffee|Frappè
Ginger ale|Ginger ale
Mate|Mate (drink)
Ayran|Ayran
''')

nuova('auto', 'Auto e moto', '🏎️', '''
Fiat 500|Fiat 500
Fiat Panda|Fiat Panda
Fiat Multipla|Fiat Multipla
Ape Piaggio|Piaggio Ape|Ape
Vespa|Vespa
Lambretta|Lambretta
Ferrari F40|Ferrari F40
Lamborghini Countach|Lamborghini Countach
Lamborghini Miura|Lamborghini Miura
Maserati|Maserati MC20
Alfa Romeo Giulia|Alfa Romeo Giulia (952)
Lancia Delta|Lancia Delta
Maggiolino|Volkswagen Beetle
Pulmino Volkswagen|Volkswagen Type 2|Bulli
Mini|Mini
Citroën 2CV|Citroën 2CV|2CV
DeLorean|DMC DeLorean
Ford Mustang|Ford Mustang
Ford Modello T|Ford Model T
Jeep|Jeep Wrangler
Hummer|Humvee
Tesla|Tesla Model S
Smart|Smart Fortwo
Porsche 911|Porsche 911
Bugatti Veyron|Bugatti Veyron
Rolls-Royce|Rolls-Royce Phantom
Cadillac|Cadillac Eldorado
Aston Martin|Aston Martin DB5
Land Rover Defender|Land Rover Defender
Trabant|Trabant
Formula 1|Formula One car
Auto da rally|Rally car
Kart|Go-kart
Harley-Davidson|Harley-Davidson
Ducati|Ducati Panigale
Moto da cross|Motocross
Chopper|Chopper (motorcycle)
Sidecar|Sidecar
Limousine bianca|Stretch limousine
Monster truck|Monster truck
Dragster|Dragster
Camion americano|Semi-trailer truck|Tir
Taxi giallo|Taxicabs of New York City|Taxi
Bus londinese|AEC Routemaster|Routemaster
Tuk-tuk|Auto rickshaw
''')

nuova('natura', 'Meraviglie della natura', '🏔️', '''
Monte Everest|Mount Everest|Everest
Cervino|Matterhorn
Monte Bianco|Mont Blanc
Monte Fuji|Mount Fuji|Fuji
Kilimangiaro|Mount Kilimanjaro
Etna|Mount Etna
Vesuvio|Mount Vesuvius
Stromboli|Stromboli
Dolomiti|Dolomites
Tre Cime di Lavaredo|Tre Cime di Lavaredo
Grand Canyon|Grand Canyon
Cascate del Niagara|Niagara Falls|Niagara
Cascate Vittoria|Victoria Falls
Cascate dell'Iguazú|Iguazu Falls|Iguazú
Salto Angel|Angel Falls
Grande Barriera Corallina|Great Barrier Reef
Uluru|Uluru|Ayers Rock
Deserto del Sahara|Sahara|Sahara
Amazzonia|Amazon rainforest|Foresta amazzonica
Fiordo|Fjord
Ghiacciaio|Glacier
Iceberg|Iceberg
Geyser|Geyser
Old Faithful|Old Faithful
Yellowstone|Yellowstone National Park
Yosemite|Yosemite National Park
Monument Valley|Monument Valley
Antelope Canyon|Antelope Canyon
Ha Long|Ha Long Bay|Baia di Ha Long
Cappadocia|Cappadocia
Pamukkale|Pamukkale
Lago di Braies|Pragser Wildsee|Braies
Lago di Como|Lake Como
Lago di Garda|Lake Garda
Grotta Azzurra|Blue Grotto (Capri)
Faraglioni|Faraglioni
Lago Bajkal|Lake Baikal
Mar Morto|Dead Sea
Salar de Uyuni|Salar de Uyuni
Galápagos|Galápagos Islands
Torres del Paine|Torres del Paine National Park
Perito Moreno|Perito Moreno Glacier
Giant's Causeway|Giant's Causeway|Selciato del gigante
Scogliere di Moher|Cliffs of Moher
Arcobaleno|Rainbow
Tornado|Tornado
Fulmine|Lightning
Aurora australe|Aurora
Duna|Dune
Oasi|Oasis
''')

nuova('rettili', 'Rettili e anfibi', '🦎', '''
Iguana|Green iguana
Varano di Komodo|Komodo dragon|Drago di Komodo
Geco leopardo|Common leopard gecko
Camaleonte velato|Veiled chameleon
Basilisco|Common basilisk
Drago barbuto|Pogona|Pogona
Moloch|Thorny devil
Clamidosauro|Frilled-neck lizard
Lucertola|Lizard
Ramarro|European green lizard
Orbettino|Anguis fragilis
Cobra|Cobra
Pitone|Pythonidae
Boa|Boa constrictor
Anaconda|Green anaconda
Serpente a sonagli|Rattlesnake
Vipera|Vipera berus
Mamba nero|Black mamba
Serpente corallo|Coral snake
Biscia|Grass snake
Alligatore|Alligator
Caimano|Caiman
Gaviale|Gharial
Testuggine|Tortoise
Tartaruga gigante|Galápagos tortoise
Tartaruga azzannatrice|Common snapping turtle
Tartaruga liuto|Leatherback sea turtle
Tuatara|Tuatara
Rana toro|Bullfrog
Rana dagli occhi rossi|Agalychnis callidryas
Rana dorata|Phyllobates terribilis|Rana freccia
Raganella|Hyla arborea
Axolotl|Axolotl
Salamandra pezzata|Fire salamander
Proteo|Olm
Cecilia|Caecilian
Rospo delle canne|Cane toad
Girino|Tadpole
''')

nuova('tecnologia', 'Tecnologia', '📱', '''
Smartphone|Smartphone|Cellulare
Telefono a gettoni|Payphone|Cabina telefonica
Telefono a disco|Rotary dial
Fax|Fax
Walkie-talkie|Walkie-talkie
Cercapersone|Pager
Floppy disk|Floppy disk|Dischetto
CD|Compact disc
Musicassetta|Cassette tape|Cassetta
VHS|VHS
Walkman|Walkman
Giradischi|Phonograph
iPod|IPod
Game Boy|Game Boy
Joystick|Joystick
Tastiera|Computer keyboard
Mouse|Computer mouse
Chiavetta USB|USB flash drive
Scheda madre|Motherboard
Microchip|Integrated circuit
Stampante|Printer (computing)
Stampante 3D|3D printing
Scanner|Image scanner
Monitor|Computer monitor
Portatile|Laptop
Tablet|Tablet computer
Smartwatch|Smartwatch
Visore VR|Virtual reality headset|Realtà virtuale
Cuffie|Headphones
Microfono|Microphone
Altoparlante|Loudspeaker|Cassa
Radio|Radio receiver
Televisore a tubo|Cathode-ray tube|Tv a tubo
Telecomando|Remote control
Polaroid|Instant camera
Macchina fotografica|Camera
Videocamera|Video camera
Proiettore|Video projector
Calcolatrice|Calculator
Macchina da scrivere|Typewriter
Telegrafo|Electrical telegraph
Robot aspirapolvere|Robotic vacuum cleaner|Roomba
Pannello solare|Solar panel
Pala eolica|Wind turbine
Batteria|Electric battery|Pila
Lampadina LED|LED lamp
Cavo HDMI|HDMI
Router|Router (computing)
Codice QR|QR code
''')

nuova('giocattoli', 'Giochi e giocattoli', '🧸', '''
Cubo di Rubik|Rubik's Cube
Yo-yo|Yo-yo
Trottola|Spinning top
Aquilone|Kite
Orsacchiotto|Teddy bear
Bambola|Doll
Matrioska|Matryoshka doll
Lego|Lego
Puzzle|Jigsaw puzzle
Domino|Dominoes
Dadi|Dice
Carte da gioco|Playing card
Scacchi|Chess
Dama|Draughts
Monopoli|Monopoly (game)
Tombola|Tombola (game)
Shanghai|Pick-up sticks
Biglie|Marble (toy)|Palline
Cavallo a dondolo|Rocking horse
Altalena|Swing (seat)
Scivolo|Playground slide
Giostra|Carousel
Ruota panoramica|Ferris wheel
Montagne russe|Roller coaster
Autoscontro|Bumper cars
Slime|Slime (toy)
Pistola ad acqua|Water gun
Bolle di sapone|Soap bubble
Pongo|Play-Doh
Pastelli|Crayon
Lavagna magica|Etch A Sketch
Molla Slinky|Slinky|Slinky
Fidget spinner|Fidget spinner
Tamagotchi|Tamagotchi
Hula hoop|Hula hoop
Monopattino|Kick scooter
Trenino|Toy train
Macchinina|Toy car
Soldatini|Toy soldier
Peluche|Stuffed toy
Burattino|Puppet
Marionetta|Marionette
Teatrino|Puppetry
Caleidoscopio|Kaleidoscope
Pallone da spiaggia|Beach ball
Freccette|Darts
Biliardino|Table football|Calcio balilla
Flipper|Pinball
Sala giochi|Arcade game|Arcade
''')

nuova('quadri', 'Quadri famosi', '🖼️', '''
Gioconda|Mona Lisa|Monna Lisa
Notte stellata|The Starry Night
L'urlo|The Scream|Urlo
Ragazza con l'orecchino di perla|Girl with a Pearl Earring
Nascita di Venere|The Birth of Venus|Venere
Primavera|Primavera (Botticelli)
Ultima Cena|The Last Supper (Leonardo)|Cenacolo
Creazione di Adamo|The Creation of Adam
Il bacio|The Kiss (Klimt)
Girasoli|Sunflowers (Van Gogh series)
Ninfee|Water Lilies (Monet series)
Impressione, levar del sole|Impression, Sunrise
La grande onda|The Great Wave off Kanagawa|Onda di Kanagawa
American Gothic|American Gothic
La libertà che guida il popolo|Liberty Leading the People
Le Déjeuner sur l'herbe|Le Déjeuner sur l'herbe|Colazione sull'erba
Il viandante sul mare di nebbia|Wanderer above the Sea of Fog
Ronda di notte|The Night Watch
Las Meninas|Las Meninas
Il giardino delle delizie|The Garden of Earthly Delights
La zattera della Medusa|The Raft of the Medusa
Il 3 maggio 1808|The Third of May 1808
Domenica pomeriggio alla Grande Jatte|A Sunday Afternoon on the Island of La Grande Jatte
Il Quarto Stato|Il Quarto Stato
Vocazione di san Matteo|The Calling of Saint Matthew
Canestra di frutta|Basket of Fruit (Caravaggio)
Bacco|Bacchus (Caravaggio)
Uomo vitruviano|Vitruvian Man
Dama con l'ermellino|Lady with an Ermine
Scuola di Atene|The School of Athens
Venere di Urbino|Venus of Urbino
La Tempesta|The Tempest (Giorgione)
Annunciazione|Annunciation (Leonardo)
Autoritratto di Van Gogh|Van Gogh self-portrait (1889)
Caffè di notte|Café Terrace at Night
La camera di Arles|Bedroom in Arles
I mangiatori di patate|The Potato Eaters
Olympia|Olympia (Manet)
Il bar delle Folies-Bergère|A Bar at the Folies-Bergère
Ballo al Moulin de la Galette|Bal du moulin de la Galette
Les Demoiselles d'Avignon|Les Demoiselles d'Avignon
La Grande Odalisca|Grande Odalisque
Ophelia|Ophelia (painting)
Il carro di fieno|The Hay Wain
''')

nuova('corpo', 'Corpo umano', '🫀', '''
Cuore|Heart
Cervello|Human brain
Polmoni|Lung
Fegato|Liver
Reni|Kidney
Stomaco|Stomach
Intestino|Intestine
Scheletro|Human skeleton
Cranio|Skull|Teschio
Colonna vertebrale|Vertebral column
Costole|Rib cage
Femore|Femur
Dente|Tooth
Occhio|Human eye
Orecchio|Ear
Naso|Human nose
Lingua|Tongue
Labbra|Lip
Mano|Hand
Piede|Foot
Unghia|Nail (anatomy)
Capelli|Hair
Barba|Beard
Baffi|Moustache
Ombelico|Navel
Ginocchio|Knee
Gomito|Elbow
Muscoli|Muscle
Bicipite|Biceps
Impronta digitale|Fingerprint
Globuli rossi|Red blood cell
DNA|DNA
Neurone|Neuron
Vene|Vein
Pupilla|Pupil
Iride|Iris (anatomy)
Lentiggini|Freckle
Fossette|Dimple
Sopracciglio|Eyebrow
Ciglia|Eyelash
''')

D['categorie'] = sorted(D['categorie'], key=lambda c: c['nome'])
json.dump(D, open(P, 'w'), ensure_ascii=False, indent=1)
print(len(D['categorie']), 'categorie:', {c['id']: len(c['voci']) for c in D['categorie']})
