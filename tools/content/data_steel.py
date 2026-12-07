"""Steel wire, wire product and reference guides. Product figures are the
site's own (steel-wires.html, wire-products.html). Gauge and weight tables are
worked from the Imperial Standard Wire Gauge and a steel density of 7.85 g/cm³."""
import math
from template import tbl, ul, ol
from data_common import prods, side, QUOTE

ARTICLES = []


def A(**kw):
    ARTICLES.append(kw)


SWG_IN = {0: 0.324, 1: 0.300, 2: 0.276, 3: 0.252, 4: 0.232, 5: 0.212, 6: 0.192, 7: 0.176, 8: 0.160, 9: 0.144, 10: 0.128,
          11: 0.116, 12: 0.104, 13: 0.092, 14: 0.080, 15: 0.072, 16: 0.064, 17: 0.056, 18: 0.048, 19: 0.040, 20: 0.036,
          21: 0.032, 22: 0.028, 23: 0.024, 24: 0.022, 25: 0.020, 26: 0.018, 27: 0.0164, 28: 0.0148, 29: 0.0136, 30: 0.0124}


def swg(g):
    d = SWG_IN[g] * 25.4
    gpm = math.pi / 4 * d * d * 7.85
    return d, gpm, 1000 / gpm


def swg_row(g):
    d, gpm, mpk = swg(g)
    return [str(g), "%.4f" % SWG_IN[g], "%.3f" % d, "%.2f" % gpm, "%.1f" % mpk]


QUOTE_STEEL = side("Get a price", "Send your requirement", "Tell us the product, diameter, coil weight and monthly quantity. We usually reply within one working day.", "enquiry.html", "Send an enquiry")

# ------------------------------------------------------------------ temper
A(
    slug="hb-vs-hhb-vs-annealed-wire.html", group="steel", kicker="Comparison",
    title="H.B. vs H.H.B. vs Annealed Wire Compared | Prime Wires",
    h1="H.B., H.H.B. and annealed wire: choosing the right temper",
    crumb="H.B. vs H.H.B. vs annealed",
    desc="Hard bright (H.B.), half hard bright (H.H.B.) and annealed mild steel wire compared: tensile, elongation, uses, cold heading, black vs bright annealed, and how to specify each to IS 280.",
    card="The same low carbon steel in three tempers. Tensile, elongation and which one your process needs.",
    lede="H.B., H.H.B. and annealed wire are the same low carbon steel. What differs is the temper: how hard the wire is left after drawing. Pick the wrong one and nails crack, mesh sags or ties snap.",
    short="<p>All three are mild steel with 0.05 to 0.20% carbon, made to IS 280 : 2006. <strong>H.B. (hard bright)</strong> is cold drawn with no anneal after the last pass: 550 to 900 N/mm², 3 to 8% elongation, stiff and strong. <strong>H.H.B. (half hard bright)</strong> is process annealed to a half hard temper: 450 to 600 N/mm², 8 to 15% elongation, for cold heading nails, screws and rivets. <strong>Annealed</strong> wire is fully softened: 320 to 450 N/mm², 15 to 25% elongation, for tying, binding, chain and as the base for G.I. and stitching wire.</p>",
    side=QUOTE_STEEL, img="product-hard-bright-wire-v2.jpg", img_alt="Hard bright mild steel wire coil", img_cap="H.B. wire",
    about=["Mild steel wire", "Hard bright wire", "Half hard wire", "Annealed wire", "Wire temper"],
    keywords=["HB wire", "HHB wire", "annealed wire", "hard bright wire uses", "MS wire types", "black annealed wire"],
    sections=[
        dict(h="What temper means", html=
             "<p>When steel wire is drawn through a die it gets harder and stronger and less able to stretch. This is called work hardening. The more it is drawn, the harder it gets.</p>"
             "<p>Annealing is a heat treatment that undoes it, softening the wire and restoring its ability to bend and stretch. The temper of the finished wire depends on how it is drawn and annealed: drawn hard and left hard (H.B.), annealed part way (H.H.B.), or annealed fully (annealed wire).</p>"),
        dict(h="Side by side", wide=True, html=
             tbl("H.B., H.H.B. and annealed wire compared", ["Property", "H.B. (hard bright)", "H.H.B. (half hard bright)", "Annealed"],
                 [["Carbon", "0.05 to 0.20%", "0.05 to 0.20%", "0.05 to 0.20%"],
                  ["Condition", "Cold drawn, not annealed", "Process annealed to half hard", "Soft annealed after drawing"],
                  ["Tensile strength", "550 to 900 N/mm², falling as diameter rises", "450 to 600 N/mm²", "320 to 450 N/mm²"],
                  ["Elongation", "3 to 8%", "8 to 15%", "15 to 25%"],
                  ["Diameter", "1.00 to 6.00 mm", "1.30 to 6.00 mm", "1.00 to 6.00 mm"],
                  ["Finish", "Bright, descaled and pickled", "Bright", "Black annealed"],
                  ["Standard", "IS 280 : 2006", "IS 280 : 2006", "IS 280 : 2006"]], wrap=True)),
        dict(h="Which temper for which job", wide=True, html=
             tbl("Choosing a temper by process", ["Your process", "Temper", "Why"],
                 [["Galvanising and copper coating base", "H.B.", "Clean, bright, stiff wire takes an even coating"],
                  ["Welded mesh, display and showcase stands, paint rollers", "H.B.", "Stiffness keeps the shape straight"],
                  ["Springs from mild steel, nails, fasteners", "H.B.", "Strength where little forming is needed"],
                  ["Cold heading: nails, screws, rivets, nuts and bolts", "H.H.B.", "Upsets without head cracking"],
                  ["Chain", "H.H.B. or annealed", "Must bend and close without cracking"],
                  ["Tying, binding, baling", "Annealed", "Twists by hand without snapping"],
                  ["Stitching wire and G.I. wire base", "Annealed", "Drawn and coated further downstream"]], wrap=True)),
        dict(h="Common mistakes", html=
             ul(["<strong>H.B. for cold heading.</strong> Hard wire cracks when the head is upset. H.H.B. is the cold heading grade: softer and more formable, not stronger.",
                 "<strong>Annealed wire where stiffness matters.</strong> Mesh and stands made from soft wire sag and bend in use.",
                 "<strong>Specifying only diameter.</strong> Two coils of 3.15 mm wire can behave completely differently. Always state the temper or the tensile band."])),
        dict(h="Black and bright annealed", html=
             "<p>Black annealed wire is annealed in an atmosphere that leaves a thin dark oxide on the surface. It is the usual finish for binding and tying wire. Bright annealed wire is annealed in a protective atmosphere that keeps the surface clean and bright. Our annealed wire is supplied black annealed; tell us if you need another finish.</p>"),
        dict(h="How to specify", html=
             ol(["Product and temper: H.B., H.H.B. or annealed", "Diameter and tolerance", "Tensile band, if your process needs a narrower one", "Finish",
                 "Coil weight", "Standard: IS 280 : 2006", "Monthly quantity", "Test certificate, if required"])
             + "<p>The wrapping test in IS 280 checks ductility: H.B. and annealed wire take 8 close turns on their own diameter without fracture. A mill test certificate is available on request. See <a href=\"indian-standards-for-steel-wire.html\">Indian standards for steel wire</a>.</p>"),
    ],
    faqs=[
        ("What is H.B. wire?", "<p>H.B. wire, or hard bright wire, is low carbon mild steel wire cold drawn through dies with no anneal after the last pass. It is stiff and strong, 550 to 900 N/mm², with a bright clean surface. It is used for galvanising and copper coating, construction, springs, nails, fasteners, welded mesh and paint rollers.</p>"),
        ("What is the difference between H.B. and H.H.B. wire?", "<p>Both are the same low carbon steel. H.B. is left hard after drawing, at 550 to 900 N/mm². H.H.B. is annealed to a half hard temper, 450 to 600 N/mm² with 8 to 15% elongation, so it can be cold headed into nails, screws and rivets without cracking.</p>"),
        ("What is annealed wire used for?", "<p>Annealed wire is soft mild steel wire, 320 to 450 N/mm² with 15 to 25% elongation. It is used for tying and binding, baling, chain, and as the base wire for G.I. wire and stitching wire.</p>"),
        ("What is the difference between black and bright annealed wire?", "<p>Black annealed wire is annealed in an atmosphere that leaves a thin dark oxide on the surface. Bright annealed wire is annealed in a protective atmosphere that keeps it clean and bright.</p>"),
        ("Which wire is used for making nails?", "<p>H.B. wire for nails made with little forming, and H.H.B. wire for nails, screws and rivets that are cold headed, because the half hard temper upsets without the head cracking.</p>"),
    ],
    related=["indian-standards-for-steel-wire.html", "binding-wire-guide.html", "swg-to-mm-wire-gauge-chart.html"],
    products=prods("hb", "hhb", "ann", "r_steel"),
)

