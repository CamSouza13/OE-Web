#!/usr/bin/env python3
"""Build evaluation.html, company.html and 404.html on the shared stylesheet.

    python3 tools/build_pages.py

These three pages used to be output of the legacy build.py in the old dark
theme. They are generated here instead, on oe.css, with the nav and footer
read from index.html so they cannot drift from the rest of the site.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
NAV = IDX[IDX.index('<header class="nav"'):IDX.index('</header>') + len('</header>')]
FOOT = IDX[IDX.index('<footer>'):IDX.index('</footer>') + len('</footer>')]
MAIL = "cameron@orbitalecology.com"
CAL = "https://calendar.app.google/F8VHXD7MMtXNDtKy9"

HEAD = """<!doctype html><html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(title)s · Orbital Ecology</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="https://orbitalecology.com/%(file)s">
<meta property="og:title" content="Orbital Ecology · %(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:image" content="https://orbitalecology.com/assets/share-card.jpg">
<meta name="twitter:card" content="summary_large_image">%(robots)s
<link rel="icon" href="assets/icon-512.png">
<link rel="stylesheet" href="assets/fonts.css">
<link rel="stylesheet" href="assets/oe.css">
<script>/* reveal-on-scroll is opt-in: if oe.js never runs, the safety timer drops the flag and every block stays visible */
var _d=document.documentElement;_d.classList.add("js");setTimeout(function(){if(!document.querySelector(".rv.shown"))_d.classList.remove("js");},1500);</script>
</head>
<body>
"""
TAIL = '\n<script src="assets/oe.js"></script>%s\n</body></html>\n'


def page(file, title, desc, body, script="", robots=""):
    html = HEAD % dict(file=file, title=title, desc=desc, robots=robots) + NAV + "\n<main>\n" + body + "\n</main>\n" + FOOT + TAIL % script
    open(os.path.join(ROOT, file), "w", encoding="utf-8").write(html)
    print(file, len(html), "bytes")


# ------------------------------------------------------------------ evaluation
EVAL = """
<section class="wrap mast">
 <p class="lbl">Evaluation</p>
 <h1>Send one export. Get the answer in three weeks.</h1>
 <p class="lede">We run your own historical data with the outcome withheld from us, and report how many
  hours of warning the engine would have given and how often it would have been wrong. There is no
  fee, no integration and no connection to anything you operate.</p>
 <div class="acts">
  <a class="btn lg" href="#request">Start a request <span class="ar">&rarr;</span></a>
  <a class="btn lg gh" href="%(cal)s" target="_blank" rel="noopener">Book a call first <span class="ar">&rarr;</span></a>
 </div>
</section>

<section class="wrap sec tight">
 <div class="hd2 rv">
  <p class="lbl">How it works</p>
  <h2>Three steps, and one of them is yours.</h2>
 </div>
 <div class="mth rv">
  <div class="st"><i>01</i><h3>You send one export</h3>
   <p>Twelve to twenty-four months of logged sensor data from a single system. Whatever your control
    system or historian exports is fine: CSV, Excel, a database dump. Add a short note on what each
    channel measures and which readings your operators trust.</p>
   <p class="k">Your effort: about an hour</p></div>
  <div class="st"><i>02</i><h3>We run it blind</h3>
   <p>You give us the dates of two or three events you would like explained. Dates only. If we knew
    what happened we could find it, and so could anyone. Withholding the outcome is what makes the
    result mean something.</p>
   <p class="k">Our side: about three weeks</p></div>
  <div class="st"><i>03</i><h3>You get a written report</h3>
   <p>How many hours ahead the engine would have flagged each event, the false alarm rate across the
    quiet stretches, the model structure and assumptions we used, and the cases where it failed.
    Yours to keep and circulate, whatever it says.</p>
   <p class="k">No fee, no obligation</p></div>
 </div>
</section>

<section class="wrap sec tight">
 <div class="hd2 rv">
  <p class="lbl">Terms</p>
  <h2>What you are agreeing to.</h2>
 </div>
 <dl class="dl rv">
  <div><dt>Cost</dt><dd>Nothing. There is no fee for an evaluation and no commitment attached to one.</dd></div>
  <div><dt>Access</dt><dd>None. We never connect to a live system, touch a control loop or change a set point. This is a file, offline, on our machines.</dd></div>
  <div><dt>Confidentiality</dt><dd>Mutual NDA before anything moves. Your data is never used to train anything for anyone else, and it is deleted when the report is delivered.</dd></div>
  <div><dt>If it fails</dt><dd>You get that in writing too. A negative report is still a report you can use, and it costs you an hour to find out.</dd></div>
  <div><dt>What happens next</dt><dd>If the result earns it, a paid ninety-day pilot on one system with an agreed performance floor. If it does not, we say so.</dd></div>
 </dl>
