"""Stitching wire guides. Every specification figure is the site's own, as
published on the product pages and in assets/js/site.js. Arithmetic (metres per
kg, pins per kg, coating thickness) is worked from those figures."""
from template import tbl, ul, ol
from data_common import prods, side, CALC, FINDER, SAMPLE, QUOTE

ARTICLES = []


def A(**kw):
    ARTICLES.append(kw)


# ------------------------------------------------------------------ gauge
A(
    slug="how-to-choose-stitching-wire-gauge.html", group="stitching", kicker="Guide",
    title="Stitching Wire Gauge for 3, 5 and 7 Ply Boxes | Prime Wires",
    h1="How to choose stitching wire gauge",
    crumb="Choosing gauge",
    desc="Which stitching wire gauge for 3 ply, 5 ply and 7 ply corrugated boxes, books and saddle stitching. Board, machine, size in mm, cost per stitch and the signs your gauge is wrong.",
    card="How your board and your machine decide the gauge, with a selection table for 3, 5 and 7 ply boxes.",
    lede="Two things decide the right stitching wire gauge: the board you stitch and the machine you stitch it on. Get both right and the stitch holds, the head runs clean and you use no more wire than you need.",
    short="<p>Use <strong>20 to 22 gauge</strong> for multiwall and heavy duty board (7 ply), <strong>23 to 24 gauge</strong> for most single and double wall cartons (3 and 5 ply), and <strong>25 to 26 gauge</strong> for light board, book stitching and saddle stitching. Then check the range your stitching head accepts, because the machine is set for one wire size. Changing grade, for example from G.I. to brass, does not change the gauge.</p>",
    side=FINDER, img="product-galvanised-stitching-wire.jpg", img_alt="Flat galvanised stitching wire on a reel", img_cap="Flat stitching wire",
    about=["Stitching wire gauge", "Corrugated box stitching", "Flat stitching wire sizes"],
    keywords=["stitching wire gauge", "which gauge stitching wire for 5 ply box", "stitching wire for 7 ply box", "flat stitching wire size", "box stitching wire size"],
    sections=[
        dict(h="What gauge means on flat wire", html=
             "<p>Wire gauge is a numbered scale where a higher number means a thinner wire. Stitching wire for corrugated boxes is flat: it starts as round wire and is rolled to a flat section, so what your machine really sees is a <strong>width</strong> and a <strong>thickness</strong> in millimetres.</p>"
             "<p>In the trade, flat sizes carry short names such as 14×25 or 12×22. The names are a convenience. When you compare suppliers, compare the millimetres. These are the sizes we make:</p>"
             + tbl("Prime Wires flat stitching wire sizes", ["Size", "Width", "Thickness"],
                   [["12×25", "2.35 mm", "0.55 mm"], ["14×25", "2.00 mm", "0.55 mm"], ["17×25", "1.65 mm", "0.55 mm"],
                    ["12×22", "2.45 mm", "0.70 mm"], ["14×22", "2.00 mm", "0.70 mm"], ["15×22", "On request", "On request"]])
             + "<p class=\"note\">Thickness tolerance ± 0.02 mm, width tolerance ± 0.05 mm. Metres and pins per kilogram for each size are in the <a href=\"stitching-wire-size-chart.html\">stitching wire size chart</a>.</p>"),
        dict(h="Start with the board", html=
             "<p>Heavier board needs a heavier wire. A wire that is too light for the board folds before its legs are through, and the stitch pulls out once the box is loaded. In India board is usually described by ply: 3 ply is single wall, 5 ply is double wall and 7 ply is triple wall.</p>"
             + tbl("Stitching wire gauge by board", ["Board", "Usual gauge", "Notes"],
                   [["3 ply, single wall", "23 to 24", "Light single wall can go to 25"],
                    ["5 ply, double wall", "23 to 24", "Heavy double wall and high GSM liners move toward 22"],
                    ["7 ply, triple wall and multiwall", "20 to 22", "Heavy duty and export pallets"],
                    ["Light board, folding work", "25 to 26", "Thin board marks easily, so use the lightest wire that holds"],
                    ["Books, notebooks, saddle stitching", "25 to 26", "Round or narrow flat book stitching wire"]], wrap=True)
             + "<p>These are starting points from our supply history. Board GSM, flute and the load the box must carry all move the answer, so treat the table as the first trial, not the last word.</p>"),
        dict(h="Then check the machine", html=
             "<p>Every stitching head is built and set for a range of wire sizes. Run a wire outside that range and the head will jam, miscut or form a poor clinch, however good the wire is. The ranges below are the sizes we usually supply for each machine. If your machine manual gives a narrower range, follow the manual.</p>"
             + tbl("Gauge range by stitching machine", ["Machine", "Type", "Gauge range", "Spool"],
                   [["Insun", "Fully automatic box stitcher", "22 to 24", "15 / 25 kg reel, 200 mm core"],
                    ["Gods Will", "Semi and fully automatic", "22 to 25", "15 / 25 kg reel"],
                    ["MEPL", "Semi automatic", "23 to 25", "5 / 15 kg reel"],
                    ["ECH", "Automatic", "22 to 24", "15 kg reel"],
                    ["Joy Dzign", "Semi automatic", "23 to 25", "5 / 15 kg reel"],
                    ["Bielomatik", "Book and saddle stitching", "24 to 26", "2 / 5 kg spool"],
                    ["Manual or foot stitcher", "Pedal or hand operated", "24 to 26", "2 / 5 kg spool"]], wrap=True)
             + "<p>Not listed? Most machines sit close to one of these. The <a href=\"machine-compatibility.html\">machine finder</a> gives a recommendation in two clicks, or tell us the make and model and we will check.</p>"),
        dict(h="Signs the gauge is wrong", html=
             "<h3>Wire too light for the board</h3>"
             + ul(["Legs fold over or buckle before they pass through the board", "The crown cuts into the outer liner", "Stitches pull out when the box is filled or stacked", "You add extra stitches to make up for weak ones"])
             + "<h3>Wire too heavy for the board or the head</h3>"
             + ul(["The head struggles to drive and clinch the wire, and jams more often", "Legs crush the flutes instead of piercing cleanly", "Stitches stand proud of the board instead of sitting flat", "The cutter and former wear faster", "You pay for metal the box does not need"])
             + "<p>If you see the first list, try one size heavier. If you see the second, try one size lighter, within your machine's range.</p>"),
        dict(h="What gauge does to your cost", html=
             "<p>Wire is bought by the kilogram but used by the millimetre, so a heavier size costs more per stitch. Our 12×22 size has a cross section of 1.715 mm², close to <strong>1.9 times</strong> the 0.9075 mm² of 17×25. Every stitch in 12×22 uses nearly twice the metal.</p>"
             "<p>That is why the lightest gauge that holds is also the cheapest. Over a year of production, running one size heavier than the board needs is a real cost. Put your own size and price into the <a href=\"cost-per-pin.html\">cost per pin calculator</a> to see it per stitch and per carton.</p>"),
        dict(h="Changing grade does not change gauge", html=
             "<p>Grade and gauge are separate choices. The gauge is the size of the wire. The grade is the metal and coating: G.I., rust resistant, Power G.I., copper coated, stainless steel, pure brass or pure copper. All seven are made in the same sizes, so a head set for one size runs any grade at that size without adjustment.</p>"
             "<p>One point to watch: brass and copper are softer than steel, so on an older head the clinch can look slightly different. Run a sample spool before you change over a whole line.</p>"),
        dict(h="How to tell us what you need", html=
             "<p>Send us these five things and we will recommend a size and grade, and send a sample spool to try:</p>"
             + ol(["The board: ply, GSM and flute if you know them", "The machine: make and model, and whether it is manual, semi automatic or fully automatic",
                   "The wire you use now: a short piece, a photo of the spool label, or the size in millimetres",
                   "Where the cartons go: dry warehouse, humid storage, coastal storage or sea export", "Your monthly quantity in kilograms"])
             + "<p>Send them through the <a href=\"enquiry.html\">enquiry form</a> or on WhatsApp.</p>"),
    ],
    faqs=[
        ("Which stitching wire gauge is used for 5 ply boxes?", "<p>Most 5 ply (double wall) cartons are stitched with 23 to 24 gauge flat wire. Heavy double wall with high GSM liners may need 22 gauge. Always check that the size is within your stitching head's range before you change.</p>"),
        ("Which stitching wire gauge is used for 7 ply boxes?", "<p>7 ply (triple wall) and other multiwall boxes usually take 20 to 22 gauge, the heaviest sizes. Lighter wire tends to fold before it passes through heavy board.</p>"),
        ("What does 14×25 mean in stitching wire?", "<p>14×25 is a trade name for a flat stitching wire size. Prime Wires 14×25 is 2.00 mm wide and 0.55 mm thick. Compare suppliers on the millimetres, not the name.</p>"),
        ("Does a thicker stitching wire make a stronger box?", "<p>Only up to a point. A wire that is too heavy for the board crushes the flutes and clinches badly, so the joint can be weaker, not stronger. The right gauge is the lightest one that holds the board without the legs folding.</p>"),
        ("Do I need to reset my machine to change from G.I. to brass stitching wire?", "<p>No, as long as you keep the same size. Changing grade changes the metal and the coating, not the width and thickness, so the head setting stays the same. Brass and copper are softer than steel, so run a sample spool first on older heads.</p>"),
    ],
    related=["stitching-wire-size-chart.html", "why-stitching-wire-breaks.html", "stitching-wire-coating-weight.html"],
    products=prods("gi", "rr", "pw", "brass"),
)

