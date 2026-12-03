#!/usr/bin/env python3
"""Generate Ivy on Spring (Murfreesboro TN) v2 site pages.
index.html + style.css are the authored specimens; everything else composes from them.
No third-party JS; server-served copy only. Unique design: ivy green / ivory / berry.
"""
import os, re, html as H

SLUG = "ivy-on-spring-murfreesboro"
ORIGIN = "https://ivy-on-spring-murfreesboro-demo.up.railway.app"
HERE = os.path.dirname(os.path.abspath(__file__)); PUB = os.path.join(HERE, "public")
idx = open(os.path.join(PUB, "index.html"), encoding="utf-8").read()

HEAD = idx.split("</head>")[0] + "</head>\n<body>\n"
FOOTER = idx[idx.index('<footer class="site">'):]
PRE_FOOTER = idx[idx.index('<a class="skip"'):idx.index('<footer class="site">')]
HEADER = PRE_FOOTER[:PRE_FOOTER.index('<main id="main">')]
def page(title, desc, path, body, ld_extra=None, og_title=None, tw_title=None):
    head = HEAD
    head = head.replace(
        '<title>Coffee Shop &amp; Local Boutique on East State Street — Ivy on Spring, Murfreesboro TN</title>',
        f"<title>{title}</title>")
    head = head.replace(
        '<meta name="description" content="Ivy on Spring is a nonprofit-run coffee shop and local-vendor boutique at 203 East State Street in Murfreesboro, Tennessee, open Tuesday to Saturday, 7 a.m. to 3 p.m.">',
        f'<meta name="description" content="{desc}">')
    head = head.replace('href="' + ORIGIN + '/">', f'href="{ORIGIN}{path}">')
    head = head.replace('content="' + ORIGIN + '/">', f'content="{ORIGIN}{path}">')
    if og_title:
        head = head.replace('content="Coffee, a boutique, and a cause — Ivy on Spring, Murfreesboro">',
                            f'content="{og_title}">')
    if tw_title:
        head = head.replace('content="Coffee, a boutique, and a cause — Ivy on Spring">',
                            f'content="{tw_title}">')
    ld = ''
    if ld_extra:
        for block in ld_extra:
            ld += '<script type="application/ld+json">\n' + json.dumps(block, indent=2) + '\n</script>\n'
    return head + ld + HEADER + '<main id="main">\n' + body + '\n</main>\n' + FOOTER

def esc(s): return H.escape(s, quote=True)
MAPQ = "203%20East%20State%20Street%2C%20Murfreesboro%2C%20TN%2037130"
MAPQ_PLAIN = "https://www.google.com/maps/search/?api=1&query=" + MAPQ
ADDR1 = "203 East State Street"
ADDR_CITY = "Murfreesboro, TN 37130"
HOURS_FULL = "Open Tuesday–Saturday, 7 a.m.–3 p.m. Closed Sunday &amp; Monday."
JOTFORM = "https://jotform.com/build/262013966677062"
import json
def ld_crumb(name, path, steps):
    items = [{"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + p}
             for i, (n, p) in enumerate(steps)]
    items.append({"@type": "ListItem", "position": len(items) + 1, "name": name, "item": ORIGIN + path})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}
BIZ = {"@type": "CafeOrCoffeeShop", "name": "Ivy on Spring",
       "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Murfreesboro",
                   "addressRegion": "TN", "postalCode": "37130", "addressCountry": "US"}}
def ld_faq(qs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}
def ld_service(name, desc, path):
    return {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc,
            "url": ORIGIN + path, "provider": dict(BIZ), "areaServed": "Murfreesboro, Tennessee"}
