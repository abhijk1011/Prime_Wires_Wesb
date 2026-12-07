"""Trade landing pages: private label manufacturing, and wholesale supply for
dealers, distributors and retailers. Company facts are those already on the
site. The private label offer (own brand labels, neutral packing) is stated as
the client asked for it; see README "Knowledge centre" for what to confirm."""
from template import (SITE, ORG_ID, WHATSAPP, esc, tbl, ul, breadcrumb, faq_schema, crumbs_html, page,
                      faq_block, cta_block, cards, icon_tiles, steps)

WHY = [
    ("factory", "Our own plant", "Wire drawn from rod, annealed, coated, flattened and spooled at our plant in Vasai."),
    ("test", "Eight tests on every lot", "Thickness, width, tensile, elongation, coating weight, adhesion, bend and winding."),
    ("ruler", "Traceable reels", "Results kept against every reel number, so a complaint can be traced and settled."),
    ("check", "ISO 9001:2015 certified", "A documented quality system, with a mill test certificate on request."),
    ("spool", "Three ranges, one source", "Stitching wire, steel wire and wire products from one manufacturer."),
    ("gear", "Since 1998", "More than 25 years of making wire, with 50+ skilled employees."),
    ("truck", "Across India", "Supplied across India, with delivery planned around your stock."),
    ("ship", "Export ready", "Exported to Europe, Africa and Asia, with sea worthy packing and documents."),
]

PAGES = []

PAGES.append(dict(
    slug="private-label-wire-manufacturing.html",
    title="Private Label and White Label Wire Manufacturer, India",
    desc="Sell stitching wire, binding wire, G.I. wire, nails, ropes and springs under your own brand. Private label and white label wire manufacturing in India, with tested, traceable reels and export packing.",
    crumb="Private label",
    kicker="Private label manufacturing",
    h1="Your brand. Our wire.",
    lede="Private label and white label manufacturing for distributors, packaging suppliers, importers and brands. We draw, coat, test and pack the wire at our own plant in Vasai, and it goes to market under your name.",
    img="home-wire-products.webp", img_alt="Prime Wires wire products range",
    service="Private label wire manufacturing",
    intro_h="What private label means here",
    intro=("<p>You choose the products, sizes and packs. We make them to an agreed specification, label and pack them with your brand, and dispatch to you or to your customers. "
           "Your customers buy from you. You get a manufacturer's quality control, test records and traceability behind your own name.</p>"
           "<p>White label usually means a standard product with your brand on it. Private label can go further, to your own specification and packs. We do both.</p>"),
    who_h="Who it is for",
    who=[("truck", "Distributors and dealers", "Build a brand your customers ask for by name, instead of a mill's."),
         ("box", "Packaging suppliers", "Add stitching wire to the board, tape and strapping you already sell."),
         ("ship", "Importers and overseas brands", "Source tested wire from India, packed and labelled for your market."),
         ("gear", "Machine sellers", "Supply wire matched to the stitching machines you sell and service."),
         ("book", "Printing supply houses", "Book stitching wire on 2 kg spools under your label."),
         ("warehouse", "Hardware and building suppliers", "Binding wire, G.I. wire and nails in your packs.")],
    what_h="What we can make under your brand",
    what=tbl("Products available for private label", ["Range", "Products", "Packs"],
             [["Stitching wire", "G.I., rust resistant, Power G.I., copper coated, stainless steel, pure brass and pure copper; book stitching wire; staple pin wire", "Spools from 2 to 25 kg; book wire spools from 1 kg and coils"],
              ["Steel wire", "H.B., H.H.B., annealed, binding, baling, high carbon and G.I. wire", "Coils and bundles to your weight"],
              ["Wire products", "Wire nails, wire ropes, springs and wire forms", "To your type, size and quantity"]], wrap=True),
    custom_h="What you can specify",
    custom=ul(["<strong>Your brand</strong> on the spool label and the carton, printed from your artwork",
               "<strong>Neutral packing</strong>, with no manufacturer branding, if you prefer",
               "<strong>Grade and size</strong>, matched to your customers' machines",
               "<strong>Spool weight and core</strong>, carton count and pallet pattern",
               "<strong>Packing</strong> for storage or sea freight, including VCI film for steel grades",
               "<strong>Documents</strong>: mill test certificates against reel numbers, on request"]),
    steps_h="How it works",
    steps=[("phone", "Tell us what you need", "Products, sizes, packs, monthly volumes and your market."),
           ("spool", "Approve samples", "Sample spools or coils to test on real machines."),
           ("ruler", "Agree the specification", "A written spec sheet, label artwork and packing."),
           ("box", "Trial lot", "A first production lot under your brand."),
           ("test", "Regular production", "Every lot tested, results kept against reel numbers."),
           ("truck", "Dispatch", "To you or your customers, in India or for export.")],
    body_h="Why the manufacturer behind your label matters",
    body=("<p>When wire carries your name, every reel that breaks or rusts is your complaint to answer. Much of the stitching wire sold in India is bought ready made and simply rewound and rebranded, by people who cannot trace a fault or change a specification.</p>"
          "<p>We start from wire rod and do every step ourselves. Each lot is tested and the results are kept against the reel number, so if one of your customers has a problem, we can trace that reel back through production and tell you why. That is the difference between a supplier and a manufacturing partner.</p>"),
    faqs=[
        ("Do you offer private label or white label stitching wire?", "<p>Yes. Prime Wires manufactures stitching wire, steel wire and wire products that buyers sell under their own brand, with their label on the spool and carton, or in neutral packing. Tell us the products, sizes and volumes, and send your artwork.</p>"),
        ("What is the difference between private label and white label?", "<p>White label usually means a manufacturer's standard product sold under the buyer's brand. Private label can also cover the buyer's own specification, packs and packaging. We do both.</p>"),
        ("What is the minimum order for private label wire?", "<p>It depends on the product, the pack and the label. Regular supply is quoted by the lot. Tell us the products and your expected monthly volume and we will quote.</p>"),
        ("Can you match the wire my customers use now?", "<p>Yes. Send us a sample or the size in millimetres and the machines your customers run, and we will match it and send sample spools for approval.</p>"),
        ("Do you supply private label wire for export?", "<p>Yes. We export to Europe, Africa and Asia, with sea worthy packing, mill test certificates and a certificate of origin on request.</p>"),
        ("Can I private label wire nails, ropes and springs?", "<p>Yes. Wire nails, wire ropes, springs and wire forms are made to your type, size and quantity, and can be packed and labelled for your brand.</p>"),
    ],
    related=["how-to-choose-a-wire-supplier.html", "importing-wire-from-india.html", "dealers-guide-to-selling-stitching-wire.html"],
    cta=dict(title="Start your private label range", text="Tell us the products, sizes, packs and monthly volumes, and where you sell. We will send a quotation and sample spools.", primary=("Send a private label enquiry", "enquiry.html?intent=private-label")),
))

