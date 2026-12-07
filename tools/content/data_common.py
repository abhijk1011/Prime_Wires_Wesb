"""Product cards reused across the guides. Figures here are the site's own,
as published on the product pages; change them there first."""


def _p(no, title, txt, href, img, link="View details"):
    return {"no": no, "title": title, "txt": txt, "href": href, "img": img, "link": link}


P = {
    "gi": _p("Stitching wire", "G.I. stitching wire", "8 to 12 g/m² zinc. The volume grade for dry storage.", "galvanised-stitching-wire.html", "product-galvanised-stitching-wire.jpg"),
    "rr": _p("Stitching wire", "Rust resistant stitching wire", "30 to 40 g/m² zinc for monsoon and long transit.", "rust-resistant-stitching-wire.html", "product-rust-resistant-stitching-wire.jpg"),
    "pw": _p("Stitching wire", "Power G.I. stitching wire", "75 to 80 g/m² zinc, the heaviest galvanised grade.", "power-gi-stitching-wire.html", "product-power-gi-stitching-wire.jpg"),
    "ss": _p("Stitching wire", "Stainless steel stitching wire", "Solid stainless, magnetic or nonmagnetic.", "stainless-steel-stitching-wire.html", "product-stainless-steel-stitching-wire.jpg"),
    "cc": _p("Stitching wire", "Copper coated stitching wire", "Copper finish on a mild steel core.", "copper-coated-stitching-wire.html", "product-copper-coated-stitching-wire.jpg"),
    "brass": _p("Stitching wire", "Pure brass stitching wire", "Solid brass. Cannot rust. The export standard.", "pure-brass-stitching-wire.html", "product-pure-brass-stitching-wire.jpg"),
    "copper": _p("Stitching wire", "Pure copper stitching wire", "Solid copper. Cannot rust. Softest clinch.", "pure-copper-stitching-wire.html", "product-pure-copper-stitching-wire-v2.jpg"),
    "book": _p("Stitching wire", "Book stitching wire", "Round and narrow flat wire for books and notebooks.", "stitching-wires.html#book", "product-book-spools-v2.jpg"),
    "hb": _p("Steel wire", "H.B. wire (hard bright)", "Hard drawn, 550 to 900 N/mm², 1.00 to 6.00 mm.", "hard-bright-wire.html", "product-hard-bright-wire-v2.jpg"),
    "hhb": _p("Steel wire", "H.H.B. wire (half hard bright)", "Half hard, 450 to 600 N/mm², for cold heading.", "half-hard-bright-wire.html", "product-half-hard-bright-wire.jpg"),
    "ann": _p("Steel wire", "Annealed wire", "Soft, 320 to 450 N/mm², 15 to 25% elongation.", "annealed-wire.html", "product-annealed-wire.jpg"),
    "binding": _p("Steel wire", "Binding wire", "16, 18 and 20 SWG for tying rebar.", "binding-wire.html", "product-binding-wire.jpg"),
    "baling": _p("Steel wire", "Baling wire", "2.00 to 4.06 mm for recycling and farm bales.", "baling-wire.html", "product-baling-wire.jpg"),
    "hc": _p("Steel wire", "High carbon wire", "Spring steel wire, 1,100 to 2,200 N/mm².", "high-carbon-wire.html", "product-high-carbon-wire.jpg"),
    "giw": _p("Steel wire", "G.I. wire", "Hot dip or electro galvanised, 0.30 to 2.50 mm.", "galvanised-gi-wire.html", "product-galvanised-gi-wire.jpg"),
    "nails": _p("Wire products", "Wire nails", "M.S., high carbon and stainless steel nails.", "wire-products.html#wire-nails", "product-wire-nails.jpg"),
    "ropes": _p("Wire products", "Wire ropes", "Commercial, high tensile, G.I., stainless and PVC coated.", "wire-products.html#wire-ropes", "product-wire-rope.svg"),
    "springs": _p("Wire products", "Springs", "Compression, tension and torsion springs, wire forms.", "wire-products.html#springs", "product-spring.svg"),
    "r_stitch": _p("Range", "All stitching wires", "Seven grades plus book and staple pin wire.", "stitching-wires.html", "product-galvanised-stitching-wire.jpg", "View range"),
    "r_steel": _p("Range", "All steel wires", "Seven steel wires drawn at our own plant.", "steel-wires.html", "product-hard-bright-wire-v2.jpg", "View range"),
    "r_products": _p("Range", "All wire products", "Wire nails, wire ropes and springs.", "wire-products.html", "product-wire-nails.jpg", "View range"),
}


def prods(*keys):
    return [P[k] for k in keys]


def side(no, title, txt, href, link):
    return {"no": no, "title": title, "txt": txt, "href": href, "link": link}


CALC = side("Calculator", "Cost per pin", "Enter your wire size, price and wire per stitch. See metres per kg, pins per kg and cost per pin.", "cost-per-pin.html", "Open the calculator")
FINDER = side("Free tool", "Machine finder", "Choose your stitching machine and where the cartons go. Get the gauge, spool and grade.", "machine-compatibility.html", "Find your wire")
SAMPLE = side("Try before you buy", "Request a sample spool", "Run our wire on your own machine before you place a regular order.", "enquiry.html", "Request a sample")
QUOTE = side("Get a price", "Send your requirement", "Tell us the product, size and monthly quantity. We usually reply within one working day.", "enquiry.html", "Send an enquiry")
