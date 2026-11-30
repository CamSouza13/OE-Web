#!/usr/bin/env python3
"""Copy the open browser tools into lab/ and dress them in the site shell.

    python3 tools/sync_lab.py /path/to/closed-systems-tools

Each tool is a static page from one of the open repositories. This script
copies the page and its script, loads oe.css before the tool's own styles and
assets/lab.css after them, and sets the page inside the site's own nav,
masthead, closing block and footer, all read from index.html.
The tool's logic is not touched: the .js files are copied byte for byte.

Nothing here runs at deploy time. Run it by hand after a tool changes, check
the pages, and commit lab/.
"""
from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

#: slug, source repository, page, scripts copied alongside, title, one-line description
TOOLS = [
    ("closure", "closedloop", "web/closure.html", ["web/closure.js"], "Closure calculator",
     "Element closure from a mass-transfer ledger, and exchange rate from a tracer decay."),
    ("designer", "closed-systems-designer", "web/index.html", ["web/designer.js"], "System designer",
     "Steady-state balances for crew life support, recirculating aquaculture, aquaponics and hydroponics."),
    ("nutrients", "hydroloop", "web/index.html", ["web/nutrients.js"], "Nutrient manager",
     "Uptake, days to depletion and salt corrections from two reservoir assays."),
    ("network", "enaflow", "web/index.html", ["web/enaflow.js"], "Network analysis",
     "Throughflow, cycling and ascendency for a steady-state compartment model."),
    ("sizing", "closedloop", "web/index.html", ["web/sizing.js"], "Crop area sizing",
     "Growing area that balances crew oxygen, carbon dioxide and food demand."),
    ("checklist", "ces-dataset", "docs/checklist.html", [], "Reporting checklist",
     "Score what a study reports against a draft minimum-information checklist."),
    ("data", "ces-dataset", "docs/index.html", [], "Closed-system dataset",
     "Source-tracked facility and experiment values, searchable and downloadable."),
    ("benchmark", "blss-benchmark", "docs/index.html", [], "Model benchmark",
     "Mass-balance simulators scored on reference scenarios with exact solutions."),
]

IDX = (ROOT / "index.html").read_text(encoding="utf-8")


def _site(fragment: str) -> str:
    """A block of site markup with its relative links pointed two folders up."""
    return re.sub(r'(href|src)="(?!https?:|mailto:|#|\.\./)', r'\1="../../', fragment)


#: The nav and footer are the site's own, read from index.html like the other generators do.
NAV = _site(IDX[IDX.index('<header class="nav"'):IDX.index('</header>') + len('</header>')])
FOOT = _site(IDX[IDX.index('<footer>'):IDX.index('</footer>') + len('</footer>')])

MAST = """
<div class="wrap mast">
 <p class="lbl">Open tool &middot; runs in your browser</p>
 <h1>%(title)s</h1>
 <p class="lede">%(lede)s</p>
</div>
<div class="wrap">
 <div class="tool">
"""

END = """
 </div>
 <p class="foot">Version 0.1.0. Tested against its reference implementation, and not peer reviewed. The calculation
  runs in this browser and nothing is uploaded. Check a result before relying on it. What each tool was checked
  against is listed on the <a href="../../research.html#tools">research page</a>.</p>
</div>
<section class="end">
 <div class="inr">
  <div class="cpy">
   <p class="lbl">Corrections</p>
   <h2>If a result here is wrong, we want to know.</h2>
   <p>Send the input you used and the result you expected. We check it against the reference and
    reply with what we found.</p>
   <ul>
    <li>Every tool on this site has a worked example you can load.</li>
    <li>What each one was checked against is on the research page.</li>
   </ul>
  </div>
  <div class="box zi">
   <div class="bgi"><img src="../../assets/img/glasshouse.webp" alt="" loading="lazy"></div>
   <div class="in2">
    <a class="btn lg" href="../../research.html#tools">All open tools <span class="ar">&rarr;</span></a>
    <a class="btn lg lt" href="mailto:cameron@orbitalecology.com?subject=Tool%%20correction">Report an error <span class="ar">&rarr;</span></a>
    <p class="fine">The tools estimate and account. They do not replace a dynamic model, a pilot
     trial or engineering review of a real system.</p>
   </div>
  </div>
 </div>
</section>
"""

