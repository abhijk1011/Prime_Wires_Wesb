"""Builds the files AI assistants read:

    llms.txt        curated summary + an index of every guide (llmstxt.org format)
    llms-full.txt   the full text of every indexable page, in Markdown, one file
    <page>.html.md  a clean Markdown copy of each page, at the page's URL + ".md"

    python3 tools/llm/build_llm.py

Run it after any page changes (tools/content/build.py first, if you used it).
It also adds <link rel="alternate" type="text/markdown"> to any page that lacks it.
Pages carrying robots noindex are skipped, so nothing unpublished leaks out here.
"""
import html
import os
import re
import sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SITE = "https://www.primewires.in/"
sys.path.insert(0, os.path.join(ROOT, "tools", "content"))

# Classes whose text is chrome, not content.
SKIP_CLASS = {"eyebrow", "kicker", "card__link", "card__soon", "card__no", "phero__cap", "sect__no", "skip", "chips",
              "toc", "toc-wrap", "vid__chip", "bento__go", "range__go", "range__ix", "hero__icon", "vh", "burger",
              "step__no", "tool", "field", "out__big", "out__unit", "out__rows"}
SKIP_TAG = {"script", "style", "svg", "form", "button", "video", "noscript", "template", "select", "input", "textarea"}
BLOCK = {"p", "div", "section", "article", "header", "footer", "figure", "figcaption", "address", "blockquote", "main", "nav", "aside", "details"}
VOID = {"br", "img", "hr", "input", "meta", "link", "source", "wbr", "use", "path"}
CARD_CLASS = ("card", "persona", "step--cta", "bento__card", "range", "nav__item")


def absolute(href):
    if not href or href.startswith(("http://", "https://", "mailto:", "tel:")):
        return href
    if href.startswith("#"):
        return href
    return SITE + href.lstrip("./")