# ------------------------------------------------------------------ breakage
A(
    slug="why-stitching-wire-breaks.html", group="stitching", kicker="Troubleshooting",
    title="Why Stitching Wire Breaks, and the Fix | Prime Wires",
    h1="Why stitching wire breaks on the machine",
    crumb="Why wire breaks",
    desc="Stitching wire breaking, jamming or snagging? A symptom by symptom guide to the causes in the wire, the spool and the machine, with a 15 minute check and what to send your supplier.",
    card="The common causes of wire breaking, jamming and snagging on the machine, and how to fix each one.",
    lede="When stitching wire breaks, the wire gets the blame. Often the cause is in the machine or the spool. Where and how the wire breaks tells you which, and most causes take minutes to fix.",
    short="<p>Stitching wire usually breaks for one of five reasons: <strong>uneven flattening</strong>, so the thickness changes along the wire; <strong>coating building up</strong> in the wire guide; the <strong>wrong gauge</strong> for the head; a <strong>worn or misaligned cutter and former</strong>; or a <strong>badly wound spool</strong> that snags. Only the first two are faults in the wire itself. Note where the break happens, check the head and the spool, and send the reel number to your supplier if the wire is at fault.</p>",
    side=SAMPLE,
    about=["Stitching wire breakage", "Stitching machine troubleshooting", "Wire feeding problems"],
    keywords=["stitching wire breaking", "stitching wire jamming", "box stitching machine problems", "wire snagging on stitcher"],
    sections=[
        dict(h="First, find where it breaks", wide=True, html=
             "<p>Before you change the wire, watch the machine and note where the wire fails. This table covers the patterns we see most often.</p>"
             + tbl("Stitching wire faults by symptom", ["What you see", "Likely cause", "What to check"],
                   [["Snags or breaks at about the same point on every reel from one lot", "A winding fault: a turn has crossed over and sunk into the layer below", "Look for crossed turns on the next reel before mounting it"],
                    ["Breaks at random points, wire edges look rough or wavy", "Uneven flattening, so thickness and width vary along the wire", "Measure thickness and width with a micrometer at five points"],
                    ["Jams in the guide, with grey or white powder in the feed path", "Coating flaking and building up in the wire guide", "Clean the guide; ask for the coating adhesion result for that lot"],
                    ["Snaps at the cutter, or stitches have ragged ends", "A blunt or chipped cutter", "Inspect and replace the cutter"],
                    ["Legs bend wrongly, clinch is uneven, wire breaks at the corners", "Worn or misaligned former and driver, or the wrong gauge for the head", "Check the head setting against the wire size; inspect the former"],
                    ["Wire drags, kinks or breaks before it reaches the head", "Spool out of line with the wire guide, or the payoff brake too tight", "Align the spool with the guide; ease the tension"]], wrap=True)),
        dict(h="Causes in the wire", html=
             "<h3>Uneven flattening</h3><p>Flat stitching wire is rolled from round wire. If the rolls are worn or badly set, the thickness and width wander along the length. The head is set for one size, so a thick patch jams and a thin patch buckles. Good wire holds a thickness tolerance of ± 0.02 mm and a width tolerance of ± 0.05 mm from the start of a reel to the end.</p>"
             "<h3>Coating build up</h3><p>Zinc or copper that is not well bonded to the steel flakes off as the wire runs through the guides. The flakes collect, the guide narrows, and the wire starts to drag and jam. A well bonded coating does not flake. Adhesion is checked with a mandrel wrap test, where the wire is wound tightly round a rod and the coating must not crack or peel.</p>"
             "<p>Wire that is tested lot by lot for thickness, width, tensile strength and coating should not break because of the wire. If it does, the test record for that reel will show why.</p>"),
        dict(h="Causes in the machine", html=
             ul(["<strong>Wrong gauge for the head.</strong> A wire outside the head's range cannot be cut and formed cleanly. See <a href=\"how-to-choose-stitching-wire-gauge.html\">how to choose stitching wire gauge</a>.",
                 "<strong>Worn cutter.</strong> A blunt cutter crushes the wire before it cuts it. Ragged stitch ends are the clue.",
                 "<strong>Worn or misaligned former and driver.</strong> The legs are bent in the wrong place, which strains the wire at the corners.",
                 "<strong>Feed rollers set too tight or too loose.</strong> Too tight marks and work hardens the wire; too loose lets it slip so the stitch length varies.",
                 "<strong>Dirty wire guide.</strong> Board dust, glue and coating flakes narrow the guide. Clean it on a schedule, not only when it jams."])
             + "<p>A change of grade does not need a head reset if the size stays the same. A change of size always does.</p>"),
        dict(h="Causes on the spool", html=
             "<p>A spool that is badly wound can make perfect wire feed badly. The usual faults are a crossed turn that buries itself in the layer below, loose winding that lets turns spill over, and a damaged flange that catches the wire. These faults repeat at the same point on every reel wound on the same machine, which is how you tell them apart from wire faults.</p>"
             "<p>Our guide to <a href=\"stitching-wire-spool-winding-problems.html\">checking a spool for winding problems</a> shows what to look for before you mount the reel.</p>"),
        dict(h="A 15 minute check", html=
             ol(["Note where the wire fails: in the feed, at the cutter, at the former, or at the clinch.",
                 "Clean the wire guide and the feed path, and look at what comes out.",
                 "Check that the spool sits straight in line with the wire guide and turns freely.",
                 "Inspect the cutter edge and the former for wear or chips.",
                 "Measure the wire with a micrometer at five points along a few metres: thickness and width.",
                 "Compare the size with the head setting and the machine manual.",
                 "Mount a reel from a different lot. If the fault goes away, the cause is in the first lot."])),
        dict(h="What to send your supplier", html=
             "<p>If the wire looks to be at fault, send your supplier:</p>"
             + ul(["The reel number from the spool label", "A metre or two of the wire, including the broken ends", "Photos of the fault and of the spool", "Your machine make and model, and the head setting", "When it happens: start, middle or end of the reel, and how often"])
             + "<p>At Prime Wires every reel is tested and the results are kept against its reel number, so we can trace a reel back through each stage of production and find the cause.</p>"),
    ],
    faqs=[
        ("Why does my stitching wire keep breaking?", "<p>The most common causes are uneven flattening, coating building up in the wire guide, the wrong gauge for the machine, a worn or misaligned cutter and former, and badly wound spools. Only the first two are faults in the wire itself. Note where it breaks, then check the head and the spool.</p>"),
        ("Is it the wire or the machine?", "<p>Mount a reel from a different lot or a different supplier. If the fault stays, it is in the machine. If it goes away, it is in the first lot of wire. A fault that appears at the same point on every reel from one lot is usually a winding problem on the spool.</p>"),
        ("Why does stitching wire jam in the wire guide?", "<p>Usually because the guide has narrowed with dust, glue or flakes of coating. Clean the guide. If you find grey or white powder, the coating may not be well bonded; ask your supplier for the coating adhesion result for that lot.</p>"),
        ("Does a heavier zinc coating cause more breakage?", "<p>Not if the coating is well bonded. Loose zinc flakes and builds up in the guide; a well bonded coating does not, whatever its weight. Rust resistant and Power G.I. wire are made to the same size as G.I., coating included.</p>"),
        ("Why do the stitch ends look ragged?", "<p>Ragged or crushed ends are almost always a blunt or chipped cutter. Replace or regrind the cutter before you change the wire.</p>"),
    ],
    related=["stitching-wire-spool-winding-problems.html", "how-to-choose-stitching-wire-gauge.html", "stitching-wire-quality-tests.html"],
)