HEAD_TOP = """<link rel="stylesheet" href="../../assets/fonts.css">
<link rel="stylesheet" href="../../assets/oe.css">
"""

HEAD_END = """<meta name="description" content="%(desc)s">
<link rel="canonical" href="https://orbitalecology.com/lab/%(slug)s/">
<meta property="og:title" content="Orbital Ecology · %(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:image" content="https://orbitalecology.com/assets/share-card.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../../assets/icon-512.png">
<link rel="stylesheet" href="../../assets/lab.css">
"""


def dress(html: str, slug: str, title: str, desc: str) -> str:
    """Put one tool page inside the site shell.

    Load order matters: oe.css first, then the tool's own rules, then lab.css.
    The tool's h1 and opening paragraph move into the masthead so every page
    opens the way the live demo does.
    """
    if html.count("</head>") != 1 or len(re.findall(r"<body[^>]*>", html)) != 1 or html.count("</body>") != 1:
        raise ValueError(f"{slug}: expected exactly one head and one body")
    lede = desc
    m = re.search(r"<h1[^>]*>.*?</h1>(\s*<p(?![^>]*class=\"note\")[^>]*>(.*?)</p>)?", html, flags=re.S)
    if not m:
        raise ValueError(f"{slug}: no h1 found")
    if m.group(2):
        lede = re.sub(r"\s+", " ", m.group(2)).strip()
    html = html[:m.start()] + html[m.end():]
    html = re.sub(r"<title>.*?</title>", f"<title>{title} · Orbital Ecology</title>", html, count=1, flags=re.S)
    html = re.sub(r"(<meta charset=[^>]*>)", lambda k: k.group(1) + "\n" + HEAD_TOP, html, count=1)
    if "assets/oe.css" not in html:
        raise ValueError(f"{slug}: no charset meta to anchor the stylesheet on")
    html = html.replace("</head>", HEAD_END % {"slug": slug, "title": title, "desc": desc} + "</head>")
    html = re.sub(r"<body[^>]*>", lambda k: '<body class="lab">\n' + NAV + "\n<main>" + MAST % {"title": title, "lede": lede},
                  html, count=1)
    # A tool that brings its own <main> keeps it as a plain block: one main per page.
    html = re.sub(r"<main>(?!\s*<div class=\"wrap mast\">)", '<div class="toolbody">', html)
    html = re.sub(r"</main>", "</div>", html)
    html = html.replace("</body>", END + "</main>\n" + FOOT + '\n<script src="../../assets/oe.js"></script>\n</body>')
    # The designer hides its intro when printing a report; the masthead is hidden by lab.css instead.
    html = html.replace("body > p", ".tool > p")
    # The portal links to its sibling page in the source repository.
    html = html.replace('href="checklist.html"', 'href="../checklist/"')
    return html


def sync(source: Path) -> list[str]:
    out = []
    for slug, repo, page, scripts, title, desc in TOOLS:
        src = source / repo / page
        if not src.is_file():
            raise FileNotFoundError(src)
        dest = ROOT / "lab" / slug
        if dest.exists():
            shutil.rmtree(dest)
        dest.mkdir(parents=True)
        (dest / "index.html").write_text(dress(src.read_text(encoding="utf-8"), slug, title, desc), encoding="utf-8")
        for script in scripts:
            shutil.copyfile(source / repo / script, dest / Path(script).name)
        out.append(slug)
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        raise SystemExit(2)
    for name in sync(Path(sys.argv[1]).resolve()):
        print("lab/" + name)