# ------------------------------------------------------------------ binding
A(
    slug="binding-wire-guide.html", group="steel", kicker="Guide",
    title="Binding Wire Gauge, Weight and kg per Tonne | Prime Wires",
    h1="Binding wire: sizes, weight per metre and how much you need",
    crumb="Binding wire guide",
    desc="Binding wire for rebar tying: 16, 18 and 20 SWG in mm, metres per kg, how much binding wire per tonne of steel, black annealed vs galvanised, and how to judge quality on site.",
    card="16, 18 and 20 SWG in millimetres, metres per kilogram, and how much binding wire a tonne of rebar needs.",
    lede="Binding wire is a small part of a building's cost and a large part of its labour. Wire that snaps when twisted, or is thicker than it needs to be, wastes both. Here are the numbers site engineers and buyers ask for.",
    short="<p>Binding wire is soft annealed mild steel wire for tying rebar. The common sizes are <strong>16 SWG (1.63 mm), 18 SWG (1.22 mm) and 20 SWG (0.91 mm)</strong>. A kilogram of 18 SWG is about <strong>109 metres</strong>, 20 SWG about 194 metres and 16 SWG about 61 metres. Estimators in India commonly allow around <strong>1% of the steel weight</strong>, roughly 8 to 12 kg of binding wire per tonne of reinforcement, depending on bar size and spacing. Good binding wire twists by hand without snapping: 300 to 450 N/mm², 15% minimum elongation.</p>",
    side=side("Our product", "Binding wire", "16, 18 and 20 SWG, black annealed or galvanised, in coils and bundles.", "binding-wire.html", "View details"),
    img="product-binding-wire.jpg", img_alt="Black annealed binding wire coils", img_cap="Binding wire",
    about=["Binding wire", "Rebar tying wire", "Construction wire", "Annealed wire"],
    keywords=["binding wire", "binding wire gauge", "18 gauge binding wire", "binding wire per tonne of steel", "binding wire weight per metre", "GI binding wire"],
    sections=[
        dict(h="Sizes and metres per kilogram", wide=True, html=
             tbl("Binding wire sizes, weight and length", ["Size", "Diameter", "Weight per metre", "Metres per kg"],
                 [["16 SWG", "1.63 mm", "%.1f g" % swg(16)[1], "%.0f m" % swg(16)[2]], ["18 SWG", "1.22 mm", "%.2f g" % swg(18)[1], "%.0f m" % swg(18)[2]],
                  ["20 SWG", "0.91 mm", "%.2f g" % swg(20)[1], "%.0f m" % swg(20)[2]]])
             + "<p class=\"note\">Worked from the Imperial Standard Wire Gauge diameters and a steel density of 7.85 g/cm³. Diameter tolerance ± 0.03 to ± 0.05 mm by size.</p>"),
        dict(h="Which size to use", html=
             ul(["<strong>18 SWG</strong> is the most widely used size for tying rebar on Indian sites. It twists easily by hand and holds most bar sizes.",
                 "<strong>20 SWG</strong> suits light bars, mesh and fabrication, where a thinner tie is enough.",
                 "<strong>16 SWG</strong> suits heavy bars and ties that must take more load during concreting."])
             + "<p>Your structural drawings or site engineer may specify a size. Follow them.</p>"),
        dict(h="How much binding wire per tonne", html=
             "<p>There is no single figure, because it depends on bar diameter, spacing and how many ties each crossing gets. A common rule used by estimators in India is about <strong>1% of the reinforcement weight</strong>, roughly <strong>8 to 12 kg of binding wire per tonne of steel</strong>. Close spacing and small bars sit at the top of the range; heavy bars at wide spacing at the bottom.</p>"
             "<p>To check from the other end, count ties. At about 109 metres per kilogram, one kilogram of 18 SWG gives roughly 360 ties of 300 mm each. Multiply your number of ties by the wire per tie and divide by the metres per kilogram.</p>"),
        dict(h="Black annealed or galvanised", html=
             "<p><strong>Black annealed</strong> binding wire is the standard for rebar inside concrete, where it is covered and protected. <strong>Galvanised</strong> binding wire has a zinc coating, so it suits ties that stay exposed: precast work, outdoor bundling, and sites near the sea where stock may sit for a while before use. We supply both.</p>"),
        dict(h="Judging quality on site", html=
             ul(["<strong>It twists without snapping.</strong> Soft annealed wire with at least 15% elongation should take several twists by hand. Brittle wire snaps at the twist.",
                 "<strong>It is the size on the label.</strong> Thin wire snaps when twisted; thick wire wastes metal on every tie. Check with a micrometer or wire gauge.",
                 "<strong>It is clean.</strong> Heavy rust that flakes, or oil, is best avoided on reinforcement.",
                 "<strong>The coil weight is right.</strong> Weigh a few coils against the invoice."])
             + "<p>We keep binding wire diameter within close limits for exactly the first two reasons.</p>"),
        dict(h="Packing and buying", html=
             "<p>Binding wire is supplied in coils and bundles. For a quote, tell us the size, black or galvanised, coil weight and quantity. Dealers and building material suppliers can see our <a href=\"wholesale-wire-supply.html\">wholesale supply</a> page.</p>"),
    ],
    faqs=[
        ("Which gauge binding wire is used in construction?", "<p>18 SWG (1.22 mm) is the most widely used size for tying rebar in India. 20 SWG (0.91 mm) is used for light bars and mesh, and 16 SWG (1.63 mm) for heavy bars.</p>"),
        ("How many metres are in 1 kg of 18 gauge binding wire?", "<p>About 109 metres. A kilogram of 20 SWG binding wire is about 194 metres, and a kilogram of 16 SWG about 61 metres.</p>"),
        ("How much binding wire is required per tonne of steel?", "<p>Estimators in India commonly allow about 1% of the steel weight, roughly 8 to 12 kg of binding wire per tonne of reinforcement. The actual figure depends on bar size, spacing and the number of ties.</p>"),
        ("What is binding wire made of?", "<p>Binding wire is low carbon mild steel wire that has been soft annealed so it can be twisted by hand without snapping. It is supplied black annealed or galvanised.</p>"),
        ("Should I use black or GI binding wire?", "<p>Black annealed binding wire is standard for rebar inside concrete. Galvanised binding wire is better where ties stay exposed, such as precast work, outdoor bundling and coastal sites.</p>"),
    ],
    related=["swg-to-mm-wire-gauge-chart.html", "hb-vs-hhb-vs-annealed-wire.html", "hot-dip-vs-electro-galvanised-wire.html"],
    products=prods("binding", "ann", "giw", "nails"),
)

