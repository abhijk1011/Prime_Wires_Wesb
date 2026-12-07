"""Shared page chrome and block renderers for the generated content pages.

The header, drawer and footer here are the same markup every hand-authored page
carries. FOOTER is also what tools/content/build.py writes back into the
existing pages, so the footer stays identical site-wide.
"""
import html as _html
import json
import re

SITE = "https://www.primewires.in/"
ORG_ID = SITE + "#org"
PHONE_HREF = "tel:+919967888837"
PHONE = "+91 99678 88837"
WHATSAPP = "https://wa.me/919967888837"
TODAY = "2026-12-07"
TODAY_HUMAN = "7 December 2026"

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62.5..125,400..900&family=Instrument+Sans:wght@400;500;600&family=Playfair+Display:ital,wght@1,500&display=swap" rel="stylesheet">')

HEADER = """<a class="skip" href="#main">Skip to content</a>
<header class="hdr">
  <div class="hdr__in">
    <a class="brand" href="index.html"><img class="brand__logo" src="assets/img/primewires-logo.png" alt="Prime Wires Pvt. Ltd." width="764" height="387"></a>
    <nav class="nav" aria-label="Primary">
      <a href="index.html">Home</a>
      <a href="about.html">About us</a>
      <div class="nav__dd">
        <button class="nav__btn" type="button" aria-expanded="false" aria-controls="nav-products">Products</button>
        <div class="nav__menu" id="nav-products">
          <div class="nav__panel">
            <a class="nav__item" href="steel-wires.html"><span class="nav__item-t">Steel wires</span><span class="nav__item-d">H.B., H.H.B., annealed, binding, baling, high carbon and G.I. wire</span></a>
            <a class="nav__item" href="stitching-wires.html"><span class="nav__item-t">Stitching wires</span><span class="nav__item-d">G.I., rust resistant, power G.I., stainless steel, copper coated, brass, copper and book stitching wire</span></a>
            <a class="nav__item" href="wire-products.html"><span class="nav__item-t">Wire products</span><span class="nav__item-d">Wire nails, wire ropes and springs</span></a>
          </div>
        </div>
      </div>
      <a href="contact.html">Contact us</a>
      <a href="cost-per-pin.html">Cost per pin</a>
    </nav>
    <div class="flexrow">
      <a class="btn btn--accent" href="enquiry.html">Enquiry</a>
      <button class="burger" aria-expanded="false" aria-controls="drawer" aria-label="Open menu"><span></span></button>
    </div>
  </div>
</header>
<div class="drawer" id="drawer">
  <a href="index.html">Home</a>
  <a href="about.html">About us</a>
  <span class="eyebrow">Products</span>
  <a class="drawer__sub" href="steel-wires.html">Steel wires</a>
  <a class="drawer__sub" href="stitching-wires.html">Stitching wires</a>
  <a class="drawer__sub" href="wire-products.html">Wire products</a>
  <a href="contact.html">Contact us</a>
  <a href="enquiry.html">Enquiry</a>
  <a href="cost-per-pin.html">Cost per pin</a>
</div>"""