# ------------------------------------------------------------------ coating weight
A(
    slug="stitching-wire-coating-weight.html", group="stitching", kicker="Guide",
    title="Stitching Wire Coating Weight Explained | Prime Wires",
    h1="Coating weight explained: G.I., rust resistant and Power G.I.",
    crumb="Coating weight",
    desc="What g/m² coating weight means on galvanised stitching wire, how thick the zinc really is, how it protects the steel, how it is tested, and which coating to choose for your storage.",
    card="What coating weight means, how thick the zinc is, how long each coating protects against rust, and how to check it.",
    lede="Three of our seven stitching wire grades are the same mild steel with different amounts of zinc. The amount of zinc, the coating weight, decides how long the wire keeps rust away. Here is what the numbers mean.",
    short="<p>Coating weight is the mass of zinc on each square metre of wire surface, in g/m². <strong>G.I. stitching wire carries 8 to 12 g/m²</strong>, about 1.1 to 1.7 microns of zinc. <strong>Rust resistant carries 30 to 40 g/m²</strong>, about 4 to 6 microns. <strong>Power G.I. carries 75 to 80 g/m²</strong>, about 11 microns. More zinc keeps rust away for longer, at 1.1× and 1.3× the price of G.I. per kilogram. All three are made to the same size, so the machine setting does not change.</p>",
    side=CALC, img="product-power-gi-stitching-wire.jpg", img_alt="Power G.I. stitching wire with heavy zinc coating", img_cap="Power G.I. stitching wire",
    about=["Zinc coating weight", "Galvanised stitching wire", "Corrosion protection"],
    keywords=["stitching wire coating weight", "g/m2 zinc coating", "rust resistant stitching wire", "power GI stitching wire", "galvanised wire zinc coating"],
    sections=[
        dict(h="What g/m² means", html=
             "<p>Coating weight is measured as grams of zinc per square metre of the wire's surface. It is the standard way to state how much zinc is on a galvanised product, because it can be measured directly: weigh a sample, strip the zinc off, weigh it again and divide by the surface area.</p>"
             "<p>Zinc has a density of about 7.14 g/cm³, so every 1 g/m² is roughly 0.14 microns of zinc. That turns the coating weights into thicknesses you can picture:</p>"
             + tbl("Zinc coating weight and approximate thickness", ["Grade", "Coating weight", "Approx. zinc thickness"],
                   [["G.I. stitching wire", "8 to 12 g/m²", "1.1 to 1.7 µm"], ["Rust resistant", "30 to 40 g/m²", "4.2 to 5.6 µm"], ["Power G.I.", "75 to 80 g/m²", "10.5 to 11.2 µm"]])
             + "<p>A sheet of office paper is about 100 microns thick. Even the heaviest galvanised stitching wire has a zinc layer a tenth of that.</p>"),
        dict(h="How zinc protects steel", html=
             "<p>Zinc protects steel in two ways. First, it is a barrier that keeps moisture off the steel. Second, zinc is more reactive than steel, so where the coating is scratched or cut, the zinc around the bare spot corrodes first and goes on protecting the steel next to it. This is called sacrificial protection.</p>"
             "<p>Both kinds of protection use up zinc. The more zinc there is, the longer it lasts. That is the whole difference between our three galvanised grades: the same steel, the same size, three amounts of zinc.</p>"
             "<p>Copper works the other way. Copper is less reactive than steel, so where a copper coating is breached the steel underneath corrodes faster. That is why <a href=\"copper-coated-stitching-wire.html\">copper coated stitching wire</a> is an appearance grade, not a rust protection grade.</p>"),
        dict(h="The three grades compared", wide=True, html=
             tbl("Galvanised stitching wire grades", ["Property", "G.I.", "Rust resistant", "Power G.I."],
                 [["Base metal", "Low carbon mild steel", "Low carbon mild steel", "Low carbon mild steel"],
                  ["Coating", "Electro zinc", "Heavy electro zinc", "Maximum electro zinc"],
                  ["Coating weight", "8 to 12 g/m²", "30 to 40 g/m²", "75 to 80 g/m²"],
                  ["Tensile strength", "700 to 900 N/mm²", "700 to 900 N/mm²", "700 to 900 N/mm²"],
                  ["Corrosion life", "Low, dry storage only", "Moderate", "High"],
                  ["Relative cost per kg", "Baseline", "1.1×", "1.3×"],
                  ["Spools", "2, 5, 15, 25 kg", "2, 5, 15, 25 kg", "5, 15, 25 kg"],
                  ["Best for", "Dry storage, local cartons", "Monsoon storage, long inland transit", "Coastal warehouses, extended storage"]], wrap=True)
             + "<p class=\"note\">Relative cost is per kilogram and moves with zinc and steel prices. Per stitch the difference is the same ratio, because all three grades weigh the same per metre.</p>"),
        dict(h="Why stitching wire is electro galvanised", html=
             "<p>There are two ways to put zinc on wire. Hot dip galvanising runs the wire through molten zinc. Electro galvanising plates the zinc on in a bath with an electric current.</p>"
             "<p>Stitching wire is electro galvanised because a stitch is bent sharply in three places and cut at both ends. An electroplated coating is thin, even and ductile, so it bends with the wire. Hot dip coatings are heavier, but on fine wire they are less even, and the iron zinc layer they form can crack on tight bends. For round <a href=\"galvanised-gi-wire.html\">G.I. wire</a> used for fencing and netting, where a heavy coating matters more than a tight bend, we offer both processes. Our guide to <a href=\"hot-dip-vs-electro-galvanised-wire.html\">hot dip vs electro galvanised wire</a> explains the difference.</p>"),
        dict(h="How coating weight is tested", html=
             "<p>We test coating weight on every production lot by the strip and weigh method:</p>"
             + ol(["A measured length of wire is weighed.", "The zinc is dissolved off in an acid that leaves the steel underneath untouched.", "The bare wire is weighed again.", "The difference in weight, divided by the surface area of the sample, gives grams of zinc per square metre."])
             + "<p>Coating adhesion is tested separately, by winding the wire tightly round a mandrel and checking that the coating does not crack or peel. Both results are kept against the reel number and can be shown on a mill test certificate on request.</p>"),
        dict(h="Which coating to choose", html=
             tbl("Choosing a coating by storage", ["Where the cartons go", "Grade"],
                 [["Dry warehouse, used within a few weeks", "G.I."], ["Humid storage, the monsoon, long inland transit", "Rust resistant"],
                  ["Coastal warehouses, months of storage", "Power G.I."], ["Sea export, pharma, food, retail facing cartons", "Pure brass or pure copper"]])
             + "<p>The heaviest zinc coating still sits on a steel core, so it delays rust rather than preventing it. For cartons that must never show a rust mark, use a solid alloy with no steel in it. See <a href=\"gi-vs-brass-stitching-wire.html\">G.I. vs brass stitching wire</a> for the cost per carton.</p>"),
    ],
    faqs=[
        ("What is the coating weight of G.I. stitching wire?", "<p>Prime Wires G.I. stitching wire carries 8 to 12 grams of zinc per square metre, about 1.1 to 1.7 microns thick. Rust resistant carries 30 to 40 g/m² and Power G.I. carries 75 to 80 g/m².</p>"),
        ("Is galvanised stitching wire rust proof?", "<p>No. It is rust resistant. The zinc is a coating over a mild steel core, so once the zinc is used up or worn through, the steel can rust. A heavier coating lasts longer. Stitching that cannot rust needs pure brass or pure copper wire.</p>"),
        ("Does a heavier zinc coating change the wire size?", "<p>No. Rust resistant and Power G.I. stitching wire are made to the same width and thickness as G.I., coating included, so the machine setting does not change.</p>"),
        ("How is zinc coating weight measured?", "<p>By the strip and weigh method: a sample is weighed, the zinc is dissolved off in acid, the bare wire is weighed again, and the difference is divided by the surface area. The result is in grams per square metre.</p>"),
        ("What is the difference between rust resistant and Power G.I. stitching wire?", "<p>Both are mild steel with an electroplated zinc coating. Rust resistant carries 30 to 40 g/m² of zinc at about 1.1 times the price of G.I. Power G.I. carries 75 to 80 g/m², the heaviest galvanised grade, at about 1.3 times.</p>"),
    ],
    related=["how-to-store-stitching-wire.html", "stitching-wire-for-export-packaging.html", "gi-vs-brass-stitching-wire.html"],
    products=prods("gi", "rr", "pw", "brass"),
)

