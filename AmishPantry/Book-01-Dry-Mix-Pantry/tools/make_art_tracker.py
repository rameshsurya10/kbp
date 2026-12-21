"""Build ART-TRACKER.html: copy-ready full-colour image prompts for
The Amish-Style Dry Mix Pantry Cookbook (Book 1, Plain Pantry Kitchen).

Every prompt = scene + one shared STYLE block + framing for its shape + one
shared AVOID block, so all ~96 images come out in one consistent style.

    python3 tools/make_art_tracker.py      # writes ART-TRACKER.html beside tools/
"""
import json
from pathlib import Path

BOOK = Path(__file__).resolve().parent.parent

STYLE = (
    "Style: warm, hand-painted watercolor and fine ink illustration for a premium "
    "full-color country cookbook. Cozy Pennsylvania farmhouse kitchen mood, plain and "
    "homey: a scrubbed pine table, white enamelware, natural linen, clear glass mason "
    "jars with plain silver lids, wooden spoons and scoops, soft morning window light. "
    "Palette: butter yellow, barn red, sage green, cream, honey and walnut brown, with "
    "clean white paper showing through the washes. Loose but accurate brushwork, "
    "delicate ink outlines, gentle shadows, realistic food proportions, appetizing, "
    "fresh and homemade-looking. Bright and inviting, never dark or moody."
)

FRAMING = {
    "Portrait 2:3": "Composition: tall full-page book illustration, main subject in the "
                    "middle, soft vignette fading to white paper at the edges.",
    "Landscape 3:2": "Composition: wide recipe-page illustration, the finished dish as the "
                     "clear focal point, a few simple props, plenty of breathing room, "
                     "soft fade to white paper at the edges.",
    "Square 1:1": "Composition: simple how-to vignette on a plain white paper background, "
                  "hands shown only from the wrist down, one clear action, no clutter.",
}

AVOID = (
    "Do NOT include: any text, letters, numbers, handwriting, writing on labels, logos, "
    "brand names, packaging with printing, watermark, signature, frame or border; no "
    "people or faces (hands only where stated); no costumes or bonnets; no photographic "
    "or 3D-render look, no plastic shine, no neon colors, no clutter, no garnish that is "
    "not in the recipe."
)


def prompt(scene: str, shape: str) -> str:
    return f"{scene}\n\n{STYLE}\n\n{FRAMING[shape]}\n\n{AVOID}"


# (key, caption, scene) per group. Keys become the image file names.
OPENERS = [
    ("ch01-plain-pantry", "Ch 1 · The Plain Pantry Way",
     "A tall farmhouse pantry cupboard with open wooden shelves lined with glass mason jars of homemade dry mixes in creamy, golden and speckled layers, dried beans, pasta and oats; blank kraft-paper tags tied with twine; a wooden flour scoop and folded linen on the bottom shelf; morning light from a side window."),
    ("ch02-storing-safely", "Ch 2 · Storing Mixes Safely",
     "On a pine counter: a row of sealed glass mason jars, a white food-grade bucket with a lid, a stack of foil storage pouches, a small kitchen scale and a few small blank white sachets beside a jar; a cool, tidy, dry corner of a farmhouse pantry."),
    ("ch03-baking-mixes", "Ch 3 · Baking Mixes",
     "Fresh golden buttermilk-style biscuits on a cooling rack, a wedge of cornbread in a black cast-iron skillet, blueberry muffins in a tin, and behind them a large jar of homemade baking mix with a wooden scoop; a dusting of flour on the table."),
    ("ch04-breakfast-mixes", "Ch 4 · Breakfast Mixes",
     "A farmhouse breakfast table: a stack of fluffy pancakes with melting butter and a jug of maple syrup, triangle scones, a bowl of crunchy granola with milk, a jar of pancake mix, a white enamel coffee pot, sunlight across the table."),
    ("ch05-soup-bases", "Ch 5 · Soup, Stew & Chili Bases",
     "A big white enamel soup pot steaming on an old stove, two bowls of golden chicken corn soup and hearty bean soup on a pine table, a basket of bread, layered jars of dried beans and soup mix nearby."),
    ("ch06-main-dish-mixes", "Ch 6 · Main-Dish Mixes",
     "A family-style supper spread: a cast-iron skillet of creamy macaroni, a casserole dish of chicken and rice, a deep-dish pot pie with a golden biscuit topping, and a bowl of herbed rice pilaf on a pine table."),
    ("ch07-seasonings-gravies", "Ch 7 · Seasonings, Gravies & Sauces",
     "Small glass jars of colorful homemade seasoning blends (paprika red, herb green, golden turmeric, peppery grey) on a wooden tray, a white gravy boat of creamy country gravy, wooden spoons, a mortar and pestle."),
    ("ch08-drinks-desserts", "Ch 8 · Drinks & Desserts",
     "Two mugs of hot cocoa with steam, a baking dish of bubbling apple crisp with crumb topping, a plate of chocolate whoopie pies with cream filling, a jar of cocoa mix, a cozy winter-afternoon feel."),
    ("ch09-jar-meals", "Ch 9 · Just-Add-Water Jar Meals",
     "A neat row of six quart mason jars on a windowsill, each filled with clearly visible colorful layers: red and white beans, golden corn, orange lentils, green split peas, egg noodles, rice and pasta shapes; plain lids, twine tags without writing."),
    ("ch10-gift-jars", "Ch 10 · Gift Jars & Pantry Plans",
     "A wicker basket of gift jars of cookie mix and soup mix, each with a red-and-white gingham fabric topper tied with twine and a blank kraft tag, pine sprigs and a few cinnamon sticks, a soft festive but simple farmhouse feel."),
]

