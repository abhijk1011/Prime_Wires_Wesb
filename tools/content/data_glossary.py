"""Wire glossary. One plain sentence or two per term, written to be quoted."""
import re
from template import SITE, ORG_ID, esc, text_of, breadcrumb, crumbs_html, page, cta_block

L = lambda href, text: '<a href="%s">%s</a>' % (href, text)  # noqa: E731

TERMS = [
    ("Annealing", "A heat treatment that softens drawn wire and restores its ability to bend and stretch. Fully annealed mild steel wire runs 320 to 450 N/mm² with 15 to 25% elongation. " + L("annealed-wire.html", "Annealed wire") + "."),
    ("Austenitic stainless steel", "Stainless steel of the 304 or 302 type. Nonmagnetic when annealed, with a slight magnetic response after cold work. Better in chloride and sustained humidity, but harder for a metal detector to find."),
    ("AWG", "American Wire Gauge, used mainly for electrical wire. Not the same as SWG: 18 AWG is about 1.024 mm, 18 SWG is 1.219 mm."),
    ("Baling wire", "Annealed or hard drawn mild steel wire, 2.00 to 4.06 mm, used to tie bales of cardboard, paper, textiles and aluminium. Also called bale wire, farm wire or soft wire. " + L("baling-wire-guide.html", "Baling wire guide") + "."),
    ("Binding wire", "Soft annealed mild steel wire for tying rebar, usually 16, 18 or 20 SWG, black annealed or galvanised. " + L("binding-wire-guide.html", "Binding wire guide") + "."),
    ("Black annealed", "Wire annealed in an atmosphere that leaves a thin dark oxide on the surface. The usual finish for binding and tying wire."),
    ("Book stitching wire", "Round or narrow flat wire used to bind books, notebooks, magazines, catalogues and cheque books, supplied on small spools or in coils. " + L("flat-vs-round-book-stitching-wire.html", "Flat vs round") + "."),
    ("Bright annealed", "Wire annealed in a protective atmosphere so the surface stays clean and bright."),
    ("Clinch", "The part of a stitch where the legs are bent over on the inside of the board or the centre of a book to hold it closed."),
    ("Coating adhesion", "How well a zinc or copper coating stays bonded to the steel. Tested by the mandrel wrap test: the coating must not crack or peel."),
    ("Coating weight", "The mass of coating metal per square metre of wire surface, in g/m². 1 g/m² of zinc is about 0.14 microns thick. " + L("stitching-wire-coating-weight.html", "Coating weight explained") + "."),
    ("Cold drawing", "Pulling wire through a series of dies at room temperature to reduce its diameter. It makes the wire harder and stronger."),
    ("Cold heading", "Forming the head of a nail, screw or rivet by upsetting the end of the wire cold. Needs half hard wire that will not crack."),
    ("Container rain", "Condensation inside a shipping container as it heats by day and cools by night. The main cause of rust on carton stitches after sea freight."),
    ("Copper coated stitching wire", "Mild steel stitching wire with 6 to 10 g/m² of electroplated copper. An appearance grade: the copper does not protect the steel where it is breached. " + L("copper-coated-stitching-wire.html", "Product") + "."),
    ("Core", "The hole in the centre of a spool or reel that fits the machine's spindle. Most fully automatic box stitchers in India take a 200 mm core."),
    ("Corrugated board ply", "The number of paper layers in corrugated board. 3 ply is single wall, 5 ply is double wall and 7 ply is triple wall."),
    ("Cost per pin", "The cost of the wire in one stitch: price per kilogram divided by pins per kilogram. The fair way to compare stitching wire. " + L("cost-per-pin.html", "Calculator") + "."),
    ("Crown", "The top of a stitch, the part that lies across the outside of the board or the spine of a book."),
    ("Electro galvanising", "Plating zinc onto wire with an electric current. Gives a thin, even, bright and ductile coating, 8 to 80 g/m² on our wires. " + L("hot-dip-vs-electro-galvanised-wire.html", "Compared with hot dip") + "."),
    ("Elongation", "How much a wire stretches before it breaks, as a percentage of its length. A measure of ductility. Galvanised stitching wire runs 2 to 6%."),
    ("Ferritic stainless steel", "Stainless steel of the 430 type. Magnetic in all conditions, so it can be caught by magnets and registers on inline metal detectors."),
    ("Flat stitching wire", "Wire rolled to a flat section, described by width and thickness, used to stitch corrugated boxes. " + L("stitching-wire-size-chart.html", "Size chart") + "."),
    ("Flattening", "Rolling round wire between rolls to a flat section of exact width and thickness."),
    ("G.I. wire", "Galvanised iron wire: mild steel wire with a zinc coating, hot dip or electro galvanised. " + L("galvanised-gi-wire.html", "G.I. wire") + "."),
    ("G.I. stitching wire", "Mild steel flat stitching wire with 8 to 12 g/m² of electro zinc. The most used stitching wire in India. " + L("galvanised-stitching-wire.html", "Product") + "."),
    ("Gauge", "A numbered scale for wire size, where a higher number usually means a thinner wire. Always confirm which gauge system, and the size in millimetres."),
    ("H.B. wire", "Hard bright wire: low carbon mild steel cold drawn with no anneal after the last pass, 550 to 900 N/mm². " + L("hard-bright-wire.html", "Product") + "."),
    ("H.H.B. wire", "Half hard bright wire: low carbon mild steel process annealed to a half hard temper, 450 to 600 N/mm², for cold heading. " + L("half-hard-bright-wire.html", "Product") + "."),
    ("High carbon wire", "Steel wire with 0.36 to 0.90% carbon, patented and cold drawn to 1,100 to 2,200 N/mm². Also called spring steel wire. " + L("high-carbon-spring-steel-wire-guide.html", "Guide") + "."),
    ("Hot dip galvanising", "Passing wire through molten zinc at around 450 °C. Gives a heavy coating, 40 to 275 g/m², bonded through iron zinc alloy layers."),
    ("IS 280", "IS 280 : 2006, the Indian Standard for mild steel wire for general engineering purposes. " + L("indian-standards-for-steel-wire.html", "Standards explained") + "."),
    ("IS 4454", "IS 4454 (Part 1) : 2001, the Indian Standard for patented and cold drawn unalloyed steel wire for mechanical springs, with SL, SM, SH, DM and DH grades."),
    ("IS 4826", "IS 4826 : 1979, the Indian Standard for hot dipped galvanised coatings on round steel wires, by coating class and diameter."),
    ("IWRC", "Independent wire rope core: a small wire rope at the centre of a wire rope, making it stronger and more crush resistant than a fibre core."),
    ("Lang's lay", "A wire rope lay in which the wires and the strands turn the same way. More wear resistant than regular lay, but both ends must be fixed."),
    ("Legs", "The two ends of a stitch that pass through the material and are bent over to form the clinch."),
    ("Mandrel wrap test", "A test where wire is wound tightly round a rod. The coating must not crack or flake, and the wire must not fracture."),
    ("Mild steel", "Low carbon steel, 0.05 to 0.20% carbon. The base metal of most steel wire and of galvanised and copper coated stitching wire."),
    ("Mill test certificate", "A manufacturer's document showing measured test results for a lot or reel of wire against its specification. " + L("stitching-wire-quality-tests.html", "What it should show") + "."),
    ("Narrow flat wire", "Flat book stitching wire, 24 to 26 gauge, which grips a wider area of the spine than round wire. Needs a head suitable for flat wire."),
    ("Patenting", "A heat treatment for high carbon wire that gives a fine, even structure able to take heavy cold drawing."),
    ("Pins per kg", "How many stitches a kilogram of wire makes: metres per kilogram divided by wire per pin. About 3,860 for 14×25 galvanised wire at 30 mm per pin."),
    ("Power G.I. stitching wire", "Mild steel stitching wire with 75 to 80 g/m² of electro zinc, the heaviest galvanised grade. " + L("power-gi-stitching-wire.html", "Product") + "."),
    ("Preece test", "A dip test in copper sulphate solution that checks how evenly zinc is spread on hot dip galvanised wire."),
    ("Private label", "Products made by a manufacturer and sold under the buyer's brand, to the buyer's specification and packing. " + L("private-label-wire-manufacturing.html", "Private label") + "."),
    ("Pure brass stitching wire", "Solid copper and zinc alloy stitching wire with no steel, so it cannot rust. 620 to 780 N/mm². " + L("pure-brass-stitching-wire.html", "Product") + "."),
    ("Pure copper stitching wire", "Solid electrolytic copper stitching wire. Cannot rust; the softest clinch of any grade. 380 to 520 N/mm². " + L("pure-copper-stitching-wire.html", "Product") + "."),
    ("Red rust", "Iron oxide on steel. On a stitch it stains the board and weakens the joint."),
    ("Reel number", "A unique number on each reel that links it to its test record, so any problem can be traced."),
    ("Rewinder", "A business that buys finished wire and rewinds it onto its own spools under its own label, without making it."),
    ("Rust resistant stitching wire", "Mild steel stitching wire with 30 to 40 g/m² of electro zinc, for monsoon storage and long inland transit. " + L("rust-resistant-stitching-wire.html", "Product") + "."),
    ("Saddle stitching", "Binding a booklet or magazine by stitching through the fold of the spine."),
    ("Spool", "The flanged reel stitching wire is wound on. Box stitching spools run 2 to 25 kg; book stitching spools from 1 kg."),
    ("Staple pin wire", "Electro galvanised mild steel wire used to make staple pins."),
    ("Strip and weigh", "The method for measuring coating weight: weigh a sample, dissolve the coating, weigh again, divide by surface area."),
    ("SWG", "Standard Wire Gauge, the British wire gauge still used in India. 16 SWG is 1.626 mm, 18 SWG 1.219 mm, 20 SWG 0.914 mm. " + L("swg-to-mm-wire-gauge-chart.html", "SWG chart") + "."),
    ("Tensile strength", "The stress at which a wire breaks when pulled, in N/mm². Galvanised stitching wire runs 700 to 900 N/mm²."),
    ("Tolerance", "The permitted variation from a nominal size. Our stitching wire holds thickness ± 0.02 mm and width ± 0.05 mm."),
    ("VCI", "Volatile corrosion inhibitor: a film or paper that releases a vapour which protects steel from rust inside a pack. Used for export packing of steel grades."),
    ("White label", "A manufacturer's standard product sold under another company's brand."),
    ("White rust", "A dull white powder that forms when zinc stays wet with little air. The first sign of corrosion on stored galvanised wire."),
    ("Wire drawing", "Reducing wire rod to wire by pulling it through dies of decreasing size."),
    ("Wire rod", "The hot rolled steel coil, usually 5.5 mm and up, that wire is drawn from."),
    ("Wire rope construction", "Written strands × wires per strand, for example 6×19: six strands of 19 wires. " + L("wire-rope-types-guide.html", "Wire rope guide") + "."),
    ("Work hardening", "The rise in strength and hardness, and loss of ductility, as wire is cold drawn."),
    ("Wrapping test", "A ductility test in IS 280: the wire is wound in close turns round its own diameter and must not fracture."),
    ("Zinc sacrificial protection", "Zinc corrodes in preference to steel, so it keeps protecting the steel even where a galvanised coating is scratched."),
]


