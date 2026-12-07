"""Buying, sourcing and supplier guides, written for purchase managers,
distributors, importers and brands. Company facts are the ones already on the
site: own plant in Vasai since 1998, 50+ employees, ISO 9001:2015, eight tests
per lot, reel traceability, export to Europe, Africa and Asia."""
from template import tbl, ul, ol
from data_common import prods, side, CALC, SAMPLE, QUOTE

ARTICLES = []


def A(**kw):
    kw.setdefault("schema_type", "Article")
    ARTICLES.append(kw)


# ------------------------------------------------------------------ price
A(
    slug="stitching-wire-price-guide.html", group="buyers", kicker="Buying guide",
    title="Stitching Wire Price per kg in India: What Decides It | Prime Wires",
    h1="What decides the price of stitching wire and steel wire",
    crumb="Price guide",
    desc="What sets the price of stitching wire, G.I. wire and steel wire per kg in India: metal markets, coating, size, packing and quantity. Relative cost of every grade, and why buyers should compare cost per pin.",
    card="Metal, coating, size, packing and quantity: what moves the price per kilogram, and why cost per pin is the number to compare.",
    lede="Wire prices move every month with steel, zinc and copper. But two quotes at the same price per kilogram can cost you very different amounts per carton. Here is what sits behind the number, and how to compare quotes fairly.",
    short="<p>The price of wire is set mainly by the <strong>metal</strong> (steel wire rod, zinc, copper and brass, all of which follow commodity markets), then by the <strong>process</strong> (finer sizes need more drawing), the <strong>coating weight</strong>, the <strong>spool and packing</strong>, and the <strong>quantity</strong>. Relative to G.I. stitching wire, rust resistant costs about 1.1×, copper coated 1.25×, Power G.I. 1.3×, pure brass 13× and pure copper 14.5× per kilogram. Compare quotes on cost per pin, on the same terms, not on price per kilogram alone.</p>",
    side=CALC,
    about=["Stitching wire price", "Steel wire price", "Wire procurement", "Cost per pin"],
    keywords=["stitching wire price per kg", "GI wire price in India", "brass stitching wire price", "binding wire price per kg", "wire price factors"],
    sections=[
        dict(h="What goes into the price", wide=True, html=
             tbl("What moves the price of wire", ["Factor", "Effect on price"],
                 [["Base metal", "The largest part. Steel wire rod, zinc, copper and brass prices follow commodity markets and move month to month."],
                  ["Grade and coating", "More zinc costs more. Solid brass and copper cost many times more than steel."],
                  ["Size", "Finer wire needs more drawing passes and runs slower, so it costs more per kilogram to make."],
                  ["Shape", "Flat stitching wire needs a flattening step after drawing and coating."],
                  ["Spool and packing", "Small spools, plastic spools, VCI wrapping and export pallets all add cost per kilogram."],
                  ["Quantity and regularity", "Regular monthly lots are cheaper to plan and make than one off small orders."],
                  ["Freight and terms", "Delivery distance, payment terms and taxes change the landed cost."]], wrap=True, left=True)),
        dict(h="Relative cost by grade", wide=True, html=
             "<p>We publish relative costs rather than prices, because prices move with the metal markets. These are per kilogram against G.I. stitching wire:</p>"
             + tbl("Relative cost of stitching wire grades", ["Grade", "Relative cost per kg", "What you pay for"],
                   [["G.I.", "Baseline", "Mild steel with 8 to 12 g/m² zinc"], ["Rust resistant", "1.1×", "Three to four times the zinc"],
                    ["Copper coated", "1.25×", "A copper finish on a steel core"], ["Power G.I.", "1.3×", "The heaviest zinc coating, 75 to 80 g/m²"],
                    ["Pure brass", "13×", "Solid copper and zinc alloy; cannot rust"], ["Pure copper", "14.5×", "Solid electrolytic copper; cannot rust"],
                    ["Stainless steel", "On request", "Solid stainless steel"]], wrap=True)
             + "<p class=\"note\">Per stitch, brass and copper cost slightly more again than these ratios, because they are denser and give fewer metres per kilogram.</p>"),
        dict(h="Compare cost per pin, not per kilogram", html=
             "<p>You buy wire by the kilogram but you use it by the millimetre. Two things make a cheap kilogram expensive:</p>"
             "<h3>Wire at the heavy end of tolerance</h3>"
             "<p>Take 14×25 stitching wire, 2.00 by 0.55 mm. A wire made at the top of a ± 0.05 mm width and ± 0.02 mm thickness tolerance, 2.05 by 0.57 mm, carries about <strong>6% more metal per metre</strong>. You get about 6% fewer pins from every kilogram. A supplier 5% cheaper per kilogram who runs heavy costs you more per pin.</p>"
             "<h3>Short weight</h3>"
             "<p>A 25 kg reel that holds 24.2 kg of wire costs 3.3% more per kilogram than its invoice says. Weigh a few reels from every delivery.</p>"
             "<p>The <a href=\"cost-per-pin.html\">cost per pin calculator</a> turns price per kilogram into cost per pin for any size and grade. The <a href=\"stitching-wire-size-chart.html\">size chart</a> shows metres and pins per kilogram.</p>"),
        dict(h="Why prices change", html=
             "<p>Steel wire rod, zinc and copper are traded commodities. When they move, wire prices follow, usually within weeks. Brass and copper stitching wire move the most, because metal is almost all of their cost.</p>"
             "<p>When you compare quotes, check the validity date, and ask how the supplier handles a large move in metal prices during a running order. For regular monthly supply, a clear agreement on this avoids surprises on both sides.</p>"),
        dict(h="How to get comparable quotes", html=
             "<p>Send every supplier the same request, with:</p>"
             + ol(["Product and grade", "Size in millimetres, not only a gauge name", "Spool weight and core size, or coil weight", "Monthly quantity and how often you order",
                   "Delivery location", "Packing needs: standard, VCI, export pallets", "Whether you need a mill test certificate with each lot", "Your payment terms"])
             + "<p>Then check that each quote states the same basis: whether GST, freight and packing are included or extra. Comparing quotes on different terms is the most common buying mistake.</p>"),
        dict(h="Five ways to lower your wire cost", html=
             ul(["<strong>Use the lightest gauge that holds.</strong> See <a href=\"how-to-choose-stitching-wire-gauge.html\">how to choose gauge</a>.",
                 "<strong>Match the grade to the storage.</strong> Power G.I. for a dry local carton is money wasted; G.I. for an export carton is a claim waiting to happen.",
                 "<strong>Use the largest spool your machine takes.</strong> Fewer changeovers, less end waste, lower packing cost per kilogram.",
                 "<strong>Order regularly.</strong> Planned monthly lots cost less to make than rush orders.",
                 "<strong>Store wire properly</strong> so none of it is lost to rust. See <a href=\"how-to-store-stitching-wire.html\">how to store stitching wire</a>."])),
    ],
    faqs=[
        ("What is the price of stitching wire per kg in India?", "<p>It moves every month with steel, zinc and copper prices, and depends on the grade, size, spool and quantity. Relative to G.I. stitching wire, rust resistant costs about 1.1×, Power G.I. 1.3×, pure brass 13× and pure copper 14.5× per kilogram. Send Prime Wires your grade, size and monthly quantity for a current price; we usually reply within one working day.</p>"),
        ("Why is brass stitching wire so expensive?", "<p>Brass is a copper and zinc alloy, and copper costs many times more than steel. Brass stitching wire costs about 13 times as much as G.I. per kilogram. Per carton the difference is much smaller: about ₹3.43 on a typical eight stitch carton.</p>"),
        ("Why does finer wire cost more per kilogram?", "<p>Finer wire is drawn through more dies and runs more slowly, so each kilogram takes more machine time and more energy to make.</p>"),
        ("How should I compare stitching wire quotes?", "<p>On cost per pin, on the same terms. Send every supplier the same specification in millimetres, check whether GST, freight and packing are included, and weigh a few reels from each delivery. A cheap kilogram of heavy or short weight wire can cost more per pin.</p>"),
    ],
    related=["how-to-choose-a-wire-supplier.html", "stitching-wire-size-chart.html", "gi-vs-brass-stitching-wire.html"],
    cta={"title": "Get a current price", "text": "Tell us the product, size, spool and monthly quantity. We usually reply within one working day with a price, and a sample on request."},
)