# ------------------------------------------------------------------ export
A(
    slug="stitching-wire-for-export-packaging.html", group="stitching", kicker="Export",
    title="Best Stitching Wire for Export Cartons and Sea Freight | Prime Wires",
    h1="Stitching wire for export cartons",
    crumb="Export packaging",
    desc="Why stitches rust in shipping containers, which stitching wire grade to use for sea freight, coastal storage and long transit, and how to stop rust claims on export cartons.",
    card="How moisture in shipping containers causes rust, and which wire to choose for sea freight.",
    lede="An export carton can leave your factory perfect and arrive with a rust stain at every stitch. The cause is the voyage, not the factory. The fix is mostly a choice of wire.",
    short="<p>Shipping containers heat by day and cool by night, and moisture condenses on anything metal inside them. Galvanised stitches are often the first thing to rust, and the complaint can arrive three to four months after shipping. For <strong>sea export, use pure brass or pure copper stitching wire</strong>: they contain no steel, so they cannot rust. For long inland transit or coastal storage, <strong>rust resistant or Power G.I.</strong> delays rust at a lower cost. Plain G.I. is for dry, local supply.</p>",
    side=side("Cost comparison", "G.I. vs brass, costed", "Brass costs 13 times more per kilogram, but only about ₹3.43 more on a typical eight stitch carton.", "gi-vs-brass-stitching-wire.html", "Read the comparison"),
    img="product-pure-brass-stitching-wire.jpg", img_alt="Pure brass flat stitching wire for export cartons", img_cap="Pure brass stitching wire",
    about=["Export packaging", "Container rain", "Stitching wire for export cartons", "Corrosion in shipping containers"],
    keywords=["stitching wire for export cartons", "brass stitching wire export", "container rain rust", "rust on carton stitches", "sea freight packaging"],
    sections=[
        dict(h="Why stitches rust at sea", html=
             "<p>A closed container is a sealed box of air, cartons, pallets and goods, all carrying some moisture. As the container heats in the sun, that moisture goes into the air. When it cools at night or in a colder sea, the air cannot hold it, and it condenses on the coldest surfaces: the container roof, the walls and any metal inside. Shippers call it container rain.</p>"
             "<p>A steel stitch is a small piece of cold metal pressed into board that is already damp. If it is galvanised, the thin zinc coating is used up quickly, the cut ends and bends were never fully covered to begin with, and red rust appears and bleeds into the board. The buyer opens the carton months later and sees a rust stain at every stitch.</p>"),
        dict(h="Choosing a grade by route", wide=True, html=
             tbl("Stitching wire grade by route and storage", ["Route and storage", "Grade", "Why"],
                 [["Local supply, dry warehouse, used within weeks", "G.I.", "Lowest cost per stitch; rust is not a risk"],
                  ["Long inland transit, monsoon storage", "Rust resistant", "30 to 40 g/m² zinc, about 1.1× the price of G.I."],
                  ["Coastal warehouse, months of storage", "Power G.I.", "75 to 80 g/m² zinc, the heaviest galvanised grade, about 1.3×"],
                  ["Sea export, any duration", "Pure brass or pure copper", "No steel, so nothing can rust; no coating to wear off"],
                  ["Sea export where a magnetic stitch is required", "Stainless steel", "Solid stainless; magnetic and nonmagnetic types on request"]], wrap=True)),
        dict(h="What brass really costs", html=
             "<p>Brass costs about 13 times more than G.I. per kilogram. Per carton it is much less dramatic, because one stitch uses only a few centimetres of wire.</p>"
             "<p>On a ₹42 double wall carton closed with eight stitches of 23 gauge wire, galvanised costs about 26 paise per carton and brass about ₹3.69, a difference of about <strong>₹3.43</strong>. Counting only the carton, brass pays for itself if it saves one carton in 12 from rejection. Count the goods inside, the freight and the customer, and it pays for itself much sooner. The <a href=\"gi-vs-brass-stitching-wire.html\">full comparison</a> works it through.</p>"),
        dict(h="Other ways to cut the risk", html=
             ul(["<strong>Stitch dry board.</strong> Board that is damp when stitched carries its moisture into the container.",
                 "<strong>Use dry pallets.</strong> Fresh timber pallets release a lot of moisture. Use seasoned or treated pallets.",
                 "<strong>Use container desiccants.</strong> They take up some of the moisture before it condenses.",
                 "<strong>Do not stuff containers in the rain</strong>, and do not leave stuffed containers standing in the sun before they sail.",
                 "<strong>Store cartons off the floor</strong> and away from walls before shipping."])
             + "<p>These steps help every grade. None of them makes a steel stitch as safe as a brass one.</p>"),
        dict(h="How we pack wire for export", html=
             "<p>The same moisture that rusts a stitch can rust a reel of wire on its way to you. Our export reels are sealed, wrapped in anti rust (VCI) film where needed, palletised, strapped and shrink wrapped. Brass and copper do not need VCI.</p>"
             "<p>Every export shipment carries a commercial invoice, packing list and mill test certificate, with a certificate of origin on request. Test results are issued against reel numbers, so a query can be traced months later. See our guide for <a href=\"importing-wire-from-india.html\">buyers importing wire from India</a>.</p>"),
    ],
    faqs=[
        ("Which stitching wire is best for export cartons?", "<p>Pure brass or pure copper stitching wire. Both are solid alloys with no steel in them, so they cannot rust in a container. Galvanised wire is a steel core with a thin zinc coating, and it often rusts on a sea voyage.</p>"),
        ("Why do carton stitches rust in shipping containers?", "<p>The container heats by day and cools by night, and moisture from the cartons, pallets and goods condenses on cold metal inside. Steel stitches are small cold metal parts pressed into damp board, so they rust first. The stain can appear three to four months after shipping.</p>"),
        ("Is Power G.I. stitching wire good enough for export?", "<p>It delays rust for longer than G.I. or rust resistant wire, and it suits coastal storage and long inland transit. For sea export, where a rust stain means a claim, pure brass or copper is the safer choice because there is no steel to rust.</p>"),
        ("Can I use copper coated stitching wire for export?", "<p>No. Copper coated wire is mild steel with a thin copper coating, and copper speeds up corrosion of the steel wherever the coating is breached. It is an appearance grade. Use pure copper or pure brass for export.</p>"),
        ("Does brass stitching wire need VCI packing?", "<p>No. Brass cannot rust, so VCI film is not required. Steel grades going by sea are wrapped in VCI film where needed.</p>"),
    ],
    related=["gi-vs-brass-stitching-wire.html", "stitching-wire-coating-weight.html", "importing-wire-from-india.html"],
    products=prods("brass", "copper", "pw", "ss"),
)

# ------------------------------------------------------------------ flat vs round
A(
    slug="flat-vs-round-book-stitching-wire.html", group="stitching", kicker="Bindery",
    title="Flat vs Round Book Stitching Wire: Which Is Better? | Prime Wires",
    h1="Flat vs round wire for book stitching",
    crumb="Flat vs round",
    desc="Round and narrow flat book stitching wire compared for notebooks, exercise books, magazines, catalogues and cheque books: grip, cover damage, machines, gauges, finishes and spool packing.",
    card="Why flat wire holds better and is less likely to cut through thin covers, and when round wire is the right choice.",
    lede="Most books, notebooks and magazines in India are stitched with round wire. Many binders abroad use flat. Both work. The difference shows on thin covers and on books that are opened a thousand times.",
    short="<p><strong>Round book stitching wire</strong> runs on almost every book and saddle stitcher, including LineOmatic, Bielomatik, Muller Martini, ECH Will and JoyDzign, and suits most notebooks, exercise books and magazines. <strong>Narrow flat wire</strong> grips a wider area of the spine, is less likely to cut through thin covers and gives a binding that lasts longer, but your stitching head must be suitable for flat wire. We make narrow flat wire in 24 to 26 gauge on 2 and 5 kg spools.</p>",
    side=SAMPLE, img="product-book-spools-v2.jpg", img_alt="Book stitching wire on small spools", img_cap="Book stitching wire",
    about=["Book stitching wire", "Saddle stitching", "Flat stitching wire", "Bindery"],
    keywords=["book stitching wire", "flat vs round stitching wire", "saddle stitching wire", "notebook stitching wire", "book binding wire spool"],
    sections=[
        dict(h="Round wire", html=
             "<p>Round wire is the standard for book and saddle stitching. It is drawn to a bright finish with even tensile strength, and it runs on manual, semi automatic and fully automatic book stitching machines, including LineOmatic, Bielomatik, Muller Martini, ECH Will and JoyDzign.</p>"
             "<p>We supply round book stitching wire for exercise books, notebooks, textbooks, duplicate and triplicate books, magazines, catalogues and cheque books, and for spiral and Wire O binding.</p>"),
        dict(h="Narrow flat wire", html=
             "<p>Narrow flat wire is rolled from round wire to a flat section. A flat stitch spreads its grip across a wider area of the spine and cover. That has three effects:</p>"
             + ul(["It is less likely to cut through thin or coated covers", "It holds the pages more firmly, so the binding lasts longer on books that are opened often", "The stitch sits flatter on the spine"])
             + "<p>The one condition: your stitching head must be suitable for flat wire. Heads built for round wire cannot feed and form a flat section. Check before you order.</p>"),
        dict(h="Side by side", wide=True, html=
             tbl("Round and narrow flat book stitching wire compared", ["Property", "Round wire", "Narrow flat wire"],
                 [["Section", "Round", "Flat, rolled from round"], ["Machines", "Almost all book and saddle stitchers", "Heads suitable for flat wire only"],
                  ["Grip on the spine", "Good", "Wider area, firmer hold"], ["Risk of cutting thin covers", "Higher", "Lower"],
                  ["Sizes", "To order", "24 to 26 gauge"], ["Grades", "To order", "Galvanised, copper coated, pure brass, pure copper"],
                  ["Packing", "Spools 1 to 250 kg, coils 1 to 100 kg", "2 and 5 kg spools"]], wrap=True)),
        dict(h="Choosing a finish", html=
             ul(["<strong>Galvanised</strong> gives a bright silver stitch and the lowest cost. The usual choice for notebooks and exercise books.",
                 "<strong>Copper coated</strong> gives a copper look at a much lower cost than solid copper, and its smooth coating feeds easily. Popular for presentation books and catalogues.",
                 "<strong>Pure brass and pure copper</strong> cannot rust, so they suit books that are stored for years or shipped by sea, and premium work where the stitch is part of the look."])
             + "<p>See <a href=\"copper-coated-vs-pure-copper-stitching-wire.html\">copper coated vs pure copper</a> for the difference between a coating and a solid metal.</p>"),
        dict(h="Spools and packing", wide=True, html=
             tbl("Book stitching wire packing", ["Pack", "Details"],
                 [["Plastic spools", "1 to 250 kg, or as you need"], ["2 kg spools", "Each spool in polythene, 12 spools per carton (24 kg)"],
                  ["5 kg spools", "Each spool in polythene, 4 spools per carton"], ["15 kg spools", "Each spool in polythene, one per carton"],
                  ["Coils", "1 to 100 kg, or as you need"], ["1.6 kg coils", "Each coil in polythene, 18 coils per carton (28.80 kg)"]], wrap=True, left=True)),
    ],
    faqs=[
        ("Is flat wire better than round wire for book stitching?", "<p>For thin covers and books that are opened often, usually yes. Flat wire grips a wider area of the spine, is less likely to cut through the cover and gives a longer lasting binding. Round wire runs on more machines and suits most notebooks and magazines. Your head must be suitable for flat wire before you change.</p>"),
        ("Which wire is used for saddle stitching?", "<p>Most saddle stitchers run round wire, usually 25 to 26 gauge for light work. Narrow flat wire can be used on heads that are suitable for flat wire.</p>"),
        ("What spool sizes does book stitching wire come in?", "<p>Prime Wires supplies book stitching wire on plastic spools from 1 to 250 kg, including 2 kg spools packed 12 to a carton, 5 kg spools packed 4 to a carton and 15 kg spools packed one to a carton, and in coils from 1 to 100 kg, including 1.6 kg coils packed 18 to a carton.</p>"),
        ("Which book stitching machines does your wire run on?", "<p>Our round book stitching wire runs on LineOmatic, Bielomatik, Muller Martini, ECH Will, JoyDzign and other manual, semi automatic and fully automatic book stitching machines.</p>"),
    ],
    related=["copper-coated-vs-pure-copper-stitching-wire.html", "how-to-choose-stitching-wire-gauge.html", "stitching-wire-spool-winding-problems.html"],
    products=prods("book", "cc", "brass", "copper"),
)