class MD(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []          # finished blocks
        self.buf = []          # current inline text
        self.skip = 0          # depth inside skipped elements
        self.stack = []        # (tag, skipped?, extra)
        self.list_stack = []   # "ul" / "ol" counters
        self.table = None
        self.cell = None
        self.card = None       # dict while inside a block link
        self.link = None
        self.heading = None

    # -------------------------------------------------- helpers
    def flush(self, prefix=""):
        text = re.sub(r"\s+", " ", "".join(self.buf)).strip()
        self.buf = []
        if text:
            self.out.append(prefix + text)

    def text_target(self):
        if self.cell is not None:
            return self.cell
        if self.card is not None:
            return self.card["cur"]
        return self.buf

    # -------------------------------------------------- parser hooks
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = set((a.get("class") or "").split())
        skipped = self.skip > 0 or tag in SKIP_TAG or (cls & SKIP_CLASS) or ("crumbs" in cls) or a.get("hidden") is not None or a.get("aria-hidden") == "true"
        if tag not in VOID:
            self.stack.append((tag, bool(skipped)))
        if skipped:
            if tag not in VOID:
                self.skip += 1
            return
        if tag == "a" and any(c in cls for c in CARD_CLASS) and self.card is None:
            self.flush()
            self.card = {"href": absolute(a.get("href")), "title": [], "rest": [], "cur": []}
            self.card["cur"] = self.card["rest"]
            return
        if self.card is not None:
            if tag in ("h2", "h3", "h4") or "bento__t" in cls or "step__t" in cls or "range__name" in cls or "nav__item-t" in cls:
                self.card["cur"] = self.card["title"]
            elif tag == "br":
                self.card["cur"].append(" ")
            elif "range__roster" in cls:
                self.card["cur"].append(" Includes: ")
            elif tag == "li":
                self.card["cur"].append(", ")
            return
        if tag in ("h1", "h2", "h3", "h4", "h5"):
            self.flush()
            self.heading = tag
        elif tag == "summary":
            self.flush()
            self.heading = "summary"
        elif tag in ("ul", "ol"):
            self.flush()
            self.list_stack.append([tag, 0])
        elif tag == "li":
            self.flush()
            if self.list_stack:
                self.list_stack[-1][1] += 1
        elif tag == "table":
            self.flush()
            self.table = {"caption": [], "rows": [], "head": 0}
        elif tag == "caption" and self.table is not None:
            self.cell = self.table["caption"]
        elif tag == "tr" and self.table is not None:
            self.table["rows"].append([])
        elif tag in ("td", "th") and self.table is not None:
            self.cell = []
            if tag == "th" and len(self.table["rows"]) == 1:
                self.table["head"] = 1
        elif tag == "dt":
            self.flush()
            self.buf.append("**")
        elif tag == "dd":
            self.buf.append(": ")
        elif tag == "a":
            href = absolute(a.get("href"))
            if href and not href.startswith("#"):
                self.link = href
                self.text_target().append("[")
        elif tag in ("strong", "b"):
            self.text_target().append("**")
        elif tag == "br":
            self.text_target().append(" ")
        elif tag == "img":
            alt = (a.get("alt") or "").strip()
            if alt and self.table is None:
                self.flush()
                self.out.append("![%s](%s)" % (alt, absolute(a.get("src"))))
        elif tag in BLOCK:
            self.flush(self.li_prefix())

    def li_prefix(self):
        if not self.list_stack:
            return ""
        kind, n = self.list_stack[-1]
        indent = "  " * (len(self.list_stack) - 1)
        return indent + ("%d. " % n if kind == "ol" else "- ")

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        # pop to the matching tag
        while self.stack:
            t, skipped = self.stack.pop()
            if skipped and self.skip:
                self.skip -= 1
            if t == tag:
                break
        else:
            return
        if self.skip:
            return
        if self.card is not None:
            if tag in ("h2", "h3", "h4") or (tag in ("span", "div") and self.card["cur"] is self.card["title"]):
                self.card["cur"] = self.card["rest"]
            if tag == "a":
                title = re.sub(r"\s+", " ", "".join(self.card["title"])).strip()
                rest = re.sub(r"\s+", " ", "".join(self.card["rest"])).replace("→", "").strip()
                if not title:
                    title, rest = rest, ""
                if title:
                    self.out.append("- [%s](%s)%s" % (title, self.card["href"], (": " + rest) if rest else ""))
                self.card = None
            return
        if tag in ("h1", "h2", "h3", "h4", "h5"):
            level = {"h1": "# ", "h2": "## ", "h3": "### ", "h4": "#### ", "h5": "##### "}[tag]
            self.flush(level)
            self.heading = None
        elif tag == "summary":
            self.flush("### ")
            self.heading = None
        elif tag in ("ul", "ol"):
            self.flush(self.li_prefix())
            if self.list_stack:
                self.list_stack.pop()
        elif tag == "li":
            self.flush(self.li_prefix())
        elif tag in ("td", "th") and self.table is not None and self.cell is not None:
            txt = re.sub(r"\s+", " ", "".join(self.cell)).strip().replace("|", "/")
            if self.table["rows"]:
                self.table["rows"][-1].append(txt)
            self.cell = None
        elif tag == "caption":
            self.cell = None
        elif tag == "table" and self.table is not None:
            self.emit_table()
            self.table = None
        elif tag == "dd":
            self.flush()
        elif tag == "dt":
            self.buf.append("**")
        elif tag == "a" and self.link:
            self.text_target().append("](%s)" % self.link)
            self.link = None
        elif tag in ("strong", "b"):
            self.text_target().append("**")
        elif tag in BLOCK:
            self.flush(self.li_prefix())

    def handle_data(self, data):
        if self.skip:
            return
        self.text_target().append(data)

    def emit_table(self):
        t = self.table
        rows = [r for r in t["rows"] if any(c for c in r)]
        if not rows:
            return
        cap = re.sub(r"\s+", " ", "".join(t["caption"])).strip()
        if cap:
            self.out.append("Table: " + cap)
        width = max(len(r) for r in rows)
        rows = [r + [""] * (width - len(r)) for r in rows]
        head = rows[0]
        body = rows[1:] if (t["head"] or len(rows) > 1) else []
        lines = ["| " + " | ".join(head) + " |", "|" + "---|" * width]
        lines += ["| " + " | ".join(r) + " |" for r in body]
        self.out.append("\n".join(lines))

    def result(self):
        self.flush()
        text = "\n\n".join(b for b in self.out if b.strip())
        text = text.replace("** **", " ").replace("****", "")
        text = re.sub(r"\[\s*\]\([^)]*\)", "", text)
        text = re.sub(r"\[\s+", "[", text)
        text = re.sub(r"\s+\]\(", "](", text)
        text = text.replace("Includes: , ", "Includes: ")
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip() + "\n"


def meta(doc, name):
    m = re.search(r'<meta name="%s" content="([^"]*)"' % name, doc)
    return html.unescape(m.group(1)) if m else ""


def page_md(fn, doc):
    title = html.unescape(re.search(r"<title>(.*?)</title>", doc, re.S).group(1)).strip()
    desc = meta(doc, "description")
    main = re.search(r'<main[^>]*>(.*)</main>', doc, re.S)
    crumbs = re.search(r'<nav class="crumbs[^"]*"[^>]*>(.*?)</nav>', doc, re.S)
    p = MD()
    p.feed(main.group(1) if main else doc)
    body = p.result()
    url = SITE if fn == "index.html" else SITE + fn
    head = ["# %s" % title, "", "> %s" % desc if desc else "", "", "Source: %s" % url]
    if crumbs:
        trail = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", crumbs.group(1)))).strip()
        head.append("Breadcrumb: " + re.sub(r"\s*/\s*", " > ", trail))
    if 'class="tool"' in doc and fn != "enquiry.html":
        head.append("Note: this page has an interactive tool. Open the source URL in a browser to use it; the reference data is below.")
    head.append("Publisher: Prime Wires Pvt. Ltd., Waliv, Vasai East, Palghar, Maharashtra 401208, India. +91 99678 88837. info@primewires.in")
    # the page's own H1 repeats the title; drop the first "# " line of the body if present
    body = re.sub(r"\A# [^\n]*\n+", "", body)
    return "\n".join(l for l in head if l is not None) + "\n\n" + body


ORDER_FIRST = ["index.html", "about.html", "stitching-wires.html", "steel-wires.html", "wire-products.html",
               "private-label-wire-manufacturing.html", "wholesale-wire-supply.html", "faq.html", "knowledge-centre.html"]
ORDER_LAST = ["glossary.html", "cost-per-pin.html", "machine-compatibility.html", "contact.html", "enquiry.html"]


def ordered(pages):
    first = [p for p in ORDER_FIRST if p in pages]
    last = [p for p in ORDER_LAST if p in pages]
    mid = sorted(p for p in pages if p not in first and p not in last)
    return first + mid + last


def ensure_alternate(fn, doc):
    if 'type="text/markdown"' in doc:
        return doc
    tag = '<link rel="alternate" type="text/markdown" href="%s.md" title="Markdown version for AI assistants">' % fn
    return re.sub(r'(<link rel="canonical"[^>]*>)', r"\1\n" + tag, doc, count=1)


def llms_index():
    import data_stitching, data_buyers, data_steel, data_landing, data_faq  # noqa: E401
    arts = data_stitching.ARTICLES + data_buyers.ARTICLES + data_steel.ARTICLES
    groups = [("buyers", "Buying, sourcing and supplier guides"), ("stitching", "Stitching wire guides"),
              ("steel", "Steel wire guides"), ("products", "Wire products guides"), ("reference", "Charts, standards and reference")]
    out = ["## Private label, wholesale and trade", ""]
    for lp in data_landing.PAGES:
        out.append("- [%s](%s%s): %s" % (re.sub(r"\s*\|.*$", "", lp["title"]), SITE, lp["slug"], lp["desc"]))
    out.append("")
    for key, label in groups:
        out += ["## " + label, ""]
        if key == "stitching":
            out.append("- [G.I. vs brass stitching wire, costed](%sgi-vs-brass-stitching-wire.html): Galvanised versus pure brass on coating, corrosion, tensile, cost per stitch and cost per carton, with the break even rejection rate." % SITE)
        for a in arts:
            if a["group"] == key:
                out.append("- [%s](%s%s): %s" % (a["h1"], SITE, a["slug"], a["desc"]))
        out.append("")
    out += ["## Common questions, answered", ""]
    pick = {"Which stitching wire is best for corrugated box manufacturing?", "What is the difference between G.I. stitching wire and brass stitching wire?",
            "How do I choose the correct stitching wire gauge?", "How many pins are in 1 kg of stitching wire?", "Which gauge binding wire is used in construction?",
            "How much binding wire is needed per tonne of steel?", "What is the difference between hot dip and electro galvanised wire?",
            "What is the price of stitching wire per kg?", "Do you offer private label or white label wire?", "Do you sell wholesale to dealers and distributors?",
            "Do you export wire?", "Which tests do you run on stitching wire?", "Who is Prime Wires?", "Where is your factory?", "What is your minimum order quantity?"}
    from template import text_of
    for _, _, qs in data_faq.CATS:
        for q, a in qs:
            if q in pick:
                out.append("- %s %s" % (q, text_of(a)))
    out.append("")
    out += ["## Company", "",
            "- [About us](%sabout.html): Company overview, mission, product portfolio, quality regime, export practice and core values of Prime Wires Private Limited, Vasai (East), Palghar, Maharashtra." % SITE,
            "- [Knowledge centre](%sknowledge-centre.html): Every guide, grouped by topic." % SITE,
            "- [FAQs](%sfaq.html): %d answers on stitching wire, steel wire, wire products, prices, samples, private label, wholesale, export and quality." % (SITE, data_faq.count()),
            "- [Wire glossary](%sglossary.html): Plain definitions of wire terms." % SITE,
            "- [Contact](%scontact.html): Address, phone, email and directions." % SITE,
            "- [Enquiry](%senquiry.html): Ask for a price, a sample, technical advice, private label, dealer prices or a plant visit." % SITE, "",
            "## Machine readable versions", "",
            "- [llms-full.txt](%sllms-full.txt): The full text of every page on this site in one Markdown file." % SITE,
            "- Every page has a clean Markdown copy at its own URL with .md added, for example %sfaq.html.md" % SITE, ""]
    return "\n".join(out)


def main():
    pages = []
    for fn in sorted(os.listdir(ROOT)):
        if not fn.endswith(".html"):
            continue
        path = os.path.join(ROOT, fn)
        doc = open(path, encoding="utf-8").read()
        if re.search(r'<meta name="robots" content="[^"]*noindex', doc):
            stale = path + ".md"
            if os.path.exists(stale):
                os.remove(stale)
            continue
        new = ensure_alternate(fn, doc)
        if new != doc:
            open(path, "w", encoding="utf-8").write(new)
        pages.append(fn)
    mds = {}
    for fn in pages:
        doc = open(os.path.join(ROOT, fn), encoding="utf-8").read()
        mds[fn] = page_md(fn, doc)
        open(os.path.join(ROOT, fn + ".md"), "w", encoding="utf-8").write(mds[fn])

    head = open(os.path.join(HERE, "llms-head.md"), encoding="utf-8").read().rstrip() + "\n\n"
    tail = open(os.path.join(HERE, "llms-tail.md"), encoding="utf-8").read()
    open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write(head + llms_index() + "\n" + tail)

    full = [head.split("## Steel Wires")[0].rstrip(), "",
            "This file holds the full text of every published page on %s, in Markdown, one page after another." % SITE,
            "Each page starts with a level one heading, its description and its source URL.", ""]
    for fn in ordered(pages):
        full.append("\n---\n")
        full.append(mds[fn])
    full.append("\n---\n")
    full.append(tail)
    open(os.path.join(ROOT, "llms-full.txt"), "w", encoding="utf-8").write("\n".join(full))
    size = os.path.getsize(os.path.join(ROOT, "llms-full.txt"))
    print("pages: %d markdown mirrors; llms-full.txt %d KB; llms.txt %d KB"
          % (len(pages), size // 1024, os.path.getsize(os.path.join(ROOT, "llms.txt")) // 1024))


if __name__ == "__main__":
    main()