PAGES.append(dict(
    slug="wholesale-wire-supply.html",
    title="Wholesale Wire Supplier for Dealers | Prime Wires",
    desc="Wholesale supply of stitching wire, binding wire, G.I. wire, wire nails and more for dealers, distributors, wholesalers and retailers, direct from the manufacturer in Vasai, Maharashtra, India.",
    crumb="Dealers and wholesale",
    kicker="Wholesale and trade supply",
    h1="Wire for dealers, distributors and retailers",
    lede="Buy direct from the manufacturer. Stitching wire, steel wire and wire products, made and tested at our own plant in Vasai, in the packs your customers buy, for resale across India and abroad.",
    img="home-products.webp", img_alt="Prime Wires stitching wire, steel wire and wire products",
    service="Wholesale wire supply",
    intro_h="Direct from the manufacturer",
    intro=("<p>Buying from the plant that makes the wire means steadier quality, reels you can trace, and one source for three product ranges. "
           "Whether you run a packaging trade counter, a hardware store, a printing supply business or an import house, we supply in the packs that sell.</p>"),
    who_h="Who we supply",
    who=[("box", "Packaging material traders", "Stitching wire for corrugated box makers."),
         ("book", "Printing and stationery suppliers", "Book stitching wire for printers and notebook makers."),
         ("warehouse", "Hardware and building material dealers", "Binding wire, G.I. wire and wire nails."),
         ("gear", "Industrial distributors", "H.B., H.H.B., annealed and high carbon wire."),
         ("ship", "Importers and exporters", "Export packed wire with full documents."),
         ("coin", "Retailers", "Small packs that move off the shelf.")],
    what_h="What sells, and in which packs",
    what=tbl("Products and resale packs", ["Product", "Your customers", "Packs"],
             [["G.I., rust resistant and Power G.I. stitching wire", "Corrugated box makers", "15 and 25 kg reels for automatic stitchers; 2 and 5 kg for manual"],
              ["Pure brass and copper stitching wire", "Exporters, pharma and food packers", "2, 5, 15 kg; brass also 25 kg"],
              ["Book stitching wire", "Printers, binderies, notebook makers", "2 kg spools, 12 per carton; 1.6 kg coils, 18 per carton"],
              ["Binding wire", "Builders and contractors", "Coils and bundles"],
              ["G.I. wire", "Fencing, netting, electrical and general trade", "Coils"],
              ["Wire nails", "Builders, carpenters, furniture and packing case makers", "To order"],
              ["Wire ropes and springs", "Engineering and industrial buyers", "To order"]], wrap=True),
    custom_h="What you get",
    custom=ul(["<strong>Consistent lots</strong>, tested before dispatch, so the reel you sell this month runs like last month's",
               "<strong>Reel traceability</strong>, so a customer complaint can be traced to its test record",
               "<strong>Resale packs</strong> sized for your counter and your customers' machines",
               "<strong>One supplier</strong> for stitching wire, steel wire and wire products",
               "<strong>Technical backup</strong> for your customers: gauge, grade and machine advice",
               "<strong>Your own brand</strong>, if you want it: see <a href=\"private-label-wire-manufacturing.html\">private label</a>"]),
    steps_h="How to start",
    steps=[("phone", "Tell us about your business", "Location, products you sell, monthly volumes."),
           ("coin", "Get trade prices", "Quoted by product, pack and volume."),
           ("spool", "Try samples", "Spools and coils to show your customers."),
           ("truck", "Regular supply", "Planned around your stock and your season.")],
    body_h="Selling on value, not on price",
    body=("<p>Your customers compare price per kilogram. Show them cost per pin instead. Our free <a href=\"cost-per-pin.html\">cost per pin calculator</a>, <a href=\"machine-compatibility.html\">machine finder</a> and <a href=\"knowledge-centre.html\">guides</a> are there for you to use with your customers, so you sell the right grade for each job and keep the customer.</p>"
          "<p>Read our <a href=\"dealers-guide-to-selling-stitching-wire.html\">guide for dealers</a> on what to stock and how to store it.</p>"),
    faqs=[
        ("Do you sell stitching wire wholesale?", "<p>Yes. Prime Wires supplies stitching wire, steel wire and wire products wholesale to dealers, distributors, wholesalers and retailers in India and abroad, direct from its plant in Vasai, Maharashtra.</p>"),
        ("How do I become a distributor or dealer?", "<p>Send us your location, the products you sell and your expected monthly volumes through the enquiry form or on WhatsApp. We will send trade prices and samples.</p>"),
        ("Do you supply small retailers?", "<p>Yes. Tell us the products and packs you need. Book stitching wire on 2 kg spools and small spools of stitching wire are common retail packs.</p>"),
        ("Do you deliver across India?", "<p>Yes. Prime Wires supplies customers across India, and exports to Europe, Africa and Asia.</p>"),
        ("Can I buy different products in one order?", "<p>Yes. We make stitching wire, steel wire and wire products, so one order can cover several lines.</p>"),
        ("Can I sell your wire under my own brand?", "<p>Yes. See our private label manufacturing page, or tell us in your enquiry.</p>"),
    ],
    related=["dealers-guide-to-selling-stitching-wire.html", "stitching-wire-price-guide.html", "how-to-store-stitching-wire.html"],
    cta=dict(title="Get trade prices", text="Tell us where you are, what you sell and your monthly volumes. We usually reply within one working day.", primary=("Send a dealer enquiry", "enquiry.html?intent=dealer")),
))