# ------------------------------------------------------------------ storage
A(
    slug="how-to-store-stitching-wire.html", group="stitching", kicker="Operations",
    title="How to Store Stitching Wire Without Rust | Prime Wires",
    h1="How to store stitching wire without rust",
    crumb="Storing wire",
    desc="How to store galvanised stitching wire so it stays rust free: condensation, white rust, pallets, wrapping, the corrugator steam problem, monsoon stock and a simple store room checklist.",
    card="Simple steps to keep stored wire free from rust, including the monsoon and the corrugator steam problem.",
    lede="Galvanised stitching wire rarely rusts because of the weather outside. It rusts because of moisture that forms on the reel inside your own store room. A few habits stop almost all of it.",
    short="<p>Keep spools in their original wrapping, <strong>on pallets off the floor</strong>, in a dry covered area <strong>away from outside walls, the corrugator and the boiler</strong>. Avoid places where the temperature swings, because moisture condensing on cold metal is the main cause of rust in stored galvanised wire. Use the oldest stock first. For monsoon stock, buy a heavier zinc coating. Brass and copper wire do not rust in storage.</p>",
    side=side("Heavier coating", "Rust resistant stitching wire", "30 to 40 g/m² zinc for monsoon stock and storage without humidity control.", "rust-resistant-stitching-wire.html", "View details"),
    about=["Stitching wire storage", "White rust", "Galvanised wire storage", "Corrugated box plant"],
    keywords=["how to store stitching wire", "white rust galvanised wire", "stitching wire rust in storage", "monsoon wire storage"],
    sections=[
        dict(h="Why stored wire rusts", html=
             "<p>Metal changes temperature more slowly than air. When a cool morning turns into a warm, humid day, or a reel is brought from a cold truck into a warm room, the reel stays cold for a while and moisture from the air condenses on it. Inside a tightly wound reel that moisture has nowhere to go.</p>"
             "<p>On galvanised wire the first sign is <strong>white rust</strong>, a dull white or grey powder. It is the zinc reacting with trapped moisture. If it continues, the zinc is used up and <strong>red rust</strong> appears on the steel underneath. Red rust on a spool means red stains on cartons.</p>"),
        dict(h="The store room rules", html=
             ol(["<strong>Keep the original wrapping on</strong> until the spool goes on the machine.",
                 "<strong>Store on pallets or racks</strong>, never directly on a concrete floor, which stays cold and damp.",
                 "<strong>Keep away from outside walls, doors and roof leaks.</strong>",
                 "<strong>Keep away from the corrugator, the boiler and the glue kitchen.</strong> Steam and warm, wet air from them is the biggest moisture source in a box plant.",
                 "<strong>Let cold reels warm up in their wrapping</strong> before you open them, so moisture forms on the wrapping, not the wire.",
                 "<strong>Use the oldest stock first.</strong> Mark the date received on each carton.",
                 "<strong>Keep away from chemicals.</strong> Acid fumes, fertiliser and salt speed up corrosion."])),
        dict(h="Planning for the monsoon", html=
             "<p>The monsoon months are when stored G.I. wire most often starts to rust. Two simple changes help:</p>"
             + ul(["<strong>Buy smaller lots more often</strong>, so wire spends less time in your store room.",
                   "<strong>Switch monsoon stock to a heavier coating.</strong> <a href=\"rust-resistant-stitching-wire.html\">Rust resistant</a> wire carries 30 to 40 g/m² of zinc against 8 to 12 for G.I., at about 1.1 times the price. It is the same size, so the machine setting does not change."])
             + "<p>For cartons that will sit in coastal or humid warehouses for months after stitching, <a href=\"power-gi-stitching-wire.html\">Power G.I.</a> or a solid alloy is the better choice. See <a href=\"stitching-wire-coating-weight.html\">coating weight explained</a>.</p>"),
        dict(h="What to do with a stained reel", html=
             "<p>A thin, dull white film on galvanised wire is usually zinc reacting with trapped moisture. If the wire underneath is still bright and it feeds cleanly, it can normally be used for cartons that go into dry local supply. Use it first.</p>"
             "<p>If you can see <strong>red rust</strong>, do not use that wire on cartons that will be stored, exported or seen by a retail customer. The rust will spread into the board. Set the reel aside and tell your supplier the reel number and how it was stored.</p>"),
        dict(h="Brass and copper", html=
             "<p>Pure brass and pure copper stitching wire contain no steel, so they cannot rust in storage. Over time brass may tarnish and copper darkens to a patina. Both are surface effects that do not stain the carton, and the wire can be kept for as long as you need.</p>"),
    ],
    faqs=[
        ("How should stitching wire be stored?", "<p>Keep spools in their original wrapping, on pallets rather than on the floor, in a dry covered area away from outside walls, the corrugator and the boiler. Avoid places where the temperature changes sharply. Use older stock first.</p>"),
        ("What is white rust on galvanised wire?", "<p>White rust is the dull white or grey powder that forms when zinc stays wet with little air. It is the zinc coating corroding. A light film is cosmetic, but if it continues the zinc is used up and red rust appears on the steel.</p>"),
        ("How long can galvanised stitching wire be stored?", "<p>It depends on the coating and the store room. G.I. wire with 8 to 12 g/m² of zinc is meant for dry storage and use within weeks to a few months. Heavier coatings last longer. Brass and copper wire can be stored indefinitely.</p>"),
        ("Why does stitching wire rust inside the store room?", "<p>Because moisture condenses on the cold metal when the temperature changes, and the corrugator, boiler and glue kitchen add a lot of warm, wet air to a box plant. Keeping wire wrapped, off the floor and away from those areas prevents most of it.</p>"),
    ],
    related=["stitching-wire-coating-weight.html", "stitching-wire-for-export-packaging.html", "gi-vs-brass-stitching-wire.html"],
    products=prods("gi", "rr", "pw", "brass"),
)