# ------------------------------------------------------------------ hot dip vs electro
A(
    slug="hot-dip-vs-electro-galvanised-wire.html", group="steel", kicker="Comparison",
    title="Hot Dip vs Electro Galvanised Wire: Coating, Life and Uses | Prime Wires",
    h1="Hot dip vs electro galvanised wire",
    crumb="Hot dip vs electro",
    desc="Hot dip and electro galvanised G.I. wire compared: how each is made, coating weights by class under IS 4826, adhesion, finish, corrosion life, and which to use for fencing, mesh, armouring and binding.",
    card="How each coating is made, light, medium and heavy coating classes, and which suits fencing, mesh and indoor work.",
    lede="G.I. wire is mild steel wire with zinc on it. How the zinc gets there, by dipping in molten zinc or by electroplating, decides how much zinc there is, how it looks and where the wire belongs.",
    short="<p><strong>Hot dip galvanised wire</strong> is passed through molten zinc. It carries a heavy coating, from 40 up to 275 g/m² in light, medium and heavy classes under IS 4826, bonded to the steel through an iron zinc alloy layer. It is the choice for fencing, netting and cable armouring outdoors. <strong>Electro galvanised wire</strong> is plated with zinc by an electric current. Its coating is thinner, 8 to 40 g/m², but even, bright and ductile, which suits forming, stitching, binding and indoor work. Prime Wires makes both, from 0.30 to 2.50 mm.</p>",
    side=side("Our product", "G.I. wire", "Hot dip or electro galvanised, light, medium or heavy coating, 0.30 to 2.50 mm.", "galvanised-gi-wire.html", "View details"),
    img="product-galvanised-gi-wire.jpg", img_alt="Galvanised G.I. wire coil", img_cap="G.I. wire",
    about=["Hot dip galvanising", "Electro galvanising", "G.I. wire", "Zinc coating"],
    keywords=["hot dip galvanised wire", "electro galvanised wire", "GI wire coating", "difference between hot dip and electro galvanised", "GI wire for fencing"],
    sections=[
        dict(h="How each is made", html=
             "<h3>Hot dip</h3><p>Cleaned steel wire runs continuously through a bath of molten zinc at around 450 °C, and the excess is wiped off as it leaves. The zinc reacts with the steel to form iron zinc alloy layers under a layer of pure zinc, so the coating is bonded to the steel metallurgically.</p>"
             "<h3>Electro galvanised</h3><p>Steel wire runs through a zinc solution and an electric current deposits zinc on its surface. The coating weight is set by the current and the time in the bath, so it can be controlled closely and kept very even. There is no alloy layer.</p>"),
        dict(h="Side by side", wide=True, html=
             tbl("Hot dip and electro galvanised wire compared", ["Property", "Hot dip", "Electro galvanised"],
                 [["Coating weight", "Light 40 to 120 g/m²; medium 75 to 150 g/m²; heavy 150 to 275 g/m², by diameter", "8 to 40 g/m²"],
                  ["Bond", "Metallurgical, through iron zinc alloy layers", "Plated, no alloy layer"], ["Evenness", "Good; heavier at higher classes", "Very even"],
                  ["Finish", "Silver grey", "Bright silver"], ["Forming and tight bends", "Alloy layer can crack on very tight bends", "Ductile; bends with the wire"],
                  ["Corrosion life outdoors", "Long; rises with coating class", "Shorter; for indoor or protected use"],
                  ["Tests", "Mandrel wrap adhesion, Preece dip uniformity", "Mandrel wrap adhesion, coating weight"],
                  ["Standard", "IS 4826 : 1979 coating on IS 280 base wire", "IS 280 base wire; coating to agreement"]], wrap=True)),
        dict(h="Coating class and life", html=
             "<p>Zinc protects steel by corroding slowly in its place, so a coating's life rises with its weight. In the same atmosphere, a heavy class coating lasts roughly in proportion to its extra zinc over a light class one. Coastal and industrial air uses zinc faster than dry inland air.</p>"
             "<p>IS 4826 sets the minimum coating mass for light, medium and heavy classes by wire diameter, because thin wire cannot carry as much zinc as thick wire. Tell us the diameter and where the wire will be used, and we will suggest a class.</p>"),
        dict(h="Which to use", wide=True, html=
             tbl("Choosing a galvanising process by use", ["Use", "Process", "Coating"],
                 [["Fencing, chain link, barbed wire, farm use", "Hot dip", "Medium or heavy"], ["Wire mesh and netting outdoors", "Hot dip", "Medium or heavy"],
                  ["Cable armouring", "Hot dip", "To the cable specification"], ["Wire ropes", "Hot dip, high tensile", "To the rope specification"],
                  ["Binding wire for exposed ties", "Electro or hot dip", "Light"], ["Stitching wire, staple pin wire", "Electro", "8 to 80 g/m² by grade"],
                  ["Imitation jewellery, electricals, indoor engineering", "Electro", "Light, bright finish"]], wrap=True)),
        dict(h="How to specify", html=
             ol(["Process: hot dip or electro galvanised", "Diameter and tolerance", "Coating class or minimum coating weight in g/m²", "Tensile: annealed (350 to 550 N/mm²) or hard drawn (550 to 900 N/mm²)",
                 "Coil weight", "Standards: IS 280 base wire, IS 4826 coating", "Quantity, and the use, so we can advise"])),
    ],
    faqs=[
        ("What is the difference between hot dip and electro galvanised wire?", "<p>Hot dip wire is passed through molten zinc and carries a heavy coating, 40 to 275 g/m², bonded through an iron zinc alloy layer. Electro galvanised wire is plated with zinc by electric current and carries a thinner, more even and brighter coating, 8 to 40 g/m². Hot dip lasts longer outdoors; electro galvanised bends and forms better.</p>"),
        ("Which galvanised wire is best for fencing?", "<p>Hot dip galvanised wire with a medium or heavy coating class, because it carries much more zinc and lasts longer outdoors.</p>"),
        ("What is the Preece test?", "<p>The Preece test checks how evenly zinc is spread on hot dip galvanised wire. Samples are dipped in copper sulphate solution for timed intervals; a bright copper deposit appears where the zinc is too thin.</p>"),
        ("What does IS 4826 cover?", "<p>IS 4826 : 1979 covers hot dipped galvanised coatings on round steel wires. It sets the minimum coating mass by diameter for light, medium and heavy classes, and the adhesion and uniformity tests.</p>"),
        ("Why is stitching wire electro galvanised and not hot dip?", "<p>Because every stitch is bent sharply and cut. An electroplated coating is thin, even and ductile, so it bends with the wire, while the alloy layer of a hot dip coating can crack on tight bends.</p>"),
    ],
    related=["indian-standards-for-steel-wire.html", "stitching-wire-coating-weight.html", "binding-wire-guide.html"],
    products=prods("giw", "binding", "hb", "ropes"),
)

