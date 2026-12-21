"""The 100 puzzle themes: ten sections of ten, everyday subjects for US adults and seniors.

Sections 1-5 fill Part 1 (Gentle), sections 6-10 fill Part 2 (Challenging). Every word is a generic common
noun or US place name: no brands or trademarks, no real people, no song, movie or TV titles, nothing
political, religious or medical (see data/banned.py). US spelling throughout. Words are listed as printed;
the grid hides them without spaces.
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
        "In the Garden",
        ("Spring Planting", "Getting the beds ready for a new season",
         "SEEDS, SOIL, TROWEL, SHOVEL, RAKE, HOE, COMPOST, MULCH, SPROUT, SEEDLING, RAISED BED, WATERING CAN, "
         "ROWS, LABELS, GLOVES, KNEELER"),
        ("The Flower Bed", "Bright blooms from spring to fall",
         "ROSE, TULIP, DAISY, LILY, PANSY, PETUNIA, MARIGOLD, ZINNIA, ASTER, IRIS, PEONY, DAHLIA, POPPY, "
         "VIOLET, LILAC, SNAPDRAGON, BEGONIA"),
        ("The Vegetable Patch", "Fresh from the backyard to the table",
         "TOMATO, CARROT, PEPPER, CUCUMBER, LETTUCE, SPINACH, RADISH, ONION, BEANS, PEAS, SQUASH, ZUCCHINI, "
         "PUMPKIN, BEET, KALE, CELERY"),
        ("The Herb Garden", "Fragrant leaves for cooking and tea",
         "BASIL, MINT, PARSLEY, ROSEMARY, THYME, SAGE, OREGANO, DILL, CHIVES, CILANTRO, LAVENDER, TARRAGON, "
         "FENNEL, MARJORAM, BAY LEAF, LEMON BALM"),
        ("Garden Tools", "Everything a busy gardener reaches for",
         "SPADE, PRUNERS, SHEARS, WHEELBARROW, HOSE, SPRINKLER, NOZZLE, PITCHFORK, EDGER, LOPPERS, CULTIVATOR, "
         "TILLER, SEED TRAY, KNEE PAD, BUCKET, TWINE"),
        ("Fruit Trees and Berries", "Sweet treats ripening in the sun",
         "APPLE, PEAR, PEACH, PLUM, CHERRY, APRICOT, FIG, NECTARINE, STRAWBERRY, BLUEBERRY, RASPBERRY, "
         "BLACKBERRY, GRAPE, ORCHARD, BLOSSOM, HARVEST"),
        ("Garden Visitors", "Little creatures among the leaves",
         "BUTTERFLY, BUMBLEBEE, LADYBUG, DRAGONFLY, CATERPILLAR, EARTHWORM, GRASSHOPPER, CRICKET, FIREFLY, "
         "MOTH, SNAIL, SPIDER, ANT, BEETLE, HONEYBEE, TOAD"),
        ("Shade Trees", "Tall friends that cool the yard",
         "OAK, MAPLE, BIRCH, WILLOW, ELM, PINE, SPRUCE, CEDAR, ASPEN, DOGWOOD, MAGNOLIA, REDWOOD, SYCAMORE, "
         "HICKORY, CHESTNUT, POPLAR"),
        ("Lawn and Yard", "A tidy patch of green outside the door",
         "LAWN, MOWER, GRASS, CLIPPINGS, LEAF BLOWER, HEDGE, SHRUBS, FENCE, GATE, PATIO, BIRDBATH, HAMMOCK, "
         "FLAGSTONE, PICNIC TABLE, WEEDS"),
        ("The Garden Shed", "Supplies and shelters for growing things",
         "GREENHOUSE, POTTING BENCH, CLAY POTS, TRELLIS, STAKES, BULBS, CUTTINGS, FERTILIZER, SEED PACKETS, "
         "WINDOW BOX, ARBOR, GAZEBO, SUNDIAL, COLD FRAME, PERGOLA"),
    ),
    _section(
        "In the Kitchen",
        ("Baking Day", "Warm smells drifting from the oven",
         "FLOUR, SUGAR, BUTTER, EGGS, YEAST, DOUGH, OVEN, ROLLING PIN, MIXING BOWL, WHISK, SPATULA, "
         "MEASURING CUP, VANILLA, CINNAMON, NUTMEG, APRON, TIMER"),
        ("Pots and Pans", "The workhorses of every stovetop",
         "SKILLET, SAUCEPAN, STOCKPOT, GRIDDLE, ROASTER, WOK, DUTCH OVEN, COLANDER, LADLE, TONGS, KETTLE, LID, "
         "STRAINER, BAKING SHEET, POTHOLDER, TRIVET"),
        ("The Breakfast Table", "A hearty start to the morning",
         "PANCAKES, WAFFLES, BACON, SAUSAGE, OATMEAL, TOAST, JAM, MUFFIN, BISCUITS, GRITS, OMELET, HASH BROWNS, "
         "SYRUP, COFFEE, ORANGE JUICE, CEREAL, YOGURT"),
        ("Soups and Stews", "Comfort in a bowl on a chilly day",
         "CHOWDER, BROTH, CHILI, GUMBO, MINESTRONE, NOODLE, BARLEY, LENTIL, SPLIT PEA, BEEF STEW, DUMPLINGS, "
         "CRACKERS, BISQUE, BOWL, SIMMER, STOCK"),
        ("Sweet Desserts", "Save room for something sweet",
         "PIE, COOKIES, BROWNIES, PUDDING, COBBLER, CUPCAKE, FUDGE, SUNDAE, SHORTCAKE, CUSTARD, ECLAIR, TART, "
         "MERINGUE, SHERBET, ICE CREAM"),
        ("The Fruit Bowl", "Juicy picks from near and far",
         "BANANA, ORANGE, LEMON, LIME, MANGO, PAPAYA, KIWI, PINEAPPLE, CANTALOUPE, WATERMELON, HONEYDEW, "
         "GRAPEFRUIT, TANGERINE, COCONUT, POMEGRANATE, GUAVA"),
        ("The Spice Rack", "A pinch of flavor in every jar",
         "PEPPERCORN, PAPRIKA, CUMIN, GINGER, CLOVES, ALLSPICE, CURRY, TURMERIC, CHILI POWDER, GARLIC, "
         "ONION POWDER, SALT, MUSTARD, CARDAMOM, SAFFRON"),
        ("Sunday Dinner", "The whole family around one table",
         "POT ROAST, ROAST CHICKEN, MEATLOAF, HAM, GREEN BEANS, CORNBREAD, DINNER ROLLS, COLESLAW, CASSEROLE, "
         "APPLESAUCE, ICED TEA, NAPKINS, TABLECLOTH, CENTERPIECE, SIDE DISHES, GRAVY BOAT"),
        ("Kitchen Gadgets", "Handy helpers in the drawer and on the counter",
         "TOASTER, BLENDER, MIXER, CAN OPENER, PEELER, GRATER, MICROWAVE, WAFFLE IRON, SLOW COOKER, RICE COOKER, "
         "JUICER, KITCHEN SCALE, EGG BEATER, NUTCRACKER, GARLIC PRESS, SALAD SPINNER"),
        ("The Picnic Basket", "Lunch on a blanket in the shade",
         "SANDWICH, PICKLES, POTATO SALAD, LEMONADE, BLANKET, BASKET, FRIED CHICKEN, COOLER, PAPER PLATES, "
         "CHIPS, CORN ON THE COB, FIELD, SHADE TREE, FORKS, PLAID"),
    ),
    _section(
        "Around the House",
        ("The Living Room", "Where everyone gathers at the end of the day",
         "SOFA, ARMCHAIR, RECLINER, COFFEE TABLE, LAMP, RUG, CURTAINS, BOOKCASE, FIREPLACE, MANTEL, CUSHIONS, "
         "OTTOMAN, TELEVISION, CLOCK, END TABLE, PHOTOGRAPHS"),
        ("In the Bedroom", "Rest, comfort and a good night's sleep",
         "BED, PILLOW, SHEETS, MATTRESS, DRESSER, NIGHTSTAND, CLOSET, HANGERS, MIRROR, ALARM CLOCK, SLIPPERS, "
         "ROBE, PAJAMAS, COMFORTER, HEADBOARD, NIGHTLIGHT"),
        ("Laundry Day", "Washing, drying and folding",
         "WASHER, DRYER, DETERGENT, BLEACH, SOFTENER, LINT, HAMPER, IRONING BOARD, CLOTHESLINE, CLOTHESPINS, "
         "STARCH, FOLDING, SOCKS, TOWELS, STAIN, SPIN CYCLE, SUDS"),
        ("Cleaning House", "Sweeping, scrubbing and making it shine",
         "BROOM, DUSTPAN, MOP, BUCKET, VACUUM, SPONGE, SCRUB BRUSH, DUSTER, POLISH, RAGS, WINDOWS, SOAP, SHINE, "
         "TIDY, SWEEP, CHORES, VINEGAR"),
        ("The Sewing Basket", "Mending, hemming and making new",
         "NEEDLE, THREAD, THIMBLE, PINS, PINCUSHION, SCISSORS, BUTTONS, ZIPPER, FABRIC, HEM, SEAM, BOBBIN, "
         "SPOOL, TAPE MEASURE, NOTIONS, SNAPS"),
        ("The Toolbox", "Fixing things around the house",
         "HAMMER, NAILS, SCREWDRIVER, WRENCH, PLIERS, SAW, DRILL, LEVEL, CHISEL, CLAMP, SANDPAPER, TAPE, WIRE, "
         "BOLTS, NUTS, FILE, VISE"),
        ("Attic Treasures", "Keepsakes tucked away for safekeeping",
         "TRUNK, LETTERS, OLD COINS, PHOTO ALBUM, QUILT, ROCKING HORSE, DOLLHOUSE, TEA SET, HATBOX, LACE, "
         "RECORDS, CRADLE, LANTERN, YEARBOOK, SCRAPBOOK, KEEPSAKES"),
        ("The Front Porch", "Waving to neighbors as they pass by",
         "ROCKING CHAIR, SWING, WELCOME MAT, MAILBOX, DOORBELL, RAILING, STEPS, SCREEN DOOR, PORCH LIGHT, FERNS, "
         "WIND CHIMES, FLOWER POTS, NEIGHBORS, WAVE, GLIDER, SHADE"),
        ("A Cozy Night In", "Slow, quiet hours at home",
         "COCOA, MARSHMALLOW, CANDLELIGHT, NOVEL, POPCORN, CARD GAME, RADIO, TEAPOT, WOOL SOCKS, FLANNEL, "
         "EMBERS, HEARTH, FOOTSTOOL, QUIET, STORYBOOK, WARM MILK"),
        ("Rooms of the House", "A walk from the front door to the back",
         "KITCHEN, PARLOR, DEN, PANTRY, FOYER, HALLWAY, BASEMENT, ATTIC, GARAGE, NURSERY, STUDY, LIBRARY, "
         "SUNROOM, MUDROOM, LAUNDRY, DINING ROOM, GUEST ROOM"),
    ),
    _section(
        "Nature and Weather",
        ("Weather Words", "What the forecast might bring",
         "RAIN, SNOW, SLEET, HAIL, FOG, MIST, DRIZZLE, THUNDER, LIGHTNING, WIND, BREEZE, CLOUDY, SUNNY, FROST, "
         "DEW, HUMID, FORECAST"),
        ("Clouds and Sky", "Look up and watch the day go by",
         "CUMULUS, STRATUS, CIRRUS, NIMBUS, SUNRISE, SUNSET, TWILIGHT, DAWN, DUSK, HORIZON, RAINBOW, MOONLIGHT, "
         "SUNBEAM, AURORA, ZENITH, OVERCAST"),
        ("At the Seashore", "Salt air and sand between the toes",
         "WAVES, TIDE, SHELLS, DUNES, SEAGULL, CRAB, STARFISH, SEAWEED, LIGHTHOUSE, PIER, DRIFTWOOD, SANDCASTLE, "
         "SURF, BOARDWALK, BEACH BALL, SEA BREEZE"),
        ("In the Forest", "A quiet walk beneath tall trees",
         "FERN, MOSS, MUSHROOM, PINECONE, ACORN, TRAIL, STREAM, LOG, BARK, CANOPY, CLEARING, UNDERBRUSH, "
         "TIMBER, SAPLING, WILDFLOWER, PATHWAY"),
        ("Mountains and Valleys", "High peaks and the green land below",
         "PEAK, SUMMIT, RIDGE, CLIFF, CANYON, VALLEY, MEADOW, GLACIER, AVALANCHE, BOULDER, SLOPE, CAVE, "
         "WATERFALL, PLATEAU, FOOTHILLS, ALPINE, TIMBERLINE"),
        ("Rivers and Lakes", "Fresh water flowing to the sea",
         "RIVER, LAKE, POND, CREEK, BROOK, RAPIDS, DELTA, MARSH, SWAMP, BAYOU, LAGOON, ESTUARY, CURRENT, SHORE, "
         "BANK, DAM, ISLAND, CANAL"),
        ("Rocks and Minerals", "Treasures found in the ground",
         "GRANITE, MARBLE, QUARTZ, SLATE, LIMESTONE, SANDSTONE, BASALT, PUMICE, FLINT, OBSIDIAN, MICA, AGATE, "
         "JADE, GARNET, CRYSTAL, PEBBLE, FOSSIL"),
        ("Wild Weather", "Batten down the hatches",
         "HURRICANE, TORNADO, BLIZZARD, DOWNPOUR, GUST, SQUALL, FLOOD, DROUGHT, HEAT WAVE, COLD SNAP, ICE STORM, "
         "UMBRELLA, RAINCOAT, GALOSHES, SANDBAGS, THUNDERCLAP"),
        ("The Night Sky", "Stargazing on a clear, dark evening",
         "MOON, STARS, PLANET, GALAXY, METEOR, TELESCOPE, ORBIT, CRATER, ECLIPSE, SHOOTING STAR, BIG DIPPER, "
         "NORTH STAR, MARS, VENUS, SATURN, JUPITER, COMET"),
        ("In the Desert", "Hot days, cool nights and wide skies",
         "CACTUS, SAND, OASIS, SCORPION, LIZARD, ROADRUNNER, COYOTE, TUMBLEWEED, SAGEBRUSH, YUCCA, MIRAGE, "
         "ARROYO, BUTTE, MESA, TORTOISE, GECKO"),
    ),
    _section(
        "Animals and Birds",
        ("On the Farm", "Busy mornings in the barnyard",
         "COW, PIG, HORSE, SHEEP, GOAT, CHICKEN, ROOSTER, DUCK, GOOSE, TURKEY, DONKEY, MULE, BARN, SILO, "
         "TRACTOR, HAYLOFT, PASTURE, LLAMA"),
        ("Backyard Birds", "Feathered friends at the feeder",
         "ROBIN, CARDINAL, BLUE JAY, SPARROW, FINCH, WREN, CHICKADEE, NUTHATCH, WOODPECKER, ORIOLE, "
         "MOCKINGBIRD, BLUEBIRD, TITMOUSE, JUNCO, DOVE, HUMMINGBIRD"),
        ("Pets We Love", "Loyal companions with fur, fins and feathers",
         "DOG, CAT, PUPPY, KITTEN, HAMSTER, GOLDFISH, PARAKEET, RABBIT, GUINEA PIG, TURTLE, CANARY, LEASH, "
         "COLLAR, KIBBLE, FETCH, PURR, WHISKERS"),
        ("Woodland Animals", "Who lives in the woods",
         "DEER, FOX, BEAR, RACCOON, SKUNK, SQUIRREL, CHIPMUNK, OPOSSUM, BEAVER, MOOSE, ELK, OWL, BADGER, "
         "PORCUPINE, WOLF, BOBCAT, HARE"),
        ("Ocean Life", "Creatures of the deep blue sea",
         "WHALE, DOLPHIN, SHARK, OCTOPUS, SQUID, JELLYFISH, SEAHORSE, SEAL, WALRUS, OTTER, LOBSTER, SHRIMP, "
         "OYSTER, CLAM, CORAL, STINGRAY, SEA TURTLE"),
        ("Birds by the Water", "Wading, diving and paddling",
         "HERON, EGRET, PELICAN, SWAN, MALLARD, LOON, CRANE, STORK, FLAMINGO, PUFFIN, SANDPIPER, KINGFISHER, "
         "OSPREY, CORMORANT, PLOVER, TERN"),
        ("A Day at the Zoo", "Animals from every corner of the world",
         "LION, TIGER, ELEPHANT, GIRAFFE, ZEBRA, HIPPO, RHINO, GORILLA, MONKEY, CHEETAH, LEOPARD, CAMEL, "
         "KANGAROO, KOALA, PANDA, PENGUIN, POLAR BEAR"),
        ("All About Horses", "From the stable to the open trail",
         "PONY, STALLION, MARE, FOAL, COLT, SADDLE, BRIDLE, REINS, STIRRUP, HOOVES, MANE, GALLOP, TROT, CANTER, "
         "STABLE, HORSESHOE, OATS"),
        ("Baby Animals", "Little ones taking their first steps",
         "CALF, LAMB, PIGLET, DUCKLING, GOSLING, CHICK, FAWN, CUB, JOEY, CYGNET, TADPOLE, BUNNY, OWLET, EAGLET, "
         "FILLY, HATCHLING"),
        ("Animal Homes", "Where creatures great and small live",
         "NEST, DEN, BURROW, HIVE, WEB, LODGE, HUTCH, KENNEL, COOP, PEN, STY, AQUARIUM, ANTHILL, BIRDHOUSE, "
         "DOGHOUSE, SHELL, TERRARIUM"),
    ),
    # ================================================================ Part 2: Challenging
    _section(
        "Travel and Places in the USA",
        ("Highway Travels", "Miles of open road ahead",
         "MAP, HIGHWAY, MOTEL, DINER, GAS STATION, ROAD SIGN, MILEAGE, ROAD ATLAS, SNACKS, SCENIC, DETOUR, "
         "REST STOP, BILLBOARD, TOLLBOOTH, ROUTE, LICENSE PLATE"),
        ("American States, Part 1", "From Alabama to Kentucky",
         "ALABAMA, ALASKA, ARIZONA, ARKANSAS, CALIFORNIA, COLORADO, CONNECTICUT, DELAWARE, FLORIDA, GEORGIA, "
         "HAWAII, IDAHO, ILLINOIS, INDIANA, IOWA, KENTUCKY"),
        ("American States, Part 2", "From Kansas to Ohio, plus one more",
         "KANSAS, LOUISIANA, MAINE, MARYLAND, MICHIGAN, MINNESOTA, MISSISSIPPI, MISSOURI, MONTANA, NEBRASKA, "
         "NEVADA, NEW HAMPSHIRE, NEW JERSEY, NEW MEXICO, NEW YORK, OHIO, WEST VIRGINIA"),
        ("American States, Part 3", "From North Dakota to Wyoming",
         "NORTH DAKOTA, SOUTH DAKOTA, OKLAHOMA, OREGON, PENNSYLVANIA, RHODE ISLAND, TENNESSEE, TEXAS, UTAH, "
         "VERMONT, VIRGINIA, WASHINGTON, WISCONSIN, WYOMING"),
        ("National Parks", "Wild places protected for everyone",
         "YELLOWSTONE, YOSEMITE, GRAND CANYON, ZION, GLACIER, ARCHES, EVERGLADES, ACADIA, DENALI, SEQUOIA, "
         "BIG BEND, SHENANDOAH, BADLANDS, SAGUARO, MAMMOTH CAVE, CRATER LAKE"),
        ("Big Cities", "Bright lights across the country",
         "BOSTON, CHICAGO, DENVER, DALLAS, HOUSTON, PHOENIX, SEATTLE, ATLANTA, MIAMI, DETROIT, MEMPHIS, "
         "NASHVILLE, PORTLAND, SAN DIEGO, BALTIMORE, CLEVELAND, NEW ORLEANS"),
        ("American Landscapes", "Coast to coast and border to border",
         "PRAIRIE, PLAINS, ROCKIES, APPALACHIA, OZARKS, GREAT LAKES, COASTLINE, PANHANDLE, HEARTLAND, "
         "BLUE RIDGE, MOJAVE, CASCADES, RIO GRANDE, TIDEWATER, TUNDRA, BLUEGRASS, PIEDMONT"),
        ("Packing for Vacation", "Don't forget the sunglasses",
         "SUITCASE, PASSPORT, TICKETS, SUNGLASSES, SWIMSUIT, SANDALS, TOOTHBRUSH, SUN HAT, GUIDEBOOK, POSTCARDS, "
         "ITINERARY, LUGGAGE, CARRY ON, BOARDING PASS, JACKET, TRAVEL PILLOW"),
        ("Getting Around", "Many ways to get from here to there",
         "AIRPLANE, TRAIN, TROLLEY, FERRY, TAXI, SUBWAY, BICYCLE, CANOE, SAILBOAT, HELICOPTER, MOTORCYCLE, "
         "SCOOTER, CABLE CAR, CAMPER, BLIMP, WAGON, TRUCK"),
        ("The Camping Trip", "A night under the stars",
         "TENT, CAMPFIRE, SLEEPING BAG, LANTERN, COMPASS, CANTEEN, HIKING BOOTS, BACKPACK, SMORES, TRAIL MIX, "
         "CAMPGROUND, MOSQUITO, STARGAZING, KINDLING, CAMP STOVE, TARP"),
    ),
    _section(
        "Hobbies and Crafts",
        ("Knitting and Crochet", "Cozy things made one stitch at a time",
         "YARN, NEEDLES, HOOK, STITCH, SCARF, MITTENS, SWEATER, SKEIN, PURL, CABLE, GAUGE, PATTERN, BEANIE, "
         "SHAWL, GRANNY SQUARE, TASSEL, WOOL"),
        ("The Quilting Bee", "Friends piecing patterns together",
         "PATCHWORK, QUILT, BATTING, BACKING, BINDING, BLOCKS, APPLIQUE, BORDER, CALICO, HOOP, LOG CABIN, "
         "ROTARY CUTTER, FAT QUARTER, SASHING, SCRAPS, FRIENDS"),
        ("Painting and Drawing", "Bringing a blank page to life",
         "EASEL, CANVAS, BRUSH, PALETTE, WATERCOLOR, OILS, ACRYLIC, SKETCH, PENCIL, CHARCOAL, PASTEL, CRAYON, "
         "PORTRAIT, LANDSCAPE, STILL LIFE, SHADING, MURAL"),
        ("Bird Watching", "Patience, quiet and a good pair of eyes",
         "BINOCULARS, FIELD GUIDE, FEEDER, SUET, BIRDSEED, NEST, MIGRATION, PLUMAGE, SONG, CALL, PERCH, "
         "WINGSPAN, LIFE LIST, NOTEBOOK, SPOTTING, FLOCK, TALLY"),
        ("Stamps and Coins", "Small treasures worth collecting",
         "STAMPS, COINS, PENNY, NICKEL, DIME, QUARTER, DOLLAR, POSTMARK, PERFORATION, TWEEZERS, MAGNIFIER, MINT, "
         "PROOF, VALUE, CATALOG, ENVELOPE, HINGES"),
        ("Woodworking", "Shaping something lasting from a plain board",
         "SAWDUST, LATHE, PLANE, ROUTER, MALLET, DOVETAIL, MITER, JOINT, VARNISH, GRAIN, WORKBENCH, DOWEL, "
         "VENEER, SANDER, CARVING, WHITTLE"),
        ("Photography", "Capturing a moment to keep",
         "CAMERA, LENS, FLASH, TRIPOD, SHUTTER, FOCUS, ZOOM, SNAPSHOT, NEGATIVES, DARKROOM, FILM, PRINTS, FRAME, "
         "ALBUM, SLIDES, EXPOSURE, CLOSE UP"),
        ("A Day of Fishing", "Waiting for a tug on the line",
         "ROD, REEL, BAIT, HOOK, LINE, BOBBER, SINKER, LURE, TACKLE BOX, NET, WADERS, BASS, TROUT, CATFISH, "
         "PERCH, CAST, DOCK, ROWBOAT"),
        ("Paper Crafts", "Cutting, folding and gluing for fun",
         "ORIGAMI, CARDSTOCK, GLUE STICK, STICKERS, STENCIL, RIBBON, CONFETTI, COLLAGE, PAPIER MACHE, "
         "GREETING CARD, TISSUE PAPER, CREPE, SNOWFLAKE, GLITTER, CUTOUT, POP UP"),
        ("The Jewelry Box", "Pretty things to wear and treasure",
         "BEADS, CLASP, CHARMS, PENDANT, CHAIN, PEARLS, BANGLE, BROOCH, LOCKET, EARRINGS, BRACELET, NECKLACE, "
         "GEMSTONE, STRING, CAMEO, FILIGREE"),
    ),
    _section(
        "Sports and Games",
        ("At the Ballpark", "Peanuts, pitches and a seventh-inning stretch",
         "PITCHER, CATCHER, BATTER, UMPIRE, INNING, HOME RUN, STRIKE, BUNT, DUGOUT, BULLPEN, GLOVE, MITT, BASES, "
         "OUTFIELD, SHORTSTOP, BLEACHERS, PEANUTS"),
        ("Football Sunday", "Cheering from the couch or the stands",
         "QUARTERBACK, TOUCHDOWN, FIELD GOAL, KICKOFF, HUDDLE, PUNT, FUMBLE, TACKLE, HELMET, END ZONE, LINEMAN, "
         "PASS, BLITZ, SIDELINE, TAILGATE, HALFTIME, GOAL POST"),
        ("On the Golf Course", "Eighteen holes on a sunny morning",
         "TEE, FAIRWAY, GREEN, PUTTER, IRON, DRIVER, CADDIE, BIRDIE, EAGLE, PAR, BOGEY, BUNKER, ROUGH, "
         "HOLE IN ONE, CLUBHOUSE, SWING, GOLF CART, DIVOT"),
        ("On the Tennis Court", "Back and forth across the net",
         "RACKET, SERVE, VOLLEY, LOB, ACE, DEUCE, LOVE, NET, BASELINE, BACKHAND, FOREHAND, SMASH, MATCH, SET, "
         "TIEBREAK, DOUBLES, SINGLES"),
        ("Card Games", "Shuffle up and deal",
         "DECK, SHUFFLE, DEAL, HEARTS, SPADES, CLUBS, DIAMONDS, KING, QUEEN, JACK, JOKER, RUMMY, SOLITAIRE, "
         "CRIBBAGE, BRIDGE, EUCHRE, CANASTA, PINOCHLE"),
        ("Board Game Evening", "Friends and family around the table",
         "CHECKERS, CHESS, BACKGAMMON, DOMINOES, DICE, PAWN, ROOK, KNIGHT, CHECKMATE, SPINNER, TOKENS, TILES, "
         "BINGO, CHARADES, TRIVIA, CARD TABLE, GAME PIECES"),
        ("Basketball Game", "Fast breaks and buzzer beaters",
         "HOOP, BACKBOARD, DRIBBLE, LAYUP, DUNK, REBOUND, FREE THROW, REFEREE, FOUL, COURT, SNEAKERS, BUZZER, "
         "JUMP SHOT, ASSIST, TIMEOUT, BENCH, CENTER"),
        ("Bowling and Lawn Games", "Friendly contests indoors and out",
         "BOWLING, PINS, SPARE, GUTTER, LANE, ALLEY, CROQUET, HORSESHOES, BEANBAG TOSS, BOCCE, BADMINTON, "
         "SHUFFLEBOARD, MALLET, WICKET, TETHERBALL"),
        ("At the Pool", "Cool water on a hot afternoon",
         "DIVING BOARD, LIFEGUARD, DEEP END, SHALLOW, GOGGLES, KICKBOARD, LAPS, BACKSTROKE, FREESTYLE, "
         "CANNONBALL, SPLASH, TOWEL, SUNSCREEN, LOUNGE CHAIR, SWIM CAP, FLIP FLOPS"),
        ("Puzzles and Word Games", "A little workout for the mind",
         "CROSSWORD, WORD SEARCH, RIDDLE, ANAGRAM, JIGSAW, MAZE, LOGIC, ACROSS, DOWN, PENCIL, ANSWER, HIDDEN, "
         "GRID, SOLVE, PUZZLE, BRAINTEASER, CLUES"),
    ),
    _section(
        "Holidays and Seasons",
        ("New Year's Eve", "Counting down to a fresh start",
         "COUNTDOWN, MIDNIGHT, CONFETTI, NOISEMAKER, PARTY HAT, RESOLUTION, CALENDAR, STREAMERS, HUGS, DANCE, "
         "CELEBRATE, GOOD LUCK, JANUARY, SPARKLE, FRESH START, BALL DROP"),
        ("Signs of Spring", "Warmer days and fresh green shoots",
         "TULIPS, BLOSSOMS, ROBINS, RAINDROPS, PUDDLES, KITES, BUDS, SPROUTS, APRIL, MAY, BUNNIES, NESTS, "
         "BREEZY, SHOWERS, DAFFODIL, CROCUS, LAMBS"),
        ("Summer Fun", "Long, lazy days in the sunshine",
         "SUNSHINE, BEACH, POOL, LEMONADE, WATERMELON, FIREFLIES, VACATION, BARBECUE, JUNE, JULY, AUGUST, "
         "SWIMMING, ICE CREAM, FRECKLES, FLIP FLOPS, BARE FEET"),
        ("Fourth of July", "Stars, stripes and a backyard cookout",
         "FLAG, FIREWORKS, PARADE, PICNIC, SPARKLERS, BANNER, HOT DOGS, BUNTING, MARCHING BAND, LIBERTY, "
         "FREEDOM, BLOCK PARTY, RED, WHITE, BLUE, COOKOUT"),
        ("Fall Colors", "Crisp air and crunchy leaves",
         "LEAVES, ACORNS, PUMPKINS, HAYRIDE, SCARECROW, CIDER, CORN MAZE, HARVEST, BONFIRE, OCTOBER, NOVEMBER, "
         "SEPTEMBER, GOURDS, CRISP, RAKING, AMBER, FLANNEL"),
        ("Thanksgiving Feast", "Gathering together with grateful hearts",
         "TURKEY, STUFFING, CRANBERRY, GRAVY, PUMPKIN PIE, PECAN PIE, YAMS, CORNUCOPIA, GRATITUDE, FAMILY, "
         "FEAST, LEFTOVERS, FOOTBALL, WISHBONE, THANKFUL, GATHERING"),
        ("Bundle Up for Snow", "Cold cheeks and warm mittens",
         "SNOWMAN, SNOWBALL, SLED, ICICLE, SKATES, EARMUFFS, TOBOGGAN, BOOTS, IGLOO, CHILLY, DECEMBER, "
         "FEBRUARY, PARKA, SNOWPLOW, SKI LODGE, HOT CIDER"),
        ("Holiday Cheer", "Twinkling lights and festive treats",
         "ORNAMENTS, TINSEL, WREATH, GARLAND, STOCKINGS, CANDY CANE, GINGERBREAD, REINDEER, SLEIGH, GIFT WRAP, "
         "EGGNOG, MISTLETOE, BELLS, SNOW GLOBE, FRUITCAKE, CHIMNEY, NORTH POLE"),
        ("Birthday Celebration", "Make a wish and blow out the candles",
         "CAKE, CANDLES, BALLOONS, PRESENTS, CARDS, WISHES, FROSTING, SPRINKLES, ICE CREAM, PARTY GAMES, GUESTS, "
         "PINATA, INVITATIONS, SURPRISE, BOWS, PARTY FAVORS"),
        ("The Family Gathering", "Relatives near and far under one roof",
         "COUSINS, AUNTS, UNCLES, GRANDMA, GRANDPA, NIECES, NEPHEWS, POTLUCK, PHOTOS, STORIES, HUGS, NAME TAGS, "
         "FAMILY TREE, LAUGHTER, MEMORIES, SIBLINGS, HOMECOMING"),
    ),
    _section(
        "Memory Lane",
        ("Around the Old Neighborhood", "Familiar places from years gone by",
         "MILKMAN, SODA FOUNTAIN, MALT SHOP, DRIVE IN, FIVE AND DIME, GENERAL STORE, BARBERSHOP, PAPERBOY, "
         "SOCK HOP, ROLLER RINK, BAND SHELL, PAY PHONE, PENNY CANDY, SHOESHINE, POST OFFICE, DINER"),
        ("Old-Time Gadgets", "Clever machines from another era",
         "ICEBOX, TYPEWRITER, PHONOGRAPH, WASHBOARD, PERCOLATOR, TRANSISTOR, JUKEBOX, RECORD PLAYER, "
         "ROTARY PHONE, TELEGRAM, PARTY LINE, OIL LAMP, BUTTER CHURN, WRINGER, SLIDE RULE, FOUNTAIN PEN, "
         "CARBON PAPER"),
        ("In the Classroom", "Lessons, chalk dust and recess bells",
         "CHALKBOARD, ERASER, DESK, RECESS, LUNCHBOX, RULER, CRAYONS, SPELLING BEE, REPORT CARD, SCHOOL BUS, "
         "TEACHER, HOMEWORK, GLOBE, ALPHABET, PLAYGROUND, BELL, HALL PASS, FIELD TRIP"),
        ("Childhood Games", "Playing outside until the streetlights came on",
         "HOPSCOTCH, JUMP ROPE, MARBLES, JACKS, TAG, HIDE AND SEEK, KICKBALL, RED ROVER, FOUR SQUARE, "
         "CATS CRADLE, SPINNING TOP, PAPER DOLLS, TREEHOUSE, STICKBALL, TIDDLYWINKS, DOUBLE DUTCH"),
        ("Ballroom Dancing", "Taking a twirl across the floor",
         "WALTZ, FOXTROT, TANGO, POLKA, SWING, JITTERBUG, CHA CHA, TWIST, SQUARE DANCE, LINE DANCE, BALLROOM, "
         "PARTNER, DIP, SPIN, TAP, BIG BAND, ORCHESTRA"),
        ("Musical Instruments", "Strings, keys, reeds and drums",
         "PIANO, VIOLIN, GUITAR, BANJO, FIDDLE, CELLO, HARP, FLUTE, CLARINET, TRUMPET, TROMBONE, TUBA, "
         "SAXOPHONE, DRUMS, HARMONICA, ACCORDION, UKULELE"),
        ("Saturday at the Movies", "A matinee and a bag of popcorn",
         "TICKET, POPCORN, USHER, BALCONY, MATINEE, MARQUEE, SCREEN, PROJECTOR, NEWSREEL, CARTOON, PREVIEWS, "
         "SNACK BAR, FRONT ROW, AISLE, SEATS, CURTAIN, CREDITS"),
        ("Classic Cars", "Chrome, fins and a Sunday drive",
         "CONVERTIBLE, STATION WAGON, HUBCAPS, TAILFINS, CHROME, BUMPER, HOOD ORNAMENT, WHITEWALLS, "
         "RUNNING BOARD, HEADLIGHTS, RADIATOR, CARBURETOR, GEARSHIFT, HOT ROD, COUPE, SEDAN, PICKUP"),
        ("Riding the Rails", "The clickety-clack of a train trip",
         "LOCOMOTIVE, CABOOSE, BOXCAR, DEPOT, CONDUCTOR, WHISTLE, TRACKS, ENGINEER, PLATFORM, TIMETABLE, "
         "DINING CAR, SLEEPER CAR, STEAM, COAL, CROSSING, TUNNEL, CARGO"),
        ("Simple Virtues", "Good things worth passing along",
         "KINDNESS, PATIENCE, THANK YOU, FRIENDSHIP, HONESTY, HUMOR, COURAGE, HOPE, JOY, PEACE, LOYALTY, "
         "CHEERFUL, SMILE, WISDOM, HELPFUL, POLITE"),
    ),
)

THEMES: tuple[Theme, ...] = tuple(t for _, themes in SECTIONS for t in themes)