# The Knowledge and Company columns carry the new guides, FAQ, glossary and
# the two trade pages. build.py rewrites this block into every page.
FOOTER = """<footer class="ftr">
  <div class="wrap">
    <div class="grid">
      <div class="c-4 ftr__col">
        <a class="brand brand--ftr" href="index.html"><img class="brand__logo" src="assets/img/primewires-logo-light.png" alt="Prime Wires Pvt. Ltd." width="764" height="387"></a>
        <address class="ftr__addr">
          Prime Wires Pvt. Ltd.<br>Waliv, Vasai East<br>Palghar, Maharashtra 401208, India<br>
          <a href="tel:+919967888837">+91 99678 88837</a><br>
          <a href="mailto:info@primewires.in">info@primewires.in</a>
        </address>
      </div>
      <div class="c-2 ftr__col"><h4>Products</h4><ul>
        <li><a href="steel-wires.html">Steel wires</a></li>
        <li><a href="stitching-wires.html">Stitching wires</a></li>
        <li><a href="wire-products.html">Wire products</a></li>
        <li><a href="galvanised-stitching-wire.html">G.I. stitching wire</a></li>
        <li><a href="binding-wire.html">Binding wire</a></li>
        <li><a href="stitching-wires.html#book">Book stitching wire</a></li></ul></div>
      <div class="c-2 ftr__col"><h4>Tools</h4><ul>
        <li><a href="cost-per-pin.html">Cost per pin</a></li>
        <li><a href="machine-compatibility.html">Machine finder</a></li>
        <li><a href="cost-per-pin.html#weight">Length and weight</a></li>
        <li><a href="swg-to-mm-wire-gauge-chart.html">SWG to mm chart</a></li>
        <li><a href="stitching-wire-size-chart.html">Stitching wire sizes</a></li></ul></div>
      <div class="c-2 ftr__col"><h4>Knowledge</h4><ul>
        <li><a href="knowledge-centre.html">All articles</a></li>
        <li><a href="faq.html">FAQs</a></li>
        <li><a href="glossary.html">Wire glossary</a></li>
        <li><a href="gi-vs-brass-stitching-wire.html">G.I. vs brass</a></li>
        <li><a href="how-to-choose-a-wire-supplier.html">Choosing a supplier</a></li></ul></div>
      <div class="c-2 ftr__col"><h4>Company</h4><ul>
        <li><a href="about.html">About us</a></li>
        <li><a href="about.html#quality">Quality</a></li>
        <li><a href="about.html#export">Export</a></li>
        <li><a href="private-label-wire-manufacturing.html">Private label</a></li>
        <li><a href="wholesale-wire-supply.html">Dealers and wholesale</a></li>
        <li><a href="contact.html">Contact us</a></li>
        <li><a href="enquiry.html">Enquiry</a></li></ul></div>
    </div>
    <div class="ftr__base">
      <span>&copy; <span data-year></span> Prime Wires Pvt. Ltd. All rights reserved.</span>
      <span>Designed and developed by <a href="https://www.gaa-tha.com" target="_blank" rel="noopener">gaa-tha</a></span>
    </div>
  </div>
</footer>"""


def esc(s):
    return _html.escape(s, quote=True)


def text_of(fragment):
    """Plain text of an HTML fragment, for schema answers and word counts."""
    t = re.sub(r"<[^>]+>", " ", fragment)
    t = _html.unescape(t)
    t = t.replace("→", "")
    return re.sub(r"\s+", " ", t).strip()


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, indent=1) + "</script>"


def breadcrumb(trail):
    """trail: list of (name, href or None)."""
    items = []
    for i, (name, href) in enumerate(trail, 1):
        it = {"@type": "ListItem", "position": i, "name": name}
        if href:
            it["item"] = SITE + href
        items.append(it)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def faq_schema(faqs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": text_of(a)}}
            for q, a in faqs
        ],
    }


def crumbs_html(trail):
    parts = []
    for name, href in trail:
        if href:
            parts.append('<a href="%s">%s</a>' % (href, esc(name)))
        else:
            parts.append('<span style="color:var(--text-secondary)">%s</span>' % esc(name))
    return '<nav class="crumbs wrap" aria-label="Breadcrumb">' + "<span>/</span>".join(parts) + "</nav>"


def page(*, slug, title, desc, body, schemas, og_type="website", image=None, extra_head=""):
    url = SITE + slug
    img = image or "assets/img/product-galvanised-stitching-wire.jpg"
    head = [
        "<!DOCTYPE html>",
        '<html lang="en-IN">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>%s</title>" % esc(title),
        '<meta name="description" content="%s">' % esc(desc),
        '<link rel="canonical" href="%s">' % url,
        '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">',
        '<meta name="theme-color" content="#FFFFFF">',
        '<meta property="og:type" content="%s">' % og_type,
        '<meta property="og:site_name" content="Prime Wires">',
        '<meta property="og:title" content="%s">' % esc(title),
        '<meta property="og:description" content="%s">' % esc(desc),
        '<meta property="og:url" content="%s">' % url,
        '<meta property="og:image" content="%s">' % (SITE + img),
        '<meta property="og:locale" content="en_IN">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<link rel="alternate" type="text/markdown" href="%s.md" title="Markdown version for AI assistants">' % slug,
        FONTS,
        '<script>document.documentElement.classList.add("js")</script>',
        '<link rel="stylesheet" href="assets/css/site.css">',
    ]
    if extra_head:
        head.append(extra_head)
    head.extend(ld(s) for s in schemas)
    head.append("</head>")
    return "\n".join(head) + "\n<body>\n" + HEADER + '\n<main id="main" class="shell">\n' + body + "\n</main>\n" + FOOTER + '\n<script src="assets/js/site.js"></script>\n</body>\n</html>\n'


# ---------------------------------------------------------------- blocks