# ------------------------------------------------------------------ high carbon
A(
    slug="high-carbon-spring-steel-wire-guide.html", group="steel", kicker="Guide",
    title="High Carbon and Spring Steel Wire Guide | Prime Wires",
    h1="High carbon and spring steel wire explained",
    crumb="High carbon wire",
    desc="High carbon (spring steel) wire explained: carbon content, patenting, tensile by diameter, IS 4454 SL, SM, SH, DM and DH grades, finishes, uses and how it differs from mild steel wire.",
    card="Carbon, patenting, IS 4454 grades and tensile by diameter, and when you need high carbon instead of mild steel.",
    lede="Bend a mild steel wire and it stays bent. Bend a high carbon wire and it springs back. That one property is why springs, wire ropes and hair pins are made from it, and why it is made very differently.",
    short="<p>High carbon wire, also called spring steel wire, is steel with <strong>0.36 to 0.90% carbon</strong>, against 0.05 to 0.20% in mild steel. It is <strong>patented</strong> (a heat treatment that gives a fine structure) and then <strong>cold drawn</strong> to high strength: <strong>1,100 to 2,200 N/mm²</strong>, falling as diameter rises. It is made from 0.20 to 5.00 mm, to IS 4454 (Part 1) or customer specification, for springs, wire ropes, netting, hair pins, imitation jewellery, packing items, nails and pins.</p>",
    side=QUOTE_STEEL, img="product-high-carbon-wire.jpg", img_alt="High carbon spring steel wire coil", img_cap="High carbon wire",
    about=["High carbon steel wire", "Spring steel wire", "Patenting", "IS 4454"],
    keywords=["high carbon wire", "spring steel wire", "high carbon wire tensile strength", "IS 4454 spring wire grades", "patented wire"],
    sections=[
        dict(h="High carbon vs mild steel", wide=True, html=
             tbl("High carbon wire and mild steel wire compared", ["Property", "High carbon wire", "Mild steel wire"],
                 [["Carbon", "0.36 to 0.90%", "0.05 to 0.20%"], ["Process", "Patented and cold drawn", "Drawn; hard, half hard or annealed"],
                  ["Tensile strength", "1,100 to 2,200 N/mm²", "320 to 900 N/mm² by temper"], ["Behaviour under load", "Springs back to shape", "Bends and stays bent"],
                  ["Diameter", "0.20 to 5.00 mm", "1.00 to 6.00 mm"], ["Standard", "IS 4454 (Part 1) : 2001", "IS 280 : 2006"]], wrap=True)),
        dict(h="What patenting does", html=
             "<p>High carbon steel cannot be drawn heavily as it comes from the rod mill. Patenting is a heat treatment that makes it drawable: the wire is heated until its structure changes completely, then cooled at a controlled rate, traditionally through a bath of molten lead or a fluidised bed. This gives a very fine, even structure that can take heavy cold drawing.</p>"
             "<p>Drawing then raises the strength. The finer the finished wire, the more it has been drawn, which is why tensile strength rises as diameter falls.</p>"),
        dict(h="IS 4454 spring wire grades", wide=True, html=
             "<p>IS 4454 (Part 1) covers patented and cold drawn unalloyed steel wire for mechanical springs. It sets grades by loading and by tensile level:</p>"
             + tbl("IS 4454 (Part 1) spring wire grades", ["Grade", "Loading", "Tensile level"],
                   [["SL", "Static", "Low"], ["SM", "Static", "Medium"], ["SH", "Static", "High"], ["DM", "Dynamic", "Medium"], ["DH", "Dynamic", "High"]])
             + "<p>Static springs carry a steady load or work only now and then. Dynamic springs flex repeatedly, so they need wire with better fatigue performance. Each grade has a tensile band by diameter. We supply grades 1, 2 and 3, or to your specification, with torsion and wrap tests per IS 4454, from rod to JIS G 3506 SWRH grades.</p>"),
        dict(h="Finishes", html=
             ul(["<strong>Patented:</strong> as patented, before final drawing", "<strong>Hard drawn:</strong> drawn to final tensile", "<strong>Phosphate coated:</strong> a phosphate layer that helps drawing and coiling and holds oil",
                 "<strong>Oiled:</strong> a light oil against rust in storage", "<strong>Clean surface:</strong> for plating or where oil is not wanted"])),
        dict(h="Uses", html=
             tbl("Uses of high carbon wire", ["Use", "Why high carbon"],
                 [["Springs", "Returns to shape under load"], ["Wire ropes", "High strength in small diameters"], ["Wire netting", "Holds tension without sagging"],
                  ["Hair pins and clips", "Springs back after every use"], ["Imitation jewellery", "Holds its shape"], ["Packing items, nails and pins", "Stiff and strong"]])
             + "<p>For rope making we also supply rope wire, 0.20 to 2.50 mm, galvanised or ungalvanised, and hair pin wire made for minimum wastage.</p>"),
        dict(h="How to specify", html=
             ol(["Diameter and tolerance", "Grade or tensile band", "Finish", "Coil weight", "Standard or your specification", "Use: static spring, dynamic spring, rope, netting", "Quantity, and whether you need a mill test certificate"])
             + "<p>Hardness, tensile, size tolerance and coil weight are made to customer specification.</p>"),
    ],
    faqs=[
        ("What is high carbon wire?", "<p>High carbon wire is steel wire with 0.36 to 0.90% carbon, patented and cold drawn to 1,100 to 2,200 N/mm². It springs back to shape under load, so it is used for springs, wire ropes, netting, hair pins and similar parts. It is also called spring steel wire.</p>"),
        ("Is spring steel wire the same as high carbon wire?", "<p>Yes, in common use. Spring steel wire is high carbon steel wire made for springs, usually patented and cold drawn to IS 4454 (Part 1) or a similar standard.</p>"),
        ("What does patented wire mean?", "<p>Patenting is a heat treatment for high carbon wire. The wire is heated until its structure changes completely and then cooled at a controlled rate, giving a fine structure that can be cold drawn heavily to high strength.</p>"),
        ("What are SL, SM, SH, DM and DH spring wire grades?", "<p>They are the grades of IS 4454 (Part 1). S grades are for static springs and D grades for dynamic springs that flex repeatedly. L, M and H stand for low, medium and high tensile.</p>"),
        ("Why is thin high carbon wire stronger?", "<p>Because it has been drawn more. Cold drawing raises tensile strength, and the finer the finished size, the more drawing it has had. That is why the tensile band falls as diameter rises.</p>"),
    ],
    related=["custom-springs-buying-guide.html", "wire-rope-types-guide.html", "indian-standards-for-steel-wire.html"],
    products=prods("hc", "springs", "ropes", "r_steel"),
)

