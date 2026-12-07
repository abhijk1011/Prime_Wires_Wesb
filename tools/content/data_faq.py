"""The FAQ hub. Every answer is written to stand on its own, so a search engine
or an AI assistant can lift it whole. Facts are the site's own."""
from template import (SITE, ORG_ID, esc, breadcrumb, faq_schema, crumbs_html, page, cta_block)

L = lambda href, text: '<a href="%s">%s</a>' % (href, text)  # noqa: E731

CATS = [
    ("choose", "Choosing stitching wire", [
        ("Which stitching wire is best for corrugated box manufacturing?",
         "<p>For cartons kept dry and used within a few weeks, galvanised (G.I.) stitching wire is the usual choice and the lowest cost per pin. For humid storage, the monsoon or coastal warehouses, rust resistant or Power G.I. stitching wire has a heavier zinc coating that keeps rust away for longer. For export cartons, pharma packaging and any box where a rust mark is not acceptable, use pure brass stitching wire. It contains no steel, so it cannot rust.</p>"),
        ("What is stitching wire?",
         "<p>Stitching wire is wire fed from a spool into a stitching machine, which cuts it, forms it into a staple and drives it through the material. Flat stitching wire is used to close corrugated boxes; round and narrow flat wire is used to bind books, notebooks, magazines and cheque books. It is made in galvanised steel, coated steel, stainless steel, brass and copper.</p>"),
        ("What are the different grades of stitching wire?",
         "<p>Prime Wires makes seven: G.I. (8 to 12 g/m² zinc), rust resistant (30 to 40 g/m² zinc), Power G.I. (75 to 80 g/m² zinc), copper coated (6 to 10 g/m² copper on steel), stainless steel (ferritic or austenitic), pure brass and pure copper. All seven come in the same sizes. " + L("stitching-wires.html", "Compare all grades") + ".</p>"),
        ("What is the difference between G.I. stitching wire and brass stitching wire?",
         "<p>G.I. stitching wire is mild steel wire with a zinc coating. The coating is only on the surface, so once it is scratched or worn through, the steel underneath can rust. Brass stitching wire is a solid copper and zinc alloy with no steel in it, so there is nothing to rust and no coating to wear off. Brass costs about 13 times more per kilogram, but on a typical eight stitch carton the difference is about ₹3.43. " + L("gi-vs-brass-stitching-wire.html", "See the full comparison") + ".</p>"),
        ("Is galvanised stitching wire rust proof?",
         "<p>No. Galvanised stitching wire is rust resistant, not rust proof. The zinc is a coating over a mild steel core, so where it is thin, scratched or worn through, the steel can rust. Stitching that cannot rust needs a solid alloy with no steel in it: pure brass or pure copper.</p>"),
        ("What is the difference between rust resistant and Power G.I. stitching wire?",
         "<p>Both are mild steel with an electroplated zinc coating; only the amount of zinc differs. Rust resistant carries 30 to 40 g/m² at about 1.1 times the price of G.I. Power G.I. carries 75 to 80 g/m², the heaviest galvanised grade, at about 1.3 times. " + L("stitching-wire-coating-weight.html", "Coating weight explained") + ".</p>"),
        ("Is copper coated stitching wire better than G.I. against rust?",
         "<p>No. Copper coated wire is chosen for its copper look. Copper is more noble than steel, so where the coating is breached the steel underneath corrodes faster. Zinc does the opposite and keeps protecting the steel. For rust protection choose a galvanised grade, or pure brass or copper.</p>"),
        ("Which stitching wire should I use for export cartons?",
         "<p>Pure brass or pure copper. Moisture condenses inside shipping containers as they heat and cool, and galvanised stitches are often the first thing to rust, sometimes months after shipping. Brass and copper contain no steel, so they cannot rust. " + L("stitching-wire-for-export-packaging.html", "Stitching wire for export cartons") + ".</p>"),
        ("Which stitching wire is used for food and pharmaceutical cartons?",
         "<p>A grade that cannot rust: pure brass, pure copper or stainless steel. Where loose stitches must be caught by magnets or metal detectors, ferritic (magnetic) stainless steel is used. " + L("stitching-wire-for-food-and-pharma-cartons.html", "Read the guide") + ".</p>"),
        ("Is brass stitching wire stronger than galvanised?",
         "<p>No, and it does not need to be. Galvanised stitching wire runs 700 to 900 N/mm² tensile and brass 620 to 780 N/mm². A stitch does not load the wire anywhere near its breaking strength. What matters is an even size and a clean clinch.</p>"),
        ("What is the difference between copper coated and pure copper stitching wire?",
         "<p>Copper coated is mild steel with 6 to 10 g/m² of copper, at about 1.25 times the price of G.I.; it can rust. Pure copper is solid electrolytic copper at about 14.5 times; it cannot rust. A magnet sticks to copper coated wire and not to pure copper. " + L("copper-coated-vs-pure-copper-stitching-wire.html", "Read the comparison") + ".</p>"),
    ]),
    ("sizes", "Sizes, machines and use", [
        ("How do I choose the correct stitching wire gauge?",
         "<p>The gauge depends on the board and the machine. 20 to 22 gauge suits multiwall and heavy duty board, 23 to 24 gauge most single and double wall cartons, and 25 to 26 gauge light board, book stitching and saddle stitching. Check which gauges your machine takes before you change. " + L("how-to-choose-stitching-wire-gauge.html", "How to choose gauge") + ".</p>"),
        ("What sizes does flat stitching wire come in?",
         "<p>Prime Wires makes 12×25 (2.35 × 0.55 mm), 14×25 (2.00 × 0.55 mm), 17×25 (1.65 × 0.55 mm), 12×22 (2.45 × 0.70 mm), 14×22 (2.00 × 0.70 mm) and 15×22, in all seven grades. " + L("stitching-wire-size-chart.html", "Size chart") + ".</p>"),
        ("How many pins are in 1 kg of stitching wire?",
         "<p>For 14×25 galvanised stitching wire at 30 mm of wire per pin, about 3,860 pins. For 12×22, about 2,476. It depends on the size, the metal and the wire per stitch; the " + L("cost-per-pin.html", "cost per pin calculator") + " works it out for yours.</p>"),
        ("How many metres are in 1 kg of stitching wire?",
         "<p>About 98.6 m for 12×25, 115.8 m for 14×25, 140.4 m for 17×25, 74.3 m for 12×22 and 91.0 m for 14×22 in galvanised wire. Brass and copper give about 8% and 12% fewer metres because they are denser.</p>"),
        ("Will changing grade require me to reset the machine?",
         "<p>Not if you keep the same size. Changing the grade changes the metal and coating, not the thickness and width, so a machine set for one size runs any grade at that size without adjustment. Brass and copper are softer than steel, so try a sample spool first on older heads.</p>"),
        ("Which stitching machines does your wire run on?",
         "<p>Our box stitching wire runs on manual, semi automatic and fully automatic machines including Insun, Gods Will, MEPL, ECH, Joy Dzign and Bielomatik. Our book stitching wire runs on LineOmatic, Bielomatik, Muller Martini, ECH Will, JoyDzign and others. " + L("machine-compatibility.html", "Machine finder") + ".</p>"),
        ("What spool size do automatic stitching machines take?",
         "<p>Most fully automatic box stitchers in India take 15 or 25 kg reels with a 200 mm core. Semi automatic machines usually take 5 or 15 kg, and book stitching machines take 2 or 5 kg spools. Tell us your core size and we will supply to match.</p>"),
        ("Why does stitching wire break during operation?",
         "<p>The most common causes are uneven flattening, coating building up in the wire guide, the wrong gauge for the machine, a worn or misaligned cutter and former, and badly wound spools. Only the first two are faults in the wire itself. " + L("why-stitching-wire-breaks.html", "Troubleshooting guide") + ".</p>"),
        ("My wire keeps snagging in the middle of the reel. Is it the grade?",
         "<p>Almost never. It is usually a winding problem, where a turn has crossed over and sunk into the layer below, and it tends to happen at the same point on every reel from that lot. Check the reel for crossed turns and make sure the spool sits in line with the wire guide.</p>"),
        ("Is flat or round wire better for book stitching?",
         "<p>Flat wire grips a wider area of the spine, is less likely to cut thin covers and gives a longer lasting binding, but needs a head suitable for flat wire. Round wire runs on almost every book stitcher. " + L("flat-vs-round-book-stitching-wire.html", "Flat vs round") + ".</p>"),
        ("How should stitching wire be stored?",
         "<p>Keep spools in their original wrapping, on pallets off the floor, in a dry covered area away from outside walls, the corrugator and the boiler. Avoid sharp temperature changes, because condensation on cold metal is the main cause of rust in stored galvanised wire. Use older stock first. Brass and copper do not rust in storage.</p>"),
    ]),
    ("steel", "Steel wire", [
        ("What is H.B. wire?",
         "<p>H.B. (hard bright) wire is low carbon mild steel wire cold drawn with no anneal after the last pass: 550 to 900 N/mm², 1.00 to 6.00 mm, bright finish, to IS 280 : 2006. It is used for galvanising and copper coating, construction, springs, nails, fasteners, welded mesh and paint rollers.</p>"),
        ("What is the difference between H.B., H.H.B. and annealed wire?",
         "<p>They are the same low carbon steel in three tempers. H.B. is hard (550 to 900 N/mm²), H.H.B. is half hard (450 to 600 N/mm², for cold heading), and annealed is soft (320 to 450 N/mm², for tying and binding). " + L("hb-vs-hhb-vs-annealed-wire.html", "Compare the three") + ".</p>"),
        ("Which gauge binding wire is used in construction?",
         "<p>18 SWG (1.22 mm) is the most widely used size for tying rebar in India; 20 SWG (0.91 mm) for light bars and mesh; 16 SWG (1.63 mm) for heavy bars. " + L("binding-wire-guide.html", "Binding wire guide") + ".</p>"),
        ("How much binding wire is needed per tonne of steel?",
         "<p>Estimators in India commonly allow about 1% of the steel weight, roughly 8 to 12 kg of binding wire per tonne of reinforcement, depending on bar size, spacing and the number of ties.</p>"),
        ("How many metres are in 1 kg of binding wire?",
         "<p>About 109 metres of 18 SWG, 194 metres of 20 SWG and 61 metres of 16 SWG.</p>"),
        ("What is G.I. wire?",
         "<p>G.I. (galvanised iron) wire is mild steel wire with a zinc coating that protects it from rust. Prime Wires makes it hot dip or electro galvanised, from 0.30 to 2.50 mm, for fencing, mesh and netting, wire ropes, cable armouring, binding, construction and electricals.</p>"),
        ("What is the difference between hot dip and electro galvanised wire?",
         "<p>Hot dip wire is passed through molten zinc and carries a heavy coating, 40 to 275 g/m², for long outdoor life. Electro galvanised wire is plated by electric current with a thinner, even, bright coating, 8 to 40 g/m², that bends and forms well. " + L("hot-dip-vs-electro-galvanised-wire.html", "Full comparison") + ".</p>"),
        ("What is high carbon wire used for?",
         "<p>High carbon (spring steel) wire, 0.36 to 0.90% carbon and 1,100 to 2,200 N/mm², is used for springs, wire ropes, wire netting, hair pins, imitation jewellery, packing items, nails and pins. " + L("high-carbon-spring-steel-wire-guide.html", "High carbon wire explained") + ".</p>"),
        ("What is baling wire?",
         "<p>Baling wire, also called bale wire, farm wire or soft wire, is annealed mild steel wire used to tie bales of cardboard, paper, textiles and aluminium for recycling. Prime Wires makes it from 2.00 to 4.06 mm (14 to 8 SWG), annealed or hard drawn, black or galvanised.</p>"),
        ("What is 18 SWG in mm?",
         "<p>18 SWG is 1.219 mm. 16 SWG is 1.626 mm, 20 SWG is 0.914 mm, 14 SWG is 2.032 mm and 12 SWG is 2.642 mm. " + L("swg-to-mm-wire-gauge-chart.html", "Full SWG chart") + ".</p>"),
        ("Which Indian standards apply to steel wire?",
         "<p>IS 280 : 2006 for mild steel wire, IS 4826 : 1979 for hot dip zinc coatings on round wire, and IS 4454 (Part 1) : 2001 for patented and cold drawn spring steel wire. " + L("indian-standards-for-steel-wire.html", "Standards explained") + ".</p>"),
    ]),
    ("products", "Wire nails, ropes and springs", [
        ("Do you make wire nails, wire ropes and springs?",
         "<p>Yes. We make M.S., high carbon and stainless steel wire nails; commercial, high tensile, G.I., stainless steel and PVC coated wire ropes; and compression, tension and torsion springs and wire forms. Send the type, size and quantity for a quote. " + L("wire-products.html", "Wire products") + ".</p>"),
        ("What is the difference between M.S. and high carbon nails?",
         "<p>M.S. nails are made from mild steel wire and are the lowest cost. High carbon nails, also called high tensile nails, are stiffer and stronger, at a slightly higher cost. Stainless steel nails resist rust best and cost the most.</p>"),
        ("What does 6×19 mean in wire rope?",
         "<p>Six strands, each of 19 wires. It is a general purpose construction balancing strength, flexibility and wear. " + L("wire-rope-types-guide.html", "Wire rope guide") + ".</p>"),
        ("Which wire rope is best for marine use?",
         "<p>Stainless steel SS 316 wire rope resists sea water best. Hot dip galvanised G.I. wire rope is a lower cost option for outdoor and wet conditions.</p>"),
        ("What do I need to send for a spring quote?",
         "<p>A drawing or sample, or the type, wire diameter, outer diameter, free length, number of coils, end or hook or leg details, any load at a working length, the material and the quantity. " + L("custom-springs-buying-guide.html", "Spring checklist") + ".</p>"),
        ("What materials are your springs made from?",
         "<p>Spring steel (high carbon) wire, galvanised wire or stainless steel wire, drawn at our own wire drawing plant. Every spring is checked before packing.</p>"),
    ]),
    ("buying", "Prices, samples and ordering", [
        ("What is the price of stitching wire per kg?",
         "<p>It moves every month with steel, zinc and copper prices, and depends on grade, size, spool and quantity. Relative to G.I., rust resistant costs about 1.1×, copper coated 1.25×, Power G.I. 1.3×, pure brass 13× and pure copper 14.5× per kilogram. Send your grade, size and monthly quantity for a current price. " + L("stitching-wire-price-guide.html", "What decides the price") + ".</p>"),
        ("Why don't you publish prices?",
         "<p>Because wire prices follow steel, zinc and copper, which change month to month, and depend on size, spool, packing and quantity. A published price would be out of date or wrong for your order. We usually reply to a price enquiry within one working day.</p>"),
        ("What is your minimum order quantity?",
         "<p>Samples are available as single spools to test on your own machine. Regular supply is quoted by the lot. Tell us the grade, gauge and monthly quantity you need and we will send a quote. " + L("enquiry.html", "Send an enquiry") + ".</p>"),
        ("Can I get a sample before ordering?",
         "<p>Yes. Samples are available as single spools, so you can run our wire on your own machine before you place a regular order.</p>"),
        ("How quickly do you reply to an enquiry?",
         "<p>Usually within one working day, with a price, and a sample on request.</p>"),
        ("How do I compare quotes from different wire suppliers?",
         "<p>On cost per pin and on the same terms. Send every supplier the same size in millimetres, spool and quantity, check whether GST, freight and packing are included, and weigh a few reels from each delivery.</p>"),
        ("How do I switch stitching wire supplier without downtime?",
         "<p>Match the size and spool, trial a sample spool on one machine, measure against your current wire, place a part trial lot, run both suppliers in parallel for one cycle, then change over while keeping some old stock in reserve. " + L("switching-stitching-wire-supplier.html", "Six step plan") + ".</p>"),
        ("Can you match the wire I use now?",
         "<p>Yes. Send a short piece of your current wire, or its width and thickness in millimetres, with your machine make and spool size. We will match it and send a sample spool.</p>"),
        ("What information should I include in an enquiry?",
         "<p>The product and grade, the size in millimetres or gauge, the machine if any, the spool or coil weight, your monthly quantity, where the goods will be stored or shipped, and your delivery location.</p>"),
    ]),
    ("trade", "Private label, wholesale and dealers", [
        ("Do you offer private label or white label wire?",
         "<p>Yes. We manufacture stitching wire, steel wire and wire products that buyers sell under their own brand, with their label on the spool and carton, or in neutral packing. " + L("private-label-wire-manufacturing.html", "Private label manufacturing") + ".</p>"),
        ("Do you sell wholesale to dealers and distributors?",
         "<p>Yes. We supply dealers, distributors, wholesalers and retailers in India and abroad, direct from our plant in Vasai. " + L("wholesale-wire-supply.html", "Wholesale supply") + ".</p>"),
        ("How do I become a Prime Wires dealer or distributor?",
         "<p>Send us your location, the products you sell and your expected monthly volumes through the enquiry form or on WhatsApp. We will send trade prices and samples.</p>"),
        ("Which packs suit resale?",
         "<p>For stitching wire, 15 and 25 kg reels for automatic stitchers and 2 and 5 kg spools for manual heads. For book stitching wire, 2 kg spools packed 12 to a carton and 1.6 kg coils packed 18 to a carton. Binding wire is supplied in coils and bundles.</p>"),
        ("Can one order include stitching wire, steel wire and nails?",
         "<p>Yes. We make all three ranges, so one order can cover several product lines.</p>"),
    ]),
    ("export", "Export and international buyers", [
        ("Do you export wire?",
         "<p>Yes. Prime Wires exports stitching wire, steel wire and wire products to customers in Europe, Africa and Asia. " + L("importing-wire-from-india.html", "Guide for importers") + ".</p>"),
        ("How is wire packed for export?",
         "<p>Export reels are sealed, wrapped in anti rust (VCI) film where needed, palletised, strapped and shrink wrapped. Brass and copper do not need VCI. Test certificates and packing lists are issued against reel numbers.</p>"),
        ("Which export documents do you provide?",
         "<p>Commercial invoice, packing list and mill test certificate, with a certificate of origin on request, and reel level traceability.</p>"),
        ("Can you quote on FOB, CFR or CIF terms?",
         "<p>Tell us the Incoterm you buy on and your destination port, and we will quote on that basis.</p>"),
        ("Which stitching wire suits hot and humid countries?",
         "<p>Rust resistant or Power G.I. for humid storage; pure brass or pure copper where cartons are stored long or shipped by sea; ferritic stainless steel where magnetic detection matters.</p>"),
    ]),
    ("quality", "Quality, testing and standards", [
        ("Are you ISO certified?",
         "<p>Yes. Prime Wires Pvt. Ltd. is ISO 9001:2015 certified.</p>"),
        ("Which tests do you run on stitching wire?",
         "<p>Eight on every lot: thickness and width by micrometer at 5 points (per reel), tensile strength and elongation on a universal testing machine, coating weight by strip and weigh, coating adhesion by mandrel wrap, bend and clinch by reverse bend, and spool winding by visual inspection (per reel). " + L("stitching-wire-quality-tests.html", "The eight tests") + ".</p>"),
        ("Do you provide a mill test certificate?",
         "<p>Yes, on request. Results are kept against each reel number, so every reel can be traced to its test record.</p>"),
        ("What tolerances do you hold on stitching wire?",
         "<p>Thickness ± 0.02 mm and width ± 0.05 mm, from the start of the reel to the end.</p>"),
        ("Do you make the wire yourselves?",
         "<p>Yes. Much of the stitching wire sold in India is bought ready made and rewound. We start from wire rod and do every step at our own plant: drawing, annealing, coating, flattening, spooling and testing.</p>"),
    ]),
    ("company", "About Prime Wires", [
        ("Who is Prime Wires?",
         "<p>Prime Wires Pvt. Ltd. is a manufacturer and exporter of stitching wires, steel wires and wire products, established in 1998, with its own plant in Waliv, Vasai East, Palghar, Maharashtra, India. Its products are sold under the brand name Prime. " + L("about.html", "About us") + ".</p>"),
        ("Where is your factory?",
         "<p>Unit No. 12/13/113, Jay Chamundeshwari Industrial Complex, Building No. 2, Survey No. 54, Naikpada, Village Waliv, Vasai (East), Palghar, Maharashtra 401208, India. The office and factory are at the same address, about ninety minutes from Mumbai.</p>"),
        ("What products does Prime Wires make?",
         "<p>Three ranges. Steel wires: H.B., H.H.B., annealed, binding, baling, high carbon and G.I. wire. Stitching wires: G.I., rust resistant, Power G.I., stainless steel, copper coated, pure brass and pure copper, plus book stitching wire and staple pin wire. Wire products: wire nails, wire ropes and springs.</p>"),
        ("How many people work at Prime Wires?",
         "<p>More than 50 skilled employees, under Managing Director Mr. Darshil Shah.</p>"),
        ("Can I visit your plant?",
         "<p>Yes. You are welcome to visit our plant at Waliv, Vasai (East), and see how your wire is made and tested. Book a visit through the enquiry form or by phone.</p>"),
        ("How do I contact Prime Wires?",
         "<p>Call or WhatsApp +91 99678 88837, email info@primewires.in, or use the " + L("enquiry.html", "enquiry form") + ".</p>"),
    ]),
]