def faq_band(qs):
    h = ['<section class="band paper"><div class="wrap"><div class="bandhead">',
         '<p class="kicker">Good to know</p><h2>Questions worth asking.</h2></div><div class="faq">']
    for q, a in qs:
        h.append(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>")
    h.append("</div></div></section>")
    return "\n".join(h)
def crumb(name, path):
    return f'<p class="crumb"><a href="/">Home</a> › <a href="/coffee">Coffee</a> › {name}</p>'

# ------------------------------------------------------------------ /coffee (menu hub)
COFFEE_BODY = '''
<section class="pagehero"><div class="wrap">
  <p class="crumb"><a href="/">Home</a> › Coffee &amp; drinks</p>
  <h1>Coffee, seasonal specials, and the famous trash can milkshakes.</h1>
  <p class="lede">The counter at Ivy on Spring carries brewed coffee, seasonal specials, and specialty drinks with personal stories behind them — “trash can milkshakes” included, the order the local press came to film. The pastry case is supplied by local bakers.</p>
</div></section>
<section class="band paper"><div class="wrap">
  <div class="bandhead"><p class="kicker">On the board</p><h2>What to expect at the counter.</h2>
  <p class="sub">Prices are posted on the shop’s board — current specials change with the season. This page describes what the opening press coverage reported the shop offers.</p></div>
  <div class="rules">
    <div class="rule"><p class="rname">Brewed &amp; drip coffee</p><p class="rnote">Drip coffee served while the shop is open — it anchors the annual coffee pass coverage.</p></div>
    <div class="rule"><p class="rname">Specialty &amp; seasonal drinks</p><p class="rnote">Specialty drinks with personal connections, plus seasonal specials.</p></div>
    <div class="rule"><p class="rname">Trash can milkshakes</p><p class="rnote">The signature order — a summer-camp tradition. <a href="/trash-can-milkshakes-murfreesboro">The full story</a>.</p></div>
    <div class="rule"><p class="rname">Pastries from local bakers</p><p class="rnote">The case is stocked with baked goods from Murfreesboro-area bakers.</p></div>
    <div class="rule"><p class="rname">Annual coffee pass</p><p class="rnote">Announced at opening: $75 for a year of drip coffee plus one specialty drink each week.</p></div>
    <div class="rule"><p class="rname">Board-first pricing</p><p class="rnote">Current prices live on the counter board — this site describes the offering, not the price list.</p></div>
  </div>
  <p class="minrow"><a href="/trash-can-milkshakes-murfreesboro">Milkshake story</a><a href="/boutique-murfreesboro">Boutique &amp; consignments</a><a href="/visit">Hours &amp; directions</a></p>
</div></section>
<section class="band light story"><div class="wrap">
  <div class="bandhead"><p class="kicker">Announced at opening</p><h2>A year of drip coffee for $75.</h2></div>
  <blockquote class="pull">$75 buys a year of drip coffee — plus one specialty drink every week.
    <cite>— The annual coffee pass, as reported by BoroPulse at opening</cite>
  </blockquote>
  <div class="body"><p>Passes and promotions change once the opening window closes. The board at the counter has the last word — ask before you order if you came for the deal.</p>
  <p class="srcline">Reported by BoroPulse and Murfreesboro.com coverage of the opening.</p></div>
  <span class="accent-rule" aria-hidden="true"></span>
</div></section>
<section class="band darker"><div class="wrap">
  <div class="bandhead"><p class="kicker">Keep going</p><h2>More of Ivy on Spring.</h2>
  <p class="sub">The counter is only half the shop.</p></div>
  <div class="linkcards">
    <article class="linkcard">
      <svg viewBox="0 0 64 64" aria-hidden="true"><path d="M14 20h28v16a14 14 0 0 1-28 0V20Z" fill="none" stroke="currentColor" stroke-width="3.6"/><path d="M42 24h6a6 6 0 0 1 0 12h-6" fill="none" stroke="currentColor" stroke-width="3.6"/><path d="M18 10c3 2 3 5 0 7M28 10c3 2 3 5 0 7M20 52h20l-2 6H22l-2-6Z" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"/></svg>
      <h3><a href="/trash-can-milkshakes-murfreesboro">Trash can milkshakes</a></h3>
      <p>The press-named signature drink, its summer-camp origin, and when you can order one.</p>
      <p class="more">The story</p>
    </article>
    <article class="linkcard">
      <svg viewBox="0 0 64 64" aria-hidden="true"><path d="M16 10h32l6 12-22 10L10 22l6-12Z" fill="none" stroke="currentColor" stroke-width="3.6" stroke-linejoin="round"/><path d="M12 22v28a4 4 0 0 0 4 4h32a4 4 0 0 0 4-4V22" fill="none" stroke="currentColor" stroke-width="3.6"/><path d="M26 55V38h12v17" fill="none" stroke="currentColor" stroke-width="3.6"/></svg>
      <h3><a href="/boutique-murfreesboro">The boutique</a></h3>
      <p>Vendor shelves filled with products from Murfreesboro-area small businesses — and how to get yours on them.</p>
      <p class="more">Shop local</p>
    </article>
    <article class="linkcard">
      <svg viewBox="0 0 64 64" aria-hidden="true"><path d="M32 8c-11 0-19 8-19 18 0 11 9 21 19 30 10-9 19-19 19-30 0-10-8-18-19-18Z" fill="none" stroke="currentColor" stroke-width="4" stroke-linejoin="round"/><path d="M32 20v28" stroke="currentColor" stroke-width="3.6" stroke-linecap="round"/></svg>
      <h3><a href="/visit">Hours &amp; directions</a></h3>
      <p>Tuesday–Saturday 7 a.m.–3 p.m. at 203 East State Street, with after-hours rentals on request.</p>
      <p class="more">Plan a visit</p>
    </article>
  </div>
</div></section>
'''
COFFEE_FAQ = [
  ("What does Ivy on Spring serve?", "Brewed and drip coffee, specialty and seasonal drinks, the trash can milkshakes named by Murfreesboro.com and BoroPulse coverage, and pastries from local bakers. Current menu items and prices live on the counter board."),
  ("Is the $75 annual coffee pass still available?", "BoroPulse reported it at opening — a year of drip coffee with one specialty drink each week for $75. Ask at the counter; promotions change after opening week."),
  ("Can I order ahead?", "The shop serves customers at the counter Tuesday–Saturday 7 a.m.–3 p.m. For big orders or the annual pass, call (615) 494-0499 during open hours. The online form the shop posts is for boutique consignments, not drink orders."),
  ("Where is the coffee shop in Murfreesboro?", "203 East State Street in downtown Murfreesboro, TN 37130 — the map and directions links on this page will take you there."),
]
page("Coffee, Seasonal Drinks &amp; Pastries — Ivy on Spring, Murfreesboro TN",
     "Brewed and drip coffee, seasonal specials, specialty drinks including trash can milkshakes, and pastries from local bakers at Ivy on Spring, 203 East State Street, Murfreesboro TN.",
     "/coffee",
     COFFEE_BODY + faq_band(COFFEE_FAQ),
     [ld_crumb("Coffee & drinks", "/coffee", [("Home", "/")]),
      ld_faq(COFFEE_FAQ),
      ld_service("Coffee and drinks counter", "Brewed coffee, specialty and seasonal drinks, trash can milkshakes, and pastries from local bakers.", "/coffee")],
     og_title="Coffee, seasonal specials, and trash can milkshakes — Ivy on Spring",
     tw_title="Coffee, seasonal specials, and trash can milkshakes — Ivy on Spring")

# ------------------------------------------------------------------ /trash-can-milkshakes-murfreesboro
TC_BODY = '''
<section class="pagehero"><div class="wrap">
  <p class="crumb"><a href="/">Home</a> › <a href="/coffee">Coffee</a> › Trash can milkshakes</p>
  <h1>Trash can milkshakes — Murfreesboro’s new signature order.</h1>
  <p class="lede">Murfreesboro.com’s tour of the new shop singled them out: specialty drinks with personal connections, like the “trash can milkshakes,” inspired by a summer-camp tradition — served at the counter at Ivy on Spring on East State Street.</p>
</div></section>
<section class="band paper"><div class="wrap">
  <div class="bandhead"><p class="kicker">The order</p><h2>Named by the press. Made at the counter.</h2>
  <p class="sub">What the opening coverage reported — the rest, you find out on your first visit.</p></div>
  <div class="cards3">
    <article class="card">
      <svg viewBox="0 0 64 64" aria-hidden="true"><path d="M16 8h32l-4 34a6 6 0 0 1-6 5.4A6 6 0 0 1 32 42a6 6 0 0 1-6 5.4A6 6 0 0 1 20 42L16 8Z" fill="none" stroke="currentColor" stroke-width="3.6" stroke-linejoin="round"/><path d="M18 8c4 14 6 24 6 34M46 8c-4 14-6 24-6 34M24 52h16l-2 5H26l-2-5Z" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"/></svg>
      <h3>The name is the story</h3>
      <p>The milkshakes are named after a summer-camp tradition, as shared in Murfreesboro.com’s opening-week tour of the shop.</p>
    </article>
    <article class="card">
      <svg viewBox="0 0 64 64" aria-hidden="true"><path d="M32 12v40M22 12v40M42 12v40M14 22h36" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" fill="none"/><path d="M14 12h36v40H14z" fill="none" stroke="currentColor" stroke-width="3.6"/></svg>
      <h3>Ask for it at the counter</h3>
      <p>Drinks are ordered at the register and made while you wait. The board carries current prices and specials.</p>
    </article>
    <article class="card">
      <svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="22" r="11" fill="none" stroke="currentColor" stroke-width="3.6"/><path d="M12 54c2-12 10-18 20-18s18 6 20 18" fill="none" stroke="currentColor" stroke-width="3.6" stroke-linecap="round"/></svg>
      <h3>Plan the family stop</h3>
      <p>The shop is open Tuesday–Saturday, 7 a.m.–3 p.m., and plans games and kids’ toys for young visitors.</p>
    </article>
  </div>
  <p class="minrow"><a href="/coffee">Coffee &amp; seasonal drinks</a><a href="/boutique-murfreesboro">Shop the boutique</a><a href="/visit">Hours &amp; directions</a></p>
</div></section>
<section class="band light story"><div class="wrap">
  <div class="bandhead"><p class="kicker">Why milkshakes?</p><h2>Because camp was that good.</h2></div>
  <blockquote class="pull">Specialty drinks with personal connections — like the trash can milkshake, inspired by a summer-camp tradition.
    <cite>— Murfreesboro.com’s tour of Ivy on Spring, paraphrased</cite>
  </blockquote>
  <div class="body"><p>The shop leans on memory and small-town fun: drinks named for things people actually did, a pastry case from local bakers, and a room laid out for families and gatherings. The tour shared the story from the drink names to the décor — you can judge the shakes for yourself during open hours.</p>
  <p class="srcline">Sourced from Murfreesboro.com and BoroPulse coverage. Current prices and specials are posted on the counter board.</p></div>
  <span class="accent-rule" aria-hidden="true"></span>
</div></section>
'''
TC_FAQ = [
  ("Are trash can milkshakes really on the menu?", "Murfreesboro.com’s opening coverage names them among the shop’s specialty drinks. The counter board has the current list and prices."),
  ("When can I try one?", "Tuesday–Saturday, 7 a.m.–3 p.m., at 203 East State Street, Murfreesboro, TN 37130."),
  ("What else should I order?", "Brewed and drip coffee, specialty and seasonal drinks, and pastries from local bakers — see the coffee page for what the press reported."),
]
page("Trash Can Milkshakes &amp; Signature Drinks — Ivy on Spring, Murfreesboro TN",
     "Ivy on Spring serves trash can milkshakes inspired by a summer-camp tradition, named by Murfreesboro.com coverage, plus specialty and seasonal drinks at 203 East State Street.",
     "/trash-can-milkshakes-murfreesboro",
     TC_BODY + faq_band(TC_FAQ),
     [ld_crumb("Trash can milkshakes", "/trash-can-milkshakes-murfreesboro", [("Home", "/"), ("Coffee", "/coffee")]),
      ld_faq(TC_FAQ),
      ld_service("Signature drinks and trash can milkshakes", "Specialty drinks with personal stories — including trash can milkshakes inspired by a summer-camp tradition.", "/trash-can-milkshakes-murfreesboro")],
     og_title="Trash can milkshakes — Ivy on Spring, Murfreesboro",
     tw_title="Trash can milkshakes — Ivy on Spring, Murfreesboro")

# ------------------------------------------------------------------ /boutique-murfreesboro
BT_BODY = '''
<section class="pagehero"><div class="wrap">
  <p class="crumb"><a href="/">Home</a> › Boutique &amp; consignments</p>
  <h1>A boutique built around Murfreesboro’s own makers.</h1>
  <p class="lede">Alongside the counter, Ivy on Spring runs a vendor space filled with products from local small businesses — the BoroPulse coverage calls it exactly that. The goods come from the makers themselves, stocked on consignment.</p>
</div></section>
<section class="band paper"><div class="wrap">
  <div class="bandhead"><p class="kicker">On the shelves</p><h2>Local goods, sold by the people who make them.</h2>
  <p class="sub">Every visit, something on the shelves came from a Murfreesboro-area small business.</p></div>
  <div class="rules">
    <div class="rule"><p class="rname">A true vendor space</p><p class="rnote">BoroPulse describes the boutique as “a vendor space featuring products from local small businesses.”</p></div>
    <div class="rule"><p class="rname">Gifts and finds</p><p class="rnote">Goods from local makers — easy gifts, and things you won’t find at a chain.</p></div>
    <div class="rule"><p class="rname">Consign your own goods</p><p class="rnote">The shop takes consignments — Ivy on Spring posts its own consignment interest form.</p></div>
  </div>
  <p class="minrow"><a href="''' + JOTFORM + '''" target="_blank" rel="noopener noreferrer">Consignment interest form</a><a href="/coffee">Coffee &amp; drinks</a><a href="/contact">Ask the shop a question</a></p>
</div></section>
<section class="band light story"><div class="wrap">
  <div class="bandhead"><p class="kicker">Why a boutique</p><h2>The shelves are part of the mission too.</h2></div>
  <blockquote class="pull">A coffee shop with a purpose, a vendor space for local small businesses, and an extension of a nonprofit’s work.
    <cite>— From the opening coverage on BoroPulse and Murfreesboro.com, paraphrased</cite>
  </blockquote>
  <div class="body"><p>Ivy on Spring is a project of Greenhouse Ministries, so the boutique isn’t decoration: the shop’s proceeds support the nonprofit’s work in Rutherford County, and the vendor shelves keep that work connected to other local businesses. Greenhouse Ministries’ own site lists consignment booth and building usage requests for the space.</p>
  <p class="srcline">Reported by BoroPulse and Murfreesboro.com; consignment requests listed on greenhousemin.org.</p></div>
  <span class="accent-rule" aria-hidden="true"></span>
</div></section>
'''
BT_FAQ = [
  ("Who sells in the Ivy on Spring boutique?", "Local small businesses. BoroPulse’s opening coverage describes the boutique as a vendor space featuring products from Murfreesboro-area makers."),
  ("How do I get my products in the boutique?", "The shop takes consignments. Fill out the Consignment Interest Form the shop publishes online, or ask at the counter during open hours."),
  ("Where is the boutique in Murfreesboro?", "Inside Ivy on Spring at 203 East State Street, Murfreesboro, TN 37130. Open Tuesday–Saturday, 7 a.m.–3 p.m."),
]
page("Local Vendor Boutique &amp; Consignment — Ivy on Spring, Murfreesboro TN",
     "A vendor boutique at Ivy on Spring featuring products from Murfreesboro-area small businesses, with consignment interest forms for local makers. 203 East State Street.",
     "/boutique-murfreesboro",
     BT_BODY + faq_band(BT_FAQ),
     [ld_crumb("Boutique & consignments", "/boutique-murfreesboro", [("Home", "/")]),
      ld_faq(BT_FAQ),
      ld_service("Local vendor boutique and consignment", "Boutique shelves stocked with products from local small businesses, with consignment space for Murfreesboro-area makers.", "/boutique-murfreesboro")],
     og_title="A boutique of Murfreesboro’s own makers — Ivy on Spring",
     tw_title="A boutique of Murfreesboro’s own makers — Ivy on Spring")

# ------------------------------------------------------------------ /mission
MS_BODY = '''
<section class="pagehero"><div class="wrap">
  <p class="crumb"><a href="/">Home</a> › Our mission</p>
  <h1>The mission behind the coffee.</h1>
  <p class="lede">Ivy on Spring is not just a shop with a donation jar. It is a project of Greenhouse Ministries, a Murfreesboro-based nonprofit — the café exists to keep that work going.</p>
</div></section>
<section class="band light story"><div class="wrap">
  <div class="bandhead"><p class="kicker">In their words</p><h2>Why a coffee shop?</h2></div>
  <blockquote class="pull">“Ivy On Spring is part of our new vision to plant hope in the ’Boro through other creative ways.”
    <cite>— Greenhouse Ministries, on its own site</cite>
  </blockquote>
  <div class="body"><p>Greenhouse Ministries describes itself as growing connection-based relationships and serving the underserved in Murfreesboro and Rutherford County through local volunteers. The opening coverage — Murfreesboro.com, BoroPulse, WGNS — reported the coffee shop as an extension of that mission, with proceeds supporting the ministry’s work in the community.</p>
  <p>So the business model is the mission model: specialty drinks, a pastry case from local bakers, and a boutique of local makers, all under one roof on East State Street — and what the shop earns goes back to the ministry’s work in Rutherford County.</p>
  <p class="srcline">Quote from greenhousemin.org’s Ivy on Spring page; coverage from Murfreesboro.com, BoroPulse, and WGNS.</p></div>
  <span class="accent-rule" aria-hidden="true"></span>
</div></section>
<section class="band darker"><div class="wrap">
  <div class="bandhead"><p class="kicker">How to back it</p><h2>Three easy ways to help the work.</h2>
  <p class="sub">No mailing lists, no donation pressure — just show up like you would at any good coffee shop.</p></div>
  <div class="rules">
    <div class="rule"><p class="rname">Order at the counter</p><p class="rnote">Coffee, milkshakes, pastries — purchases fund the ministry’s work in Rutherford County.</p></div>
    <div class="rule"><p class="rname">Shop the boutique</p><p class="rnote">Buys go to local makers, and the vendor space supports the shop’s mission.</p></div>
    <div class="rule"><p class="rname">Use the space</p><p class="rnote">After-hours rentals and gatherings are available — <a href="/visit">see the visit page</a> to ask.</p></div>
  </div>
  <p class="minrow"><a href="/coffee">See the menu story</a><a href="/boutique-murfreesboro">Meet the vendors</a><a href="/contact">Send the shop a note</a></p>
</div></section>
'''
MS_FAQ = [
  ("Where does the money go?", "Murfreesboro.com’s coverage reports that proceeds from Ivy on Spring support Greenhouse Ministries and its work in the community; the ministry serves Murfreesboro and Rutherford County through local volunteers."),
  ("Who runs Ivy on Spring?", "It is operated as a project of Greenhouse Ministries, the Murfreesboro-based nonprofit whose site lists Ivy on Spring among its ministries."),
  ("Is Greenhouse Ministries located in the coffee shop?", "Ivy on Spring is a ministry project of Greenhouse Ministries at 203 East State Street; the ministry’s own site (greenhousemin.org) covers the wider work and links the shop."),
]
page("Our Mission &amp; Greenhouse Ministries — Ivy on Spring, Murfreesboro TN",
     "Ivy on Spring is a coffee shop and boutique operated as a project of Greenhouse Ministries, a Murfreesboro-based nonprofit. Proceeds support its work in Rutherford County.",
     "/mission",
     MS_BODY + faq_band(MS_FAQ),
     [ld_crumb("Our mission", "/mission", [("Home", "/")]),
      ld_faq(MS_FAQ),
      {"@context": "https://schema.org", "@type": "AboutPage", "name": "Our mission — Greenhouse Ministries",
       "url": ORIGIN + "/mission", "mainEntity": {"@type": "Organization", "name": "Greenhouse Ministries",
       "url": "https://greenhousemin.org/", "description": "A Murfreesboro-based nonprofit that grows connection-based relationships and serves the underserved in Murfreesboro and Rutherford County through local volunteers."}}],
     og_title="A coffee shop that doubles as mission work — Ivy on Spring",
     tw_title="A coffee shop that doubles as mission work — Ivy on Spring")

# ------------------------------------------------------------------ /visit
VS_BODY = '''
<section class="pagehero"><div class="wrap">
  <p class="crumb"><a href="/">Home</a> › Visit &amp; rentals</p>
  <h1>Hours, directions, and renting the space after hours.</h1>
  <p class="lede">Open all week midweek-plus-weekend: Tuesday–Saturday, 7 a.m. to 3 p.m., at 203 East State Street in downtown Murfreesboro. The space is also available for after-hours rentals and gatherings.</p>
</div></section>
<section class="band light"><div class="wrap visitgrid">
  <div class="visitinfo">
    <p class="kicker">Find us</p>
    <h2>On East State Street, downtown Murfreesboro.</h2>
    <p class="addr"><a class="dlink" href="''' + MAPQ_PLAIN + '''" target="_blank" rel="noopener noreferrer">203 East State Street, Murfreesboro, TN 37130</a></p>
    <p class="hours-line">Open Tuesday–Saturday, 7 a.m.–3 p.m. Closed Sunday &amp; Monday.</p>
    <p class="visitnote">Call (615) 494-0499 or <a class="dlink" href="/contact">send a note</a> about rentals, gatherings, and large orders.</p>
  </div>
  <div class="mapcell">
    <iframe title="Map showing 203 East State Street, Murfreesboro, TN 37130" src="https://www.google.com/maps?q=203%20East%20State%20Street%2C%20Murfreesboro%2C%20TN%2037130&amp;output=embed" loading="eager"></iframe>
  </div>
</div></section>
<section class="band paper"><div class="wrap">
  <div class="bandhead"><p class="kicker">What the space does</p><h2>A coffee shop by day, a gathering place after.</h2>
  <p class="sub">What the opening coverage reported about the room itself.</p></div>
  <div class="rules">
    <div class="rule"><p class="rname">After-hours rentals</p><p class="rnote">Murfreesboro.com reported the space is available for after-hours rentals and gatherings.</p></div>
    <div class="rule"><p class="rname">Building usage requests</p><p class="rnote">Greenhouse Ministries’ site lists a building usage request for the space — or just <a href="/contact">send a note</a>.</p></div>
    <div class="rule"><p class="rname">Live music plans</p><p class="rnote">BoroPulse reported plans for coffee-shop-style live music and a meeting space.</p></div>
    <div class="rule"><p class="rname">Games &amp; kids’ toys</p><p class="rnote">The opening tour reported plans for games and toys for young visitors.</p></div>
    <div class="rule"><p class="rname">Small-town theme</p><p class="rnote">The shop is decorated with a small-town theme, per the opening coverage.</p></div>
    <div class="rule"><p class="rname">Getting here</p><p class="rnote">203 East State Street, Murfreesboro TN 37130 — use the directions link; parking options near the shop aren’t posted here.</p></div>
  </div>
  <p class="minrow"><a href="''' + MAPQ_PLAIN + '''" target="_blank" rel="noopener noreferrer">Directions</a><a href="/contact">Ask about rentals</a><a href="/coffee">Coffee &amp; drinks</a></p>
</div></section>
'''
VS_FAQ = [
  ("When is Ivy on Spring open?", "Tuesday through Saturday, 7 a.m.–3 p.m. The shop is closed Sunday and Monday."),
  ("Can I rent the space after hours?", "Yes — Murfreesboro.com’s coverage reports after-hours rentals and gatherings are available, and Greenhouse Ministries’ site lists building usage requests. Call (615) 494-0499 or send a note from this site."),
  ("Is there parking near the shop?", "Parking options near 203 East State Street aren’t listed on this site. Call the shop during open hours and they’ll tell you what’s closest."),
  ("Can I call before coming?", "Sure — (615) 494-0499 during open hours, Tuesday–Saturday 7 a.m.–3 p.m."),
]
page("Hours, Directions &amp; After-Hours Rentals — Ivy on Spring, Murfreesboro TN",
     "Visit Ivy on Spring: Tuesday–Saturday 7 a.m.–3 p.m. at 203 East State Street, Murfreesboro TN 37130. After-hours rentals, live music plans, and meeting space.",
     "/visit",
     VS_BODY + faq_band(VS_FAQ),
     [ld_crumb("Visit & rentals", "/visit", [("Home", "/")]),
      ld_faq(VS_FAQ),
      ld_service("After-hours space rentals and events", "The Ivy on Spring shop space is available for after-hours rentals, gatherings, and events beyond regular open hours.", "/visit")],
     og_title="Hours, directions, and after-hours rentals — Ivy on Spring",
     tw_title="Hours, directions, and after-hours rentals — Ivy on Spring")

# ------------------------------------------------------------------ /contact
CT_BODY = '''
<section class="pagehero"><div class="wrap">
  <p class="crumb"><a href="/">Home</a> › Contact</p>
  <h1>Send a note to Ivy on Spring.</h1>
  <p class="lede">Rentals, consignment, big orders, or a question about the shop — use the form below, call during open hours, or simply come by. Open Tuesday–Saturday, 7 a.m.–3 p.m.</p>
</div></section>
<section class="band light"><div class="wrap cformwrap">
  <form class="contact-form" method="post" action="/contact">
    <div class="frow"><label for="name">Your name</label><input id="name" name="name" type="text" required autocomplete="name" placeholder="Jamie Watkins"></div>
    <div class="frow"><label for="email">Email</label><input id="email" name="email" type="email" required autocomplete="email" placeholder="jamie@example.com"></div>
    <div class="frow"><label for="message">Message</label><textarea id="message" name="message" required placeholder="Tell us about the rental, consignment, order, or question"></textarea></div>
    <p class="formnote">Notes go straight to the shop team’s inbox. Phone: <a class="dlink" href="tel:+161****0499">(615) 494-0499</a>.</p>
    <input class="btn" type="submit" value="Send to the shop">
  </form>
  <div class="contactinfo">
    <h2>Go in person</h2>
    <p class="addr"><a class="dlink" href="''' + MAPQ_PLAIN + '''" target="_blank" rel="noopener noreferrer">203 East State Street<br>Murfreesboro, TN 37130</a></p>
    <p class="info-hours"><strong>Tuesday</strong><span>7 a.m.–3 p.m.</span><strong>Wednesday</strong><span>7 a.m.–3 p.m.</span><strong>Thursday</strong><span>7 a.m.–3 p.m.</span><strong>Friday</strong><span>7 a.m.–3 p.m.</span><strong>Saturday</strong><span>7 a.m.–3 p.m.</span><strong>Sunday</strong><span>Closed</span><strong>Monday</strong><span>Closed</span></p>
    <p class="info-tel"><a href="tel:+161****0499">(615) 494-0499</a></p>
    <p class="info-mail">Email: <a href="mailto:info@greenhousemin.org">info@greenhousemin.org</a></p>
  </div>
</div></section>
<section class="band darker ctaband"><div class="wrap">
  <h2>Prefer to just show up?</h2>
  <p class="sub">The counter is open Tuesday–Saturday from 7 a.m. — coffee, milkshakes, and the boutique shelves.</p>
  <div class="ctarow">
    <a class="btn fill" href="''' + MAPQ_PLAIN + '''" target="_blank" rel="noopener noreferrer">Get directions</a>
    <a class="btn ghost" href="tel:+161****0499">Call the shop</a>
  </div>
</div></section>
'''
CT_FAQ = [
  ("How do I reach the shop?", "Call (615) 494-0499 during open hours, email info@greenhousemin.org, use the form on this page, or come by 203 East State Street, Tuesday–Saturday 7 a.m.–3 p.m."),
  ("How do I book the space after hours?", "Call during open hours or send a note through this form and say what you need — Murfreesboro.com’s coverage reports after-hours rentals and gatherings are available."),
  ("I want to consign my products — where do I start?", "Use the Consignment Interest Form the shop publishes online, or send a note here and the shop team will point you the right way."),
]
page("Contact &amp; Directions — Ivy on Spring, Murfreesboro TN",
     "Contact Ivy on Spring in Murfreesboro: call (615) 494-0499, send a note, or visit at 203 East State Street, Tuesday–Saturday 7 a.m.–3 p.m.",
     "/contact",
     CT_BODY + faq_band(CT_FAQ),
     [ld_crumb("Contact", "/contact", [("Home", "/")]), ld_faq(CT_FAQ)],
     og_title="Contact Ivy on Spring — Murfreesboro",
     tw_title="Contact Ivy on Spring — Murfreesboro")

# ------------------------------------------------------------------ /privacy
PR_BODY = '''
<section class="utilhero"><div class="utilwrap">
  <p class="kicker">Privacy</p>
  <h1>Website Privacy Notice</h1>
  <p class="lede">Short version: this site does not track you and runs no third-party scripts. If you send a note, the shop keeps what it needs to answer.</p>
</div></section>
<section class="band light"><div class="wrap story">
  <div class="bandhead"><p class="kicker">Plain-English privacy</p><h2>What happens on this site.</h2></div>
  <div class="body">
    <p>This site sets no cookies and stores no browsing histories. The pages are static HTML; there is no advertising or analytics software, and no third-party JavaScript loads. Visiting is anonymous.</p>
    <p>If you use the contact form, the name, email address, and message you provide are used only to reply to your note about Ivy on Spring — orders, rentals, consignment, or questions. The form sends your note by email, and the server processes it transiently when you submit.</p>
    <p>Pages that show the location map load the map image from Google when you open them, which passes your IP address to Google for that image. This site itself collects no other visitor data.</p>
    <p>This site was custom-built for the shop as a small static site — no site-builder platform, no ad trackers, no analytics cookies. Questions about this notice are welcome at the counter, through the contact form, or at Ivy on Spring, 203 East State Street, Murfreesboro, TN 37130.</p>
    <p class="srcline">© 2026 Ivy on Spring. A project of Greenhouse Ministries.</p>
  </div>
  <span class="accent-rule" aria-hidden="true"></span>
</div></section>
'''
page("Website Privacy Notice — Ivy on Spring, Murfreesboro TN",
     "Ivy on Spring’s website sets no cookies, runs no third-party scripts, and keeps contact-form details only to answer your note.",
     "/privacy", PR_BODY,
     [ld_crumb("Website Privacy Notice", "/privacy", [("Home", "/")])],
     og_title="Website Privacy Notice — Ivy on Spring", tw_title="Website Privacy Notice — Ivy on Spring")

# ------------------------------------------------------------------ 404 + thanks
E404 = page("Page Not Found — Ivy on Spring, Murfreesboro TN",
        "That page doesn’t exist on the Ivy on Spring site. Start from the home page.", "/404",
        '''<section class="utilhero"><div class="utilwrap">
  <p class="kicker">Error 404</p><h1>That page isn’t here.</h1>
  <p class="lede">Use one of the links below — or head for the counter.</p>
  <div class="ctarow"><a class="btn fill" href="/">Go to the home page</a><a class="btn ghost" href="/coffee">See the coffee</a></div>
</div></section>''')
THANKS = page("Note Received — Ivy on Spring, Murfreesboro TN",
        "Your note reached Ivy on Spring. The shop team will get back to you.", "/thanks",
        '''<section class="utilhero"><div class="utilwrap">
  <p class="kicker">Note received</p><h1>Your note reached the shop.</h1>
  <p class="lede">Thanks for writing — the team will get back to you. Need directions in the meantime? The counter is open Tuesday–Saturday from 7 a.m.</p>
  <div class="ctarow"><a class="btn fill" href="''' + MAPQ_PLAIN + '''" target="_blank" rel="noopener noreferrer">Get directions</a><a class="btn ghost" href="/">Back to the home page</a></div>
</div></section>''')
util_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": ORIGIN + "/"}]}
E404 = E404.replace("<main id=\"main\">", '<main id="main">\n<script type="application/ld+json">\n' + json.dumps(util_ld, indent=2) + '\n</script>')
THANKS = THANKS.replace("<main id=\"main\">", '<main id="main">\n<script type="application/ld+json">\n' + json.dumps(util_ld, indent=2) + '\n</script>')

# ------------------------------------------------------------------ assets
FAVICON = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#16301F"/><path d="M32 9c-10.5 0-18 7.6-18 17 0 10.5 8.6 20 18 28.5C41.4 46 50 36.5 50 26c0-9.4-7.5-17-18-17Z" fill="none" stroke="#F4EFE2" stroke-width="4.5" stroke-linejoin="round"/><path d="M32 20v27" stroke="#F4EFE2" stroke-width="4" stroke-linecap="round"/></svg>'''
SITEMAP = '''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>''' + ORIGIN + '''/</loc><lastmod>2026-12-03</lastmod></url>
  <url><loc>''' + ORIGIN + '''/coffee</loc><lastmod>2026-12-03</lastmod></url>
  <url><loc>''' + ORIGIN + '''/trash-can-milkshakes-murfreesboro</loc><lastmod>2026-12-03</lastmod></url>
  <url><loc>''' + ORIGIN + '''/boutique-murfreesboro</loc><lastmod>2026-12-03</lastmod></url>
  <url><loc>''' + ORIGIN + '''/mission</loc><lastmod>2026-12-03</lastmod></url>
  <url><loc>''' + ORIGIN + '''/visit</loc><lastmod>2026-12-03</lastmod></url>
  <url><loc>''' + ORIGIN + '''/contact</loc><lastmod>2026-12-03</lastmod></url>
  <url><loc>''' + ORIGIN + '''/privacy</loc><lastmod>2026-12-03</lastmod></url>
</urlset>
'''
ROBOTS = '''User-agent: Any
Allow: /
Clean-param: ref /
Sitemap: ''' + ORIGIN + '''/sitemap.xml
Host: ivy-on-spring-murfreesboro-demo.up.railway.app
'''
def _w(name, content):
    with open(os.path.join(PUB, name), "wb") as f: f.write(content.encode("utf-8"))

COMPOSED = {"404.html": E404, "thanks.html": THANKS}
COMPOSED["coffee.html"] = page("Coffee, Seasonal Drinks &amp; Pastries — Ivy on Spring, Murfreesboro TN",
     "Brewed and drip coffee, seasonal specials, specialty drinks including trash can milkshakes, and pastries from local bakers at Ivy on Spring, 203 East State Street, Murfreesboro TN.",
     "/coffee", COFFEE_BODY + faq_band(COFFEE_FAQ),
     [ld_crumb("Coffee & drinks", "/coffee", [("Home", "/")]), ld_faq(COFFEE_FAQ),
      ld_service("Coffee and drinks counter", "Brewed coffee, specialty and seasonal drinks, trash can milkshakes, and pastries from local bakers.", "/coffee")],
     og_title="Coffee, seasonal specials, and trash can milkshakes — Ivy on Spring",
     tw_title="Coffee, seasonal specials, and trash can milkshakes — Ivy on Spring")
COMPOSED["trash-can-milkshakes-murfreesboro.html"] = page("Trash Can Milkshakes &amp; Signature Drinks — Ivy on Spring, Murfreesboro TN",
     "Ivy on Spring serves trash can milkshakes inspired by a summer-camp tradition, named by Murfreesboro.com coverage, plus specialty and seasonal drinks at 203 East State Street.",
     "/trash-can-milkshakes-murfreesboro", TC_BODY + faq_band(TC_FAQ),
     [ld_crumb("Trash can milkshakes", "/trash-can-milkshakes-murfreesboro", [("Home", "/"), ("Coffee", "/coffee")]),
      ld_faq(TC_FAQ),
      ld_service("Signature drinks and trash can milkshakes", "Specialty drinks with personal stories — including trash can milkshakes inspired by a summer-camp tradition.", "/trash-can-milkshakes-murfreesboro")],
     og_title="Trash can milkshakes — Ivy on Spring, Murfreesboro",
     tw_title="Trash can milkshakes — Ivy on Spring, Murfreesboro")
COMPOSED["boutique-murfreesboro.html"] = page("Local Vendor Boutique &amp; Consignment — Ivy on Spring, Murfreesboro TN",
     "A vendor boutique at Ivy on Spring featuring products from Murfreesboro-area small businesses, with consignment interest forms for local makers. 203 East State Street.",
     "/boutique-murfreesboro", BT_BODY + faq_band(BT_FAQ),
     [ld_crumb("Boutique & consignments", "/boutique-murfreesboro", [("Home", "/")]), ld_faq(BT_FAQ),
      ld_service("Local vendor boutique and consignment", "Boutique shelves stocked with products from local small businesses, with consignment space for Murfreesboro-area makers.", "/boutique-murfreesboro")],
     og_title="A boutique of Murfreesboro’s own makers — Ivy on Spring",
     tw_title="A boutique of Murfreesboro’s own makers — Ivy on Spring")
COMPOSED["mission.html"] = page("Our Mission &amp; Greenhouse Ministries — Ivy on Spring, Murfreesboro TN",
     "Ivy on Spring is a coffee shop and boutique operated as a project of Greenhouse Ministries, a Murfreesboro-based nonprofit. Proceeds support its work in Rutherford County.",
     "/mission", MS_BODY + faq_band(MS_FAQ),
     [ld_crumb("Our mission", "/mission", [("Home", "/")]), ld_faq(MS_FAQ),
      {"@context": "https://schema.org", "@type": "AboutPage", "name": "Our mission — Greenhouse Ministries",
       "url": ORIGIN + "/mission", "mainEntity": {"@type": "Organization", "name": "Greenhouse Ministries",
       "url": "https://greenhousemin.org/", "description": "A Murfreesboro-based nonprofit that grows connection-based relationships and serves the underserved in Murfreesboro and Rutherford County through local volunteers."}}],
     og_title="A coffee shop that doubles as mission work — Ivy on Spring",
     tw_title="A coffee shop that doubles as mission work — Ivy on Spring")
COMPOSED["visit.html"] = page("Hours, Directions &amp; After-Hours Rentals — Ivy on Spring, Murfreesboro TN",
     "Visit Ivy on Spring: Tuesday–Saturday 7 a.m.–3 p.m. at 203 East State Street, Murfreesboro TN 37130. After-hours rentals, live music plans, and meeting space.",
     "/visit", VS_BODY + faq_band(VS_FAQ),
     [ld_crumb("Visit & rentals", "/visit", [("Home", "/")]), ld_faq(VS_FAQ),
      ld_service("After-hours space rentals and events", "The Ivy on Spring shop space is available for after-hours rentals, gatherings, and events beyond regular open hours.", "/visit")],
     og_title="Hours, directions, and after-hours rentals — Ivy on Spring",
     tw_title="Hours, directions, and after-hours rentals — Ivy on Spring")
COMPOSED["contact.html"] = page("Contact &amp; Directions — Ivy on Spring, Murfreesboro TN",
     "Contact Ivy on Spring in Murfreesboro: call (615) 494-0499, send a note, or visit at 203 East State Street, Tuesday–Saturday 7 a.m.–3 p.m.",
     "/contact", CT_BODY + faq_band(CT_FAQ),
     [ld_crumb("Contact", "/contact", [("Home", "/")]), ld_faq(CT_FAQ)],
     og_title="Contact Ivy on Spring — Murfreesboro",
     tw_title="Contact Ivy on Spring — Murfreesboro")
COMPOSED["privacy.html"] = page("Website Privacy Notice — Ivy on Spring, Murfreesboro TN",
     "Ivy on Spring’s website sets no cookies, runs no third-party scripts, and keeps contact-form details only to answer your note.",
     "/privacy", PR_BODY, [ld_crumb("Website Privacy Notice", "/privacy", [("Home", "/")])],
     og_title="Website Privacy Notice — Ivy on Spring", tw_title="Website Privacy Notice — Ivy on Spring")
for name in ["coffee.html", "trash-can-milkshakes-murfreesboro.html", "boutique-murfreesboro.html",
             "mission.html", "visit.html", "contact.html", "privacy.html", "404.html", "thanks.html"]:
    _w(name, COMPOSED[name])
_w("favicon.svg", FAVICON); _w("sitemap.xml", SITEMAP); _w("robots.txt", ROBOTS)
for slug, u in {"/": "index.html", "/coffee": "coffee.html", "/trash-can-milkshakes-murfreesboro": "trash-can-milkshakes-murfreesboro.html",
                "/boutique-murfreesboro": "boutique-murfreesboro.html", "/mission": "mission.html", "/visit": "visit.html",
                "/contact": "contact.html", "/privacy": "privacy.html"}.items():
    sm = '<url><loc>{}{}</loc><lastmod>2026-12-03</lastmod></url>'.format(ORIGIN, slug)
    assert sm.encode() in SITEMAP.encode(), slug

# gen integrity checks
pages_gen = {k: open(os.path.join(PUB, k), "rb").read() for k in list(COMPOSED) + ["index.html", "robots.txt", "favicon.svg", "sitemap.xml"]}
for k, b in pages_gen.items():
    if k.endswith(".html"):
        assert b'<link rel="icon"' in b and b"<link rel=\"stylesheet\" href=\"/style.css\">" in b, k
        assert b"https://ivy-on-spring-murfreesboro-demo.up.railway.app" in b, k
        assert (b"/coffee" in b) or k in ("coffee.html",), k
        assert b'alt="' in b or not re.search(rb'<img(?!.*?alt=)[^>]*>', b), k
assert pages_gen["404.html"].count(b"<main") == 1, "404"
assert pages_gen["robots.txt"].count(b"Sitemap:") == 1 and b"Sitemap: https://ivy-on-spring-murfreesboro-demo" in pages_gen["robots.txt"]
for k in ("coffee.html", "trash-can-milkshakes-murfreesboro.html", "boutique-murfreesboro.html", "mission.html", "visit.html", "contact.html", "privacy.html"):
    assert pages_gen[k].count(b"main id=\"main\"") == 1, k
    assert b'<link rel="canonical"' in pages_gen[k], k
    assert pages_gen[k].count(b"<main") == 1, k
    assert b"<footer" in pages_gen[k], k
    assert b"https://ivy-on-spring-murfreesboro-demo" in pages_gen[k], k
import re
print("gen check: all pages complete")
print("index.html 261->authored; coffee", len(COMPOSED["coffee.html"]), "bytes … done")