# ------------------------------------------------------------------ baling
BALE = [8, 10, 12, 14]
A(
    slug="baling-wire-guide.html", group="steel", kicker="Guide",
    title="Baling Wire Guide: Gauge, Temper and Uses | Prime Wires",
    h1="Baling wire: gauge, temper and how to choose",
    crumb="Baling wire guide",
    desc="Baling wire for cardboard, paper, textiles, aluminium and farm bales: 8 to 14 SWG in mm, metres per kg, annealed vs hard drawn for hand and automatic balers, black vs galvanised, and quality checks.",
    card="Gauge, annealed or hard drawn, black or galvanised: choosing baling wire for hand tying and automatic balers.",
    lede="Baling wire has one job: hold a compressed bale together until it is opened. Too weak and the bale bursts; too stiff and it will not knot. The right choice depends on your baler and your material.",
    short="<p>Baling wire is mild steel wire, also called bale wire, farm wire or soft wire, used to tie bales of cardboard, paper, textiles, aluminium and other recycling material. We make it from <strong>2.00 to 4.06 mm (14 to 8 SWG)</strong>. Use <strong>soft annealed</strong> wire for hand baling, where it must knot easily, and <strong>hard drawn</strong> wire for automatic balers. Annealed baling wire runs 350 to 550 N/mm² with at least 12% elongation, so it ties a strong knot with very little stretch.</p>",
    side=side("Our product", "Baling wire", "2.00 to 4.06 mm, annealed or hard drawn, black or galvanised, in coils.", "baling-wire.html", "View details"),
    img="product-baling-wire.jpg", img_alt="Baling wire coils", img_cap="Baling wire",
    about=["Baling wire", "Recycling", "Bale ties", "Annealed wire"],
    keywords=["baling wire", "bale wire gauge", "baling wire for cardboard", "annealed baling wire", "baling wire manufacturer"],
    sections=[
        dict(h="Sizes and metres per kilogram", wide=True, html=
             tbl("Baling wire sizes", ["Size", "Diameter", "Weight per metre", "Metres per kg"],
                 [["%d SWG" % g, "%.2f mm" % swg(g)[0], "%.1f g" % swg(g)[1], "%.1f m" % swg(g)[2]] for g in reversed(BALE)])
             + "<p class=\"note\">Worked from the Imperial Standard Wire Gauge and a steel density of 7.85 g/cm³. Our range is 2.00 to 4.06 mm.</p>"),
        dict(h="Annealed or hard drawn", html=
             "<p><strong>Soft annealed</strong> baling wire bends and knots easily by hand and holds the knot. It is the choice for hand baling and manual tie off on vertical balers.</p>"
             "<p><strong>Hard drawn</strong> baling wire is stiffer, so it feeds straight through the wire guides and knotters of automatic horizontal balers without kinking. Your baler manufacturer states the wire it is designed for. Follow it.</p>"),
        dict(h="Choosing the gauge", html=
             ul(["<strong>Lighter sizes</strong> for small balers, hand tying and lighter bales of paper, cardboard and textiles.",
                 "<strong>Heavier sizes</strong> for large balers, dense material such as metal scrap and heavily compressed board, and bales that will be stacked high or handled roughly."])
             + "<p>A bale that bursts during handling is far more costly than a slightly heavier wire. If you are changing material or baler, trial the next size up.</p>"),
        dict(h="Black or galvanised", html=
             "<p>Black annealed wire is the standard for bales that are stored under cover and processed soon. Galvanised baling wire resists rust when bales are stored outdoors, so the ties do not weaken or stain the material.</p>"),
        dict(h="What good baling wire does", html=
             ul(["Even tensile strength and elongation along the coil, so every tie behaves the same", "A strong knot with very little stretch", "Consistent diameter, so automatic tiers do not jam",
                 "Coils that pay off without tangling"])),
    ],
    faqs=[
        ("What gauge is baling wire?", "<p>Baling wire is commonly made from about 2.00 to 4.06 mm, which is 14 to 8 SWG. Lighter sizes suit hand tying and small balers; heavier sizes suit large balers and dense material.</p>"),
        ("What is the difference between annealed and hard drawn baling wire?", "<p>Annealed baling wire is soft, so it knots easily by hand and is used for hand baling. Hard drawn baling wire is stiffer and feeds through automatic baler knotters without kinking.</p>"),
        ("What is baling wire used for?", "<p>Tying bales of corrugated cardboard, waste paper, textiles, aluminium and other recycling material, agricultural bundling and industrial packaging.</p>"),
        ("Is baling wire the same as binding wire?", "<p>Both are annealed mild steel wire, but baling wire is heavier, 2.00 to 4.06 mm, for holding compressed bales. Binding wire is finer, usually 16 to 20 SWG, for tying rebar by hand.</p>"),
    ],
    related=["swg-to-mm-wire-gauge-chart.html", "hb-vs-hhb-vs-annealed-wire.html", "binding-wire-guide.html"],
    products=prods("baling", "ann", "binding", "giw"),
)

# ------------------------------------------------------------------ SWG chart
A(
    slug="swg-to-mm-wire-gauge-chart.html", group="reference", kicker="Reference",
    title="SWG to mm Wire Gauge Chart with Weight per Metre | Prime Wires",
    h1="SWG to mm wire gauge chart",
    crumb="SWG to mm chart",
    desc="Standard Wire Gauge (SWG) to millimetre and inch conversion chart from 0 to 30 SWG, with cross section, weight per metre and metres per kg of steel wire. Includes 8, 10, 12, 14, 16, 18 and 20 SWG.",
    card="SWG 0 to 30 in inches and millimetres, with weight per metre and metres per kilogram of steel wire.",
    lede="Wire is still sold by gauge in India, but specified, tested and toleranced in millimetres. This chart converts the Standard Wire Gauge to millimetres, and adds the weight and length of steel wire for each size.",
    short="<p>In the Standard Wire Gauge, a higher number means a thinner wire. Common sizes: <strong>8 SWG = 4.064 mm, 10 SWG = 3.251 mm, 12 SWG = 2.642 mm, 14 SWG = 2.032 mm, 16 SWG = 1.626 mm, 18 SWG = 1.219 mm, 20 SWG = 0.914 mm, 22 SWG = 0.711 mm</strong>. A kilogram of 18 SWG steel wire is about 109 metres. SWG is not the same as AWG or BWG, so always confirm a size in millimetres.</p>",
    side=side("Calculator", "Length and weight", "Convert reel weight to metres for stitching wire in any grade and size.", "cost-per-pin.html#weight", "Open the calculator"),
    toc=False,
    about=["Standard Wire Gauge", "SWG to mm", "Wire gauge chart", "Steel wire weight"],
    keywords=["SWG to mm", "wire gauge chart", "18 SWG in mm", "16 SWG in mm", "20 SWG in mm", "SWG weight per metre", "standard wire gauge"],
    sections=[
        dict(h="The chart", wide=True, html=
             tbl("Standard Wire Gauge to millimetres, with steel wire weight", ["SWG", "Inch", "mm", "Steel g/m", "Steel m/kg"],
                 [swg_row(g) for g in range(0, 31)])
             + "<p class=\"note\">Diameters are the Imperial Standard Wire Gauge. Weight is for round steel wire at 7.85 g/cm³: weight per metre (g) = 0.7854 × d² × 7.85, with d in mm. Metres per kg = 1,000 ÷ weight per metre. Actual wire varies within its diameter tolerance.</p>"),
        dict(h="Reading the gauge", html=
             ul(["A <strong>higher</strong> gauge number is a <strong>thinner</strong> wire. 20 SWG is thinner than 16 SWG.",
                 "The steps are not even. Between 0 and 10 SWG each step is about 0.4 to 0.6 mm; above 20 SWG it is less than 0.1 mm.",
                 "Weight rises with the square of the diameter. Double the diameter and the wire weighs four times as much per metre."])),
        dict(h="SWG, AWG and BWG are different", html=
             "<p>Three gauge systems share similar numbers but not the same sizes. 18 SWG is 1.219 mm; 18 AWG, the American Wire Gauge used for electrical wire, is about 1.024 mm. BWG, the Birmingham Wire Gauge, differs again. A gauge number without the system named can be out by 20% or more.</p>"
             "<p>Specify in millimetres, with a tolerance. If a drawing or tender gives a gauge, check which system it means.</p>"),
        dict(h="Sizes we make", wide=True, html=
             tbl("Prime Wires products by diameter", ["Product", "Diameter range", "In SWG, roughly"],
                 [["H.B. and annealed wire", "1.00 to 6.00 mm", "4 to 19"], ["H.H.B. wire", "1.30 to 6.00 mm", "4 to 18"], ["Binding wire", "0.91, 1.22 and 1.63 mm", "20, 18 and 16"],
                  ["Baling wire", "2.00 to 4.06 mm", "14 to 8"], ["High carbon wire", "0.20 to 5.00 mm", "6 to finer than 30"], ["G.I. wire", "0.30 to 2.50 mm", "12 to 30"]], wrap=True)
             + "<p>Flat stitching wire is described by width and thickness instead. See the <a href=\"stitching-wire-size-chart.html\">stitching wire size chart</a>.</p>"),
    ],
    faqs=[
        ("What is 18 SWG in mm?", "<p>18 SWG is 1.219 mm (0.048 inch). A kilogram of 18 SWG steel wire is about 109 metres.</p>"),
        ("What is 20 SWG in mm?", "<p>20 SWG is 0.914 mm (0.036 inch). A kilogram of 20 SWG steel wire is about 194 metres.</p>"),
        ("What is 16 SWG in mm?", "<p>16 SWG is 1.626 mm (0.064 inch). A kilogram of 16 SWG steel wire is about 61 metres.</p>"),
        ("What is 14 SWG in mm?", "<p>14 SWG is 2.032 mm (0.080 inch). A kilogram of 14 SWG steel wire is about 39 metres.</p>"),
        ("What is 12 SWG in mm?", "<p>12 SWG is 2.642 mm (0.104 inch). A kilogram of 12 SWG steel wire is about 23 metres.</p>"),
        ("What is 10 SWG in mm?", "<p>10 SWG is 3.251 mm (0.128 inch). A kilogram of 10 SWG steel wire is about 15 metres.</p>"),
        ("Is a higher SWG thicker or thinner?", "<p>Thinner. In the Standard Wire Gauge, the higher the number, the smaller the diameter. 20 SWG (0.914 mm) is thinner than 16 SWG (1.626 mm).</p>"),
        ("Is SWG the same as AWG?", "<p>No. SWG is the British Standard Wire Gauge; AWG is the American Wire Gauge. The same number gives a different diameter: 18 SWG is 1.219 mm and 18 AWG about 1.024 mm.</p>"),
    ],
    related=["binding-wire-guide.html", "stitching-wire-size-chart.html", "baling-wire-guide.html"],
    products=prods("binding", "baling", "hb", "giw"),
)

