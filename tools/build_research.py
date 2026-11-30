#!/usr/bin/env python3
"""Build research.html, the open-science page.

    python3 tools/build_research.py

The catalogue below is the single record of what is published, what each item
was checked against, and its status. The nav and footer are read out of
index.html, the same way tools/build_products.py does it, so this page cannot
drift from the rest of the site.

Rules for editing the catalogue:
  - "check" says what the item was verified against. If nothing, say so.
  - Counts (tests, values, references) are copied from the repositories. Update
    AS_OF when you update them.
  - Set PUBLIC_SOURCE to True only once the GitHub repositories are public.
    Until then the page offers source on request instead of dead links.
"""
import os
from html import escape as esc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
NAV = IDX[IDX.index('<header class="nav"'):IDX.index('</header>') + len('</header>')]
FOOT = IDX[IDX.index('<footer>'):IDX.index('</footer>') + len('</footer>')]

AS_OF = "30 November 2026"
PUBLIC_SOURCE = False
GITHUB = "https://github.com/CamSouza13/"
MAIL = "cameron@orbitalecology.com"

OK, DRAFT, DESIGN, OPEN = ("ok", "Tested"), ("", "Draft"), ("", "Design only"), ("dr", "Unchecked")

#: status, name, what it does, what it was checked against, link
TOOLS = [
    (OK, "Closure calculator", "Element closure from a mass-transfer ledger, and exchange rate from a tracer decay record.",
     "Budgets, closure and the decay fit match the closedloop package in 17 cross-language tests.", "lab/closure/"),
    (OK, "System designer", "Steady-state balances for crew life support, recirculating aquaculture, aquaponics and hydroponics, with a printable design report.",
     "Every output is compared with its reference function. Reproduces the published biofilter flow of 2,453,333 L per day (Losordo and DeLong 2015).", "lab/designer/"),
    (OK, "Nutrient manager", "Uptake, days to depletion and salt corrections from two reservoir assays.",
     "Solver matches SciPy on random problems. Recipes reproduce the Hoagland solution.", "lab/nutrients/"),
    (OK, "Network analysis", "Throughflow, cycling and ascendency for a steady-state compartment model.",
     "Published values for the oyster reef and Cone Spring models.", "lab/network/"),
    (OK, "Crop area sizing", "Growing area that balances crew oxygen, carbon dioxide and food demand.",
     "Stoichiometric factors match the closedloop package.", "lab/sizing/"),
    (DRAFT, "Reporting checklist", "Score what a study reports against a minimum-information checklist, and export the record.",
     "Output validates against the schemas. The checklists are version 0.1 and have one author.", "lab/checklist/"),
    (OPEN, "Closed-system dataset", "55 source-tracked values from 11 sources, searchable and downloadable.",
     "41 values were confirmed by a second machine read and 14 were read once. None has been checked by a person.", "lab/data/"),
    (OK, "Model benchmark", "Mass-balance simulators scored on nine scenarios with exact solutions.",
     "Two independent simulators pass all nine. No outside group has submitted.", "lab/benchmark/"),
]

#: status, name, repository, what it does, what it was checked against, tests
SOFTWARE = [
    (OK, "enaflow", "enaflow", "Flow-based ecological network analysis in Python.",
     "Published values for the oyster reef and Cone Spring models.", 128),
    (OK, "closedloop", "closedloop", "Element accounting, closure metrics, leak-rate fitting, a conserving simulator and a conservation audit.",
     "Analytic solutions and element conservation to solver tolerance.", 91),
    (OK, "chamberlog", "chamberlog", "A common format for chamber and water telemetry, with a converter, operator report and ingest service.",
     "Round-trip, validation and HTTP tests. No vendor importers yet.", 72),
    (OK, "blss-benchmark", "blss-benchmark", "Reference scenarios, scoring and a leaderboard for mass-balance models.",
     "Closed-form solutions, cross-checked by independent numerical integration.", 41),
    (OK, "hydroloop", "hydroloop", "Nutrient recipes and corrections, light and energy budgets, water balance and planting schedules.",
     "The Hoagland solution. Light, water and schedule modules are checked by hand calculation only.", 39),
    (OK, "rasbudget", "rasbudget", "Nitrogen, oxygen, carbon dioxide, solids and feed budgets for recirculating aquaculture.",
     "The worked example of Losordo and DeLong (2015).", 29),
    (OK, "bioloops", "bioloops", "Balances for algae cultures, compost mixes, anaerobic digesters and insect bioconversion.",
     "The Cornell compost mixture example and the Buswell methane yield.", 20),
]