def count():
    return sum(len(c[2]) for c in CATS)


def render(card_for):
    trail = [("Home", "index.html"), ("FAQs", None)]
    b = [crumbs_html(trail)]
    b.append(
        '<section class="phero">\n  <div class="wrap">\n    <div class="phero__grid phero__grid--solo">\n'
        '      <div class="phero__card navy-card" style="--i:0">\n'
        '        <span class="kicker">%d answers</span>\n'
        '        <h1 class="phero__title">Frequently asked questions</h1>\n'
        '        <p class="phero__lede">Straight answers on stitching wire, steel wire, wire products, prices, samples, private label, export and quality. If yours is not here, see the <a href="knowledge-centre.html">knowledge centre</a> or ask us.</p>\n'
        '      </div>\n    </div>\n  </div>\n</section>' % count())
    jumps = "".join('<a class="chip" href="#%s">%s</a>' % (k, t) for k, t, _ in CATS)
    b.append('<section class="sect--tight" style="padding-top:0"><div class="wrap"><nav class="chips rv" aria-label="FAQ topics" style="justify-content:center">%s</nav></div></section>' % jumps)
    for i, (key, title, qs) in enumerate(CATS):
        det = "\n".join('<details%s><summary>%s</summary><div class="faq__a">%s</div></details>'
                        % (" open" if j == 0 else "", esc(q), a) for j, (q, a) in enumerate(qs))
        b.append('<section class="sect sect--mid%s" id="%s" data-sect="%s"><div class="wrap"><div class="grid">\n'
                 '  <div class="c-4 rv"><span class="eyebrow">%02d</span><h2 class="d2" style="margin-top:12px">%s</h2></div>\n'
                 '  <div class="c-7 start-6 rv rv-d1"><div class="faq">\n%s\n  </div></div>\n</div></div></section>'
                 % (" sect--paper" if i % 2 else "", key, title.upper()[:24], i + 1, title, det))
    b.append(cta_block(title="Still have a question?", text="Send us your question and our team will get back to you, usually within one working day.",
                       primary=("Ask a question", "enquiry.html")))
    all_q = [qa for _, _, qs in CATS for qa in qs]
    return page(slug="faq.html", title="Stitching Wire and Steel Wire FAQs | Prime Wires",
                desc="Answers on stitching wire grades, gauges and sizes, binding wire, G.I. wire, high carbon wire, nails, ropes, springs, prices, samples, private label, wholesale, export and quality testing.",
                body="\n".join(b), schemas=[breadcrumb(trail), faq_schema(all_q)])