# ------------------------------------------------------------------ standards
A(
    slug="indian-standards-for-steel-wire.html", group="reference", kicker="Standards",
    title="IS 280, IS 4826, IS 4454: Steel Wire Standards",
    h1="Indian standards for steel wire: IS 280, IS 4826 and IS 4454",
    crumb="Indian standards",
    desc="What IS 280 : 2006 (mild steel wire), IS 4826 : 1979 (hot dip galvanised coatings) and IS 4454 (Part 1) : 2001 (spring steel wire) cover, which products they apply to, and what to ask a supplier.",
    card="What IS 280, IS 4826 and IS 4454 cover, which wires they apply to, and what to ask your supplier.",
    lede="Three Indian Standards cover most of the steel wire bought in India. Knowing what each one sets, and what it does not, lets you write a tighter purchase order and read a test certificate properly.",
    short="<p><strong>IS 280 : 2006</strong> covers mild steel wire for general engineering: chemistry, diameter tolerance, tensile and the wrapping test. It applies to H.B., H.H.B., annealed, binding and baling wire, and to the base wire under G.I. <strong>IS 4826 : 1979</strong> covers hot dipped galvanised coatings on round steel wire, with minimum coating mass by diameter for light, medium and heavy classes. <strong>IS 4454 (Part 1) : 2001</strong> covers patented and cold drawn unalloyed steel wire for springs, with SL, SM, SH, DM and DH grades.</p>",
    side=QUOTE_STEEL,
    about=["IS 280", "IS 4826", "IS 4454", "Bureau of Indian Standards", "Steel wire standards"],
    keywords=["IS 280 2006", "IS 4826", "IS 4454 part 1", "steel wire standard India", "mild steel wire standard"],
    schema_type="TechArticle",
    sections=[
        dict(h="The three standards", wide=True, html=
             tbl("Indian Standards for steel wire", ["Standard", "Title", "Sets", "Our products"],
                 [["IS 280 : 2006", "Mild steel wire for general engineering purposes", "Chemistry, diameter tolerance, tensile, wrapping test", "H.B., H.H.B., annealed, binding, baling; base wire for G.I."],
                  ["IS 4826 : 1979", "Hot dipped galvanized coatings on round steel wires", "Minimum coating mass by diameter for light, medium and heavy classes; adhesion and uniformity tests", "Hot dip G.I. wire"],
                  ["IS 4454 (Part 1) : 2001", "Steel wire for mechanical springs, patented and cold drawn, unalloyed", "SL, SM, SH, DM and DH grades and their tensile bands by diameter", "High carbon wire"]], wrap=True)),
        dict(h="IS 280: mild steel wire", html=
             "<p>IS 280 is the base standard for low carbon wire. It sets the chemistry, the diameter tolerance by size, the tensile requirements for each condition, and the wrapping test, in which the wire is wound in close turns round its own diameter and must not fracture. Our H.B. and annealed wire take 8 close turns on their own diameter without fracture.</p>"
             "<p>When you order, state the condition (hard, half hard or annealed) as well as the diameter. See <a href=\"hb-vs-hhb-vs-annealed-wire.html\">H.B., H.H.B. and annealed wire</a>.</p>"),
        dict(h="IS 4826: hot dip zinc coatings", html=
             "<p>IS 4826 sets how much zinc a hot dip galvanised wire must carry. Because thin wire cannot hold as much zinc as thick wire, the minimum coating mass depends on the diameter as well as the class. It also covers coating adhesion, tested by wrapping the wire round a mandrel, and uniformity, tested by the Preece dip test.</p>"
             "<p>Our hot dip coatings run light 40 to 120 g/m², medium 75 to 150 g/m² and heavy 150 to 275 g/m², by diameter. Electro galvanised coatings, 8 to 40 g/m², are made to agreement. See <a href=\"hot-dip-vs-electro-galvanised-wire.html\">hot dip vs electro galvanised wire</a>.</p>"),
        dict(h="IS 4454: spring steel wire", html=
             "<p>IS 4454 (Part 1) covers patented and cold drawn unalloyed wire for springs. Its S grades are for static springs and D grades for dynamic springs that flex repeatedly, each at low, medium or high tensile. It sets the tensile band for each grade by diameter, and torsion and wrap tests. See <a href=\"high-carbon-spring-steel-wire-guide.html\">high carbon and spring steel wire</a>.</p>"),
        dict(h="Writing it into an order", html=
             ol(["Name the standard and its year, for example IS 280 : 2006", "State the condition, grade or coating class the standard offers", "Give the diameter; the standard supplies the tolerance unless you need tighter",
                 "Ask for a mill test certificate showing results against the standard's requirements"])
             + "<p>If a tender or contract asks for IS marked material, ask your supplier for evidence of certification for that specific product before you order.</p>"),
    ],
    faqs=[
        ("What is IS 280?", "<p>IS 280 : 2006 is the Indian Standard for mild steel wire for general engineering purposes. It sets chemistry, diameter tolerance, tensile and the wrapping test, and applies to hard, half hard and annealed mild steel wire, binding and baling wire, and the base wire under galvanised wire.</p>"),
        ("What is IS 4826?", "<p>IS 4826 : 1979 is the Indian Standard for hot dipped galvanised coatings on round steel wires. It sets the minimum zinc coating mass by diameter for light, medium and heavy classes, plus adhesion and uniformity tests.</p>"),
        ("What is IS 4454?", "<p>IS 4454 (Part 1) : 2001 is the Indian Standard for patented and cold drawn unalloyed steel wire for mechanical springs. It defines SL, SM, SH, DM and DH grades and their tensile bands by diameter.</p>"),
        ("Which standard applies to G.I. wire?", "<p>Two together: IS 280 : 2006 for the mild steel base wire, and IS 4826 : 1979 for a hot dip zinc coating.</p>"),
    ],
    related=["hb-vs-hhb-vs-annealed-wire.html", "hot-dip-vs-electro-galvanised-wire.html", "high-carbon-spring-steel-wire-guide.html"],
    products=prods("hb", "giw", "hc", "r_steel"),
)