DATA = [
    (OPEN, "Closed ecological system dataset", "ces-dataset", "Facility and experiment values with a source, a locator and a verification level on every row.",
     "Schema validator passes. 0 of 55 values checked by a person."),
    (DRAFT, "Minimum-information checklists", "ces-dataset", "Four draft reporting checklists: closed ecological systems, hydroponics, recirculating aquaculture and aquaponics.",
     "Machine-readable schemas. Not yet reviewed by another group."),
    (OK, "Space biogeochemistry bibliography", "space-biogeochemistry-literature", "26 tagged references on element cycling in closed systems.",
     "21 citations verified complete. 5 are marked incomplete."),
    (OK, "Closed systems course", "closed-systems-course", "Six teaching notebooks with solutions, from element accounting to sizing.",
     "Every notebook executes end to end."),
    (DESIGN, "Chamber sensor node and benchtop kit", "chamber-node", "Firmware, logger and gas-exchange analysis for a sealed chamber, with a kit design and protocol.",
     "Logic tested against stand-in sensors. No hardware has been built."),
]

TESTS = sum(t[5] for t in SOFTWARE) + 40 + 13 + 31 + 7  # dataset, designer, chamber node, bibliography


def chip(status):
    cls, label = status
    return '<span class="st2%s">%s</span>' % (" " + cls if cls else "", label)


def source(repo):
    if PUBLIC_SOURCE:
        return '<a href="%s%s" target="_blank" rel="noopener">Source &rarr;</a>' % (GITHUB, repo)
    return '<a href="mailto:%s?subject=%s">Request source</a>' % (MAIL, esc("Source request: " + repo).replace(" ", "%20"))


def tool_rows():
    return "".join(
        '<tr><td>%s</td><td class="nm"><b>%s</b><span>%s</span></td><td class="ck">%s</td>'
        '<td class="go"><a href="%s">Open &rarr;</a></td></tr>' % (chip(s), esc(n), esc(d), esc(c), href)
        for s, n, d, c, href in TOOLS)


def soft_rows():
    return "".join(
        '<tr><td>%s</td><td class="nm"><b>%s</b><span>%s</span></td><td class="ck">%s %d tests.</td>'
        '<td class="go">%s</td></tr>' % (chip(s), esc(n), esc(d), esc(c), t, source(repo))
        for s, n, repo, d, c, t in SOFTWARE)


def data_rows():
    return "".join(
        '<tr><td>%s</td><td class="nm"><b>%s</b><span>%s</span></td><td class="ck">%s</td>'
        '<td class="go">%s</td></tr>' % (chip(s), esc(n), esc(d), esc(c), source(repo))
        for s, n, repo, d, c in DATA)


DESC = ("The methods, data and tools behind our work on closed living systems, "
        "published with what each one was checked against.")
THEAD = '<thead><tr><th>Status</th><th>%s</th><th>Checked against</th><th></th></tr></thead>'