# ------------------------------------------------------------------ supplier checklist
A(
    slug="how-to-choose-a-wire-supplier.html", group="buyers", kicker="Buying guide",
    title="How to Choose a Wire Manufacturer: Buyer's Checklist",
    h1="How to choose a wire manufacturer: a checklist for buyers",
    crumb="Choosing a supplier",
    desc="A buyer's checklist for choosing a stitching wire, steel wire or wire products manufacturer in India: manufacturer or rewinder, testing, traceability, consistency, packing, delivery and a supplier scorecard.",
    card="Manufacturer or rewinder, testing, traceability, consistency and delivery: the questions to ask before you place a regular order.",
    lede="Wire looks like a commodity until a bad lot stops your line. The supplier you choose decides how often that happens and how fast it gets fixed. These are the questions that separate a manufacturer from a middleman.",
    short="<p>Choose a supplier that <strong>makes the wire itself</strong> rather than rewinding someone else's, <strong>tests every lot</strong> and keeps results against reel numbers, holds <strong>tight tolerances from reel to reel</strong>, supplies the <strong>spool and packing your machines need</strong>, delivers on time, and gives honest technical advice. Visit the plant if you can, trial a sample spool on your own machine, and score each supplier on the same checklist.</p>",
    side=side("Visit us", "Book a plant visit", "See wire drawn, coated, flattened, tested and spooled at our plant in Vasai, about ninety minutes from Mumbai.", "enquiry.html", "Book a visit"),
    img="plant-drawing-floor.jpg", img_alt="Wire drawing machines and palletised wire coils on a manufacturing floor", img_cap="Wire drawing",
    about=["Supplier selection", "Wire manufacturer", "Procurement checklist", "Stitching wire manufacturer India"],
    keywords=["stitching wire manufacturer in India", "how to choose wire supplier", "steel wire supplier checklist", "reliable wire manufacturer", "wire supplier audit"],
    sections=[
        dict(h="Manufacturer, trader or rewinder", wide=True, html=
             "<p>Three kinds of business sell wire, and they are not the same:</p>"
             + tbl("Types of wire supplier", ["Supplier", "What they do", "What it means for you"],
                   [["Manufacturer", "Draws wire from rod, anneals, coats, flattens, tests and spools it", "Can control quality, trace a fault to its cause and change the specification"],
                    ["Rewinder", "Buys wire ready made and rewinds it onto their own spools and labels", "Can only pass on another mill's paperwork; problems are hard to trace"],
                    ["Trader", "Buys and resells finished wire from one or more mills", "Useful for small or mixed needs; quality depends on whoever made it"]], wrap=True)
             + "<p>Much of the stitching wire sold in India is bought ready made and simply rewound and rebranded. Ask directly: which steps do you do yourselves?</p>"),
        dict(h="Twelve questions to ask", html=
             ol(["Do you draw the wire from rod yourselves, or buy it ready made?", "Which steps happen at your plant: drawing, annealing, coating, flattening, spooling?",
                 "Which tests do you run, and how often: per reel or per lot?", "Will you send a mill test certificate with measured results against reel numbers?",
                 "What are your thickness and width tolerances?", "What coating weight do you guarantee for each grade, and how is it tested?",
                 "Which machines does your wire run on today?", "Can you supply my spool weight and core size?",
                 "How do you pack for storage or for export?", "What is your usual delivery time for my monthly quantity?",
                 "If a reel fails on my machine, what happens next?", "Can I visit the plant?"])),
        dict(h="What to look for on a plant visit", html=
             ul(["Wire drawing machines in use, with wire rod in stock: proof the wire is made here", "An annealing and a coating line, if they sell galvanised or coated grades",
                 "Flattening and spooling in progress", "A testing area with a micrometer, a universal testing machine and records", "Reel labels that carry reel numbers",
                 "Finished stock stored off the floor, wrapped and dry"])
             + "<p>A manufacturer is usually glad to show you round. Reluctance to allow a visit is a signal in itself.</p>"),
        dict(h="Check the paperwork", html=
             ul(["<strong>Company and tax registration</strong>, matching the name on the invoice", "<strong>ISO 9001 certificate</strong>, if claimed: check the certification body and validity date printed on it",
                 "<strong>A sample mill test certificate</strong> with measured results, not just the specification", "<strong>A specification sheet</strong> for each product you will buy"])
             + "<p>See <a href=\"stitching-wire-quality-tests.html\">the mill test certificate and eight tests to ask for</a>.</p>"),
        dict(h="A supplier scorecard", wide=True, html=
             "<p>Score each supplier from 1 to 5 on the same criteria, weighted for what matters to your plant:</p>"
             + tbl("Wire supplier scorecard", ["Criterion", "Weight", "What good looks like"],
                   [["Makes the wire itself", "High", "Draws, coats and tests at its own plant"], ["Consistency", "High", "Size within tolerance from reel to reel and lot to lot"],
                    ["Testing and traceability", "High", "Measured results against reel numbers, on request"], ["Performance on your machine", "High", "Sample spool runs clean across shifts"],
                    ["Delivery", "Medium", "On time, with stock planned around your needs"], ["Packing", "Medium", "Your spool, core and packing, dry on arrival"],
                    ["Technical support", "Medium", "Honest advice on grade and gauge, quick answers"], ["Cost per pin", "Medium", "Compared on the same terms, not price per kg alone"],
                    ["Range", "Low", "Can supply related products from one source"]], wrap=True)),
        dict(h="How Prime Wires answers these", html=
             ul(["Our own plant in Vasai, Palghar, Maharashtra, making wire since 1998", "We start from wire rod and do every step ourselves: drawing, annealing, coating, flattening, spooling and testing",
                 "Eight tests on every lot, with results kept against the reel number; mill test certificate on request", "ISO 9001:2015 certified",
                 "50+ skilled employees", "Three ranges from one supplier: steel wires, stitching wires and wire products",
                 "Supplied across India and exported to Europe, Africa and Asia", "Plant visits welcome, about ninety minutes from Mumbai"])
             + "<p>And honest advice: if your cartons will sit in a humid port for months, we will tell you plain G.I. wire is not the right choice, even if it is the cheaper sale.</p>"),
    ],
    faqs=[
        ("How do I find a reliable stitching wire manufacturer in India?", "<p>Look for a company that draws, coats and tests the wire at its own plant, tests every lot and keeps results against reel numbers, and will let you visit. Trial a sample spool on your own machine before a regular order. Prime Wires Pvt. Ltd. makes stitching wire, steel wire and wire products at its own plant in Vasai, Maharashtra, and has done since 1998.</p>"),
        ("What questions should I ask a wire supplier?", "<p>Ask whether they make the wire or rewind it, which tests they run and how often, whether they issue mill test certificates against reel numbers, what tolerances they hold, which machines their wire runs on, what spools and packing they supply, their delivery time, and whether you can visit the plant.</p>"),
        ("What is the difference between a wire manufacturer and a rewinder?", "<p>A manufacturer draws the wire from rod and coats, flattens, tests and spools it. A rewinder buys finished wire and rewinds it onto its own spools under its own label. A rewinder cannot trace a fault to its cause or change the specification.</p>"),
        ("How do I check a supplier's ISO 9001 certificate?", "<p>Ask for a copy, then check the certification body and validity date printed on it. Most certification bodies let you confirm a certificate on their website or by email.</p>"),
    ],
    related=["switching-stitching-wire-supplier.html", "stitching-wire-quality-tests.html", "stitching-wire-price-guide.html"],
    cta={"title": "Put us on your supplier list", "text": "Send us your specification and monthly quantity. We will send a price, a sample spool to trial, and a time to visit the plant if you would like to."},
)