# ------------------------------------------------------------------ nails
A(
    slug="wire-nails-buying-guide.html", group="products", kicker="Buying guide",
    title="Wire Nails Buying Guide: Sizes and Steel | Prime Wires",
    h1="Wire nails: M.S., high carbon or stainless steel",
    crumb="Wire nails guide",
    desc="How wire nails are made, the difference between M.S., high carbon (high tensile) and stainless steel nails, which to use for construction, carpentry, furniture and packing cases, and how to order.",
    card="How wire nails are made, M.S. vs high carbon vs stainless, and what to send for a quote.",
    lede="A wire nail is a piece of wire cut, headed and pointed. What it is made of decides how it drives, how it holds and how it ages. We make three types, from the lowest cost to the most rust resistant.",
    short="<p>Wire nails are made from steel wire that is cut to length, headed and pointed. <strong>M.S. nails</strong>, from mild steel wire, are the lowest cost and most widely used, for construction, carpentry, furniture and packing cases. <strong>High carbon nails</strong>, also called high tensile nails, are stiffer and stronger, and slightly costlier. <strong>Stainless steel nails</strong> resist rust far better than either, for outdoor, coastal and visible work, and cost the most. To order, give the type, length, wire size and quantity.</p>",
    side=side("Our product", "Wire nails", "M.S., high carbon and stainless steel nails, quoted to type, size and quantity.", "wire-products.html#wire-nails", "View details"),
    img="product-wire-nails.jpg", img_alt="Steel wire nails", img_cap="Wire nails",
    about=["Wire nails", "Construction nails", "Stainless steel nails", "High tensile nails"],
    keywords=["wire nails", "wire nails manufacturer", "MS nails", "high carbon nails", "stainless steel nails", "wire nail sizes"],
    sections=[
        dict(h="How wire nails are made", html=
             "<p>Nails start as coils of wire. A nail making machine straightens the wire, grips it, forms the head by upsetting the end, cuts it to length and forms the point, at high speed. The finished nails are then cleaned or polished.</p>"
             "<p>Because the head is cold formed, the wire must be able to upset without cracking. That is why half hard H.H.B. wire is the usual choice for mild steel nails. We draw our own mild steel wire for M.S. nails.</p>"),
        dict(h="The three types", wide=True, html=
             tbl("Wire nail types compared", ["Type", "Made from", "Strength", "Rust resistance", "Cost"],
                 [["M.S. nails", "Mild steel wire drawn at our plant", "Standard", "Low", "Lowest"],
                  ["High carbon nails", "High carbon steel wire", "Higher; stiffer", "Low", "Slightly above M.S."],
                  ["Stainless steel nails", "Stainless steel wire", "Good", "Far better than M.S. or high carbon", "Highest"]], wrap=True)),
        dict(h="Which nail for which job", html=
             ul(["<strong>Construction shuttering, carpentry, furniture, packing cases:</strong> M.S. nails, the lowest cost per nail.",
                 "<strong>Hard timber and dense material, where a nail must not bend as it is driven:</strong> high carbon nails.",
                 "<strong>Outdoor work, coastal sites, treated timber, and visible work where rust stains matter:</strong> stainless steel nails."])),
        dict(h="How to order", html=
             "<p>In India nails are often described by length and wire gauge, for example 2 inch × 12 SWG. Send us either that, or the length and shank diameter in millimetres, with:</p>"
             + ol(["The type: M.S., high carbon or stainless steel", "Length", "Wire size or shank diameter", "Head type, if not standard", "Quantity and packing"])
             + "<p>See the <a href=\"swg-to-mm-wire-gauge-chart.html\">SWG to mm chart</a> to convert gauges.</p>"),
    ],
    faqs=[
        ("What are wire nails made of?", "<p>Wire nails are made from steel wire that is cut to length, headed and pointed. Prime Wires makes them from mild steel, high carbon steel and stainless steel wire.</p>"),
        ("What is the difference between M.S. and high carbon nails?", "<p>M.S. nails are made from mild steel wire and are the lowest cost. High carbon nails, also called high tensile nails, are made from high carbon steel wire and are stiffer and stronger, at a slightly higher cost.</p>"),
        ("Are stainless steel nails worth the cost?", "<p>Where rust matters, yes: outdoors, near the sea, in treated timber and on visible work. Stainless steel nails resist rust far better than M.S. or high carbon nails, but cost the most.</p>"),
        ("Do you supply wire nails in bulk?", "<p>Yes. Prime Wires supplies M.S., high carbon and stainless steel wire nails to builders, dealers and manufacturers, quoted to the type, size and quantity you need.</p>"),
    ],
    related=["hb-vs-hhb-vs-annealed-wire.html", "swg-to-mm-wire-gauge-chart.html", "dealers-guide-to-selling-stitching-wire.html"],
    products=prods("nails", "hhb", "hb", "r_products"),
)

# ------------------------------------------------------------------ wire rope
A(
    slug="wire-rope-types-guide.html", group="products", kicker="Guide",
    title="Wire Rope Types Explained: 6×19, 7×7, IWRC | Prime Wires",
    h1="Wire rope types and construction explained",
    crumb="Wire rope guide",
    desc="Wire rope explained: what 6×19, 6×37 and 7×7 mean, fibre core vs IWRC, lay, and the five types we make: commercial, high tensile, G.I., stainless steel 304 and 316, and PVC coated. How to specify and order.",
    card="What 6×19 and 7×7 mean, fibre core vs steel core, and the five rope types we make.",
    lede="A wire rope is wires twisted into strands and strands laid into a rope. How many wires, how many strands, what sits in the middle and which way they turn decide whether a rope is flexible, strong or hard wearing.",
    short="<p>Wire rope construction is written as strands × wires per strand. <strong>6×19</strong> is six strands of 19 wires, a general purpose balance of strength and flexibility; <strong>6×37</strong> has more, finer wires and is more flexible; <strong>7×7</strong> is stiffer and more wear resistant. A <strong>fibre core</strong> makes a rope more flexible; an <strong>independent wire rope core (IWRC)</strong> makes it stronger and more crush resistant. We make commercial, high tensile, G.I., stainless steel (SS 304 and SS 316) and PVC coated ropes, in the sizes and quantities you need.</p>",
    side=side("Our product", "Wire ropes", "Five types, made from wire we test at each stage. Quoted to your size and quantity.", "wire-products.html#wire-ropes", "View details"),
    about=["Wire rope", "Wire rope construction", "Stainless steel wire rope", "Galvanised wire rope"],
    keywords=["wire rope", "6x19 wire rope", "7x7 wire rope", "IWRC wire rope", "stainless steel wire rope 316", "PVC coated wire rope", "wire rope manufacturer"],
    sections=[
        dict(h="Reading the construction", html=
             "<p>A rope described as 6×19 has <strong>six strands</strong>, each made of <strong>19 wires</strong>. The strands are laid round a core.</p>"
             + tbl("Common wire rope constructions", ["Construction", "Character", "Typical use"],
                   [["7×7", "Stiffer, fewer and thicker wires, good wear resistance", "Guy wires, control cables, fencing"],
                    ["7×19", "More flexible than 7×7", "Control cables, small pulleys"],
                    ["6×19", "Balance of strength, flexibility and wear", "General engineering, hauling"],
                    ["6×37", "Many fine wires, very flexible, less wear resistant", "Ropes running over small sheaves"]], wrap=True)
             + "<p>The rule of thumb: more, finer wires make a more flexible rope; fewer, thicker wires make a rope that resists abrasion better.</p>"),
        dict(h="Fibre core or steel core", html=
             ul(["<strong>Fibre core (FC):</strong> natural or synthetic fibre in the centre. More flexible, lighter, holds lubricant. Less resistant to crushing on drums.",
                 "<strong>Independent wire rope core (IWRC):</strong> a small wire rope in the centre. Stronger, more resistant to crushing and heat. Slightly less flexible."])),
        dict(h="Lay", html=
             "<p>In <strong>regular lay</strong>, the wires in each strand turn the opposite way to the strands in the rope. It is stable and resists crushing. In <strong>Lang's lay</strong>, wires and strands turn the same way, which gives better wear resistance but needs both ends fixed. Ropes are also right hand or left hand lay. Right hand regular lay is the most common.</p>"),
        dict(h="The five types we make", wide=True, html=
             tbl("Prime Wires wire rope types", ["Type", "Made from", "Choose it for"],
                 [["Commercial", "Mild steel wire", "Low cost, where high strength is not needed"],
                  ["High tensile", "High carbon steel wire", "Most uses, including general and heavy engineering"],
                  ["G.I.", "High tensile hot dip galvanised wire", "Outdoor and wet conditions; even zinc, bright finish, consistent strength"],
                  ["Stainless steel", "SS 304 or SS 316 wire", "Very durable; 316 for marine and chemical exposure"],
                  ["PVC coated", "Any of the above, PVC coated", "Coloured or clear coating for protection, handling and appearance"]], wrap=True)),
        dict(h="How to order", html=
             ol(["Type and material", "Rope diameter", "Construction, for example 6×19", "Core: fibre or IWRC", "Lay, if it matters for your use", "Finish or coating", "Length per piece and total quantity"])
             + "<p>For lifting, use rope with a known minimum breaking load and apply the safety factor your regulations require. Ask for the test record for the rope you buy.</p>"),
    ],
    faqs=[
        ("What does 6×19 mean in wire rope?", "<p>It means the rope has six strands and each strand has 19 wires. 6×19 is a general purpose construction with a balance of strength, flexibility and wear resistance.</p>"),
        ("What is IWRC in wire rope?", "<p>IWRC stands for independent wire rope core: a small wire rope at the centre of the rope instead of a fibre core. It makes the rope stronger and more resistant to crushing.</p>"),
        ("Which wire rope is best for marine use?", "<p>Stainless steel SS 316 wire rope resists sea water best. Hot dip galvanised G.I. wire rope is a lower cost alternative for outdoor and wet conditions.</p>"),
        ("What is PVC coated wire rope used for?", "<p>Where the rope needs protection from wear and weather, is handled often, or must be seen: for example barriers, gym equipment, clotheslines and guard cables. We PVC coat any of our rope types, in colours or clear.</p>"),
        ("Do you make wire ropes to order?", "<p>Yes. Prime Wires makes commercial, high tensile, G.I., stainless steel and PVC coated wire ropes in the sizes and quantities buyers need.</p>"),
    ],
    related=["high-carbon-spring-steel-wire-guide.html", "hot-dip-vs-electro-galvanised-wire.html", "custom-springs-buying-guide.html"],
    products=prods("ropes", "hc", "giw", "r_products"),
)