JAR_MEALS = [
    # breakfast
    ("jm-pancake-breakfast", "Pancake Breakfast Jar", "a tall stack of golden pancakes with a pat of butter and warm maple syrup on a white enamel plate"),
    ("jm-apple-cinnamon-oatmeal", "Apple-Cinnamon Oatmeal Jar", "a bowl of creamy oatmeal topped with soft cinnamon apple pieces and a drizzle of brown sugar syrup"),
    ("jm-baked-oatmeal", "Farmhouse Baked Oatmeal Jar", "a square of golden baked oatmeal on a plate with a splash of milk, the baking pan behind it"),
    ("jm-cornmeal-mush-maple", "Fried Cornmeal Mush & Maple Jar", "crisp golden slices of fried cornmeal mush on a plate with maple syrup"),
    ("jm-farmhouse-scones", "Farmhouse Cranberry Scone Jar", "triangle scones studded with dried cranberries on a wooden board with butter"),
    ("jm-waffles", "Country Waffle Jar", "two crisp golden waffles with butter and syrup on a plate"),
    ("jm-cinnamon-wheat-cereal", "Cinnamon Hot Wheat Cereal Jar", "a bowl of smooth hot wheat cereal with cinnamon sugar and a splash of milk"),
    ("jm-morning-muffins", "Morning Spice Muffin Jar", "domed spiced breakfast muffins with raisins in a muffin tin"),
    ("jm-hot-multigrain", "Hot Multigrain Cereal Jar", "a bowl of hearty hot multigrain cereal with brown sugar and dried fruit"),
    ("jm-breakfast-biscuits-gravy", "Breakfast Biscuits & Gravy Jar", "split biscuits smothered in creamy peppered country gravy on a plate"),
    # lunch
    ("jm-chicken-corn-soup", "Pennsylvania-Dutch-Style Chicken Corn Soup Jar", "a bowl of golden chicken corn soup with egg noodles and chopped hard-cooked egg"),
    ("jm-ham-bean-soup", "Ham & Bean Soup Jar", "a bowl of thick navy bean soup with pieces of ham and a slice of cornbread"),
    ("jm-split-pea-soup", "Split Pea Soup Jar", "a bowl of thick green split pea soup with crackers"),
    ("jm-lentil-rice-soup", "Lentil & Rice Soup Jar", "a bowl of hearty lentil and rice soup with carrots"),
    ("jm-friendship-bean-soup", "Friendship Bean Soup Jar", "a bowl of colorful mixed-bean soup in tomato broth"),
    ("jm-chicken-noodle-soup", "Old-Fashioned Chicken Noodle Soup Jar", "a bowl of chicken noodle soup with wide egg noodles, carrots and celery"),
    ("jm-corn-chowder", "Creamy Corn Chowder Jar", "a bowl of creamy corn and potato chowder"),
    ("jm-cheesy-potato-soup", "Cheesy Potato Soup Jar", "a bowl of creamy cheesy potato soup with a sprinkle of chives"),
    ("jm-minestrone-pasta", "Garden Minestrone Pasta Soup Jar", "a bowl of minestrone-style soup with small pasta, beans and vegetables"),
    ("jm-black-bean-soup", "Black Bean Soup Jar", "a bowl of smooth black bean soup with a swirl of sour cream"),
    ("jm-taco-soup", "Taco Soup Jar", "a bowl of hearty taco soup with beans, corn and a little shredded cheese"),
    ("jm-beef-barley-soup", "Beef & Barley Soup Jar", "a bowl of beef and barley soup with vegetables"),
    # dinner
    ("jm-chicken-dumplings", "Chicken & Dumplings Jar", "a deep pot of chicken stew topped with fluffy drop dumplings"),
    ("jm-biscuits-sausage-gravy", "Biscuits & Sausage Gravy Supper Jar", "a skillet of sausage gravy beside a pan of golden biscuits"),
    ("jm-pot-pie-skillet", "Chicken Pot Pie Skillet Jar", "a cast-iron skillet of chicken pot pie filling with golden biscuit topping"),
    ("jm-stroganoff-noodles", "Beef Stroganoff-Style Noodles Jar", "a plate of creamy beef and mushroom gravy over egg noodles"),
    ("jm-skillet-lasagna", "Skillet Lasagna-Style Pasta Jar", "a skillet of ruffled pasta in tomato meat sauce with melted cheese"),
    ("jm-farmhouse-chili", "Farmhouse Chili Jar", "a bowl of thick bean and beef chili with a wedge of cornbread"),
    ("jm-red-beans-rice", "Red Beans & Rice Jar", "a plate of red beans over white rice"),
    ("jm-spanish-style-rice-beans", "Spanish-Style Rice & Beans Jar", "a skillet of tomato rice with pinto beans"),
    ("jm-chicken-rice-casserole", "Chicken & Rice Casserole Jar", "a casserole dish of creamy chicken and rice with a golden top"),
    ("jm-cheesy-macaroni", "Cheesy Macaroni Jar", "a skillet of creamy stovetop macaroni and cheese"),
    ("jm-shepherds-pie-skillet", "Shepherd's-Pie-Style Skillet Jar", "a skillet of beef and vegetable filling under fluffy browned mashed potato"),
    ("jm-tuna-noodle-skillet", "Tuna Noodle Skillet Jar", "a skillet of creamy tuna and egg noodles with peas"),
    ("jm-chicken-fried-rice", "Chicken Fried Rice Jar", "a skillet of chicken fried rice with peas and carrots"),
    ("jm-beefy-noodle-skillet", "Beefy Noodle Skillet Jar", "a skillet of ground beef and macaroni in a savory tomato sauce"),
    ("jm-sweet-sour-rice", "Sweet & Sour Chicken Rice Jar", "a plate of rice with glossy sweet and sour chicken and peppers"),
    ("jm-ham-potato-scallop", "Ham & Potato Scallop Jar", "a baking dish of scalloped potatoes with ham"),
    ("jm-chili-cornbread-pie", "Cornbread-Topped Chili Pie Jar", "a baking dish of chili under a golden cornbread crust, one scoop served"),
    ("jm-pot-roast-noodles", "Pot-Roast Gravy & Noodles Jar", "a bowl of tender beef in brown gravy over egg noodles"),
]