def tbl(caption, headers, rows, wrap=False, left=False):
    cls = "tbl tbl--wrap" if wrap else "tbl"
    if left:
        cls += " tbl--left"
    out = ['<div class="tbl-wrap"><table class="%s">' % cls]
    if caption:
        out.append("<caption>%s</caption>" % caption)
    out.append("<thead><tr>" + "".join("<th>%s</th>" % h for h in headers) + "</tr></thead><tbody>")
    for r in rows:
        out.append("<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def ul(items):
    return "<ul>" + "".join("<li>%s</li>" % i for i in items) + "</ul>"


def ol(items):
    return "<ol>" + "".join("<li>%s</li>" % i for i in items) + "</ol>"


def faq_block(faqs, heading="Common questions", eyebrow="FAQ", paper=True):
    det = []
    for i, (q, a) in enumerate(faqs):
        det.append('<details%s><summary>%s</summary><div class="faq__a">%s</div></details>'
                   % (" open" if i == 0 else "", esc(q), a))
    return ('<section class="sect sect--mid%s" data-sect="FAQ"><div class="wrap"><div class="grid">\n'
            '  <div class="c-4 rv"><span class="eyebrow">%s</span><h2 class="d2" style="margin-top:12px">%s</h2></div>\n'
            '  <div class="c-7 start-6 rv rv-d1"><div class="faq">\n%s\n  </div></div>\n'
            '</div></div></section>' % (" sect--paper" if paper else "", eyebrow, heading, "\n".join(det)))


def cta_block(title="Need a price, a sample or advice?",
              text="Tell us the product, size and monthly quantity. We usually reply within one working day, with a price and a sample on request.",
              primary=("Send an enquiry", "enquiry.html")):
    return ('<section class="sect sect--mid" data-sect="ENQUIRY"><div class="wrap"><div class="cta-card navy-card cta-card--center">\n'
            '  <h2 class="d2 rv">%s</h2>\n'
            '  <p class="lede rv" style="margin:20px auto 0;max-width:52ch">%s</p>\n'
            '  <div class="flexrow rv" style="margin-top:32px;justify-content:center">\n'
            '    <a class="btn btn--solid btn--lg" href="%s">%s&nbsp;&nbsp;→</a>\n'
            '    <a class="btn btn--ghost btn--lg" href="%s" rel="noopener" target="_blank">WhatsApp us</a>\n'
            '    <a class="btn btn--ghost btn--lg" href="%s">Call %s</a>\n'
            '  </div>\n'
            '</div></div></section>' % (title, text, primary[1], primary[0], WHATSAPP, PHONE_HREF, PHONE))


def cards(items, cols4=False):
    """items: list of dict(no, title, txt, href, link) ; optional img."""
    out = ['<div class="cards%s">' % (" cards--4" if cols4 else "")]
    for it in items:
        if it.get("img"):
            out.append('<a class="card card--photo rv" href="%(href)s"><div class="card__img"><img src="assets/img/%(img)s" alt="" loading="lazy"></div>'
                       '<div class="card__body"><span class="card__no">%(no)s</span><h3 class="d4" style="margin-top:9px">%(title)s</h3>'
                       '<p class="card__txt">%(txt)s</p><span class="card__link">%(link)s</span></div></a>' % it)
        else:
            out.append('<a class="card rv" href="%(href)s"><span class="card__no">%(no)s</span><h3 class="d4" style="margin-top:9px">%(title)s</h3>'
                       '<p class="card__txt">%(txt)s</p><span class="card__link">%(link)s</span></a>' % it)
    out.append("</div>")
    return "".join(out)


def icon_tiles(items, three=False):
    out = ['<div class="icon-grid%s rv" style="margin-top:40px">' % (" icon-grid--3" if three else "")]
    for icon, t, d in items:
        out.append('<div class="icon-tile"><svg class="icon"><use href="assets/img/icons.svg#icon-%s"></use></svg>'
                   '<div><div class="icon-tile__t">%s</div><div class="icon-tile__d">%s</div></div></div>' % (icon, t, d))
    out.append("</div>")
    return "".join(out)


def steps(items):
    out = ['<div class="steps" style="margin-top:40px">']
    for i, (icon, t, d) in enumerate(items, 1):
        out.append('<div class="step rv"><svg class="icon step__icon"><use href="assets/img/icons.svg#icon-%s"></use></svg>'
                   '<span class="step__no">%02d</span><h3 class="step__t">%s</h3><p class="step__d">%s</p></div>' % (icon, i, t, d))
    out.append("</div>")
    return "".join(out)