# ------------------------------------------------------------------ springs
A(
    slug="custom-springs-buying-guide.html", group="products", kicker="Buying guide",
    title="How to Order Custom Springs: Specification Checklist | Prime Wires",
    h1="How to order custom springs",
    crumb="Ordering springs",
    desc="How to specify compression, tension and torsion springs and wire forms for a quote: wire diameter, outer diameter, free length, coils, ends, hooks, legs, load and material. Spring steel, galvanised or stainless.",
    card="The dimensions and details a spring maker needs for compression, tension and torsion springs.",
    lede="A spring quote is only as good as the specification behind it. Send a drawing or a sample if you have one. If not, these are the details that decide how a spring is made and how it behaves.",
    short="<p>For a spring quote, send a <strong>drawing or sample</strong>, or give: the <strong>type</strong> (compression, tension, torsion or wire form), <strong>wire diameter</strong>, <strong>outer diameter</strong>, <strong>free length</strong>, <strong>number of coils</strong>, the <strong>ends</strong> (or hooks, or legs), any <strong>load at a working length</strong>, the <strong>material</strong> (spring steel, galvanised or stainless steel wire) and the <strong>quantity</strong>. Prime Wires makes springs from wire drawn at its own plant, and checks every spring before packing.</p>",
    side=side("Our product", "Springs", "Compression, tension and torsion springs and wire forms, made to your drawing or sample.", "wire-products.html#springs", "View details"),
    about=["Springs", "Compression springs", "Tension springs", "Torsion springs", "Wire forms"],
    keywords=["spring manufacturer", "custom springs", "compression spring specification", "tension spring", "torsion spring", "wire forms manufacturer"],
    sections=[
        dict(h="The four types", wide=True, html=
             tbl("Spring types", ["Type", "How it works", "Typical use"],
                 [["Compression", "Resists being pushed shorter", "Ball pens, switches, valves, mechanisms"],
                  ["Tension (extension)", "Resists being pulled longer; hooks or loops at the ends", "Return springs, doors, material handling"],
                  ["Torsion", "Resists twisting; legs at the ends", "Hinges, clips, hair clips, files"],
                  ["Wire forms", "Bent wire shapes, not coiled springs", "Hangers, clips, brackets, LED light fittings"]], wrap=True)),
        dict(h="What to specify", wide=True, html=
             tbl("Spring specification checklist", ["Detail", "Compression", "Tension", "Torsion"],
                 [["Wire diameter", "Yes", "Yes", "Yes"], ["Outer or inner diameter", "Yes", "Yes", "Yes"], ["Free length", "Yes", "Length inside hooks", "Body length"],
                  ["Number of coils", "Total and active", "Body coils", "Body coils"], ["Ends", "Closed and ground, closed, or open", "Hook or loop type and position", "Leg lengths and angle"],
                  ["Load", "Load at a working length", "Load at an extended length; initial tension", "Torque at an angle"],
                  ["Direction of wind", "If it matters", "If it matters", "Yes"], ["Material and finish", "Yes", "Yes", "Yes"], ["Quantity", "Yes", "Yes", "Yes"]], wrap=True)),
        dict(h="Choosing the material", html=
             ul(["<strong>Spring steel wire</strong> (high carbon): the standard for strength and springback, at the lowest cost. See <a href=\"high-carbon-spring-steel-wire-guide.html\">high carbon wire</a>.",
                 "<strong>Galvanised wire:</strong> a zinc coating for springs exposed to moisture.",
                 "<strong>Stainless steel wire:</strong> for wet, outdoor or hygienic uses where rust is not acceptable."])
             + "<p>We draw the wire for our springs at our own plant, so the wire and the spring come from one source.</p>"),
        dict(h="From drawing to delivery", html=
             ol(["Send your drawing, sample or the details above, with quantity", "We quote, usually within one working day", "Sample springs are made for approval where needed",
                 "Production, with every spring checked before packing", "Packing and dispatch"])),
        dict(h="Where our springs are used", html=
             "<p>Hangers, LED lights, hair clips, ball pens, files, material handling equipment, electrical switches and other industrial equipment. If your part is a bent wire shape rather than a coiled spring, we make wire forms too.</p>"),
    ],
    faqs=[
        ("What information do I need to order a spring?", "<p>A drawing or sample, or the type, wire diameter, outer diameter, free length, number of coils, end or hook or leg details, any load at a working length, the material and the quantity.</p>"),
        ("What types of springs do you make?", "<p>Prime Wires makes compression, tension and torsion springs and wire forms, from spring steel, galvanised or stainless steel wire drawn at its own plant.</p>"),
        ("Can you make a spring from a sample?", "<p>Yes. Send us the sample with the quantity you need and we will quote, and make sample springs for approval where needed.</p>"),
        ("What is the difference between a tension and a compression spring?", "<p>A compression spring resists being pushed shorter. A tension spring, also called an extension spring, resists being pulled longer and has hooks or loops at its ends.</p>"),
    ],
    related=["high-carbon-spring-steel-wire-guide.html", "wire-rope-types-guide.html", "wire-nails-buying-guide.html"],
    products=prods("springs", "hc", "giw", "r_products"),
)