def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def count():
    return len(TERMS)


def render():
    trail = [("Home", "index.html"), ("Knowledge centre", "knowledge-centre.html"), ("Glossary", None)]
    terms = sorted(TERMS, key=lambda t: t[0].lower())
    letters = []
    for t, _ in terms:
        if t[0].upper() not in letters:
            letters.append(t[0].upper())
    b = [crumbs_html(trail)]
    b.append(
        '<section class="phero">\n  <div class="wrap">\n    <div class="phero__grid phero__grid--solo">\n'
        '      <div class="phero__card navy-card" style="--i:0">\n'
        '        <span class="kicker">%d terms</span>\n'
        '        <h1 class="phero__title">Wire glossary</h1>\n'
        '        <p class="phero__lede">Plain definitions of the terms used in buying, specifying and testing stitching wire, steel wire, wire ropes and springs.</p>\n'
        '      </div>\n    </div>\n  </div>\n</section>' % len(terms))
    jumps = "".join('<a class="chip" href="#l-%s">%s</a>' % (l.lower(), l) for l in letters)
    b.append('<section class="sect--tight" style="padding-top:0"><div class="wrap"><nav class="chips rv" aria-label="Letters" style="justify-content:center">%s</nav></div></section>' % jumps)
    b.append('<section class="sect sect--mid" style="padding-top:0" data-sect="GLOSSARY"><div class="wrap"><div class="grid"><div class="c-10 start-2">')
    cur = None
    for t, d in terms:
        letter = t[0].upper()
        if letter != cur:
            if cur is not None:
                b.append("</dl>")
            b.append('<h2 class="d3 rv" id="l-%s" style="margin:40px 0 8px">%s</h2><dl class="gloss">' % (letter.lower(), letter))
            cur = letter
        b.append('<div class="gloss__item" id="%s"><dt>%s</dt><dd>%s</dd></div>' % (slug(t), esc(t), d))
    b.append("</dl></div></div></div></section>")
    b.append(cta_block(title="Need a term explained?", text="If a supplier, a drawing or a tender uses a term we have not covered, ask us. We will explain it and add it here.",
                       primary=("Ask a question", "enquiry.html")))
    schema = {
        "@context": "https://schema.org", "@type": "DefinedTermSet", "name": "Prime Wires wire glossary",
        "url": SITE + "glossary.html", "publisher": {"@id": ORG_ID}, "inLanguage": "en-IN",
        "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t, "description": text_of(d), "url": SITE + "glossary.html#" + slug(t)} for t, d in terms],
    }
    return page(slug="glossary.html", title="Wire Glossary: 68 Wire Terms Explained | Prime Wires",
                desc="Plain definitions of wire terms: annealing, coating weight, SWG, tensile strength, elongation, H.B. and H.H.B. wire, patenting, Preece test, VCI, IWRC, white rust, mill test certificate and more.",
                body="\n".join(b), schemas=[breadcrumb(trail), schema])