# ------------------------------------------------------------------ switching supplier
A(
    slug="switching-stitching-wire-supplier.html", group="buyers", kicker="Buying guide",
    title="Switching Stitching Wire Supplier, Step by Step | Prime Wires",
    h1="How to switch your stitching wire supplier without stopping production",
    crumb="Switching supplier",
    desc="A step by step plan to change stitching wire or steel wire supplier safely: match the size, trial a sample spool, measure the results, run a trial lot, agree a specification sheet and keep safety stock.",
    card="A six step trial plan to replace a supplier without downtime, with a scorecard and a specification sheet to agree.",
    lede="Most buyers who want a new wire supplier have a reason: breaks, late deliveries, short weight, rust complaints. The risk is that the switch causes the very downtime it was meant to stop. A staged trial removes that risk.",
    short="<p>Switch in stages. <strong>Match the size</strong> in millimetres and the spool and core. <strong>Trial a sample spool</strong> on one machine across several shifts. <strong>Measure</strong> breaks, jams, clinch quality and pins per kilogram against your current wire. Place a <strong>trial lot</strong> with a mill test certificate. <strong>Run both suppliers side by side</strong> for a cycle, then change over fully against a written <strong>specification sheet</strong>, keeping some old stock in reserve.</p>",
    side=SAMPLE,
    about=["Changing suppliers", "Supplier trial", "Stitching wire procurement"],
    keywords=["change stitching wire supplier", "new wire supplier trial", "replace wire supplier", "alternative stitching wire supplier"],
    sections=[
        dict(h="Signs it is time to switch", html=
             ul(["Wire breaks or jams more often than it used to, and the machine checks out", "One lot runs well and the next does not", "Reels weigh less than their labels",
                 "Rust complaints from your customers", "Deliveries arrive late or part shipped", "No test certificates, or certificates that never change",
                 "No answer when something goes wrong"])),
        dict(h="Before you start", html=
             "<p>Gather what a new supplier needs to match your current wire exactly:</p>"
             + ul(["The size in millimetres: measure width and thickness with a micrometer, or send a short piece", "The grade and, for galvanised wire, the coating weight if known",
                   "Spool weight and core size, and the machine each spool goes on", "Monthly consumption per size", "The problems you have now, with reel numbers if you have them"])),
        dict(h="The six step plan", html=
             ol(["<strong>Match.</strong> Agree the size in millimetres, grade, spool and core with the new supplier.",
                 "<strong>Sample.</strong> Run a sample spool on one machine, across several shifts and operators.",
                 "<strong>Measure.</strong> Record breaks, jams, clinch quality and stitches per reel against your current wire. Weigh the spool before and after.",
                 "<strong>Trial lot.</strong> Order a part of one month's volume, with a mill test certificate against reel numbers.",
                 "<strong>Run in parallel.</strong> Use both suppliers for one ordering cycle on different machines or shifts.",
                 "<strong>Change over.</strong> Move fully once the results hold, against a written specification sheet. Keep some old stock in reserve for the first weeks."])),
        dict(h="Trial scorecard", wide=True, html=
             tbl("What to record during a stitching wire trial", ["Measure", "How", "Compare with"],
                 [["Breaks and jams per reel", "Operator log per shift", "Your current wire on the same machine"], ["Clinch quality", "Inspect stitched samples each shift", "Your quality standard"],
                  ["Thickness and width", "Micrometer, five points", "The agreed size and tolerance"], ["Pins per kilogram", "Count stitches, weigh spool before and after", "The size chart figure for that size"],
                  ["Net reel weight", "Weigh full reel against label", "The invoiced weight"], ["Winding", "Look at both faces of each reel", "Even layers, no crossed turns"]], wrap=True)),
        dict(h="Avoiding downtime", html=
             ul(["<strong>Change one thing at a time.</strong> Do not change supplier, gauge and grade together. If something goes wrong you will not know which caused it.",
                 "<strong>Keep safety stock</strong> of your current wire until the new supply has run cleanly for a full cycle.",
                 "<strong>Tell the operators</strong> what is being trialled and ask them to log every stop.",
                 "<strong>Check the head first.</strong> A worn cutter or former will make any new wire look bad. See <a href=\"why-stitching-wire-breaks.html\">why stitching wire breaks</a>."])),
        dict(h="Agree a specification sheet", wide=True, html=
             "<p>Before full supply, write down what you are buying. It protects both sides.</p>"
             + tbl("Stitching wire specification sheet", ["Item", "Example"],
                   [["Product and grade", "G.I. stitching wire"], ["Size and tolerance", "2.00 × 0.55 mm, ± 0.05 / ± 0.02 mm"], ["Tensile strength", "700 to 900 N/mm²"],
                    ["Coating weight", "8 to 12 g/m²"], ["Spool and core", "25 kg reel, 200 mm core"], ["Label", "Grade, size, net weight, reel number"],
                    ["Packing", "Shrink wrapped and palletised"], ["Documents", "Mill test certificate per lot, against reel numbers"], ["Delivery", "Monthly, to your schedule"]], wrap=True, left=True)),
        dict(h="How we support a switch", html=
             "<p>Send us a short piece of the wire you use now, or its size in millimetres, and we will match it. We send sample spools so you can trial on your own machine before ordering, issue mill test certificates against reel numbers on request, and keep the test record for every reel so any query can be traced. You are welcome to visit the plant before you decide.</p>"),
    ],
    faqs=[
        ("How do I change stitching wire supplier without downtime?", "<p>Match the size and spool, trial a sample spool on one machine, measure the results against your current wire, place a part trial lot, run both suppliers in parallel for one cycle, then change over fully while keeping some old stock in reserve.</p>"),
        ("Can you match the stitching wire I use now?", "<p>Yes. Send Prime Wires a short piece of your current wire or its width and thickness in millimetres, with your machine make and spool size, and we will match it and send a sample spool to trial.</p>"),
        ("How long should a wire supplier trial take?", "<p>Run the sample spool across several shifts, then one ordering cycle of a trial lot in parallel with your current supplier. For most plants that is a few weeks to a month.</p>"),
        ("Do you provide samples for trial?", "<p>Yes. Samples are available as single spools to test on your own machine before you place a regular order.</p>"),
    ],
    related=["how-to-choose-a-wire-supplier.html", "stitching-wire-quality-tests.html", "how-to-choose-stitching-wire-gauge.html"],
    cta={"title": "Start a trial", "text": "Send us your current size, machine and monthly quantity, or post us a short piece of wire. We will match it and send a sample spool.", "primary": ("Request a sample spool", "enquiry.html")},
)