MIX_SPOTS = [
    ("mx-biscuit", "All-Purpose Biscuit & Baking Mix", "golden flaky biscuits"),
    ("mx-pancake", "Pancake Mix", "a short stack of pancakes"),
    ("mx-waffle", "Waffle Mix", "a crisp waffle"),
    ("mx-cornbread", "Cornbread Mix", "a wedge of golden cornbread in a cast-iron skillet"),
    ("mx-muffin", "Basic Muffin Mix", "domed muffins in a tin"),
    ("mx-quick-bread", "Quick Bread Mix", "a sliced loaf of quick bread"),
    ("mx-dinner-roll", "Dinner Roll Mix", "a pan of soft pull-apart dinner rolls"),
    ("mx-pizza-crust", "Pizza Crust Mix", "a homemade pizza with a golden crust"),
    ("mx-pie-crust", "Pie Crust Mix", "an apple pie with a crimped golden crust"),
    ("mx-chocolate-chip-cookie", "Chocolate Chip Cookie Mix", "chocolate chip cookies on a rack"),
    ("mx-oatmeal-cookie", "Oatmeal Raisin Cookie Mix", "chewy oatmeal raisin cookies"),
    ("mx-sugar-cookie", "Soft Sugar Cookie Mix", "soft round sugar cookies"),
    ("mx-brownie", "Fudgy Brownie Mix", "squares of fudgy brownies"),
    ("mx-yellow-cake", "Yellow Cake Mix", "a slice of yellow cake with chocolate frosting"),
    ("mx-chocolate-cake", "Chocolate Cake Mix", "a slice of dark chocolate cake"),
    ("mx-gingerbread", "Gingerbread Mix", "a square of dark gingerbread with whipped cream"),
    ("mx-whoopie-pie", "Whoopie Pie Mix", "chocolate whoopie pies with white cream filling"),
    ("mx-shoofly-crumb", "Shoofly Crumb Topping Mix", "a slice of shoofly-style molasses crumb pie"),
    ("mx-scone", "Scone Mix", "golden triangle scones"),
    ("mx-granola", "Maple Granola Mix", "a jar and a bowl of clustered granola"),
    ("mx-breakfast-cookie", "Breakfast Cookie Mix", "thick oat breakfast cookies"),
    ("mx-hot-cocoa", "Hot Cocoa Mix", "a mug of hot cocoa"),
    ("mx-spiced-cider", "Spiced Cider Mix", "a mug of hot spiced cider with a cinnamon stick"),
    ("mx-vanilla-pudding", "Vanilla Pudding Mix", "glass cups of creamy vanilla pudding"),
    ("mx-crisp-topping", "Fruit Crisp Topping Mix", "a baking dish of berry crisp"),
    ("mx-cobbler", "Cobbler Topping Mix", "peach cobbler with a golden biscuit top"),
    ("mx-taco-seasoning", "Taco Seasoning Mix", "a skillet of seasoned taco meat with warm tortillas"),
    ("mx-ranch-style", "Ranch-Style Dressing Mix", "a bowl of creamy herb dip with fresh vegetables"),
    ("mx-country-gravy", "Country Gravy Mix", "a white gravy boat of peppered country gravy"),
    ("mx-cheese-sauce", "Cheese Sauce Mix", "a saucepan of golden cheese sauce over macaroni"),
]