# ------------------------------------------------------------------ quality
A(
    slug="stitching-wire-quality-tests.html", group="stitching", kicker="Standards",
    title="Stitching Wire Quality: The 8 Tests to Ask For",
    h1="Stitching wire quality: the mill test certificate and eight tests to ask for",
    crumb="Quality and testing",
    desc="What a stitching wire mill test certificate should show, the eight tests a good manufacturer runs on every lot, how to read the results, simple incoming checks and the red flags in a supplier's paperwork.",
    card="What a mill test certificate should include, the eight tests to ask for, and how to check incoming wire yourself.",
    lede="Two reels can look identical and run very differently. The difference is in the numbers: thickness, width, strength, elongation and coating. A good supplier measures them on every lot and shows you the results.",
    short="<p>Ask for a <strong>mill test certificate</strong> against each reel or lot. It should show measured results, not just ranges, for eight things: <strong>thickness, width, tensile strength, elongation, coating weight, coating adhesion, bend and clinch, and spool winding</strong>. Check the results against the specification, measure a few reels yourself with a micrometer, and treat certificates with no reel numbers or identical results every time as a warning sign.</p>",
    side=QUOTE, img="plant-quality-lab.jpg", img_alt="Wire testing bench with micrometer and tensile testing machine", img_cap="Testing",
    about=["Mill test certificate", "Stitching wire quality control", "Wire testing", "Supplier quality"],
    keywords=["stitching wire mill test certificate", "wire quality tests", "stitching wire specification", "incoming inspection wire"],
    sections=[
        dict(h="The eight tests", wide=True, html=
             "<p>These are the tests we run, how, and how often. They are a good list to ask any stitching wire supplier about.</p>"
             + tbl("Tests on every lot of stitching wire", ["Test", "Method", "How often", "What it catches"],
                   [["Thickness", "Micrometer, 5 points", "Per reel", "Uneven flattening, wrong size"],
                    ["Width", "Micrometer, 5 points", "Per reel", "Uneven flattening, wrong size"],
                    ["Tensile strength", "Universal testing machine", "Per lot", "Wire too soft to drive or too hard to clinch"],
                    ["Elongation", "Universal testing machine", "Per lot", "Brittle wire that cracks at the bends"],
                    ["Coating weight", "Strip and weigh", "Per lot", "Too little zinc for the grade"],
                    ["Coating adhesion", "Mandrel wrap", "Per lot", "Coating that flakes and builds up in the guide"],
                    ["Bend and clinch", "Reverse bend", "Per lot", "Wire that cracks when the stitch is formed"],
                    ["Spool winding", "Visual inspection", "Per reel", "Crossed turns and loose winding that snag"]], wrap=True)),
        dict(h="What a certificate should show", html=
             ul(["The supplier's name and the date of testing", "Your order reference", "The grade and size", "The reel numbers or lot number it covers",
                 "For each test, the <strong>measured result</strong> and the specified range", "The test method", "A signature or stamp from the person responsible"])
             + "<p>Results are what matter. A certificate that only repeats the specification tells you what the wire should be, not what it is.</p>"),
        dict(h="Reading the results", wide=True, html=
             "<p>Compare each result with the specification for the grade. These are ours for the galvanised grades:</p>"
             + tbl("Specification for G.I., rust resistant and Power G.I. stitching wire", ["Property", "Specification"],
                   [["Thickness tolerance", "± 0.02 mm"], ["Width tolerance", "± 0.05 mm"], ["Tensile strength", "700 to 900 N/mm²"], ["Elongation", "2 to 6%"],
                    ["Coating weight", "G.I. 8 to 12 g/m²; rust resistant 30 to 40 g/m²; Power G.I. 75 to 80 g/m²"]], wrap=True, left=True)
             + "<p>Pure brass runs 620 to 780 N/mm² and pure copper 380 to 520 N/mm². Lower tensile is normal for these metals and does not mean a weaker stitch.</p>"),
        dict(h="Checks you can do yourself", html=
             ol(["<strong>Weigh the reel</strong> and compare it with the label. Short weight is common and easy to catch.",
                 "<strong>Measure thickness and width</strong> with a micrometer at five points along the first few metres.",
                 "<strong>Look at the winding</strong>: even layers, no crossed turns, the end secured.",
                 "<strong>Bend a piece</strong> back and forth by hand. It should bend cleanly without cracking at the first fold.",
                 "<strong>Run a trial</strong> on your own machine before a full changeover, and keep a few stitched samples."])),
        dict(h="Red flags", html=
             ul(["No reel or lot numbers, so nothing can be traced", "The same results on every certificate, order after order", "Ranges where measured results should be",
                 "No coating weight on a galvanised grade", "A supplier who cannot say whether they draw the wire themselves or buy it ready made"])
             + "<p>Much stitching wire sold in India is bought ready made and simply rewound and rebranded. A rewinder can only pass on someone else's paperwork. A manufacturer who draws and coats the wire can trace a problem to its cause.</p>"),
        dict(h="Where ISO 9001 fits", html=
             "<p>Prime Wires is ISO 9001:2015 certified. ISO 9001 certifies a quality management system: that processes are documented, followed, measured and improved. It does not set a specification for the wire itself. The specification and the test results on the certificate are what tell you about the wire in your hands.</p>"
             "<p>Every Prime Wires reel can be traced to its test record. A mill test certificate is available on request.</p>"),
    ],
    faqs=[
        ("What is a mill test certificate for stitching wire?", "<p>A mill test certificate is a document from the manufacturer that shows the measured test results for a lot or reel of wire, such as thickness, width, tensile strength, elongation and coating weight, against the specification. It should carry reel or lot numbers so results can be traced.</p>"),
        ("Which tests should be done on stitching wire?", "<p>Eight: thickness and width by micrometer, tensile strength and elongation on a universal testing machine, coating weight by strip and weigh, coating adhesion by mandrel wrap, bend and clinch by reverse bend, and a visual check of the spool winding.</p>"),
        ("What tensile strength should stitching wire have?", "<p>Prime Wires galvanised, rust resistant, Power G.I. and copper coated stitching wire run 700 to 900 N/mm². Pure brass runs 620 to 780 N/mm² and pure copper 380 to 520 N/mm².</p>"),
        ("Does ISO 9001 mean the wire is good quality?", "<p>ISO 9001 certifies the manufacturer's quality management system, not the wire's specification. Check the test results on the mill test certificate as well.</p>"),
    ],
    related=["how-to-choose-a-wire-supplier.html", "why-stitching-wire-breaks.html", "stitching-wire-coating-weight.html"],
)

# ------------------------------------------------------------------ copper coated vs copper
A(
    slug="copper-coated-vs-pure-copper-stitching-wire.html", group="stitching", kicker="Comparison",
    title="Copper Coated vs Pure Copper Stitching Wire",
    h1="Copper coated vs pure copper stitching wire",
    crumb="Copper coated vs copper",
    desc="Copper coated and pure copper stitching wire look alike but are different metals. Strength, rust, cost and clinch compared, plus three quick tests to tell them apart.",
    card="One is a coating and one is solid metal. How to tell them apart and how each one ages.",
    lede="On a carton or a book spine, copper coated and pure copper stitching wire look much the same. Underneath, one is mild steel with a thin copper skin and the other is copper all the way through. They age very differently.",
    short="<p><strong>Copper coated stitching wire</strong> is mild steel with 6 to 10 g/m² of electroplated copper: 700 to 900 N/mm² tensile, about 1.25 times the price of G.I. It is an appearance grade and can rust where the coating is breached. <strong>Pure copper stitching wire</strong> is solid electrolytic copper: 380 to 520 N/mm², about 14.5 times the price of G.I., and it cannot rust. A magnet tells them apart in a second: it sticks to copper coated wire and not to pure copper.</p>",
    side=CALC, img="product-pure-copper-stitching-wire-v2.jpg", img_alt="Pure copper flat stitching wire on a spool", img_cap="Pure copper stitching wire",
    about=["Copper coated stitching wire", "Pure copper stitching wire", "Galvanic corrosion"],
    keywords=["copper coated stitching wire", "pure copper stitching wire", "copper stitching wire price", "how to identify copper wire"],
    sections=[
        dict(h="Side by side", wide=True, html=
             tbl("Copper coated and pure copper stitching wire compared", ["Property", "Copper coated", "Pure copper"],
                 [["Base metal", "Low carbon mild steel", "Electrolytic copper, solid"], ["Coating", "Electro copper, 6 to 10 g/m²", "None required"],
                  ["Tensile strength", "700 to 900 N/mm²", "380 to 520 N/mm²"], ["Density", "7.85 g/cm³", "8.90 g/cm³"],
                  ["Finish", "Bright red gold", "Rich red"], ["Corrosion", "Low to moderate; rusts where the coating is breached", "Immune; darkens to a patina"],
                  ["Magnetic", "Yes", "No"], ["Relative cost per kg", "1.25×", "14.5×"], ["Spools", "2, 5, 15 kg", "2, 5, 15 kg"]], wrap=True)),
        dict(h="Why copper coating is not rust protection", html=
             "<p>Zinc protects steel even where the coating is scratched, because zinc corrodes in preference to steel. Copper does the opposite. Copper is more noble than steel, so where a copper coating is cut or scratched and moisture gets in, the steel at the breach corrodes <strong>faster</strong> than bare steel would.</p>"
             "<p>Every stitch is cut at both ends and bent in three places. So copper coated wire is chosen for its look, not for rust protection. For dry, presentation work it is excellent value. For humid storage or export, it is the wrong choice.</p>"),
        dict(h="How to tell them apart", html=
             ol(["<strong>The magnet test.</strong> A magnet sticks to copper coated wire because of its steel core. It does not stick to pure copper.",
                 "<strong>The cut end.</strong> Cut the wire and look at the end. Copper coated shows a silver grey steel core with a thin copper rim. Pure copper is copper colour all the way through.",
                 "<strong>The weight.</strong> Copper is denser than steel, so a metre of pure copper weighs about 13% more than a metre of copper coated wire of the same size."])
             + "<p>If you are paying the pure copper price, a magnet is the cheapest quality check you will ever buy.</p>"),
        dict(h="How each one stitches", html=
             "<p>Copper coated wire has the same steel core and strength as G.I., so it drives and clinches like G.I. Its smooth coating feeds easily through the machine.</p>"
             "<p>Pure copper is the softest of our grades. It gives the softest clinch, which suits multiwall board and older stitching heads, and premium binding. Because it is soft, try a sample spool first; the clinch can look slightly different from steel on an older head.</p>"),
        dict(h="Which one to choose", html=
             tbl("Choosing between copper coated and pure copper", ["Need", "Choose"],
                 [["Copper look for presentation cartons and books, dry storage", "Copper coated"], ["Copper look at the lowest cost", "Copper coated"],
                  ["Cannot rust: export, humid storage, long life", "Pure copper or pure brass"], ["Softest clinch, multiwall board, older heads", "Pure copper"]])
             + "<p>If you need rust free stitching but not the copper colour, pure brass is a little cheaper than copper per kilogram. See <a href=\"gi-vs-brass-stitching-wire.html\">G.I. vs brass</a>.</p>"),
    ],
    faqs=[
        ("Is copper coated stitching wire rust proof?", "<p>No. It is mild steel with a thin copper coating. Where the coating is breached, the steel underneath can rust, and copper actually speeds this up. It is an appearance grade. Pure copper and pure brass cannot rust.</p>"),
        ("How can I tell if stitching wire is pure copper?", "<p>Use a magnet. It sticks to copper coated wire because of the steel core, and does not stick to pure copper. You can also cut the wire: pure copper is copper colour all the way through.</p>"),
        ("Why is pure copper stitching wire so expensive?", "<p>Because it is solid copper, a far more costly metal than steel, and it is denser, so a kilogram gives fewer metres. It costs about 14.5 times as much as G.I. per kilogram. Per stitch the difference is smaller; the cost per pin calculator shows it.</p>"),
        ("Is pure copper or pure brass better for stitching?", "<p>Both cannot rust. Brass is stronger, at 620 to 780 N/mm², and a little cheaper. Copper is softer, at 380 to 520 N/mm², and gives the softest clinch for multiwall board and older heads. Choose copper for its colour or its softness, brass otherwise.</p>"),
    ],
    related=["gi-vs-brass-stitching-wire.html", "stitching-wire-coating-weight.html", "flat-vs-round-book-stitching-wire.html"],
    products=prods("cc", "copper", "brass", "r_stitch"),
)