PAGE = """<!doctype html><html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Research · Orbital Ecology</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="https://orbitalecology.com/research.html">
<meta property="og:title" content="Orbital Ecology · Research">
<meta property="og:description" content="%(desc)s">
<meta property="og:image" content="https://orbitalecology.com/assets/share-card.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/icon-512.png">
<link rel="stylesheet" href="assets/fonts.css">
<link rel="stylesheet" href="assets/oe.css">
<script>/* reveal-on-scroll is opt-in: if oe.js never runs, the safety timer drops the flag and every block stays visible */
var _d=document.documentElement;_d.classList.add("js");setTimeout(function(){if(!document.querySelector(".rv.shown"))_d.classList.remove("js");},1500);</script>
</head>
<body>
%(nav)s
<main class="rs">

<section class="wrap phd">
 <div class="grid">
  <div>
   <p class="lbl"><i></i>Research &middot; Open science</p>
   <h1>The open record.</h1>
   <p class="lede">The methods, data and tools behind our work on closed living systems, published
    with what each one was checked against.</p>
   <div class="acts">
    <a class="btn lg" href="#tools">Open the tools <span class="ar">&rarr;</span></a>
    <a class="btn lg gh" href="#papers">Papers <span class="ar">&rarr;</span></a>
   </div>
  </div>
  <figure class="fr rv zi" style="margin:0">
   <img src="assets/img/cupola.webp" alt="Earth seen from the cupola of the International Space Station" loading="lazy">
  </figure>
 </div>
</section>

<section class="wrap sec tight">
 <div class="hd2 rv">
  <p class="lbl">Why this page exists</p>
  <h2 class="dbl"><b>A method nobody can run is a claim.</b> So the working parts are here to be run.</h2>
 </div>
 <p class="lede rv">Closed-system science is spread across agencies, farms and laboratories that rarely
  share code or report the same quantities. We publish the pieces we needed and could not find: the
  accounting, the reference problems, the data with its sources attached, and the tools built on them.</p>
 <div class="nums rv">
  <div class="c"><div class="v">12</div>
   <p class="t">open projects across software, data, standards, teaching and hardware.</p>
   <p class="s">Version 0.1.0 throughout</p></div>
  <div class="c"><div class="v">%(tests)d</div>
   <p class="t">automated tests passing across the projects.</p>
   <p class="s">As of %(asof)s</p></div>
  <div class="c"><div class="v">8</div>
   <p class="t">tools that run in a browser, with nothing to install and nothing uploaded.</p>
   <p class="s">Listed below</p></div>
  <div class="c"><div class="v">0 / 55</div>
   <p class="t">dataset values checked by a person against the source. The rest of this page is
    held to the same plain accounting.</p>
   <p class="s">Human check outstanding</p></div>
 </div>
</section>

<section class="wrap sec tight" id="tools">
 <div class="hd2 rv">
  <p class="lbl">Tools</p>
  <h2>Run them here.</h2>
 </div>
 <p class="lede rv">Each tool is a single page. The calculation happens in your browser and no data
  leaves it. Every one has a worked example you can load.</p>
 <table class="rec rv">%(th_tool)s
  <tbody>%(tools)s</tbody></table>
</section>

<section class="wrap sec tight" id="software">
 <div class="hd2 rv">
  <p class="lbl">Software and data</p>
  <h2>The libraries underneath.</h2>
 </div>
 <p class="lede rv">Python packages under the MIT licence, except enaflow, which is GPL-3.0-or-later. No default parameter value
  ships unless it has a published source or follows from stoichiometry.</p>
 <h3 class="grp rv">Software</h3>
 <table class="rec rv">%(th_soft)s
  <tbody>%(soft)s</tbody></table>
 <h3 class="grp rv">Data, standards, teaching and hardware</h3>
 <table class="rec rv">%(th_data)s
  <tbody>%(data)s</tbody></table>
 <p class="fine2 rv">%(srcnote)s</p>
</section>

<section class="stmt">
 <div class="wrap inr">
  <p class="lbl rv">How to read the labels</p>
  <h2 class="rv">Tested is a narrower word than proven.</h2>
  <p class="rv">Nothing on this page has had outside peer review, and all of it was built with
   AI assistance and checked by the tests described here. Each label says exactly what stands behind an item, and no more.</p>
  <ul class="rv">
   <li><b>Tested.</b> Automated tests pass, and the row names what the item was checked against.
    Where that is a published value or an exact solution, the row says which.</li>
   <li><b>Draft.</b> Usable and machine-checked, and waiting on review by people outside this company.</li>
   <li><b>Unchecked.</b> Extracted by machine. No person has compared it with the source yet.</li>
   <li><b>Design only.</b> Written and tested in software. Never built or run as hardware.</li>
  </ul>
 </div>
</section>

<section class="wrap sec tight" id="papers">
 <div class="hd2 rv">
  <p class="lbl">Papers</p>
  <h2>What is written down.</h2>
 </div>
 <p class="lede rv">There are no peer-reviewed papers from this work yet. They will be listed here
  when they are accepted, with their data and code. Until then, this is the full list.</p>
 <table class="rec rv"><thead><tr><th>Status</th><th>Document</th><th>What it is</th><th></th></tr></thead>
  <tbody>
   <tr><td><span class="st2">Company document</span></td>
    <td class="nm"><b>Technical overview</b><span>Orbital Ecology, 2026</span></td>
    <td class="ck">Revision 2026.08. The estimation method, the domains it covers and the evidence for it. Written by the company and not peer reviewed.</td>
    <td class="go"><a href="paper/index.html">Read &rarr;</a></td></tr>
   <tr><td><span class="st2">Record</span></td>
    <td class="nm"><b>Validation record</b><span>Completed tests of the engine</span></td>
    <td class="ck">Results against the reference models these fields use, and a held-out backtest on commercial operating history.</td>
    <td class="go"><a href="index.html#record">Read &rarr;</a></td></tr>
  </tbody></table>
 <h3 class="grp rv">Citing this work</h3>
 <p class="cite rv">Souza, Cameron. 2026. [name of the tool or package], version 0.1.0. Orbital Ecology. https://orbitalecology.com/research.html</p>
 <p class="fine2 rv">No DOI has been issued. Cite the original source of any dataset value alongside the dataset.
  Author record: <a class="tx" href="https://orcid.org/0009-0006-0296-3697" target="_blank" rel="noopener">ORCID 0009-0006-0296-3697</a></p>
</section>

<section class="end">
 <div class="inr">
  <div class="cpy rv">
   <p class="lbl">Corrections</p>
   <h2>If something here is wrong, we want to know.</h2>
   <p>Send the input you used and the result you expected. We check it against the reference and
    reply with what we found.</p>
   <ul>
    <li>Errors in a calculation, a source or a citation are all in scope.</li>
    <li>A value you have checked against its source is as useful as a bug report.</li>
    <li>If you run a simulator, the benchmark is open to your results.</li>
   </ul>
  </div>
  <div class="box rv zi">
   <div class="bgi"><img src="assets/img/glasshouse.webp" alt="" loading="lazy"></div>
   <div class="in2">
    <a class="btn lg" href="mailto:%(mail)s?subject=Research%%20correction">Report an error <span class="ar">&rarr;</span></a>
    <a class="btn lg lt" href="#tools">Open the tools <span class="ar">&rarr;</span></a>
    <p class="fine">The tools estimate and account. They do not replace a dynamic model, a pilot
     trial or engineering review of a real system.</p>
   </div>
  </div>
 </div>
</section>
</main>
%(foot)s
<script src="assets/oe.js"></script>
</body></html>
"""

SRC_NOTE = ("Source repositories open in a new tab." if PUBLIC_SOURCE else
            "The source repositories are private at present. Ask and we will send the code, the tests and the "
            "licence file for any item.")

html = PAGE % dict(desc=esc(DESC), nav=NAV, foot=FOOT, tests=TESTS, asof=AS_OF, mail=MAIL,
                   th_tool=THEAD % "Tool", th_soft=THEAD % "Package", th_data=THEAD % "Item",
                   tools=tool_rows(), soft=soft_rows(), data=data_rows(), srcnote=SRC_NOTE)
open(os.path.join(ROOT, "research.html"), "w", encoding="utf-8").write(html)
print("research.html", len(html), "bytes;", TESTS, "tests")
