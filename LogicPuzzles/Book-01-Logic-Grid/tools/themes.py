"""Story themes for the logic grid puzzles: categories and the English phrasing for each.

Template fields: {s} = "baker"/"one" (the subject noun, shortened on second mention),
{item} = the item label. Every attribute category needs at least 5 items and every ordered
category at least 7 values, so any 5-item puzzle can pick a random subset or window.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Attr:
    header: str            # grid label
    desc: str              # intro phrase, e.g. "the pie they baked"
    items: tuple[str, ...]
    ref: str               # noun phrase:  "the {s} who baked the {item} pie"
    pred: str              # predicate:    "baked the {item} pie"
    neg: str               # negation:     "did not bake the {item} pie"


@dataclass(frozen=True)
class Ordered:
    header: str
    desc: str
    values: tuple[int, ...]   # evenly spaced
    kind: str                 # money | years | minutes | places | count:<unit> | number:<unit>
    ref: str                  # "the {s} whose pie sold for {item}"
    pred: str
    neg: str
    less: str                 # "sold a pie for less than"
    more: str
    exact_less: str           # "sold a pie for exactly {diff} less than"
    exact_more: str


@dataclass(frozen=True)
class Theme:
    key: str
    title: str
    subject: str
    subjects: str
    intro: str               # "{N} friends ..." (N is a number word)
    attrs: tuple[Attr, ...]
    ordered: Ordered


_SINGULAR = {"grandchildren": "grandchild"}


def _unit(unit: str, amount: int) -> str:
    if amount != 1:
        return f"{amount} {unit}"
    return f"1 {_SINGULAR.get(unit, unit[:-1] if unit.endswith('s') else unit)}"


def value_label(o: Ordered, v: int) -> str:
    if o.kind == "money":
        return f"${v}"
    if o.kind == "years":
        return str(v)
    if o.kind == "minutes":
        h, mnt = divmod(v, 60)
        suffix = "a.m." if h < 12 else "p.m."
        return f"{(h - 1) % 12 + 1}:{mnt:02d} {suffix}"
    if o.kind == "places":
        return {1: "1st", 2: "2nd", 3: "3rd"}.get(v, f"{v}th")
    if o.kind.startswith("number:"):
        return str(v)
    return _unit(o.kind.split(":", 1)[1], v)


def diff_label(o: Ordered, amount: int) -> str:
    if o.kind == "money":
        return f"${amount}"
    if o.kind == "years":
        return f"{amount} year" + ("s" if amount != 1 else "")
    if o.kind == "minutes":
        if amount % 60 == 0:
            h = amount // 60
            return f"{h} hour" + ("s" if h != 1 else "")
        return f"{amount} minutes"
    if o.kind == "places":
        return {1: "one place", 2: "two places", 3: "three places"}.get(amount, f"{amount} places")
    return _unit(o.kind.split(":", 1)[1], amount)


def A(header, desc, items, ref, pred, neg):  # noqa: N802  (compact constructor for the data below)
    return Attr(header, desc, tuple(items.split(", ")), ref, pred, neg)


THEMES: tuple[Theme, ...] = (
    Theme("bake", "The Church Bake Sale", "baker", "bakers",
          "{N} bakers each brought one pie to the church bake sale.",
          (A("Pie", "the pie they baked", "apple, cherry, pecan, peach, pumpkin, lemon, blueberry",
             "the {s} who baked the {item} pie", "baked the {item} pie", "did not bake the {item} pie"),
           A("Cloth", "the color of their tablecloth", "red, blue, green, yellow, white, purple",
             "the {s} with the {item} tablecloth", "had the {item} tablecloth", "did not have the {item} tablecloth"),
           A("Helper", "the relative who helped", "sister, neighbor, son, daughter, husband, cousin",
             "the {s} helped by a {item}", "was helped by a {item}", "was not helped by a {item}")),
          Ordered("Price", "the price their pie sold for", (4, 5, 6, 7, 8, 9, 10, 11), "money",
                  "the {s} whose pie sold for {item}", "sold a pie for {item}", "did not sell a pie for {item}",
                  "sold a pie for less than", "sold a pie for more than",
                  "sold a pie for exactly {diff} less than", "sold a pie for exactly {diff} more than")),
    Theme("garden", "The Garden Club Show", "gardener", "gardeners",
          "{N} members of the garden club each entered one flower in the spring show.",
          (A("Flower", "the flower they entered", "rose, tulip, daisy, lily, iris, peony, dahlia",
             "the {s} who entered the {item}", "entered the {item}", "did not enter the {item}"),
           A("Street", "the street they live on", "Oak Street, Elm Street, Maple Street, Pine Street, Cedar Street, Birch Street",
             "the {s} who lives on {item}", "lives on {item}", "does not live on {item}"),
           A("Tool", "their favorite garden tool", "trowel, rake, hoe, pruners, watering can, wheelbarrow",
             "the {s} whose favorite tool is the {item}", "likes the {item} best", "does not like the {item} best")),
          Ordered("Years", "how many years they have gardened", (3, 6, 9, 12, 15, 18, 21, 24), "years",
                  "the {s} who has gardened for {item} years", "has gardened for {item} years",
                  "has not gardened for {item} years",
                  "has gardened for fewer years than", "has gardened for more years than",
                  "has gardened exactly {diff} fewer than", "has gardened exactly {diff} longer than")),
    Theme("train", "The Morning Trains", "passenger", "passengers",
          "{N} passengers each caught a different morning train from the same station.",
          (A("City", "the city they traveled to", "Boston, Denver, Austin, Chicago, Seattle, Atlanta, Phoenix",
             "the {s} headed to {item}", "traveled to {item}", "did not travel to {item}"),
           A("Reading", "what they read on the way", "a novel, a newspaper, a cookbook, a magazine, a biography, a travel guide",
             "the {s} who read {item}", "read {item}", "did not read {item}"),
           A("Snack", "the snack they bought", "a bagel, a muffin, an apple, a pretzel, a banana, a scone",
             "the {s} who bought {item}", "bought {item}", "did not buy {item}")),
          Ordered("Departure", "when their train left", (420, 450, 480, 510, 540, 570, 600, 630), "minutes",
                  "the {s} whose train left at {item}", "left at {item}", "did not leave at {item}",
                  "left earlier than", "left later than",
                  "left exactly {diff} earlier than", "left exactly {diff} later than")),
    Theme("quilt", "The Quilting Circle", "quilter", "quilters",
          "{N} friends in the quilting circle each finished one quilt this winter.",
          (A("Pattern", "the quilt pattern", "log cabin, star, nine-patch, wedding ring, pinwheel, bear paw",
             "the {s} who sewed the {item} quilt", "sewed the {item} quilt", "did not sew the {item} quilt"),
           A("Color", "the main color", "navy, rose, gold, forest green, lavender, rust",
             "the {s} whose quilt is mostly {item}", "made a mostly {item} quilt", "did not make a mostly {item} quilt"),
           A("Gift", "who received the quilt", "a grandson, a granddaughter, a niece, a nephew, a friend, a neighbor",
             "the {s} who gave a quilt to {item}", "gave the quilt to {item}", "did not give the quilt to {item}")),
          Ordered("Hours", "how many hours it took", (20, 25, 30, 35, 40, 45, 50, 55), "count:hours",
                  "the {s} who spent {item} on the quilt", "spent {item} on the quilt", "did not spend {item} on the quilt",
                  "spent fewer hours than", "spent more hours than",
                  "spent exactly {diff} fewer than", "spent exactly {diff} more than")),
    Theme("fishing", "The Lake Fishing Derby", "angler", "anglers",
          "{N} anglers entered the lake fishing derby on Saturday morning.",
          (A("Fish", "the fish they caught", "bass, trout, perch, catfish, walleye, crappie, pike",
             "the {s} who caught the {item}", "caught the {item}", "did not catch the {item}"),
           A("Bait", "the bait they used", "worms, minnows, crickets, a spinner, a jig, a spoon lure",
             "the {s} who used {item}", "used {item}", "did not use {item}"),
           A("Boat", "the color of their boat", "red, green, silver, white, blue, orange",
             "the {s} in the {item} boat", "fished from the {item} boat", "did not fish from the {item} boat")),
          Ordered("Weight", "how much their fish weighed", (2, 3, 4, 5, 6, 7, 8, 9), "count:pounds",
                  "the {s} whose fish weighed {item}", "landed a fish weighing {item}",
                  "did not land a fish weighing {item}",
                  "landed a lighter fish than", "landed a heavier fish than",
                  "landed a fish exactly {diff} lighter than", "landed a fish exactly {diff} heavier than")),
    Theme("library", "The Library Book Club", "reader", "readers",
          "{N} members of the library book club each recommended one book this month.",
          (A("Genre", "the kind of book", "mystery, western, romance, history, poetry, science fiction",
             "the {s} who chose the {item} book", "chose the {item} book", "did not choose the {item} book"),
           A("Drink", "what they drink while reading", "coffee, tea, cocoa, cider, lemonade, milk",
             "the {s} who reads with {item}", "reads with {item}", "does not read with {item}"),
           A("Chair", "their favorite reading spot", "on the porch swing, in the recliner, in the window seat, in the rocking chair, on the sofa, in the hammock",
             "the {s} who reads {item}", "reads {item}", "does not read {item}")),
          Ordered("Pages", "how long the book is", (200, 250, 300, 350, 400, 450, 500, 550), "count:pages",
                  "the {s} whose book has {item}", "picked a book with {item}", "did not pick a book with {item}",
                  "picked a shorter book than", "picked a longer book than",
                  "picked a book exactly {diff} shorter than", "picked a book exactly {diff} longer than")),
    Theme("chili", "The Firehouse Chili Cook-Off", "cook", "cooks",
          "{N} cooks entered the firehouse chili cook-off.",
          (A("Chili", "the chili they made", "white bean, three bean, turkey, venison, veggie, brisket",
             "the {s} who made the {item} chili", "made the {item} chili", "did not make the {item} chili"),
           A("Secret", "their secret ingredient", "cocoa, cinnamon, coffee, maple syrup, smoked paprika, lime",
             "the {s} who added {item}", "added {item}", "did not add {item}"),
           A("Pot", "the pot they used", "cast iron, slow cooker, stockpot, dutch oven, pressure cooker, copper pot",
             "the {s} who cooked in the {item}", "cooked in the {item}", "did not cook in the {item}")),
          Ordered("Place", "where they finished", (1, 2, 3, 4, 5, 6, 7), "places",
                  "the {s} who finished {item}", "finished {item}", "did not finish {item}",
                  "finished ahead of", "finished behind",
                  "finished exactly {diff} ahead of", "finished exactly {diff} behind")),
    Theme("birds", "The Backyard Bird Count", "birder", "birders",
          "{N} neighbors joined the weekend backyard bird count.",
          (A("Bird", "the bird they spotted first", "cardinal, blue jay, robin, goldfinch, chickadee, wren, oriole",
             "the {s} who spotted the {item} first", "spotted the {item} first", "did not spot the {item} first"),
           A("Feeder", "the seed in their feeder", "sunflower, thistle, millet, suet, peanuts, safflower",
             "the {s} who filled the feeder with {item}", "filled the feeder with {item}",
             "did not fill the feeder with {item}"),
           A("Gear", "the gear they used", "binoculars, a camera, a spotting scope, a field guide, a notebook, a bird app",
             "the {s} who used {item}", "used {item}", "did not use {item}")),
          Ordered("Count", "how many birds they counted", (12, 15, 18, 21, 24, 27, 30, 33), "count:birds",
                  "the {s} who counted {item}", "counted {item}", "did not count {item}",
                  "counted fewer birds than", "counted more birds than",
                  "counted exactly {diff} fewer than", "counted exactly {diff} more than")),
    Theme("antiques", "The Antique Market", "shopper", "shoppers",
          "{N} shoppers each bought one treasure at the antique market.",
          (A("Item", "what they bought", "clock, lamp, teapot, mirror, rocking horse, sewing box, lantern",
             "the {s} who bought the {item}", "bought the {item}", "did not buy the {item}"),
           A("Booth", "the booth they bought it from", "Booth A, Booth B, Booth C, Booth D, Booth E, Booth F",
             "the {s} who shopped at {item}", "shopped at {item}", "did not shop at {item}"),
           A("Room", "the room their find went in", "in the kitchen, in the den, in the bedroom, in the hallway, on the porch, in the dining room",
             "the {s} who put the find {item}", "put the find {item}", "did not put the find {item}")),
          Ordered("Price", "what they paid", (15, 20, 25, 30, 35, 40, 45, 50), "money",
                  "the {s} who paid {item}", "paid {item}", "did not pay {item}",
                  "paid less than", "paid more than",
                  "paid exactly {diff} less than", "paid exactly {diff} more than")),
    Theme("hike", "The Sunday Trail Walk", "walker", "walkers",
          "{N} friends each picked a different trail at the state park on Sunday.",
          (A("Trail", "the trail they walked", "Ridge, Creek, Meadow, Pine Loop, Falls, Lakeshore",
             "the {s} who took the {item} trail", "took the {item} trail", "did not take the {item} trail"),
           A("Hat", "the hat they wore", "straw hat, ball cap, sun visor, bucket hat, knit cap, cowboy hat",
             "the {s} in the {item}", "wore the {item}", "did not wear the {item}"),
           A("Saw", "the animal they saw", "deer, fox, rabbit, turtle, heron, squirrel",
             "the {s} who saw a {item}", "saw a {item}", "did not see a {item}")),
          Ordered("Miles", "how far they walked", (2, 3, 4, 5, 6, 7, 8, 9), "count:miles",
                  "the {s} who walked {item}", "walked {item}", "did not walk {item}",
                  "walked a shorter distance than", "walked farther than",
                  "walked exactly {diff} less than", "walked exactly {diff} farther than")),
    Theme("reunion", "The Class Reunion", "classmate", "classmates",
          "{N} old classmates met again at the high school reunion.",
          (A("Town", "the town they live in now", "Riverside, Fairview, Greenville, Springfield, Clinton, Madison",
             "the {s} who now lives in {item}", "now lives in {item}", "does not live in {item}"),
           A("Job", "the job they retired from", "a teacher, a nurse, a mail carrier, a banker, an electrician, a farmer",
             "the {s} who retired as {item}", "retired as {item}", "did not retire as {item}"),
           A("Club", "the school club they were in", "the band, the chess club, the choir, the yearbook staff, the drama club, 4-H",
             "the {s} who was in {item}", "was in {item}", "was not in {item}")),
          Ordered("Grandkids", "how many grandchildren they have", (1, 2, 3, 4, 5, 6, 7), "count:grandchildren",
                  "the {s} with {item}", "has {item}", "does not have {item}",
                  "has fewer grandchildren than", "has more grandchildren than",
                  "has exactly {diff} fewer than", "has exactly {diff} more than")),
    Theme("orchard", "The Apple Orchard", "picker", "pickers",
          "{N} families went apple picking at the orchard on a crisp fall day.",
          (A("Apple", "the apple they picked", "Gala, Fuji, Honeycrisp, McIntosh, Granny Smith, Jonagold",
             "the {s} who picked {item} apples", "picked {item} apples", "did not pick {item} apples"),
           A("Treat", "the treat they bought", "cider donuts, apple butter, caramel apples, apple pie, cider, fudge",
             "the {s} who bought {item}", "bought {item}", "did not buy {item}"),
           A("Row", "the row they picked in", "Row 1, Row 2, Row 3, Row 4, Row 5, Row 6",
             "the {s} who picked in {item}", "picked in {item}", "did not pick in {item}")),
          Ordered("Pounds", "how many pounds they picked", (5, 10, 15, 20, 25, 30, 35, 40), "count:pounds",
                  "the {s} who picked {item}", "picked {item}", "did not pick {item}",
                  "picked fewer pounds than", "picked more pounds than",
                  "picked exactly {diff} fewer than", "picked exactly {diff} more than")),
    Theme("cars", "The Classic Car Show", "owner", "owners",
          "{N} owners showed their classic cars at the county fairgrounds.",
          (A("Color", "the color of their car", "cherry red, sky blue, cream, black, mint green, canary yellow",
             "the {s} of the {item} car", "showed the {item} car", "did not show the {item} car"),
           A("Body", "the body style", "convertible, pickup, coupe, station wagon, sedan, hardtop",
             "the {s} who showed the {item}", "showed the {item}", "did not show the {item}"),
           A("Award", "the ribbon they won", "Best Paint, Best Interior, Best Engine, People's Choice, Best Chrome, Judges' Pick",
             "the {s} who won {item}", "won {item}", "did not win {item}")),
          Ordered("Year", "the year their car was built", (1950, 1953, 1956, 1959, 1962, 1965, 1968, 1971), "years",
                  "the {s} whose car was built in {item}", "owns a car built in {item}", "does not own a car built in {item}",
                  "owns an older car than", "owns a newer car than",
                  "owns a car exactly {diff} older than", "owns a car exactly {diff} newer than")),
    Theme("pets", "The Pet Parade", "owner", "owners",
          "{N} neighbors walked their pets in the town's summer pet parade.",
          (A("Pet", "the pet they walked", "beagle, poodle, collie, terrier, pug, dachshund",
             "the {s} of the {item}", "walked the {item}", "did not walk the {item}"),
           A("Costume", "the pet's costume", "cowboy, firefighter, bumblebee, pirate, chef, superhero",
             "the {s} whose pet dressed as a {item}", "dressed the pet as a {item}", "did not dress the pet as a {item}"),
           A("Treat", "the pet's favorite treat", "bacon strips, peanut butter, cheese, chicken, carrots, biscuits",
             "the {s} whose pet loves {item}", "has a pet that loves {item}", "does not have a pet that loves {item}")),
          Ordered("Age", "the pet's age", (2, 3, 4, 5, 6, 7, 8, 9), "years",
                  "the {s} whose pet is {item} years old", "has the pet that is {item} years old", "does not have the pet that is {item} years old",
                  "has a younger pet than", "has an older pet than",
                  "has a pet exactly {diff} younger than", "has a pet exactly {diff} older than")),
    Theme("fair", "The County Fair Jams", "canner", "canners",
          "{N} home canners entered jars of jam at the county fair.",
          (A("Jam", "the jam they entered", "strawberry, grape, raspberry, apricot, blackberry, plum, fig",
             "the {s} who entered {item} jam", "entered {item} jam", "did not enter {item} jam"),
           A("Lid", "the lid cover color", "gingham, plaid, polka dot, striped, floral, plain white",
             "the {s} with the {item} lid cover", "used a {item} lid cover", "did not use a {item} lid cover"),
           A("Farm", "where the fruit came from", "their own yard, a roadside stand, a farmers market, a neighbor, a pick-your-own farm, a church friend",
             "the {s} whose fruit came from {item}", "got the fruit from {item}", "did not get the fruit from {item}")),
          Ordered("Score", "the judges' score", (80, 83, 86, 89, 92, 95, 98), "count:points",
                  "the {s} who scored {item}", "scored {item}", "did not score {item}",
                  "scored lower than", "scored higher than",
                  "scored exactly {diff} lower than", "scored exactly {diff} higher than")),
    Theme("cruise", "The River Cruise", "traveler", "travelers",
          "{N} travelers took the same river cruise and each booked a different cabin.",
          (A("Tour", "the shore tour they took", "castle, vineyard, cathedral, market, museum, garden",
             "the {s} who toured the {item}", "toured the {item}", "did not tour the {item}"),
           A("Souvenir", "the souvenir they bought", "a scarf, a mug, a print, a cuckoo clock, a music box, a tea towel",
             "the {s} who bought {item}", "bought {item}", "did not buy {item}"),
           A("Dinner", "their dinner choice", "salmon, steak, chicken, pasta, pork, vegetable risotto",
             "the {s} who ordered the {item}", "ordered the {item}", "did not order the {item}")),
          Ordered("Deck", "the deck their cabin was on", (1, 2, 3, 4, 5, 6, 7), "number:decks",
                  "the {s} on deck {item}", "stayed on deck {item}", "did not stay on deck {item}",
                  "stayed on a lower deck than", "stayed on a higher deck than",
                  "stayed exactly {diff} below", "stayed exactly {diff} above")),
    Theme("choir", "The Holiday Choir Concert", "singer", "singers",
          "{N} singers each had a solo at the holiday choir concert.",
          (A("Song", "the song they sang", "the carol, the hymn, the lullaby, the folk song, the spiritual, the anthem",
             "the {s} who sang {item}", "sang {item}", "did not sing {item}"),
           A("Voice", "their voice part", "soprano, alto, tenor, baritone, bass, mezzo",
             "the {s} who sings {item}", "sings {item}", "does not sing {item}"),
           A("Scarf", "the color of their scarf", "red, green, gold, silver, white, blue",
             "the {s} in the {item} scarf", "wore a {item} scarf", "did not wear a {item} scarf")),
          Ordered("Time", "when they sang", (1140, 1150, 1160, 1170, 1180, 1190, 1200), "minutes",
                  "the {s} who sang at {item}", "sang at {item}", "did not sing at {item}",
                  "sang earlier than", "sang later than",
                  "sang exactly {diff} earlier than", "sang exactly {diff} later than")),
    Theme("woodshop", "The Woodworking Fair", "woodworker", "woodworkers",
          "{N} woodworkers each built one piece for the woodworking fair.",
          (A("Piece", "the piece they built", "bench, birdhouse, bookshelf, cradle, rocking chair, toy chest",
             "the {s} who built the {item}", "built the {item}", "did not build the {item}"),
           A("Wood", "the wood they used", "oak, maple, cherry, walnut, pine, cedar",
             "the {s} who worked in {item}", "worked in {item}", "did not work in {item}"),
           A("Finish", "the finish they used", "tung oil, wax, varnish, milk paint, stain, shellac",
             "the {s} who used {item}", "finished with {item}", "did not finish with {item}")),
          Ordered("Days", "how many days it took", (2, 3, 4, 5, 6, 7, 8, 9), "count:days",
                  "the {s} who spent {item} on the piece", "spent {item} on the piece", "did not spend {item} on the piece",
                  "finished in fewer days than", "took more days than",
                  "finished exactly {diff} sooner than", "took exactly {diff} longer than")),
    Theme("diner", "The Corner Diner", "regular", "regulars",
          "{N} regulars ate breakfast at the corner diner on Tuesday.",
          (A("Order", "what they ordered", "pancakes, waffles, an omelet, French toast, biscuits and gravy, oatmeal",
             "the {s} who ordered {item}", "ordered {item}", "did not order {item}"),
           A("Seat", "where they sat", "the counter, the window booth, the corner booth, the patio, the back table, the front table",
             "the {s} who sat at {item}", "sat at {item}", "did not sit at {item}"),
           A("Side", "the side they added", "bacon, sausage, hash browns, fruit, grits, toast",
             "the {s} who added {item}", "added {item}", "did not add {item}")),
          Ordered("Arrival", "when they arrived", (360, 375, 390, 405, 420, 435, 450), "minutes",
                  "the {s} who arrived at {item}", "arrived at {item}", "did not arrive at {item}",
                  "arrived earlier than", "arrived later than",
                  "arrived exactly {diff} earlier than", "arrived exactly {diff} later than")),
    Theme("stamps", "The Stamp Collectors", "collector", "collectors",
          "{N} members of the stamp club each brought their favorite stamp to the meeting.",
          (A("Subject", "what the stamp shows", "a lighthouse, a train, an eagle, a ship, a flower, a bridge",
             "the {s} whose stamp shows {item}", "brought a stamp showing {item}", "did not bring a stamp showing {item}"),
           A("Country", "where the stamp is from", "Canada, Ireland, Norway, Mexico, Japan, Italy",
             "the {s} with the stamp from {item}", "brought a stamp from {item}", "did not bring a stamp from {item}"),
           A("Found", "where they found it", "at an estate sale, at a flea market, in a letter from a friend, at a club swap, in an old album, at an auction",
             "the {s} who found the stamp {item}", "found the stamp {item}", "did not find the stamp {item}")),
          Ordered("Year", "the year the stamp was issued", (1920, 1930, 1940, 1950, 1960, 1970, 1980), "years",
                  "the {s} whose stamp was issued in {item}", "has a stamp from {item}", "does not have a stamp from {item}",
                  "has an older stamp than", "has a newer stamp than",
                  "has a stamp exactly {diff} older than", "has a stamp exactly {diff} newer than")),
)