HOW_TO = [
    ("how-weigh-flour", "Measuring by weight", "Hands spooning flour into a bowl sitting on a small digital kitchen scale (blank display)."),
    ("how-whisk-big-batch", "Whisking a big batch", "Hands whisking a huge bowl of flour mix with a large balloon whisk, a light puff of flour."),
    ("how-funnel-fill", "Filling a jar with a funnel", "Hands pouring dry mix through a wide canning funnel into a quart mason jar."),
    ("how-layer-jar", "Layering a jar meal", "Hands adding a layer of dried beans on top of a layer of rice inside a quart jar, crisp visible layers."),
    ("how-tap-settle", "Settling the layers", "Hands gently tapping a filled quart jar on a folded towel so the layers settle level."),
    ("how-oxygen-absorber", "Adding an oxygen absorber", "Hands dropping a small blank white sachet on top of dried beans in a jar, before closing the lid."),
    ("how-bucket-storage", "Bulk storage in a bucket", "A white food-grade bucket lined with a large foil pouch, filled with rice, lid beside it."),
    ("how-label-lid", "Labeling the lid", "Hands writing on a blank round kraft label on a jar lid with a pencil (no letters visible, the pencil just touching)."),
    ("how-rotation-shelf", "First in, first out", "A pantry shelf with older jars at the front and newer jars at the back, a small arrow drawn in the air as a soft painted swoosh."),
    ("how-baking-powder-test", "Testing baking powder", "A small glass of hot water with a spoonful of powder fizzing up in bubbles."),
    ("how-cut-in-butter", "Cutting in butter", "Hands using a pastry blender to cut cold butter cubes into flour mix in a bowl."),
    ("how-gift-topper", "Dressing a gift jar", "Hands tying a gingham fabric circle over a jar lid with twine."),
]