# ------------------------------------------------------------------ spool winding
A(
    slug="stitching-wire-spool-winding-problems.html", group="stitching", kicker="Operations",
    title="Checking a Stitching Wire Spool for Winding Problems | Prime Wires",
    h1="Checking a spool for winding problems",
    crumb="Spool winding",
    desc="How to spot crossed turns, loose winding, damaged flanges and core problems on a stitching wire spool before they snag on the machine, and how to tell a winding fault from a wire fault.",
    card="How to spot feed problems on the reel before you change the wire.",
    lede="A wire that snags at the same point on every reel is rarely a bad wire. It is usually a bad wind. Two minutes with the reel before it goes on the machine will tell you.",
    short="<p>A good spool has even layers, no crossed turns, a secured end, undamaged flanges and the right core for your machine. The most common fault is a <strong>crossed turn</strong> that sinks into the layer below and snags when the wire reaches it, usually at the same point on every reel from that lot. Check the reel before mounting it, keep it aligned with the wire guide, and send the reel number to your supplier if you find a winding fault.</p>",
    side=FINDER,
    about=["Wire spool winding", "Stitching wire feeding", "Level winding"],
    keywords=["stitching wire spool problems", "wire snagging spool", "crossed turns wire reel", "stitching wire reel core size"],
    sections=[
        dict(h="What a good spool looks like", html=
             ul(["Layers wound evenly side to side, each turn lying beside the last", "No turn crossing over others or buried in a lower layer",
                 "The outer end secured so it cannot spring loose", "Flanges flat and undamaged, with no burrs that can catch the wire",
                 "A clear label with the grade, size, net weight and reel number", "A core that fits your machine's spool holder"])),
        dict(h="The common faults", wide=True, html=
             tbl("Spool winding faults", ["Fault", "What happens on the machine", "How to spot it"],
                 [["Crossed or buried turn", "The wire snags or snaps when it reaches that layer, often at the same point on every reel of the lot", "A turn lying across others, or a dip in the surface of a layer"],
                  ["Loose winding", "Turns spill over the flange or tangle when the reel spins", "The surface feels soft; turns move when pressed"],
                  ["Uneven layers", "The wire pulls at a changing angle, so feed tension varies", "Humps at the flanges or a hollow in the middle"],
                  ["Damaged flange", "The wire catches on the flange edge and kinks", "Bent, cracked or burred flanges"],
                  ["Wrong core size", "The reel wobbles or will not mount", "Measure the bore against your holder"]], wrap=True)),
        dict(h="Check before you mount", html=
             ol(["Look along both faces of the reel for crossed turns, humps and hollows.", "Press the surface gently. It should feel firm.",
                 "Check both flanges for damage.", "Turn the reel by hand on its holder. It should spin freely without wobbling.",
                 "Free the end carefully and feed it straight to the guide."])
             + "<p>Most fully automatic box stitchers in India take 15 or 25 kg reels with a 200 mm core. Semi automatic machines usually take 5 or 15 kg, and book stitching machines take 2 or 5 kg spools. Tell us your core size and we will supply to match.</p>"),
        dict(h="The machine side", html=
             ul(["<strong>Alignment.</strong> The spool should sit straight in line with the wire guide. A spool at an angle drags the wire against the flange.",
                 "<strong>Payoff tension.</strong> A brake that is too tight stretches and strains the wire; too loose and the reel overruns and spills turns.",
                 "<strong>Holder condition.</strong> A worn spindle lets the reel wobble, which looks like a winding fault but is not."])),
        dict(h="Winding fault or wire fault", html=
             "<p>A winding fault tends to repeat at about the same point on every reel wound on the same machine, and the wire itself measures correctly. A wire fault, such as uneven flattening, appears at random points and shows up as thickness or width outside tolerance when you measure. See <a href=\"why-stitching-wire-breaks.html\">why stitching wire breaks</a> for the full list.</p>"
             "<p>Either way, send your supplier the reel number, photos of the reel and a description of where on the reel the problem starts. Spool winding is one of the eight checks we run on every reel.</p>"),
    ],
    faqs=[
        ("My wire keeps snagging in the middle of the reel. Is it the grade?", "<p>Almost never. Snagging in the middle of a reel is usually a winding problem, where a turn of wire has crossed over and sunk into the layer below. It tends to happen at the same point on every reel from that lot. Check the reel for crossed turns, and make sure the spool sits straight in line with the wire guide.</p>"),
        ("What spool size do automatic stitching machines take?", "<p>Most fully automatic box stitchers in India take 15 or 25 kg reels with a 200 mm core. Semi automatic machines usually take 5 or 15 kg, and book stitching machines take 2 or 5 kg spools.</p>"),
        ("Why does the wire spill off the reel?", "<p>Either the reel was wound too loosely, or the payoff brake is too loose and the reel overruns when the machine stops. Check the winding first, then the brake.</p>"),
    ],
    related=["why-stitching-wire-breaks.html", "how-to-choose-stitching-wire-gauge.html", "stitching-wire-quality-tests.html"],
)

# ------------------------------------------------------------------ size chart
SIZE_ROWS = [
    # size, w, t, area, g/m steel, m/kg steel, m/kg brass, m/kg copper, pins/kg @30mm steel, @45mm steel
    ["12×25", "2.35", "0.55", "1.293", "10.15", "98.6", "90.8", "86.9", "3,285", "2,190"],
    ["14×25", "2.00", "0.55", "1.100", "8.64", "115.8", "106.7", "102.1", "3,860", "2,574"],
    ["17×25", "1.65", "0.55", "0.908", "7.12", "140.4", "129.3", "123.8", "4,679", "3,119"],
    ["12×22", "2.45", "0.70", "1.715", "13.46", "74.3", "68.4", "65.5", "2,476", "1,651"],
    ["14×22", "2.00", "0.70", "1.400", "10.99", "91.0", "83.8", "80.3", "3,033", "2,022"],
]
A(
    slug="stitching-wire-size-chart.html", group="reference", kicker="Reference",
    title="Stitching Wire Size Chart: mm, m/kg, Pins/kg | Prime Wires",
    h1="Stitching wire size chart",
    crumb="Size chart",
    desc="Flat stitching wire sizes 12×25, 14×25, 17×25, 12×22 and 14×22 in millimetres, with weight per metre, metres per kg and pins per kg for G.I., brass and copper. Formula and worked example.",
    card="Width, thickness, metres per kg and pins per kg for every size, in steel, brass and copper.",
    lede="How many pins are in a kilogram of stitching wire? How many metres on a 25 kg reel? It depends on the size and the metal. This chart answers both for every size we make.",
    short="<p>A kilogram of <strong>14×25</strong> galvanised stitching wire (2.00 × 0.55 mm) is about <strong>116 metres</strong>, which makes about <strong>3,860 pins at 30 mm per pin</strong>. A kilogram of <strong>12×22</strong> (2.45 × 0.70 mm) is about 74 metres, or 2,476 pins. Brass is about 8% denser than steel and copper about 13%, so they give fewer metres per kilogram. Metres per kg = 1,000 ÷ (width × thickness × density).</p>",
    side=CALC, img="product-narrow-flat.jpg", img_alt="Narrow flat stitching wire", img_cap="Flat stitching wire",
    toc=False,
    about=["Stitching wire size chart", "Pins per kg", "Metres per kg", "Flat wire dimensions"],
    keywords=["stitching wire size chart", "how many pins in 1 kg stitching wire", "stitching wire metres per kg", "14x25 stitching wire size", "flat stitching wire dimensions"],
    sections=[
        dict(h="Sizes and metres per kilogram", wide=True, html=
             tbl("Prime Wires flat stitching wire: dimensions, weight and length", ["Size", "Width mm", "Thickness mm", "Section mm²", "Steel g/m", "Steel m/kg", "Brass m/kg", "Copper m/kg"],
                 [r[:8] for r in SIZE_ROWS])
             + "<p class=\"note\">Densities: 7.85 g/cm³ for G.I., rust resistant, Power G.I. and copper coated (all mild steel); 8.52 g/cm³ for pure brass; 8.90 g/cm³ for pure copper. 15×22 dimensions on request. Thickness tolerance ± 0.02 mm, width tolerance ± 0.05 mm. Figures are nominal, without scrap or wastage.</p>"),
        dict(h="Pins per kilogram", wide=True, html=
             "<p>Pins per kilogram depend on how much wire each stitch uses. That depends on the leg length and crown width your machine is set for, so we give two common figures. Use the <a href=\"cost-per-pin.html\">cost per pin calculator</a> with your own wire per stitch.</p>"
             + tbl("Pins per kilogram, mild steel grades", ["Size", "At 30 mm per pin", "At 45 mm per pin"], [[r[0], r[8], r[9]] for r in SIZE_ROWS])
             + "<p class=\"note\">For pure brass multiply by about 0.92, and for pure copper by about 0.88.</p>"),
        dict(h="The formula", html=
             "<p>Every figure in the chart comes from one line of arithmetic:</p>"
             + ul(["<strong>Section area</strong> (mm²) = width × thickness", "<strong>Weight per metre</strong> (g) = section area × density",
                   "<strong>Metres per kilogram</strong> = 1,000 ÷ weight per metre", "<strong>Pins per kilogram</strong> = metres per kilogram ÷ wire per pin in metres",
                   "<strong>Cost per pin</strong> = price per kilogram ÷ pins per kilogram"])
             + "<p>There is no hidden wastage factor. If your machine scraps wire at changeover, allow for it separately.</p>"),
        dict(h="Worked example", html=
             "<p>Take 14×25 G.I. stitching wire, 2.00 mm wide and 0.55 mm thick, with 30 mm of wire per pin.</p>"
             + ol(["Section area = 2.00 × 0.55 = 1.10 mm²", "Weight per metre = 1.10 × 7.85 = 8.64 g", "Metres per kg = 1,000 ÷ 8.64 = 115.8 m",
                   "Pins per kg = 115.8 ÷ 0.030 = about 3,860 pins", "A 25 kg reel holds about 2,895 metres, or about 96,500 pins"])
             + "<p>At a price of P rupees per kilogram, each pin costs P ÷ 3,860 rupees.</p>"),
        dict(h="Matching a size you already use", html=
             "<p>Size names differ between suppliers, and some describe flat wire by a single gauge number. The safe way to match is by millimetres. Measure the width and thickness of your current wire with a micrometer, or send us a short piece, and we will match it to the nearest size and confirm it suits your stitching head.</p>"),
    ],
    faqs=[
        ("How many pins are in 1 kg of stitching wire?", "<p>For 14×25 galvanised stitching wire (2.00 × 0.55 mm) at 30 mm of wire per pin, about 3,860 pins. For 12×22 (2.45 × 0.70 mm), about 2,476 pins. Heavier sizes and denser metals such as brass and copper give fewer pins per kilogram.</p>"),
        ("How many metres are in 1 kg of stitching wire?", "<p>It depends on the size: about 98.6 m for 12×25, 115.8 m for 14×25, 140.4 m for 17×25, 74.3 m for 12×22 and 91.0 m for 14×22, in galvanised (mild steel) wire.</p>"),
        ("What is the size of 14×25 stitching wire in mm?", "<p>Prime Wires 14×25 flat stitching wire is 2.00 mm wide and 0.55 mm thick, with a section of 1.10 mm².</p>"),
        ("How many metres of wire are on a 25 kg reel?", "<p>For 14×25 galvanised wire, about 2,895 metres. For 12×22, about 1,858 metres. Multiply the metres per kilogram for your size by the net weight of the reel.</p>"),
        ("Why does brass stitching wire give fewer pins per kg?", "<p>Because brass is denser than steel, 8.52 g/cm³ against 7.85, so a kilogram of brass is a shorter length of wire of the same size. Copper, at 8.90 g/cm³, gives fewer still.</p>"),
    ],
    related=["how-to-choose-stitching-wire-gauge.html", "stitching-wire-price-guide.html", "gi-vs-brass-stitching-wire.html"],
    products=prods("gi", "brass", "copper", "r_stitch"),
)