# ------------------------------------------------------------------ importing
A(
    slug="importing-wire-from-india.html", group="buyers", kicker="Export",
    title="Importing Wire from India: Buyer's Guide | Prime Wires",
    h1="Importing stitching wire and steel wire from India",
    crumb="Importing from India",
    desc="A guide for importers and overseas buyers of stitching wire, steel wire and wire products from India: specifying, packing for sea freight, documents, Incoterms, choosing grades for your climate and placing a first order.",
    card="Specification, sea packing, documents, Incoterms and grade choice for buyers outside India.",
    lede="India makes and exports wire for packaging, printing, construction and industry. Buying it well from overseas comes down to a precise specification, packing that survives the voyage, and complete paperwork.",
    short="<p>To import wire from India, send the manufacturer an exact specification in millimetres, with the spool, core and packing you need. Ask for <strong>sea worthy packing</strong>: sealed reels, VCI film for steel grades, pallets and shrink wrap. Agree the <strong>Incoterm</strong>, and check the documents: commercial invoice, packing list, mill test certificate and, if you need it, a certificate of origin. For stitching wire going to humid climates, consider brass, copper or a heavier zinc coating. Prime Wires exports to Europe, Africa and Asia.</p>",
    side=QUOTE,
    about=["Import from India", "Wire exporter India", "Export packing", "Incoterms"],
    keywords=["stitching wire exporter India", "import steel wire from India", "wire manufacturer exporter India", "binding wire exporter", "stitching wire supplier for Africa"],
    sections=[
        dict(h="Specify exactly", html=
             ul(["<strong>Product and grade</strong>, for example pure brass stitching wire, or electro galvanised G.I. wire", "<strong>Size in millimetres</strong>, with tolerance. Gauge names differ between countries.",
                 "<strong>Spool weight and core size</strong> for stitching wire, or coil weight for steel wire", "<strong>Labels</strong>: language, your brand if you are buying private label",
                 "<strong>Quantity per shipment</strong> and how often", "<strong>Destination port</strong> and the Incoterm you buy on",
                 "<strong>Standards</strong> your customers expect, if any"])
             + "<p>For stitching wire, also tell us the stitching machines your customers run. See <a href=\"how-to-choose-stitching-wire-gauge.html\">how to choose gauge</a>.</p>"),
        dict(h="Packing for the voyage", html=
             "<p>Moisture inside a container can rust steel wire before it reaches you. Export packing should keep it dry:</p>"
             + ul(["Reels sealed in polythene", "Anti rust (VCI) film for steel grades where needed; not required for brass or copper", "Palletised, strapped and shrink wrapped",
                   "Reel labels and pallet marks that match the packing list"])
             + "<p>This is how we pack every export order. See <a href=\"stitching-wire-for-export-packaging.html\">stitching wire for export cartons</a> for the same problem on your customers' cartons.</p>"),
        dict(h="Documents", wide=True, html=
             tbl("Export documents for a wire shipment", ["Document", "What it is for"],
                 [["Commercial invoice", "The sale: goods, quantities, prices, terms. Used for customs clearance."], ["Packing list", "What is in each package and pallet, with weights."],
                  ["Mill test certificate", "Measured test results, against reel numbers."], ["Certificate of origin", "Where the goods were made; can reduce import duty under trade agreements. On request."],
                  ["Bill of lading", "Issued by the shipping line; title to the goods for sea freight."]], wrap=True, left=True)
             + "<p class=\"note\">Your customs broker will confirm the tariff classification and any other documents your country requires.</p>"),
        dict(h="Incoterms in brief", wide=True, html=
             "<p>Incoterms set who pays for what and where the risk passes. The common ones for sea freight:</p>"
             + tbl("Common Incoterms for sea freight", ["Term", "Seller arranges", "Risk passes to buyer"],
                   [["EXW (Ex Works)", "Goods ready at the factory", "At the factory"], ["FOB (Free on Board)", "Delivery to the ship at the port of loading, export clearance", "When goods are on board"],
                    ["CFR (Cost and Freight)", "As FOB, plus sea freight to your port", "When goods are on board"], ["CIF (Cost, Insurance and Freight)", "As CFR, plus marine insurance", "When goods are on board"],
                    ["DAP (Delivered at Place)", "Delivery to your named place, not unloaded or import cleared", "At your named place"]], wrap=True)
             + "<p>Tell us the term you buy on and your port, and we will quote on that basis.</p>"),
        dict(h="Grades for your climate", html=
             tbl("Stitching wire grade by destination climate", ["Climate and use", "Suggested grade"],
                 [["Temperate, dry warehousing, quick turnover", "G.I. or rust resistant"], ["Tropical or humid storage", "Rust resistant or Power G.I."],
                  ["Coastal or long storage, export packing", "Pure brass or pure copper"], ["Food and pharma with metal detection", "Stainless steel, ferritic"]])
             + "<p>For round steel wire such as fencing or netting wire, hot dip galvanised G.I. wire with a heavier coating class suits outdoor use. See <a href=\"hot-dip-vs-electro-galvanised-wire.html\">hot dip vs electro galvanised</a>.</p>"),
        dict(h="Your first order", html=
             ol(["Send your specification and target quantity.", "Approve sample spools or coils on your own machines.", "Agree price, Incoterm, payment terms and delivery in a proforma invoice.",
                 "Confirm label and packing details, including any private label artwork.", "Receive the shipment with its documents, and check reels against the packing list and certificate."])
             + "<p>If you plan to sell the wire under your own brand, see <a href=\"private-label-wire-manufacturing.html\">private label manufacturing</a>.</p>"),
    ],
    faqs=[
        ("Do you export stitching wire and steel wire?", "<p>Yes. Prime Wires Pvt. Ltd. exports stitching wire, steel wire and wire products from its plant in Vasai, Maharashtra, to customers in Europe, Africa and Asia.</p>"),
        ("What documents come with an export order?", "<p>A commercial invoice, packing list and mill test certificate, with a certificate of origin on request. Test results are issued against reel numbers so any query can be traced.</p>"),
        ("How is wire packed for export?", "<p>Reels are sealed, wrapped in anti rust (VCI) film where needed, palletised, strapped and shrink wrapped. Brass and copper do not need VCI.</p>"),
        ("Can you quote FOB or CIF?", "<p>Tell us the Incoterm you buy on and your destination port, and we will quote on that basis.</p>"),
        ("Can I import wire under my own brand?", "<p>Yes. We make wire for buyers who sell it under their own brand. Tell us the products, sizes and volumes, and send your label artwork.</p>"),
    ],
    related=["stitching-wire-for-export-packaging.html", "how-to-choose-a-wire-supplier.html", "dealers-guide-to-selling-stitching-wire.html"],
    cta={"title": "Send an export enquiry", "text": "Tell us the product, size, quantity, destination port and Incoterm. We will reply with a quotation and arrange samples."},
)