</section>

<section class="wrap sec tight" id="request">
 <div class="hd2 rv">
  <p class="lbl">Request</p>
  <h2>Tell us what you have.</h2>
 </div>
 <p class="lede rv">A rough answer is fine. If you are not sure what you log or whether it is usable,
  say so. That is a normal place to start, and it is a five minute conversation.</p>
 <form class="evalform frm rv" data-mail="%(mail)s" data-source="Evaluation page" novalidate>
  <input type="hidden" name="_subject" value="Evaluation request">
  <input type="hidden" name="source" value="Evaluation page">
  <div class="form">
   <label for="fn">Name<input id="fn" name="name" required autocomplete="name" placeholder="Your name"></label>
   <label for="fe">Work email<input id="fe" name="email" type="email" required autocomplete="email" placeholder="you@company.com"></label>
   <label for="fc">Company or institution<input id="fc" name="company" autocomplete="organization" placeholder="Where you work"></label>
   <label for="fs">System<select id="fs" name="system">
    <option>Recirculating aquaculture (RAS)</option><option>Hatchery or nursery</option><option>Glasshouse or CEA</option>
    <option>Hydroponic nutrient loop</option><option>Aquaponics</option><option>Biological wastewater treatment</option>
    <option>Anaerobic digestion</option><option>Fermentation or bioprocess</option><option>Closed habitat or life support</option>
    <option>Something else</option></select></label>
   <label for="fd" class="wide">What data could you send<textarea id="fd" name="data" rows="5" placeholder="What you log, how often, how far back, and anything you already know is missing."></textarea></label>
  </div>
  <div class="fsend">
   <button class="btn lg" type="submit">Request the evaluation <span class="ar">&rarr;</span></button>
   <p class="fine2">No fee. No connection to any live system. Mutual NDA before any file moves.</p>
  </div>
  <p class="fok" role="status" aria-live="polite"></p>
 </form>
</section>

<section class="end">
 <div class="inr">
  <div class="cpy rv">
   <p class="lbl">Or skip the form</p>
   <h2>Email us directly.</h2>
   <p>Write a line about the system and what you log. We reply within one working day.</p>
   <ul>
    <li>The engine is read-only. It reads a file and returns a forecast with a confidence band.</li>
    <li>It connects to no control loop and changes no set point.</li>
   </ul>
  </div>
  <div class="box rv zi">
   <div class="bgi"><img src="assets/img/ponds.webp" alt="" loading="lazy"></div>
   <div class="in2">
    <a class="btn lg" href="mailto:%(mail)s?subject=Evaluation%%20request">%(mail)s <span class="ar">&rarr;</span></a>
    <a class="btn lg lt" href="%(cal)s" target="_blank" rel="noopener">Book a call <span class="ar">&rarr;</span></a>
    <p class="fine">Validated against the reference models these fields use, and backtested on real
     commercial operating history. No production deployment yet.</p>
   </div>
  </div>
 </div>
</section>
""" % dict(mail=MAIL, cal=CAL)

EVAL_JS = """
<script>
(function(){
 var f=document.querySelector("form.evalform"); if(!f) return;
 var ok=f.querySelector(".fok"), btn=f.querySelector("button[type=submit]"), label=btn.innerHTML;
 function val(n){ var e=f.elements[n]; return e?e.value.trim():""; }
 function show(msg){ ok.textContent=msg; ok.classList.add("on"); }
 f.addEventListener("submit",function(ev){
   if(!val("name")||!val("email")){
     ev.preventDefault(); show("Name and work email are needed so we can send the report back."); return;
   }
   if(f.getAttribute("action")){
     ev.preventDefault();
     btn.disabled=true; btn.textContent="Sending";
     fetch(f.action,{method:"POST",body:new FormData(f),headers:{Accept:"application/json"}})
       .then(function(r){
         if(!r.ok) throw 0;
         f.querySelector(".form").style.display="none";
         f.querySelector(".fsend").style.display="none";
         show("Thank you. We will reply within one working day with an NDA and the file spec.");
       })
       .catch(function(){
         btn.disabled=false; btn.innerHTML=label;
         show("That did not send. Email "+f.dataset.mail+" and we will pick it up there.");
       });
     return;
   }
   ev.preventDefault();
   var NL=String.fromCharCode(10);
   var body=["Name: "+val("name"),"Email: "+val("email"),"Company: "+val("company"),
             "System: "+val("system"),"","Data available:",val("data"),"",
             "Sent from "+f.dataset.source].join(NL);
   location.href="mailto:"+f.dataset.mail+"?subject="+
     encodeURIComponent("Evaluation request")+"&body="+encodeURIComponent(body);
   show("Your mail client should open with this filled in. If it does not, email "+f.dataset.mail+".");
 });
})();
</script>"""

# --------------------------------------------------------------------- company
COMPANY = """
<section class="wrap mast">
 <p class="lbl">Company</p>
 <h1>A control company for living infrastructure.</h1>
 <p class="lede">Orbital Ecology develops software, models and edge systems for environments where
  biology and machinery must operate as one system: terrestrial production, environmental restoration
  and off-world life support.</p>