# ------------------------------------------------------------------ food and pharma
A(
    slug="stitching-wire-for-food-and-pharma-cartons.html", group="stitching", kicker="Guide",
    title="Stitching Wire for Food and Pharma Cartons",
    h1="Stitching wire for food and pharmaceutical cartons",
    crumb="Food and pharma",
    desc="Choosing stitching wire for food and pharmaceutical shipper cartons: rust stains, loose stitches, magnetic and nonmagnetic stainless steel, brass and copper, and what to ask your supplier.",
    card="Rust, loose stitches and metal detection: how food and pharma packers choose stitching wire.",
    lede="Food and pharmaceutical customers judge a shipper carton harder than anyone. A rust stain looks like contamination, and a loose stitch is a foreign body. The wire you choose affects both.",
    short="<p>For food and pharmaceutical cartons, use a wire that <strong>cannot rust</strong>: pure brass, pure copper or stainless steel. Where loose stitches must be caught by magnets or metal detectors, <strong>ferritic (magnetic, 430 type) stainless steel</strong> is the usual choice. Where a magnetic response is itself a problem, <strong>austenitic (nonmagnetic, 304 or 302 type)</strong> stainless is used, but it is markedly harder for a metal detector to see. Ask your supplier what documents they can provide for your market before you order.</p>",
    side=side("Ask us", "Stainless steel stitching wire", "Ferritic or austenitic, in all our sizes. Specification and price on application.", "stainless-steel-stitching-wire.html", "View details"),
    img="product-stainless-steel-stitching-wire.jpg", img_alt="Stainless steel flat stitching wire", img_cap="Stainless steel stitching wire",
    about=["Food packaging", "Pharmaceutical packaging", "Stainless steel stitching wire", "Metal detection"],
    keywords=["stitching wire for food cartons", "pharma carton stitching wire", "stainless steel stitching wire", "magnetic stitching wire metal detector"],
    sections=[
        dict(h="The two risks", html=
             "<p><strong>Rust.</strong> A rust stain on a food or medicine carton reads as poor hygiene, even when the product inside is sealed. Customers reject cartons for it. Galvanised wire can rust once its zinc is used up; pure brass, pure copper and stainless steel cannot rust in the same way.</p>"
             "<p><strong>Loose stitches.</strong> A stitch that falls out of a carton in a clean area is a foreign body. Many food and pharma plants use magnets and metal detectors to catch metal. Whether a stitch can be caught depends on the metal it is made of.</p>"),
        dict(h="Magnetic and nonmagnetic wire", html=
             "<p>Metal detectors find ferrous (magnetic) metals most easily. Nonferrous metals such as brass and copper are harder to detect, and nonmagnetic austenitic stainless steel is usually the hardest of all. Magnets only catch magnetic metals.</p>"
             + tbl("Stitching wire grades by magnetism and rust", ["Grade", "Magnetic", "Can rust", "Notes"],
                   [["G.I. and other galvanised grades", "Yes", "Yes, once the zinc is used up", "Lowest cost"],
                    ["Stainless steel, ferritic (430 type)", "Yes, in all conditions", "Immune to red rust", "Registers on inline metal detectors"],
                    ["Stainless steel, austenitic (304 or 302 type)", "No when annealed; slight after cold work", "Immune to red rust", "Better in chloride and sustained humidity; harder to detect"],
                    ["Pure brass", "No", "No", "Tarnishes cosmetically"], ["Pure copper", "No", "No", "Patinates cosmetically"]], wrap=True)),
        dict(h="Choosing for your line", html=
             ul(["<strong>Your plant relies on magnets or metal detection to catch stray metal:</strong> ferritic stainless steel.",
                 "<strong>A magnetic response causes a problem in your process or product:</strong> austenitic stainless steel, accepting that it is harder to detect.",
                 "<strong>You need rust free stitching and detection is not a concern:</strong> pure brass, which is the common choice for export, pharmaceutical and food cartons.",
                 "<strong>Cost matters most and cartons stay dry:</strong> galvanised, with a heavier coating for humid storage."])
             + "<p>Your customer's quality team may already have a rule. Ask them first.</p>"),
        dict(h="Stitching well matters as much as the metal", html=
             "<p>Most loose stitches come from poor stitching, not from the wire: the wrong gauge for the board, a worn head, or too few stitches. Use the right gauge (see <a href=\"how-to-choose-stitching-wire-gauge.html\">how to choose gauge</a>), keep the cutter and former in good condition, and check clinch quality at the start of every shift.</p>"),
        dict(h="What to ask your supplier", html=
             ol(["Which stainless type is offered: ferritic, austenitic, or both", "The tensile strength and the sizes available for your machine",
                 "What test results come with each lot", "What documents they can provide for your market and your customer", "A sample spool to trial on your line"])
             + "<p>Our stainless steel stitching wire is made in all our sizes, 12×25, 14×25, 17×25, 12×22, 14×22 and 15×22. Its tensile band, spools and price are given on application. <a href=\"enquiry.html\">Ask us</a> and tell us how the cartons will be used.</p>"),
    ],
    faqs=[
        ("Which stitching wire is best for pharmaceutical cartons?", "<p>A grade that cannot rust: pure brass, pure copper or stainless steel. Pure brass is the common standard for export and pharmaceutical cartons. Where loose stitches must be caught by magnets or metal detectors, ferritic stainless steel is used.</p>"),
        ("Is stainless steel stitching wire magnetic?", "<p>It depends on the type. Ferritic stainless steel (430 type) is magnetic in all conditions. Austenitic stainless steel (304 or 302 type) is nonmagnetic when annealed and shows a slight response after cold work.</p>"),
        ("Can metal detectors find brass stitching wire?", "<p>Metal detectors can find nonferrous metals such as brass, but less easily than magnetic steel. Nonmagnetic stainless steel is usually the hardest to detect. If detection matters, ferritic stainless steel is the safer choice.</p>"),
        ("Do you supply stainless steel stitching wire?", "<p>Yes. Prime Wires makes solid stainless steel stitching wire in ferritic (magnetic) and austenitic (nonmagnetic) types, in all our flat sizes. The tensile band, spools and price are quoted on application.</p>"),
    ],
    related=["stitching-wire-for-export-packaging.html", "gi-vs-brass-stitching-wire.html", "stitching-wire-quality-tests.html"],
    products=prods("ss", "brass", "copper", "pw"),
)
