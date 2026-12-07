"""Builds the knowledge centre: articles, trade landing pages, FAQ hub and glossary.

    python3 tools/content/build.py

Writes the generated pages to the repo root, rewrites knowledge-centre.html and
faq.html, refreshes the footer and the "Related guides" block on the existing
product pages, regenerates sitemap.xml, and checks every generated page for
dashes in visible text (the site's copy style has none).

Afterwards run tools/llm/build_llm.py to refresh llms.txt, llms-full.txt and
the .md mirrors.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)

from template import (SITE, ORG_ID, TODAY, TODAY_HUMAN, FOOTER, esc, text_of, ld, breadcrumb,  # noqa: E402
                      faq_schema, crumbs_html, page, faq_block, cta_block, cards)
import data_stitching  # noqa: E402
import data_buyers  # noqa: E402
import data_steel  # noqa: E402
import data_faq  # noqa: E402
import data_glossary  # noqa: E402
import data_landing  # noqa: E402

ARTICLES = data_stitching.ARTICLES + data_buyers.ARTICLES + data_steel.ARTICLES
BY_SLUG = {a["slug"]: a for a in ARTICLES}

# The hand-written flagship article, so the hub and related blocks can link it.
EXTERNAL = {
    "gi-vs-brass-stitching-wire.html": {
        "slug": "gi-vs-brass-stitching-wire.html", "group": "stitching", "kicker": "Comparison",
        "h1": "G.I. vs brass stitching wire",
        "card": "Brass costs more per kilogram, but per carton the difference is small. A full cost comparison of the two most used stitching wires.",
    },
}

GROUPS = [
    ("buyers", "For buyers", "Buying, sourcing and supplier guides",
     "For purchase managers, distributors, importers and brands: how wire is priced, how to judge a manufacturer, and how to switch suppliers without stopping production."),
    ("stitching", "Stitching wire", "Stitching wire guides",
     "Grades, sizes, coatings, machines, storage and export for corrugated box makers, printers and binderies."),
    ("steel", "Steel wire", "Steel wire guides",
     "Temper, carbon, coating and gauge for buyers of M.S., G.I., binding, baling and high carbon wire."),
    ("products", "Wire products", "Wire nails, wire ropes and springs",
     "What to specify, and what to send for a quote, when you buy finished wire products."),
    ("reference", "Reference", "Charts and reference",
     "Gauge charts, size tables, standards and definitions to keep open while you work."),
]


def card_for(slug):
    a = BY_SLUG.get(slug) or EXTERNAL.get(slug)
    if not a:
        raise KeyError(slug)
    return {"no": a["kicker"], "title": a["h1"], "txt": a["card"], "href": a["slug"], "link": "Read guide"}


def words(a):
    parts = [a["lede"], a["short"]] + [s["html"] for s in a["sections"]] + [q + " " + x for q, x in a.get("faqs", [])]
    return len(text_of(" ".join(parts)).split())


# ---------------------------------------------------------------- article

def render_article(a):
    mins = max(3, round(words(a) / 200))
    trail = [("Home", "index.html"), ("Knowledge centre", "knowledge-centre.html"), (a["crumb"], None)]
    img = a.get("img")
    hero_media = ""
    if img:
        hero_media = ('<figure class="phero__media phero__media--product phero__media--article" style="--i:1"><img src="assets/img/%s" alt="%s">'
                      '<figcaption class="phero__cap">%s</figcaption></figure>' % (img, esc(a["img_alt"]), a["img_cap"]))
    body = [crumbs_html(trail), "<article>"]
    body.append(
        '<section class="phero">\n  <div class="wrap">\n    <div class="phero__grid%s">\n'
        '      <div class="phero__card navy-card" style="--i:0">\n'
        '        <span class="kicker">%s &middot; %d min read</span>\n'
        '        <h1 class="phero__title">%s</h1>\n'
        '        <p class="phero__lede">%s</p>\n'
        '        <p class="phero__meta">Updated <time datetime="%s">%s</time> &middot; Prime Wires technical team, Vasai</p>\n'
        '      </div>\n      %s\n    </div>\n  </div>\n</section>'
        % ("" if img else " phero__grid--solo", a["kicker"], mins, a["h1"], a["lede"], TODAY, TODAY_HUMAN, hero_media))

    side = a["side"]
    body.append(
        '<!-- Short answer block, kept self contained so search engines and AI assistants can quote it. -->\n'
        '<section class="sect--tight"><div class="wrap"><div class="grid" style="align-items:stretch">\n'
        '  <div class="c-8 rv"><div class="out" style="height:100%%"><span class="eyebrow">In short</span>'
        '<div class="out__short">%s</div></div></div>\n'
        '  <div class="c-4 rv rv-d1"><a class="card" href="%s" style="height:100%%;padding:var(--space-6)">'
        '<span class="card__no">%s</span><h2 class="d3" style="margin-top:12px">%s</h2><p class="card__txt">%s</p>'
        '<span class="card__link">%s</span></a></div>\n'
        '</div></div></section>' % (a["short"], side["href"], side["no"], side["title"], side["txt"], side["link"]))

    if a.get("toc", True) and len(a["sections"]) >= 4:
        toc = "".join('<li><a href="#s%d">%s</a></li>' % (i, s["h"]) for i, s in enumerate(a["sections"], 1))
        body.append('<nav class="sect--tight toc-wrap" aria-label="On this page" style="padding-top:0"><div class="wrap"><div class="toc rv">'
                    '<span class="eyebrow">On this page</span><ol>%s</ol></div></div></nav>' % toc)

    for i, s in enumerate(a["sections"], 1):
        paper = " sect--paper" if i % 2 == 0 else ""
        label = re.sub(r"[^A-Za-z0-9 ]", "", s["h"]).upper()[:28]
        if s.get("wide"):
            body.append(
                '<section class="sect sect--mid%s" id="s%d" data-sect="%s"><div class="wrap">\n'
                '  <div class="grid"><div class="c-8 rv"><span class="eyebrow">%02d</span><h2 class="d2" style="margin-top:12px">%s</h2></div></div>\n'
                '  <div class="rv prose prose--wide" style="margin-top:32px">%s</div>\n'
                '</div></section>' % (paper, i, label, i, s["h"], s["html"]))
        else:
            body.append(
                '<section class="sect sect--mid%s" id="s%d" data-sect="%s"><div class="wrap"><div class="grid">\n'
                '  <div class="c-3 rv"><span class="eyebrow">%02d</span><h2 class="d3" style="margin-top:12px">%s</h2></div>\n'
                '  <div class="c-7 start-5 rv rv-d1 prose">%s</div>\n'
                '</div></div></section>' % (paper, i, label, i, s["h"], s["html"]))

    if a.get("faqs"):
        body.append(faq_block(a["faqs"], paper=len(a["sections"]) % 2 == 1))
    body.append("</article>")

    if a.get("products"):
        body.append('<section class="sect sect--mid" data-sect="PRODUCTS"><div class="wrap">\n'
                    '  <span class="eyebrow">Products in this guide</span>\n'
                    '  <h2 class="d2" style="margin-top:12px;margin-bottom:32px">Made at our plant in Vasai</h2>\n'
                    '  %s\n</div></section>' % cards(a["products"], cols4=len(a["products"]) >= 4))
    rel = [card_for(s) for s in a.get("related", [])]
    if rel:
        body.append('<section class="sect sect--mid sect--paper" data-sect="RELATED"><div class="wrap">\n'
                    '  <span class="eyebrow">Keep reading</span>\n'
                    '  <h2 class="d2" style="margin-top:12px;margin-bottom:32px">Related guides</h2>\n'
                    '  %s\n</div></section>' % cards(rel))
    body.append(cta_block(**a.get("cta", {})))

    schema_article = {
        "@context": "https://schema.org",
        "@type": a.get("schema_type", "TechArticle"),
        "headline": a["h1"],
        "description": a["desc"],
        "image": SITE + "assets/img/" + (img or "plant-quality-lab.jpg"),
        "author": {"@type": "Organization", "@id": ORG_ID, "name": "Prime Wires", "url": SITE},
        "publisher": {"@type": "Organization", "@id": ORG_ID, "name": "Prime Wires",
                      "logo": {"@type": "ImageObject", "url": SITE + "assets/img/primewires-logo.png"}},
        "datePublished": a.get("published", TODAY),
        "dateModified": TODAY,
        "inLanguage": "en-IN",
        "mainEntityOfPage": SITE + a["slug"],
        "articleSection": a["group_label"],
        "wordCount": words(a),
        "about": a["about"],
        "keywords": ", ".join(a.get("keywords", a["about"])),
    }
    schemas = [breadcrumb(trail), schema_article]
    if a.get("faqs"):
        schemas.append(faq_schema(a["faqs"]))
    for extra in a.get("schemas", []):
        schemas.append(extra)
    return page(slug=a["slug"], title=a["title"], desc=a["desc"], body="\n".join(body), schemas=schemas,
                og_type="article", image="assets/img/" + (img or "plant-quality-lab.jpg"),
                extra_head='<meta property="article:published_time" content="%s">\n<meta property="article:modified_time" content="%s">'
                           % (a.get("published", TODAY), TODAY))


# ---------------------------------------------------------------- hub

def render_hub():
    trail = [("Home", "index.html"), ("Knowledge centre", None)]
    body = [crumbs_html(trail)]
    body.append(
        '<section class="phero">\n  <div class="wrap">\n    <div class="phero__grid">\n'
        '      <div class="phero__card navy-card" style="--i:0">\n'
        '        <span class="kicker">Knowledge centre</span>\n'
        '        <h1 class="phero__title">Wire guides, charts and answers</h1>\n'
        '        <p class="phero__lede">Practical guides on stitching wire, steel wire and wire products, written by the people who draw, coat and test the wire at our plant in Vasai. Every figure is stated, and every guide answers the question first.</p>\n'
        '        <div class="flexrow"><a class="btn btn--solid btn--lg" href="faq.html">Browse %d answers</a><a class="btn btn--ghost btn--lg" href="glossary.html">Wire glossary</a></div>\n'
        '      </div>\n'
        '      <figure class="phero__media" style="--i:1"><img src="assets/img/plant-quality-lab.jpg" alt="Wire testing bench with micrometer, tensile testing machine and coil scale"></figure>\n'
        '    </div>\n  </div>\n</section>' % data_faq.count())
    # jump links
    jumps = "".join('<a class="chip" href="#%s">%s</a>' % (g[0], g[1]) for g in GROUPS)
    body.append('<section class="sect--tight" style="padding-top:0"><div class="wrap"><div class="chips rv" style="justify-content:center">%s'
                '<a class="chip" href="faq.html">FAQs</a><a class="chip" href="glossary.html">Glossary</a></div></div></section>' % jumps)
    item_list = []
    for gi, (key, short, heading, intro) in enumerate(GROUPS):
        members = [a for a in ARTICLES if a["group"] == key]
        if key == "stitching":
            members = [EXTERNAL["gi-vs-brass-stitching-wire.html"]] + members
        items = [card_for(a["slug"]) for a in members]
        for a in members:
            item_list.append(a["slug"])
        body.append('<section class="sect sect--mid%s" id="%s" data-sect="%s"><div class="wrap">\n'
                    '  <div class="grid intro"><div class="c-6 rv"><span class="eyebrow">%s</span><h2 class="d2" style="margin-top:12px">%s</h2></div>'
                    '<div class="c-6 rv rv-d1 intro__body"><p class="lede">%s</p></div></div>\n'
                    '  <div style="margin-top:40px">%s</div>\n</div></section>'
                    % (" sect--paper" if gi % 2 else "", key, short.upper(), short, heading, intro, cards(items)))
    body.append(cta_block(title="Have a question we have not answered?",
                          text="Send it to us. Our technical team will reply, and if it is a question other buyers ask too, we will add the answer here.",
                          primary=("Ask a question", "enquiry.html")))
    schemas = [breadcrumb(trail), {
        "@context": "https://schema.org", "@type": "CollectionPage",
        "name": "Prime Wires knowledge centre", "url": SITE + "knowledge-centre.html",
        "description": "Guides, charts and answers on stitching wire, steel wire and wire products.",
        "publisher": {"@id": ORG_ID}, "inLanguage": "en-IN",
        "mainEntity": {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i, "url": SITE + s} for i, s in enumerate(item_list, 1)]},
    }]
    return page(slug="knowledge-centre.html",
                title="Wire Knowledge Centre: Guides and Charts | Prime Wires",
                desc="Guides, charts and answers on stitching wire, steel wire, binding wire, G.I. wire, wire nails, ropes and springs: grades, gauges, coatings, prices, standards, sourcing and export.",
                body="\n".join(body), schemas=schemas, image="assets/img/plant-quality-lab.jpg")


# ---------------------------------------------------------------- site wide edits

FOOTER_RE = re.compile(r'<footer class="ftr">.*?</footer>', re.S)
GUIDES_RE = re.compile(r"\n?<!-- guides:start -->.*?<!-- guides:end -->", re.S)

# Product and tool pages that get a "Related guides" block, and which guides.
GUIDES_ON = {
    "stitching-wires.html": ["how-to-choose-stitching-wire-gauge.html", "stitching-wire-coating-weight.html", "stitching-wire-size-chart.html"],
    "galvanised-stitching-wire.html": ["stitching-wire-coating-weight.html", "how-to-store-stitching-wire.html", "why-stitching-wire-breaks.html"],
    "rust-resistant-stitching-wire.html": ["stitching-wire-coating-weight.html", "how-to-store-stitching-wire.html", "stitching-wire-for-export-packaging.html"],
    "power-gi-stitching-wire.html": ["stitching-wire-coating-weight.html", "stitching-wire-for-export-packaging.html", "how-to-store-stitching-wire.html"],
    "stainless-steel-stitching-wire.html": ["stitching-wire-for-food-and-pharma-cartons.html", "stitching-wire-for-export-packaging.html", "stitching-wire-quality-tests.html"],
    "copper-coated-stitching-wire.html": ["copper-coated-vs-pure-copper-stitching-wire.html", "flat-vs-round-book-stitching-wire.html", "stitching-wire-coating-weight.html"],
    "pure-brass-stitching-wire.html": ["gi-vs-brass-stitching-wire.html", "stitching-wire-for-export-packaging.html", "stitching-wire-for-food-and-pharma-cartons.html"],
    "pure-copper-stitching-wire.html": ["copper-coated-vs-pure-copper-stitching-wire.html", "gi-vs-brass-stitching-wire.html", "flat-vs-round-book-stitching-wire.html"],
    "steel-wires.html": ["hb-vs-hhb-vs-annealed-wire.html", "swg-to-mm-wire-gauge-chart.html", "indian-standards-for-steel-wire.html"],
    "hard-bright-wire.html": ["hb-vs-hhb-vs-annealed-wire.html", "swg-to-mm-wire-gauge-chart.html", "indian-standards-for-steel-wire.html"],
    "half-hard-bright-wire.html": ["hb-vs-hhb-vs-annealed-wire.html", "wire-nails-buying-guide.html", "indian-standards-for-steel-wire.html"],
    "annealed-wire.html": ["hb-vs-hhb-vs-annealed-wire.html", "binding-wire-guide.html", "baling-wire-guide.html"],
    "binding-wire.html": ["binding-wire-guide.html", "swg-to-mm-wire-gauge-chart.html", "hb-vs-hhb-vs-annealed-wire.html"],
    "baling-wire.html": ["baling-wire-guide.html", "swg-to-mm-wire-gauge-chart.html", "hb-vs-hhb-vs-annealed-wire.html"],
    "high-carbon-wire.html": ["high-carbon-spring-steel-wire-guide.html", "custom-springs-buying-guide.html", "wire-rope-types-guide.html"],
    "galvanised-gi-wire.html": ["hot-dip-vs-electro-galvanised-wire.html", "indian-standards-for-steel-wire.html", "swg-to-mm-wire-gauge-chart.html"],
    "wire-products.html": ["wire-nails-buying-guide.html", "wire-rope-types-guide.html", "custom-springs-buying-guide.html"],
    "cost-per-pin.html": ["stitching-wire-size-chart.html", "stitching-wire-price-guide.html", "gi-vs-brass-stitching-wire.html"],
    "machine-compatibility.html": ["how-to-choose-stitching-wire-gauge.html", "stitching-wire-spool-winding-problems.html", "switching-stitching-wire-supplier.html"],
    "about.html": ["how-to-choose-a-wire-supplier.html", "stitching-wire-quality-tests.html", "importing-wire-from-india.html"],
    "gi-vs-brass-stitching-wire.html": ["stitching-wire-for-export-packaging.html", "stitching-wire-coating-weight.html", "stitching-wire-for-food-and-pharma-cartons.html"],
}


def guides_block(slugs):
    return ('\n<!-- guides:start -->\n<section class="sect sect--mid sect--paper" data-sect="GUIDES"><div class="wrap">\n'
            '  <span class="eyebrow">From the knowledge centre</span>\n'
            '  <h2 class="d2" style="margin-top:12px;margin-bottom:32px">Related guides</h2>\n'
            '  %s\n</div></section>\n<!-- guides:end -->' % cards([card_for(s) for s in slugs]))


def update_existing():
    changed = []
    for fn in sorted(os.listdir(ROOT)):
        if not fn.endswith(".html"):
            continue
        p = os.path.join(ROOT, fn)
        src = open(p, encoding="utf-8").read()
        out = FOOTER_RE.sub(lambda m: FOOTER, src, count=1)
        if fn in GUIDES_ON:
            out = GUIDES_RE.sub("", out)
            out = out.replace("\n</main>", guides_block(GUIDES_ON[fn]) + "\n</main>", 1)
        if out != src:
            open(p, "w", encoding="utf-8").write(out)
            changed.append(fn)
    return changed


# ---------------------------------------------------------------- lint

VISIBLE_DASH = re.compile(r"[\-‐‑‒–—―]")


def lint(fn, doc):
    body = doc.split("<body>", 1)[1]
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S)
    body = re.sub(r"<!--.*?-->", " ", body, flags=re.S)
    text = re.sub(r"<[^>]+>", "\n", body)
    import html as h
    problems = []
    for line in text.split("\n"):
        line = h.unescape(line).strip()
        # "gaa-tha" is the agency's own name in the footer credit, not copy.
        if line and VISIBLE_DASH.search(line.replace("gaa-tha", "")):
            problems.append(line[:110])
    head = doc.split("<body>", 1)[0]
    for m in re.finditer(r'<(title)>(.*?)</title>|name="description" content="([^"]*)"', head):
        t = m.group(2) or m.group(3) or ""
        if VISIBLE_DASH.search(h.unescape(t)):
            problems.append("HEAD: " + t[:110])
    return ["%s: %s" % (fn, p) for p in problems]


# ---------------------------------------------------------------- sitemap

def write_sitemap(new_pages):
    old = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    entries = re.findall(r"<loc>(.*?)</loc>\s*<lastmod>(.*?)</lastmod>\s*<priority>(.*?)</priority>", old)
    seen = {}
    for loc, lastmod, prio in entries:
        seen[loc] = [lastmod, prio]
    touched = set(update_existing.changed) if hasattr(update_existing, "changed") else set()
    for loc in seen:
        fn = loc.replace(SITE, "") or "index.html"
        if fn in touched:
            seen[loc][0] = TODAY
    for fn, prio in new_pages:
        seen[SITE + fn] = [TODAY, prio]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, (lastmod, prio) in seen.items():
        lines.append("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n    <priority>%s</priority>\n  </url>" % (loc, lastmod, prio))
    lines.append("</urlset>\n")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(lines))


# ---------------------------------------------------------------- main

def main():
    group_labels = {g[0]: g[1] for g in GROUPS}
    outputs = {}
    for a in ARTICLES:
        a["group_label"] = group_labels[a["group"]]
        for s in a.get("related", []):
            if s not in BY_SLUG and s not in EXTERNAL:
                raise SystemExit("unknown related slug %s in %s" % (s, a["slug"]))
        outputs[a["slug"]] = render_article(a)
    for lp in data_landing.PAGES:
        outputs[lp["slug"]] = data_landing.render(lp, card_for)
    outputs["knowledge-centre.html"] = render_hub()
    outputs["faq.html"] = data_faq.render(card_for)
    outputs["glossary.html"] = data_glossary.render()

    problems = []
    for fn, doc in outputs.items():
        problems += lint(fn, doc)
    if problems:
        print("\n".join(problems))
        raise SystemExit("copy lint failed: %d lines with dashes" % len(problems))

    for fn, doc in outputs.items():
        open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(doc)
    update_existing.changed = update_existing()

    new_pages = [(a["slug"], "0.8" if a["group"] in ("buyers", "reference") else "0.7") for a in ARTICLES]
    new_pages += [(lp["slug"], "0.9") for lp in data_landing.PAGES]
    new_pages += [("knowledge-centre.html", "0.8"), ("faq.html", "0.8"), ("glossary.html", "0.7")]
    write_sitemap(new_pages)
    print("wrote %d pages; updated %d existing pages" % (len(outputs), len(update_existing.changed)))
    total = sum(words(a) for a in ARTICLES)
    print("articles: %d, words: %d, FAQ answers: %d, glossary terms: %d"
          % (len(ARTICLES), total, data_faq.count(), data_glossary.count()))


if __name__ == "__main__":
    main()