</section>

<section class="thesis">
 <div class="wrap in">
  <p class="lbl rv">Corporate thesis</p>
  <p class="q rv">Make complex living systems reliable enough to become infrastructure.</p>
 </div>
</section>

<section class="wrap sec tight">
 <div class="hd2 rv">
  <p class="lbl">Stage</p>
  <h2>Where the company is.</h2>
 </div>
 <dl class="dl rv">
  <div><dt>Stage</dt><dd>Seed. Pre-revenue.</dd></div>
  <div><dt>Proof</dt><dd>Simulation-validated against the reference models each field already uses, and backtested on real commercial operating history in aquaculture. No production deployment.</dd></div>
  <div><dt>First pilots</dt><dd>Scheduled for the first half of 2027.</dd></div>
  <div><dt>People</dt><dd>The founder's background is on the <a class="tx" href="team.html">team page</a>.</dd></div>
  <div><dt>Open work</dt><dd>The tools, data and methods we publish are on the <a class="tx" href="research.html">research page</a>.</dd></div>
  <div><dt>Registered address</dt><dd>749 York Court, San Diego, CA 92109</dd></div>
 </dl>
</section>

<section class="end">
 <div class="inr">
  <div class="cpy rv">
   <p class="lbl">Contact</p>
   <h2>Talk to us.</h2>
   <p>A short call is the quickest way to find out whether your logs hold what the engine needs.</p>
   <ul>
    <li>No connection to any live system. No change to any control loop.</li>
    <li>An evaluation costs nothing and the file is deleted afterwards.</li>
   </ul>
  </div>
  <div class="box rv zi">
   <div class="bgi"><img src="assets/img/vision.webp" alt="" loading="lazy"></div>
   <div class="in2">
    <a class="btn lg" href="%(cal)s" target="_blank" rel="noopener">Book a call <span class="ar">&rarr;</span></a>
    <a class="btn lg lt" href="mailto:%(mail)s">%(mail)s <span class="ar">&rarr;</span></a>
    <p class="fine">Simulation-validated and backtested. No production deployment.</p>
   </div>
  </div>
 </div>
</section>
""" % dict(mail=MAIL, cal=CAL)

# ------------------------------------------------------------------------- 404
NOTFOUND = """
<section class="wrap mast nf">
 <p class="lbl">404</p>
 <h1>Not found.</h1>
 <p class="lede">That page does not exist. It may have moved when the product pages were consolidated.</p>
 <div class="acts">
  <a class="btn lg" href="/index.html">Back to the start <span class="ar">&rarr;</span></a>
  <a class="btn lg gh" href="/research.html">Research and open tools <span class="ar">&rarr;</span></a>
 </div>
</section>
"""

page("evaluation.html", "Evaluation",
     "Send one export of logged sensor data. We run it blind and report how much warning the engine would have given. No fee and no connection to any live system.",
     EVAL, EVAL_JS)
page("company.html", "Company",
     "Orbital Ecology develops software, models and edge systems for environments where biology and machinery must operate as one system.",
     COMPANY)
# GitHub Pages serves 404.html for any missing path, at any depth, so its links are root-relative.
nav404 = NAV.replace('href="', 'href="/').replace('src="', 'src="/').replace('href="/http', 'href="http')
foot404 = FOOT.replace('href="', 'href="/').replace('src="', 'src="/').replace('href="/http', 'href="http').replace('href="/mailto', 'href="mailto')
html = (HEAD % dict(file="404.html", title="Not found", desc="That page does not exist.", robots='\n<meta name="robots" content="noindex">')
        ).replace('href="assets/', 'href="/assets/') + nav404 + "\n<main>\n" + NOTFOUND + "\n</main>\n" + foot404 + (TAIL % "").replace('src="assets/', 'src="/assets/')
open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(html)
print("404.html", len(html), "bytes")