APLUS = [
    ("aplus-pantry-shelf", "A+ banner · Pantry shelf panorama",
     "A wide panorama of a sunny farmhouse pantry wall: shelves of colorful layered mason jars, baskets, a pine counter with a scoop and linen; plenty of plain cream wall space on the left third for text to be added later."),
    ("aplus-jar-meals-row", "A+ banner · Jar meals row",
     "A wide row of ten colorful layered quart jar meals on a long pine shelf, plain lids, twine; plain cream space above for text added later."),
    ("aplus-baking-spread", "A+ banner · Baking spread",
     "A wide overhead view of a pine table with biscuits, cornbread, muffins, cookies and a pie, each made from homemade mixes, jars of mix between them."),
    ("aplus-cozy-supper", "A+ banner · Cozy supper",
     "A wide view of a farmhouse supper table set for a family: chicken and dumplings, a basket of rolls, a skillet of macaroni, a pitcher of water, warm evening window light; no people."),
]


def items():
    out = []
    for k, cap, scene in OPENERS:
        out.append(dict(key=k, file=f"{k}.png", caption=cap, group="1 · Chapter openers (full page)",
                        shape="Portrait 2:3", prompt=prompt(scene, "Portrait 2:3")))
    for k, name, dish in JAR_MEALS:
        scene = (f"The finished dish: {dish}, served on a farmhouse table. In the soft-focus "
                 f"background, one quart mason jar showing the dry layered ingredients it was made from.")
        out.append(dict(key=k, file=f"{k}.png", caption=name, group="2 · Jar meals (recipe pages)",
                        shape="Landscape 3:2", prompt=prompt(scene, "Landscape 3:2")))
    for k, name, dish in MIX_SPOTS:
        scene = (f"What this mix makes: {dish}, freshly baked or cooked, on a pine board or white "
                 f"enamel plate, with a small glass jar of the dry homemade mix beside it.")
        out.append(dict(key=k, file=f"{k}.png", caption=name, group="3 · Headline mixes (recipe pages)",
                        shape="Landscape 3:2", prompt=prompt(scene, "Landscape 3:2")))
    for k, cap, scene in HOW_TO:
        out.append(dict(key=k, file=f"{k}.png", caption=cap, group="4 · How-to steps",
                        shape="Square 1:1", prompt=prompt(scene, "Square 1:1")))
    for k, cap, scene in APLUS:
        out.append(dict(key=k, file=f"{k}.png", caption=cap, group="5 · A+ content banners (crop to 970×600)",
                        shape="Landscape 3:2", prompt=prompt(scene, "Landscape 3:2")))
    return out