# ------------------------------------------------------------------ dealers
A(
    slug="dealers-guide-to-selling-stitching-wire.html", group="buyers", kicker="For dealers",
    title="Selling Stitching Wire: A Guide for Dealers | Prime Wires",
    h1="Selling wire: a guide for dealers, traders and distributors",
    crumb="Guide for dealers",
    desc="For dealers, traders and distributors of stitching wire, binding wire, G.I. wire and wire products: who buys, what to stock, pack sizes, seasons, storage, selling on cost per pin and building your own brand.",
    card="Who buys, what to stock, which pack sizes sell, and how to sell on cost per pin, for dealers and distributors.",
    lede="Wire is a repeat purchase. A box maker or a builder who trusts your wire comes back every month. Here is how to build that business: what to stock, how to keep it, and how to sell it.",
    short="<p>Stock what your customers' machines and jobs use: <strong>G.I. stitching wire</strong> in the common sizes on 15 and 25 kg reels for automatic box stitchers and 2 and 5 kg spools for manual heads; <strong>rust resistant</strong> for the monsoon; <strong>brass</strong> for exporters; <strong>book stitching wire</strong> for printers; and <strong>binding wire, G.I. wire and nails</strong> for hardware and building trade. Store it dry, sell it on cost per pin, and buy from a manufacturer whose reels can be traced.</p>",
    side=side("For the trade", "Wholesale supply", "Wire for dealers, distributors and retailers, in resale pack sizes, from one manufacturer.", "wholesale-wire-supply.html", "See wholesale supply"),
    about=["Wire dealers", "Wire distribution", "Stitching wire business", "Wholesale wire"],
    keywords=["stitching wire dealer", "stitching wire distributor", "wire trading business", "binding wire wholesale", "become wire distributor"],
    sections=[
        dict(h="Who buys wire", wide=True, html=
             tbl("Customers for wire, and what they buy", ["Customer", "Products", "Typical packs"],
                 [["Corrugated box makers", "Flat stitching wire: G.I., rust resistant, Power G.I., brass", "15 and 25 kg reels for automatic; 2 and 5 kg spools for manual"],
                  ["Printers, binderies, notebook makers", "Round and narrow flat book stitching wire", "2 kg spools, 12 per carton; 1.6 kg coils, 18 per carton"],
                  ["Builders and contractors", "Binding wire, G.I. wire, wire nails", "Coils and bundles"],
                  ["Recycling yards and farms", "Baling wire", "Coils"],
                  ["Nail, spring, mesh and fastener makers", "H.B., H.H.B., annealed and high carbon wire", "Coils to specification"],
                  ["Packers and exporters", "Brass, copper and stainless stitching wire", "Spools to their machines"]], wrap=True)),
        dict(h="What to stock", html=
             ul(["<strong>Fast movers:</strong> G.I. stitching wire in the sizes local box makers run, on the spools their machines take.",
                 "<strong>Seasonal:</strong> rust resistant stitching wire ahead of the monsoon.",
                 "<strong>Premium:</strong> pure brass for exporters and pharmaceutical packers. Lower volume, higher value per kilogram.",
                 "<strong>Bindery:</strong> book stitching wire on 2 kg spools, the pack printers buy most.",
                 "<strong>Hardware:</strong> binding wire in 16, 18 and 20 SWG, G.I. wire and wire nails."])
             + "<p>Ask your customers which stitching machines they run. The <a href=\"machine-compatibility.html\">machine finder</a> shows the gauge range and spool for the common makes.</p>"),
        dict(h="Keep stock in good condition", html=
             "<p>A dealer's store room is where galvanised wire most often starts to rust, because it sits longer there than anywhere else. Keep reels wrapped, on pallets off the floor, away from outside walls, and sell the oldest stock first. In the monsoon, buy smaller lots more often. See <a href=\"how-to-store-stitching-wire.html\">how to store stitching wire</a>.</p>"),
        dict(h="Sell on cost per pin", html=
             "<p>Customers compare price per kilogram. You win by showing them cost per pin. A box maker who sees that brass adds about ₹3.43 to an export carton, or that a heavy wire from a cheaper source gives 6% fewer pins per kilogram, buys on value, not on price.</p>"
             "<p>Our <a href=\"cost-per-pin.html\">cost per pin calculator</a> is free for you to use with your customers, and the <a href=\"stitching-wire-size-chart.html\">size chart</a> shows pins per kilogram for every size.</p>"),
        dict(h="Choose a manufacturer you can stand behind", html=
             "<p>When a customer complains, you need answers fast. Buy from a manufacturer that tests every lot and keeps the results against reel numbers, so a complaint can be traced and settled. See <a href=\"how-to-choose-a-wire-supplier.html\">how to choose a wire manufacturer</a>.</p>"),
        dict(h="Build your own brand", html=
             "<p>Many distributors sell wire under their own name. It builds loyalty to you rather than to a mill, and lets you change source without changing what your customers ask for. We make wire for <a href=\"private-label-wire-manufacturing.html\">private label</a> buyers in India and abroad.</p>"),
    ],
    faqs=[
        ("Can I become a dealer or distributor for Prime Wires?", "<p>Yes. Prime Wires works with dealers, traders and distributors in India and abroad. Send us your location, the products you sell and your expected monthly volumes through the enquiry form.</p>"),
        ("Which stitching wire sells most?", "<p>G.I. stitching wire is the most used by corrugated box makers in India and the best value choice for cartons kept dry and used within a few weeks. Rust resistant wire sells ahead of the monsoon and brass to exporters.</p>"),
        ("What pack sizes suit resale?", "<p>For stitching wire, 15 and 25 kg reels for automatic box stitchers and 2 and 5 kg spools for manual heads. For book stitching wire, 2 kg spools packed 12 to a carton and 1.6 kg coils packed 18 to a carton.</p>"),
        ("Can I sell your wire under my own brand?", "<p>Yes. We manufacture wire for buyers who sell it under their own brand. See our private label page or send an enquiry with your products and volumes.</p>"),
    ],
    related=["how-to-choose-a-wire-supplier.html", "stitching-wire-price-guide.html", "how-to-store-stitching-wire.html"],
    products=prods("gi", "book", "binding", "nails"),
    cta={"title": "Become a Prime Wires dealer", "text": "Tell us where you are, what you sell and your monthly volumes. We will send trade prices and samples.", "primary": ("Send a dealer enquiry", "enquiry.html")},
)