def render(lp, card_for):
    trail = [("Home", "index.html"), (lp["crumb"], None)]
    b = [crumbs_html(trail)]
    b.append(
        '<section class="phero">\n  <div class="wrap">\n    <div class="phero__grid">\n'
        '      <div class="phero__card navy-card" style="--i:0">\n'
        '        <span class="kicker">%s</span>\n'
        '        <h1 class="phero__title">%s</h1>\n'
        '        <p class="phero__lede">%s</p>\n'
        '        <div class="flexrow"><a class="btn btn--solid btn--lg" href="%s">%s</a>'
        '<a class="btn btn--ghost btn--lg" href="%s" target="_blank" rel="noopener">WhatsApp us</a></div>\n'
        '      </div>\n'
        '      <figure class="phero__media" style="--i:1"><img src="assets/img/%s" alt="%s"></figure>\n'
        '    </div>\n  </div>\n</section>'
        % (lp["kicker"], lp["h1"], lp["lede"], lp["cta"]["primary"][1], lp["cta"]["primary"][0], WHATSAPP, lp["img"], esc(lp["img_alt"])))
    b.append('<section class="sect sect--mid" data-sect="OVERVIEW"><div class="wrap"><div class="grid">\n'
             '  <div class="c-4 rv"><span class="eyebrow">Overview</span><h2 class="d2" style="margin-top:12px">%s</h2></div>\n'
             '  <div class="c-7 start-6 rv rv-d1 prose">%s</div>\n</div></div></section>' % (lp["intro_h"], lp["intro"]))
    b.append('<section class="sect sect--mid sect--paper" data-sect="WHO"><div class="wrap">\n'
             '  <span class="eyebrow">For</span><h2 class="d2" style="margin-top:12px">%s</h2>\n  %s\n</div></section>' % (lp["who_h"], icon_tiles(lp["who"], three=True)))
    b.append('<section class="sect sect--mid" data-sect="PRODUCTS"><div class="wrap">\n'
             '  <div class="grid"><div class="c-8 rv"><span class="eyebrow">Range</span><h2 class="d2" style="margin-top:12px">%s</h2></div></div>\n'
             '  <div class="rv prose prose--wide" style="margin-top:32px">%s</div>\n'
             '  <div class="grid" style="margin-top:48px"><div class="c-4 rv"><h3 class="d3">%s</h3></div><div class="c-7 start-6 rv rv-d1 prose">%s</div></div>\n'
             '</div></section>' % (lp["what_h"], lp["what"], lp["custom_h"], lp["custom"]))
    b.append('<section class="sect sect--mid sect--paper" data-sect="PROCESS"><div class="wrap">\n'
             '  <span class="eyebrow">Process</span><h2 class="d2" style="margin-top:12px">%s</h2>\n  %s\n</div></section>' % (lp["steps_h"], steps(lp["steps"])))
    b.append('<section class="sect sect--mid" data-sect="WHY"><div class="wrap"><div class="grid">\n'
             '  <div class="c-4 rv"><span class="eyebrow">Why Prime Wires</span><h2 class="d2" style="margin-top:12px">%s</h2></div>\n'
             '  <div class="c-7 start-6 rv rv-d1 prose">%s</div>\n</div>\n  %s\n</div></section>' % (lp["body_h"], lp["body"], icon_tiles(WHY)))
    b.append(faq_block(lp["faqs"]))
    b.append('<section class="sect sect--mid" data-sect="RELATED"><div class="wrap">\n'
             '  <span class="eyebrow">Read next</span>\n'
             '  <h2 class="d2" style="margin-top:12px;margin-bottom:32px">Guides for buyers</h2>\n  %s\n</div></section>' % cards([card_for(s) for s in lp["related"]]))
    b.append(cta_block(**lp["cta"]))
    service = {
        "@context": "https://schema.org", "@type": "Service",
        "name": lp["service"], "serviceType": lp["service"], "url": SITE + lp["slug"],
        "description": lp["desc"], "provider": {"@type": "Organization", "@id": ORG_ID, "name": "Prime Wires"},
        "areaServed": [{"@type": "Country", "name": "India"}, {"@type": "Place", "name": "Europe"},
                       {"@type": "Place", "name": "Africa"}, {"@type": "Place", "name": "Asia"}],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Product ranges", "itemListElement": [
            {"@type": "OfferCatalog", "name": "Stitching wires", "url": SITE + "stitching-wires.html"},
            {"@type": "OfferCatalog", "name": "Steel wires", "url": SITE + "steel-wires.html"},
            {"@type": "OfferCatalog", "name": "Wire products", "url": SITE + "wire-products.html"}]},
    }
    return page(slug=lp["slug"], title=lp["title"], desc=lp["desc"], body="\n".join(b),
                schemas=[breadcrumb(trail), service, faq_schema(lp["faqs"])], image="assets/img/" + lp["img"])