HTML = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Art Prompt Tracker · Dry Mix Pantry</title>
<style>
:root{--bg:#f6f4ef;--card:#fff;--ink:#1d1b18;--mut:#6b665e;--line:#e2ddd3;--ok:#2f7d4f;--okbg:#e9f4ed;--acc:#9c3d2b}
@media (prefers-color-scheme:dark){:root{--bg:#141311;--card:#1e1c19;--ink:#eee9df;--mut:#a39d92;--line:#34302a;--ok:#5fbf86;--okbg:#1b2c22;--acc:#e08a6f}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:14px/1.45 system-ui,sans-serif}
header{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:12px 16px}
h1{font:600 18px Georgia,serif;margin:0}
.count{font-weight:600;margin-top:4px}
.prog{height:6px;background:var(--line);border-radius:3px;overflow:hidden;margin-top:8px}
.prog i{display:block;height:100%;background:var(--ok);width:0}
main{padding:14px 16px 40px}
details.how{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 14px;margin-bottom:6px}
details.how summary{font-weight:600;cursor:pointer}
details.how li{margin:3px 0}
h2{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--mut);margin:18px 0 8px}
.grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
@media (max-width:1100px){.grid{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:700px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:440px){.grid{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 12px;display:flex;flex-direction:column;gap:6px}
.card.done{background:var(--okbg);border-color:var(--ok)}
.fn{font:600 13px ui-monospace,Consolas,monospace;word-break:break-all}
.n{color:var(--mut);font-weight:400;margin-right:4px}
.cap{color:var(--mut);font-size:13px;font-family:Georgia,serif;font-style:italic;flex:1}
.tag{font-size:11px;font-weight:600;color:var(--acc)}
button{font:600 13px system-ui,sans-serif;border:1px solid var(--ink);background:var(--ink);color:var(--bg);border-radius:7px;padding:8px;cursor:pointer;width:100%}
.card.done button{background:transparent;color:var(--ok);border-color:var(--ok)}
.card.done .fn::after{content:"  \\2713";color:var(--ok)}
</style></head><body>
<header>
 <h1>Art Prompt Tracker · The Amish-Style Dry Mix Pantry Cookbook (full color)</h1>
 <div class="count" id="count"></div>
 <div class="prog"><i id="pbar"></i></div>
</header>
<main>
<details class="how"><summary>How to use (read once)</summary><ol>
<li>Click <b>Copy</b> on a card, paste into the image tool, generate. The card turns green; click <b>Unlock</b> to undo.</li>
<li>Pick the shape shown on the card (Portrait 2:3, Landscape 3:2 or Square 1:1) in the image tool.</li>
<li>Save each image with the exact file name on the card into <code>AmishPantry/Book-01-Dry-Mix-Pantry/art/raw/</code>.</li>
<li>Upscale every image 2× before it goes in the book (print needs 300 DPI).</li>
<li>Reject and regenerate any image that shows text or letters, a brand, a face, or food that does not match the caption.</li>
<li>Keep generating in one chat thread if you can, so the style stays consistent. If a batch drifts, paste the first approved image back in as a style reference.</li>
</ol></details>
<div id="list"></div>
</main>
<script>
const ITEMS = __ITEMS__;
const KEY = "pantry-b1-art-tracker-v1";
let state = {};
try { state = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { state = {}; }
function save(){ try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }
function copy(text){ if (navigator.clipboard) { navigator.clipboard.writeText(text).catch(() => fallback(text)); } else fallback(text); }
function fallback(text){ const ta = document.createElement("textarea"); ta.value = text; document.body.appendChild(ta);
  ta.select(); try { document.execCommand("copy"); } catch (e) {} ta.remove(); }
function esc(s){ return s.replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c])); }
function render(){
  const list = document.getElementById("list"); list.innerHTML = "";
  let grid = null, grp = null;
  ITEMS.forEach((it, i) => {
    if (it.group !== grp) { grp = it.group; const h = document.createElement("h2"); h.textContent = grp; list.appendChild(h);
      grid = document.createElement("div"); grid.className = "grid"; list.appendChild(grid); }
    const done = !!state[it.key];
    const c = document.createElement("div"); c.className = "card" + (done ? " done" : "");
    c.innerHTML = `<div class="fn"><span class="n">${i+1}.</span>${esc(it.file)}</div>
      <div class="cap">${esc(it.caption)}</div><div class="tag">${esc(it.shape)} · upscale 2×</div>
      <button>${done ? "Unlock" : "Copy"}</button>`;
    c.querySelector("button").onclick = () => { if (done) state[it.key] = false; else { copy(it.prompt); state[it.key] = true; } save(); render(); };
    grid.appendChild(c);
  });
  const total = ITEMS.length, d = ITEMS.filter(it => state[it.key]).length;
  document.getElementById("count").textContent = `${d} / ${total} done · ${total - d} left`;
  document.getElementById("pbar").style.width = (100 * d / total) + "%";
}
render();
</script></body></html>
"""


def main() -> None:
    data = items()
    keys = [d["key"] for d in data]
    assert len(keys) == len(set(keys)), "duplicate image keys"
    (BOOK / "ART-TRACKER.html").write_text(HTML.replace("__ITEMS__", json.dumps(data, ensure_ascii=False)), encoding="utf-8")
    (BOOK / "art" / "raw").mkdir(parents=True, exist_ok=True)
    print(f"wrote ART-TRACKER.html with {len(data)} prompts")


if __name__ == "__main__":
    main()
