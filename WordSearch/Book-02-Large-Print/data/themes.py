"""Volume 2: 100 new puzzle themes, ten sections of ten, everyday subjects for US adults and seniors.

Sections 1-5 fill Part 1 (Gentle), sections 6-10 fill Part 2 (Challenging). No title or section repeats
Volume 1, and tests/test_themes.py keeps every word list clear of the Volume 1 lists. Every word is a
generic common noun or place name: no brands or trademarks, no real people, no song, movie or TV titles,
nothing political, religious or medical (see data/banned.py). US spelling throughout. Words are listed
as printed; the grid hides them without spaces.
"""
from __future__ import annotations

from typing import NamedTuple


class Theme(NamedTuple):
    title: str
    section: str
    description: str
    words: tuple[str, ...]


def _section(name: str, *rows: tuple[str, str, str]) -> tuple[str, tuple[Theme, ...]]:
    return name, tuple(Theme(title, name, desc, tuple(w.strip() for w in words.split(",")))
                       for title, desc, words in rows)


SECTIONS: tuple[tuple[str, tuple[Theme, ...]], ...] = (
    # ================================================================ Part 1: Gentle
    _section(
        "Around Town",
        ("The Bakery", "Warm loaves and treats fresh from the oven",
         "BREAD, ROLLS, BAGEL, MUFFIN, SCONE, CROISSANT, DANISH, DONUT, PRETZEL, BAGUETTE, CUPCAKE, "
         "BISCUIT, CINNAMON BUN, RYE, SOURDOUGH, OVEN"),
        ("The Post Office", "Stamps, parcels and letters on the way",
         "LETTER, STAMP, ENVELOPE, PARCEL, PACKAGE, POSTCARD, MAILBOX, ZIP CODE, ADDRESS, COUNTER, CLERK, "
         "SCALE, TRUCK, DELIVERY, POSTMARK, RECEIPT"),
        ("The Hardware Store", "Aisles of handy fixes for the home",
         "PAINT, PRIMER, ROLLER, DROP CLOTH, LUMBER, PLYWOOD, HINGES, DOORKNOB, PADLOCK, KEYS, CHAIN, ROPE, "
         "LIGHT BULB, FAUCET, CAULK, GLUE"),
        ("The Library", "Quiet shelves full of stories",
         "BOOKS, SHELVES, LIBRARIAN, CARD, CATALOG, DUE DATE, FICTION, NOVEL, ATLAS, MAGAZINE, NEWSPAPER, "
         "READING, STUDY, BOOKMARK, AUTHOR, STORIES"),
        ("Main Street", "A stroll past the shops downtown",
         "SIDEWALK, STOREFRONT, AWNING, BENCH, LAMPPOST, CROSSWALK, TOWN HALL, FOUNTAIN, CLOCK TOWER, BANK, "
         "CAFE, FLORIST, BOUTIQUE, PARKING, TRAFFIC, CORNER"),
        ("The Farmers Market", "Fresh picks from local growers",
         "BASKET, STALL, TENT, HONEY, JAM, EGGS, CIDER, CORN, MELON, PEACHES, FLOWERS, SALSA, PICKLES, "
         "FARMER, SAMPLES, VENDOR"),
        ("The Barber Shop", "A trim, a shave and a good chat",
         "BARBER, CHAIR, MIRROR, COMB, SCISSORS, CLIPPERS, RAZOR, LATHER, TOWEL, TRIM, SHAVE, MUSTACHE, "
         "BEARD, SIDEBURNS, POLE, TONIC"),
        ("The Diner", "Booths, counters and a bottomless cup",
         "BOOTH, COUNTER, STOOL, WAITRESS, MENU, COFFEE, PIE, MILKSHAKE, BURGER, FRIES, PANCAKES, OMELET, "
         "JUKEBOX, NAPKIN, KETCHUP, CHECK"),
        ("The Toy Store", "Shelves of fun for every age",
         "DOLLHOUSE, TEDDY BEAR, BLOCKS, PUZZLE, ROBOT, PUPPET, WAGON, DRUM, TRAIN SET, ROCKING HORSE, "
         "TOY SOLDIER, SPINNING TOP, FIRE TRUCK, CRAYONS, BEACH BALL, KALEIDOSCOPE"),
        ("The Town Park", "Green space for everyone in town",
         "PLAYGROUND, SWINGS, SLIDE, SANDBOX, SEESAW, BANDSTAND, POND, DUCKS, PATH, BENCHES, PICNIC, JOGGER, "
         "BICYCLE, KITE, STATUE, SHADE"),
    ),
    _section(
        "Good Things to Eat",
        ("Pizza Night", "Toppings, crust and plenty of cheese",
         "DOUGH, CRUST, SAUCE, CHEESE, PEPPERONI, SAUSAGE, MUSHROOM, OLIVES, ONIONS, PEPPERS, BASIL, "
         "OREGANO, ANCHOVY, PINEAPPLE, SLICE, PIZZA STONE"),
        ("The Sandwich Counter", "Stacked high on fresh bread",
         "HAM, TURKEY, TUNA, SALAMI, LETTUCE, TOMATO, PICKLE, MUSTARD, MAYO, HOAGIE, CLUB, WRAP, PANINI, "
         "MELT, DELI, TOAST"),
        ("The Ice Cream Parlor", "Scoops, cones and sundaes",
         "VANILLA, CHOCOLATE, MINT CHIP, SCOOP, SUNDAE, SPRINKLES, SYRUP, CHERRY, WHIPPED CREAM, "
         "BANANA SPLIT, FLOAT, MALT, SHERBET, WAFFLE CONE, NUTS, FUDGE"),
        ("The Cookie Jar", "Homemade treats for little hands",
         "OATMEAL, RAISIN, GINGERSNAP, SHORTBREAD, MACAROON, SUGAR COOKIE, PEANUT BUTTER, DOUGHNUT, "
         "SPATULA, COOLING RACK, CRUMBS, MILK, ICING, BAKING SHEET, JAR, LID"),
        ("Backyard Barbecue", "Fire up the grill for friends",
         "GRILL, CHARCOAL, BURGERS, HOT DOGS, RIBS, CHICKEN, CORNCOB, COLESLAW, POTATO SALAD, BAKED BEANS, "
         "TONGS, APRON, LEMONADE, SMOKE, COOLER, BRISKET"),
        ("The Pie Shop", "Flaky crusts and sweet fillings",
         "PECAN, PEACH, BLUEBERRY, KEY LIME, MERINGUE, CUSTARD, COCONUT CREAM, RHUBARB, LATTICE, PIE PLATE, "
         "ROLLING PIN, FILLING, WEDGE, A LA MODE, MINCEMEAT, BOYSENBERRY"),
        ("Pasta Night", "Noodles, sauces and garlic bread",
         "SPAGHETTI, LASAGNA, RAVIOLI, PENNE, LINGUINE, FETTUCCINE, MACARONI, NOODLES, MEATBALLS, MARINARA, "
         "ALFREDO, PESTO, PARMESAN, GARLIC BREAD, COLANDER, TORTELLINI"),
        ("The Salad Bar", "Crisp greens and all the fixings",
         "ROMAINE, ARUGULA, CROUTONS, DRESSING, VINAIGRETTE, RANCH, CHICKPEAS, BEETS, AVOCADO, BACON BITS, "
         "FETA, OLIVE OIL, CARROTS, SPROUTS, CUCUMBERS, BOWL"),
        ("Snack Time", "Little bites between meals",
         "POPCORN, PRETZELS, PEANUTS, CRACKERS, CHEESE STICKS, GRAPES, APPLE SLICES, TRAIL MIX, CHIPS, DIP, "
         "NACHOS, CELERY STICKS, RAISINS, GRANOLA, YOGURT, HUMMUS"),
        ("The Candy Shop", "Sweet jars in every color",
         "LOLLIPOP, TAFFY, GUMDROPS, JELLY BEANS, LICORICE, PEPPERMINT, BUTTERSCOTCH, CARAMEL, TOFFEE, "
         "GUMBALL, MARSHMALLOW, ROCK CANDY, BRITTLE, NOUGAT, TRUFFLE, CANDY CANE"),
    ),
    _section(
        "Creatures Great and Small",
        ("Dog Breeds", "Loyal friends of every shape and size",
         "BEAGLE, POODLE, BOXER, COLLIE, TERRIER, BULLDOG, DALMATIAN, LABRADOR, RETRIEVER, SPANIEL, "
         "DACHSHUND, CHIHUAHUA, HUSKY, PUG, MASTIFF, SHEEPDOG"),
        ("Cats of All Kinds", "Whiskers, purrs and soft paws",
         "SIAMESE, PERSIAN, TABBY, CALICO, MAINE COON, RAGDOLL, SPHYNX, TUXEDO, KITTEN, WHISKERS, PURR, "
         "MEOW, LITTER BOX, CATNIP, YARN, POUNCE"),
        ("Reptiles and Amphibians", "Scales, shells and slippery skin",
         "TURTLE, TORTOISE, LIZARD, GECKO, IGUANA, CHAMELEON, ALLIGATOR, CROCODILE, PYTHON, COBRA, FROG, "
         "SALAMANDER, NEWT, TADPOLE, RATTLESNAKE, GILA MONSTER"),
        ("On Safari", "Wild animals of the African plains",
         "RHINO, CHEETAH, LEOPARD, GAZELLE, WILDEBEEST, HYENA, BUFFALO, BABOON, MEERKAT, OSTRICH, WARTHOG, "
         "IMPALA, JACKAL, ZEBRA, SAVANNA, ACACIA"),
        ("Arctic Animals", "Life at the top of the world",
         "POLAR BEAR, WALRUS, SEAL, ARCTIC FOX, CARIBOU, REINDEER, MUSK OX, SNOWY OWL, NARWHAL, BELUGA, "
         "PUFFIN, LEMMING, ORCA, PTARMIGAN, ICE FLOE, TUNDRA"),
        ("Birds of Prey", "Sharp eyes high above",
         "EAGLE, HAWK, FALCON, OSPREY, OWL, KESTREL, CONDOR, VULTURE, HARRIER, BUZZARD, TALONS, BEAK, "
         "WINGSPAN, SOARING, NEST, SWOOP"),
        ("Freshwater Fish", "Catches from creeks, rivers and lakes",
         "PERCH, PIKE, WALLEYE, CRAPPIE, BLUEGILL, CARP, SALMON, STURGEON, MUSKIE, SUNFISH, MINNOW, "
         "CRAYFISH, SHINER, GAR, BOWFIN, DARTER"),
        ("Seashells", "Treasures left by the tide",
         "CONCH, CLAM, SCALLOP, OYSTER, MUSSEL, COCKLE, WHELK, COWRIE, SAND DOLLAR, STARFISH, LIMPET, "
         "NAUTILUS, PERIWINKLE, AUGER, TIDE POOL, PEARL"),
        ("Animals Down Under", "Creatures of Australia",
         "KANGAROO, KOALA, WOMBAT, PLATYPUS, EMU, DINGO, WALLABY, KOOKABURRA, ECHIDNA, CASSOWARY, BANDICOOT, "
         "QUOKKA, POSSUM, COCKATOO, GALAH, OUTBACK"),
        ("Rain Forest Life", "Bright creatures under a green roof",
         "TOUCAN, PARROT, MACAW, SLOTH, JAGUAR, TAPIR, ANTEATER, OCELOT, MONKEY, GORILLA, ORANGUTAN, "
         "TREE FROG, BOA, CANOPY, VINES, ORCHID"),
    ),
    _section(
        "Home and Family",
        ("Family Tree", "The people who make us who we are",
         "MOTHER, FATHER, SISTER, BROTHER, GRANDMA, GRANDPA, AUNT, UNCLE, COUSIN, NIECE, NEPHEW, DAUGHTER, "
         "SON, TWINS, IN LAWS, ANCESTORS"),
        ("Wedding Day", "Rings, vows and a happy couple",
         "BRIDE, GROOM, VEIL, BOUQUET, RINGS, VOWS, CAKE, BEST MAN, USHER, AISLE, GARTER, RECEPTION, "
         "FIRST DANCE, HONEYMOON, FLOWER GIRL, CONFETTI"),
        ("A New Baby", "Tiny socks and sweet lullabies",
         "CRADLE, CRIB, BLANKET, RATTLE, BOTTLE, BIB, DIAPER, PACIFIER, STROLLER, LULLABY, BOOTIES, BONNET, "
         "MOBILE, NURSERY, BASSINET, TEETHER"),
        ("Moving Day", "Boxes, tape and a brand new address",
         "BOXES, TAPE, MOVERS, TRUCK, DOLLY, PACKING, LABELS, FURNITURE, MATTRESS, LAMP, RUG, UNPACK, "
         "NEIGHBORS, CLOSET, HALLWAY, MARKER"),
        ("The Recipe Box", "Family favorites written by hand",
         "RECIPE, INDEX CARD, CUPS, TEASPOON, TABLESPOON, PINCH, DASH, STIR, WHISK, MIX, BAKE, SIMMER, "
         "CHOP, MEASURE, SERVES, NOTES"),
        ("A Rainy Day", "Staying in while the drops fall",
         "UMBRELLA, RAINCOAT, PUDDLE, GALOSHES, DRIZZLE, WINDOW, BOARD GAME, JIGSAW, BLANKET, COCOA, BOOK, "
         "NAP, SOUP, CANDLE, SLIPPERS, PITTER PATTER"),
        ("The Family Car", "Road trips in the old station wagon",
         "STATION WAGON, BACKSEAT, TRUNK, STEERING, SEAT BELT, WIPERS, HEADLIGHTS, BUMPER, HORN, TIRES, "
         "GAS TANK, RADIO, GLOVE BOX, DASHBOARD, ODOMETER, CUP HOLDER"),
        ("The Home Office", "A quiet corner to get things done",
         "DESK, LAPTOP, PRINTER, STAPLER, PAPER CLIP, CALENDAR, FOLDERS, NOTEPAD, PENCIL, ERASER, "
         "FILE CABINET, ENVELOPES, KEYBOARD, MOUSE, BOOKSHELF, HIGHLIGHTER"),
        ("Bath Time", "Bubbles, towels and a rubber duck",
         "BATHTUB, BUBBLES, SOAP, SPONGE, SHAMPOO, TOWEL, WASHCLOTH, RUBBER DUCK, SHOWER, LOOFAH, BATH MAT, "
         "FAUCET, DRAIN, ROBE, SLIPPERS, LOTION"),
        ("Housewarming Party", "Welcoming friends to a new home",
         "GUESTS, DOORBELL, WELCOME MAT, HOUSEPLANT, CANDLES, PLATTER, APPETIZERS, PUNCH, NAPKINS, "
         "GIFT BASKET, TOUR, BACKYARD, MUSIC, LAUGHTER, HUGS, CARDS"),
    ),
    _section(
        "Fashion and Color",
        ("Hats of All Kinds", "Toppers for sun, snow and style",
         "FEDORA, BERET, BEANIE, COWBOY HAT, SUN HAT, BASEBALL CAP, STRAW HAT, TOP HAT, BOWLER, VISOR, "
         "DERBY, PANAMA, TRAPPER, HELMET, NEWSBOY, CLOCHE"),
        ("Shoes and Boots", "Every step of the way",
         "SNEAKERS, LOAFERS, SANDALS, BOOTS, HEELS, FLATS, CLOGS, MOCCASINS, WADERS, OXFORDS, PUMPS, "
         "FLIP FLOPS, LACES, SOLES, BUCKLE, ESPADRILLE"),
        ("Fabrics and Textiles", "Cloth for sewing, quilting and more",
         "COTTON, LINEN, WOOL, SILK, SATIN, VELVET, DENIM, FLANNEL, CORDUROY, TWEED, CHIFFON, FLEECE, "
         "CANVAS, CASHMERE, GINGHAM, MUSLIN"),
        ("In the Closet", "Hangers full of favorite clothes",
         "HANGERS, SHIRTS, BLOUSE, SKIRT, JEANS, SLACKS, SWEATER, CARDIGAN, VEST, JACKET, BLAZER, DRESS, "
         "SCARF, BELT, NECKTIE, SHOE RACK"),
        ("Colors of the Rainbow", "Every shade from red to violet",
         "RED, ORANGE, YELLOW, GREEN, BLUE, INDIGO, VIOLET, PURPLE, PINK, BROWN, BLACK, WHITE, GRAY, GOLD, "
         "SILVER, TURQUOISE"),
        ("Shades and Hues", "Fancy names for favorite colors",
         "CRIMSON, SCARLET, MAROON, CORAL, TEAL, NAVY, AQUA, IVORY, BEIGE, TAN, OLIVE, LIME, MAGENTA, AMBER, "
         "MAUVE, SAPPHIRE"),
        ("Patterns and Prints", "Stripes, dots and checks",
         "STRIPES, POLKA DOTS, PLAID, PAISLEY, HOUNDSTOOTH, FLORAL, CHECKERED, ARGYLE, HERRINGBONE, TARTAN, "
         "ZIGZAG, PINSTRIPE, CAMOUFLAGE, ANIMAL PRINT, SOLID, GEOMETRIC"),
        ("Buttons and Bows", "Little details that finish an outfit",
         "BUTTONS, BOWS, RIBBON, ZIPPER, SNAPS, HOOKS, SEQUINS, BEADS, LACE, POCKET, COLLAR, CUFFS, TASSEL, "
         "FRINGE, EMBROIDERY, APPLIQUE"),
        ("Dressing Up", "Fancy clothes for a special night",
         "GOWN, BOW TIE, CUFFLINKS, CORSAGE, PEARLS, GLOVES, STOLE, CLUTCH, TIARA, SASH, SHAWL, BROOCH, "
         "LIMOUSINE, TAILCOAT, EVENING BAG, PERFUME"),
        ("The Tailor Shop", "Measured, pinned and stitched to fit",
         "TAILOR, TAPE MEASURE, TROUSERS, PINCUSHION, NEEDLE, SUIT JACKET, CHALK, MANNEQUIN, HEMLINE, ALTER, FITTING, "
         "SLEEVE, IRON, STEAM, BUTTONHOLE, LAPEL"),
    ),
    # ================================================================ Part 2: Challenging
    _section(
        "Around the World",
        ("Countries of Europe", "From the Atlantic coast to the Alps",
         "FRANCE, SPAIN, ITALY, GERMANY, PORTUGAL, GREECE, IRELAND, NORWAY, SWEDEN, FINLAND, DENMARK, "
         "POLAND, AUSTRIA, BELGIUM, HUNGARY, ICELAND"),
        ("Countries of the Americas", "North, Central and South",
         "CANADA, MEXICO, BRAZIL, PERU, CHILE, ARGENTINA, COLOMBIA, ECUADOR, BOLIVIA, URUGUAY, PARAGUAY, "
         "PANAMA, COSTA RICA, CUBA, JAMAICA, GUATEMALA"),
        ("Countries of Asia", "Lands across the largest continent",
         "JAPAN, CHINA, INDIA, KOREA, VIETNAM, THAILAND, NEPAL, MONGOLIA, PHILIPPINES, INDONESIA, MALAYSIA, "
         "SINGAPORE, LAOS, CAMBODIA, BHUTAN, SRI LANKA"),
        ("Countries of Africa", "Deserts, rivers and wide plains",
         "EGYPT, KENYA, MOROCCO, GHANA, ETHIOPIA, TANZANIA, NAMIBIA, BOTSWANA, UGANDA, SENEGAL, MALI, CHAD, "
         "ZAMBIA, RWANDA, TUNISIA, MADAGASCAR"),
        ("World Capitals", "Capital cities around the globe",
         "PARIS, LONDON, ROME, MADRID, BERLIN, TOKYO, CAIRO, OTTAWA, DUBLIN, VIENNA, ATHENS, LISBON, OSLO, "
         "LIMA, NAIROBI, CANBERRA"),
        ("Great Rivers", "Mighty waters that shape the land",
         "NILE, MISSISSIPPI, YANGTZE, DANUBE, THAMES, RHINE, VOLGA, GANGES, MEKONG, CONGO, ZAMBEZI, "
         "COLORADO, COLUMBIA, HUDSON, ORINOCO, SEINE"),
        ("Island Hopping", "Sandy shores surrounded by sea",
         "HAWAII, BERMUDA, BAHAMAS, FIJI, TAHITI, BALI, SICILY, CRETE, MALTA, CYPRUS, BORNEO, GREENLAND, "
         "TASMANIA, ARUBA, BARBADOS, CORSICA"),
        ("Oceans and Seas", "The great waters of the world",
         "ATLANTIC, PACIFIC, INDIAN, ARCTIC, SOUTHERN, CARIBBEAN, BALTIC, CORAL SEA, RED SEA, DEAD SEA, "
         "BERING, ARABIAN, ADRIATIC, AEGEAN, NORTH SEA, CASPIAN"),
        ("Mountain Peaks", "High points on every continent",
         "EVEREST, KILIMANJARO, DENALI, MATTERHORN, FUJI, ELBRUS, ACONCAGUA, MONT BLANC, RAINIER, WHITNEY, "
         "SHASTA, HOOD, PIKES PEAK, ALPS, ANDES, HIMALAYAS"),
        ("Map and Compass", "Finding your way across the globe",
         "NORTH, SOUTH, EAST, WEST, LATITUDE, LONGITUDE, EQUATOR, MERIDIAN, LEGEND, GLOBE, HEMISPHERE, "
         "CONTINENT, BORDER, TROPICS, COORDINATES, CARTOGRAPHER"),
    ),
    _section(
        "Science and Discovery",
        ("Planets and Moons", "A tour of our solar system",
         "MERCURY, VENUS, EARTH, MARS, JUPITER, SATURN, URANUS, NEPTUNE, PLUTO, TITAN, EUROPA, PHOBOS, "
         "GANYMEDE, CALLISTO, ASTEROID, DWARF PLANET"),
        ("Space Exploration", "Rockets, astronauts and the stars",
         "ROCKET, ASTRONAUT, LAUNCH, COUNTDOWN, SPACESUIT, SHUTTLE, CAPSULE, SATELLITE, TELESCOPE, ORBITER, "
         "LANDER, ROVER, MISSION, GRAVITY, SPACEWALK, LIFTOFF"),
        ("Dinosaur Days", "Giant reptiles of long ago",
         "T REX, STEGOSAURUS, TRICERATOPS, RAPTOR, BRONTOSAURUS, DIPLODOCUS, ANKYLOSAURUS, FOSSIL, BONES, "
         "SKELETON, JURASSIC, EXTINCT, TAR PIT, PTERODACTYL, SPINOSAURUS, PALEONTOLOGY"),
        ("The Science Lab", "Beakers, burners and bright ideas",
         "BEAKER, FLASK, TEST TUBE, MICROSCOPE, MAGNET, GOGGLES, PIPETTE, EXPERIMENT, HYPOTHESIS, DATA, "
         "LAB COAT, BURNER, FUNNEL, PETRI DISH, ATOM, MOLECULE"),
        ("Great Inventions", "Bright ideas that changed daily life",
         "WHEEL, TELEPHONE, AIRPLANE, TELEVISION, COMPUTER, CAMERA, COMPASS, CLOCK, ENGINE, STEAMBOAT, "
         "ELEVATOR, REFRIGERATOR, MICROWAVE, PRINTING, VACCINE, INTERNET"),
        ("Electricity", "Sparks, circuits and power",
         "CURRENT, VOLTAGE, CIRCUIT, BATTERY, WIRE, SWITCH, OUTLET, PLUG, FUSE, GENERATOR, WATTS, AMPS, "
         "CONDUCTOR, SPARK, LIGHTNING, SOLAR PANEL"),
        ("Weather Instruments", "Tools that measure wind and rain",
         "THERMOMETER, BAROMETER, ANEMOMETER, RAIN GAUGE, WIND VANE, HYGROMETER, BALLOON, RADAR, FORECAST, "
         "HUMIDITY, PRESSURE, DEGREES, CELSIUS, FAHRENHEIT, WINDSOCK, ALMANAC"),
        ("Simple Machines", "Levers, pulleys and other helpers",
         "LEVER, PULLEY, SCREW, RAMP, AXLE, GEAR, SPRING, FULCRUM, INCLINE, WINCH, CRANK, CRANE, BALANCE, "
         "FORCE, LOAD, EFFORT"),
        ("Measure It", "Inches, pounds and gallons",
         "INCH, FOOT, YARD, MILE, OUNCE, POUND, TON, PINT, QUART, GALLON, ACRE, RULER, SECOND, MINUTE, HOUR, "
         "LIGHT YEAR"),
        ("The Five Senses", "Seeing, hearing and more",
         "SIGHT, HEARING, TASTE, TOUCH, SMELL, EYES, EARS, NOSE, TONGUE, FINGERTIPS, SWEET, SALTY, SOUR, "
         "BITTER, LOUD, SOFT"),
    ),
    _section(
        "Work and Trades",
        ("The Construction Site", "Hard hats and heavy machines",
         "HARD HAT, BULLDOZER, EXCAVATOR, CEMENT, CONCRETE, REBAR, SCAFFOLD, BRICKS, BLUEPRINT, FOREMAN, "
         "DUMP TRUCK, LEVEL, SURVEYOR, GIRDER, FORKLIFT, JACKHAMMER"),
        ("The Restaurant", "From the kitchen to your table",
         "CHEF, WAITER, HOSTESS, RESERVATION, APPETIZER, ENTREE, DESSERT, TIP, SPECIALS, BUSBOY, DISHWASHER, "
         "PANTRY, KITCHEN, TABLECLOTH, LINE COOK, CANDLELIGHT"),
        ("The Newsroom", "Getting the story out on time",
         "REPORTER, EDITOR, HEADLINE, DEADLINE, COLUMN, PRESS, INTERVIEW, PHOTOGRAPHER, FRONT PAGE, BYLINE, "
         "CAPTION, ARTICLE, NEWSPRINT, EDITION, SOURCES, TYPESET"),
        ("At the Bank", "Saving, spending and counting coins",
         "TELLER, VAULT, DEPOSIT, SAVINGS, CHECKING, LOAN, INTEREST, COINS, BILLS, WITHDRAWAL, NICKEL, STATEMENT, "
         "QUARTER, ACCOUNT, PASSBOOK, SAFE"),
        ("The Airport", "Tickets, gates and takeoff",
         "RUNWAY, TERMINAL, GATE, BOARDING PASS, LUGGAGE, PILOT, COCKPIT, HANGAR, TOWER, CUSTOMS, PASSPORT, "
         "SECURITY, TAKEOFF, LANDING, CARRY ON, BAGGAGE CLAIM"),
        ("The Fire Station", "Brave crews ready to roll",
         "FIREFIGHTER, LADDER, HYDRANT, SIREN, HELMET, AXE, ALARM, RESCUE, HOSE, EXTINGUISHER, SPRINKLER, "
         "DRILL, BUNKER GEAR, FIREHOUSE, BELL, CHIEF"),
        ("Ships and Sailing", "Life on the open water",
         "SAILBOAT, ANCHOR, MAST, RUDDER, HULL, DECK, STERN, PORT, STARBOARD, CAPTAIN, CREW, LIGHTHOUSE, "
         "HARBOR, DOCK, SAILS, LIFE JACKET"),
        ("On the Ranch", "Cattle, cowboys and wide open land",
         "CATTLE, CORRAL, LASSO, SPURS, RODEO, BUNKHOUSE, CHUCK WAGON, STAMPEDE, PRAIRIE, HERD, COWBOY, "
         "STEER, BRANDING IRON, CAMPFIRE, RANCHER, WINDMILL"),
        ("The Theater Stage", "Lights up and curtain up",
         "STAGE, CURTAIN, SPOTLIGHT, ACTOR, ACTRESS, SCRIPT, REHEARSAL, AUDIENCE, APPLAUSE, ENCORE, COSTUME, "
         "PROPS, DIRECTOR, TICKETS, INTERMISSION, BALCONY"),
        ("Community Helpers", "Neighbors who keep our town running",
         "MAIL CARRIER, TEACHER, OFFICER, BUS DRIVER, PLUMBER, ELECTRICIAN, CARPENTER, MECHANIC, BAKER, "
         "GROCER, JANITOR, LIFEGUARD, VOLUNTEER, PAINTER, FLORIST, COACH"),
    ),
    _section(
        "Arts and Entertainment",
        ("Dancing Feet", "Steps from ballet to the barn dance",
         "BALLET, TAP, JAZZ, HIP HOP, POLKA, MODERN, CANCAN, SQUARE DANCE, CLOGGING, HULA, FLAMENCO, "
         "IRISH JIG, BREAKDANCE, CONGA, LIMBO, HORA"),
        ("At the Circus", "Under the big top",
         "RINGMASTER, CLOWN, ACROBAT, TRAPEZE, JUGGLER, TIGHTROPE, UNICYCLE, BIG TOP, POPCORN, STILTS, "
         "MAGICIAN, LION TAMER, ELEPHANT, CALLIOPE, SAWDUST, CANNON"),
        ("The County Fair", "Rides, ribbons and prize pigs",
         "FERRIS WHEEL, CAROUSEL, COTTON CANDY, CORN DOG, BLUE RIBBON, LIVESTOCK, MIDWAY, PRIZES, "
         "FUNNEL CAKE, BUMPER CARS, PIE CONTEST, TRACTOR, QUILTS, GAMES, GRANDSTAND, PIGLETS"),
        ("The Art Museum", "Masterpieces on every wall",
         "GALLERY, SCULPTURE, CURATOR, EXHIBIT, MOSAIC, POTTERY, MARBLE, BRONZE, TAPESTRY, FRESCO, ARTIFACT, "
         "PEDESTAL, DOCENT, VASE, MASTERPIECE, MURAL"),
        ("Poetry Corner", "Rhymes, rhythms and lovely lines",
         "POEM, RHYME, STANZA, SONNET, HAIKU, LIMERICK, BALLAD, METER, RHYTHM, POET, SIMILE, METAPHOR, ODE, "
         "IMAGERY, COUPLET, ALLITERATION"),
        ("Storybook Lands", "Castles, dragons and happy endings",
         "CASTLE, DRAGON, KNIGHT, PRINCESS, QUEEN, WIZARD, GIANT, TROLL, FAIRY, UNICORN, WAND, MOAT, SPELL, "
         "BEANSTALK, KINGDOM, GOLDEN EGG"),
        ("Singing Together", "Voices raised in harmony",
         "SOPRANO, ALTO, TENOR, BASS, BARITONE, HARMONY, MELODY, CHORUS, SOLO, DUET, TRIO, QUARTET, LYRICS, "
         "KARAOKE, A CAPPELLA, SONGBOOK"),
        ("Game Show Night", "Contestants, buzzers and big prizes",
         "HOST, CONTESTANT, BUZZER, STUDIO, JACKPOT, TRIVIA, CATEGORY, ROUND, WINNER, BONUS, SCOREBOARD, "
         "CHAMPION, PODIUM, TIMER, DOUBLE, ANSWER"),
        ("The Magic Show", "Rabbits, hats and a touch of wonder",
         "RABBIT, TOP HAT, WAND, CARDS, ILLUSION, TRICK, CAPE, DISAPPEAR, ABRACADABRA, HANDKERCHIEF, "
         "LEVITATE, VANISH, COINS, DOVES, SECRET, REVEAL"),
        ("Movie Genres", "Something for every taste on screen",
         "WESTERN, COMEDY, MUSICAL, MYSTERY, ROMANCE, DRAMA, ADVENTURE, CARTOON, DOCUMENTARY, THRILLER, "
         "FANTASY, SILENT FILM, CLASSIC, DETECTIVE, SPY, NEWSREEL"),
    ),
    _section(
        "Simple Pleasures",
        ("A Cup of Tea", "Steeped, sipped and shared",
         "TEAPOT, KETTLE, TEACUP, SAUCER, STEEP, LEMON, SUGAR CUBES, CHAMOMILE, GREEN TEA, ICED TEA, SCONES, "
         "INFUSER, TEA BAG, LOOSE LEAF, OOLONG, DARJEELING"),
        ("The Coffee Shop", "A warm mug and a good chat",
         "ESPRESSO, LATTE, MOCHA, CAPPUCCINO, AMERICANO, BARISTA, BEANS, GRINDER, MUG, FOAM, DECAF, ROAST, "
         "BISCOTTI, CREAMER, PASTRY, COLD BREW"),
        ("Letter Writing", "Putting pen to paper for someone dear",
         "STATIONERY, FOUNTAIN PEN, INK, NOTE CARD, GREETING, SIGNATURE, CURSIVE, WAX SEAL, PEN PAL, DEAR, "
         "SINCERELY, POSTSCRIPT, PARAGRAPH, KEEPSAKE, NEWS, LOVE"),
        ("Watching the Sunset", "Golden light at the end of the day",
         "SUNSET, HORIZON, DUSK, TWILIGHT, GOLDEN, EVENING, SHADOWS, FIREFLIES, BREEZE, STILLNESS, "
         "AFTERGLOW, SILHOUETTE, LAWN CHAIR, PEACEFUL, CALM, WESTWARD"),
        ("Feeding the Birds", "Seed, suet and feathered friends",
         "FEEDER, BIRDSEED, SUET, THISTLE, MILLET, SUNFLOWER, BIRDHOUSE, SQUIRREL, CHIRPING, FEATHERS, "
         "NESTING, SONGBIRD, PERCHED, HOPPER, CRUMBS, DAWN"),
        ("A Good Book", "Curling up with a story",
         "PAGES, PLOT, HERO, VILLAIN, ARMCHAIR, READING LAMP, SEQUEL, ENDING, CHARACTER, SETTING, PAPERBACK, "
         "HARDCOVER, CLIFFHANGER, NARRATOR, PROLOGUE, LIBRARY CARD"),
        ("Good Neighbors", "Small kindnesses on our street",
         "WAVE, SMILE, HELLO, CASSEROLE, BORROW, SHARE, MOW, BLOCK PARTY, WELCOME, HELPING HAND, CARPOOL, "
         "GARDEN, COOKIES, CHAT, FRIENDSHIP, KINDNESS"),
        ("Things That Make Us Smile", "Little joys worth noticing",
         "SUNSHINE, RAINBOW, PUPPIES, LAUGHTER, HUGS, BIRDSONG, SNOWFLAKES, BUTTERFLIES, BALLOONS, GIGGLES, "
         "STARLIGHT, PICNICS, SURPRISES, PHOTOS, WARM SOCKS, HOT COCOA"),
        ("Morning Walk", "Fresh air and an easy pace",
         "SIDEWALK, TRAIL, DEWDROPS, SUNRISE, LEASH, STRETCH, BREATHE, HILLS, STROLL, WATER BOTTLE, PEDOMETER, "
         "FRESH AIR, BLUE SKY, STEPS, ROBINS, MAILBOXES"),
        ("Home Sweet Home", "The place where the heart lives",
         "DOORSTEP, HEARTH, FIREPLACE, KITCHEN TABLE, FAMILY, COMFORT, ROOTS, MEMORIES, TRADITIONS, "
         "ROCKING CHAIR, WINDOWSILL, GARDEN GATE, PORCH LIGHT, HOMEMADE, BELONGING, LOVE"),
    ),
)

THEMES: tuple[Theme, ...] = tuple(t for _, themes in SECTIONS for t in themes)
