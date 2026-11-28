"""Page builders. Every page is written through build.page()."""
import json, datetime, re, html as H
from email.utils import format_datetime
import build as B
import related
import config as C
from content.services import SERVICES, BY_SLUG as SVC, DELIVERABLES, OUTCOMES, SPECIMENS, MONTH_ON_PROJECT, WA_TOPIC
import content.services as SV
import content.answers as ANS
import content.plot_to_keys as PTK
from content.areas import AREAS, BY_SLUG as AREA
from content.projects import PROJECTS, BY_SLUG as PROJ

esc = H.escape
pic = B.picture

# ---------------------------------------------------------------- helpers
def service_rows(items):
    return '<div class="service-list">' + "".join(
        f'<a class="service-row" href="/services/{s["slug"]}/"><h3>{esc(s["short"])}</h3>'
        f'<p>{esc(s["lede"])}</p><span class="go">Read more</span></a>' for s in items) + "</div>"

def work_cards(projects, first_wide=True):
    pattern = ["wide", "", "", "wide", "half", "half"]
    out = []
    for i, p in enumerate(projects):
        cls = pattern[i % len(pattern)]
        sizes = "(max-width:880px) 100vw, 66vw" if cls == "wide" else "(max-width:880px) 100vw, 50vw" if cls == "half" else "(max-width:880px) 100vw, 33vw"
        out.append(f'<a class="work-card {cls}" href="/work/{p["slug"]}/"><figure>{pic(p["slug"] + "-01", p["name"] + ", " + p["place"] + " — " + p["summary"], sizes)}</figure>'
                   f'<h3>{esc(p["name"])}</h3><p>{esc(p["type"])}, {esc(p["place"])}</p></a>')
    return '<div class="work-grid">' + "".join(out) + "</div>"

STAGES = [
 ("Brief and budget", "What you want, what it should cost, and whether the plot allows it."),
 ("Team", "Choosing and appointing the consultant, and later the contractor, on fair terms."),
 ("Design and approvals", "Design reviewed against cost at every stage; approvals tracked."),
 ("Contract", "Bids compared like-for-like and a contract that leaves little to argue about."),
 ("Construction", "Site visits, reporting, payment review and variation control."),
 ("Handover", "Snagging, commissioning, documents and the defects period."),
]

def stages_html(light=False):
    lis = "".join(f"<li><h3>{esc(t)}</h3><p>{esc(d)}</p></li>" for t, d in STAGES)
    return f'<ol class="stages{" stages--light" if light else ""}">{lis}</ol>'

# ---------------------------------------------------------------- home
SVC_IMG = {
 "owners-representative": ("quay-house-01", ["quay-house-03", "quay-house-05", "quay-house-12"], "quay-house"),
 "villa-construction-project-management": ("sea-glass-house-02", ["sea-glass-house-03", "sea-glass-house-04", "sea-glass-house-06"], "sea-glass-house"),
 # Renovation (the Nakheel NOC service) and plot due diligence use UAE library images (owner's decision, 5 Nov 2026);
 # the "From the builder's side" feature on each stays a UK project built by P Chapman Construction.
 "villa-renovation-project-management": ("uae-palm-jumeirah-02", ["uae-jumeirah-islands-02", "uae-palm-jumeirah-03", "uae-jumeirah-islands-03"], "menwinnion"),
 "villa-extension-project-management": ("uae-arabian-ranches-02", ["uae-jumeirah-islands-04", "uae-arabian-ranches-03", "uae-al-barari-02"], "polgreen-manor"),
 "plot-due-diligence": ("uae-dubai-islands-01", ["uae-palm-jebel-ali-01", "uae-dubai-islands-02", "uae-island-e-03"], "saqqara"),
 "design-and-approvals": ("owers-house-01", ["owers-house-07", "owers-house-05", "the-lookout-04"], "owers-house"),
 "consultant-and-contractor-selection": ("gooden-heane-01", ["gooden-heane-02", "gooden-heane-03", "gooden-heane-05"], "gooden-heane"),
 "cost-and-programme-control": ("polgreen-manor-01", ["polgreen-manor-05", "polgreen-manor-04", "polgreen-manor-03"], "polgreen-manor"),
 "site-visits-and-reporting": ("the-lookout-02", ["the-lookout-03", "the-lookout-11", "the-lookout-07"], "the-lookout"),
 "variations-delays-and-claims": ("trelowen-01", ["trelowen-02", "trelowen-07", "trelowen-04"], "trelowen"),
 "stalled-project-rescue": ("esplanade-road-01", ["esplanade-road-06", "esplanade-road-02", "esplanade-road-04"], "esplanade-road"),
 "snagging-and-handover": ("ansells-01", ["ansells-02", "ansells-08", "ansells-03"], "ansells"),
 "materials-and-specialist-sourcing": ("morvoren-01", ["morvoren-02", "morvoren-03", "morvoren-05"], "morvoren"),
 "overseas-owners": ("blue-seas-02", ["blue-seas-01", "blue-seas-03", "blue-seas-11"], "blue-seas"),
 "development-advisory": ("three-mile-beach-01", ["three-mile-beach-02", "three-mile-beach-03", "three-mile-beach-10"], "three-mile-beach"),
}
def area_images(slug):
    """(hero, support images) for an area page, from the UAE library folder of the same name (uae-<slug>).
    The hero is the folder's "hero" image; supports are the rest, widest first (images under 1280 px, such as the
    880 px Jumeirah Bay images, are only ever used at strip size)."""
    imgs = B.MANIFEST[f"uae-{slug}"]
    hero = next(m["base"] for m in imgs if m["role"] == "hero")
    support = sorted((m for m in imgs if m["base"] != hero), key=lambda m: -min(m["w"], 1280))
    return hero, [m["base"] for m in support]

# Article heroes (brief 2026-11-05, section 2). Place-specific articles use their area's UAE images; general Dubai
# articles use the general Dubai image, Dubai Hills or a Palm aerial; articles about the builder's view (contracts,
# choosing a contractor, what the contractor knows, sourcing) keep a UK photograph captioned as P Chapman
# Construction's work. Slugs whose article does not exist yet are simply unused.
GENERAL_DUBAI = ["uae-dubai-skyline-villas-01", "uae-dubai-hills-estate-04", "uae-dubai-hills-estate-05", "uae-palm-jumeirah-02"]
POST_IMG = {
    # place-specific
    "palm-jumeirah-villa-renovation": "uae-palm-jumeirah-01",
    "nakheel-noc-villa-renovation": "uae-palm-jumeirah-02",
    "how-to-plan-a-villa-renovation-dubai": "uae-palm-jumeirah-03",
    "buying-a-villa-plot-in-dubai-checks": "uae-dubai-islands-01",
    "dubai-islands-plot-guide": "uae-island-e-03",
    "abu-dhabi-villa-permit-tamm": "uae-hudayriyat-03",
    "villa-renovation-mistakes-dubai": "uae-jumeirah-islands-01",
    "renovate-or-rebuild-villa-dubai": "uae-jumeirah-islands-02",
    "villa-renovation-cost-dubai": "uae-jumeirah-islands-03",
    "villa-renovation-timeline-dubai": "uae-jumeirah-islands-04",
    "jumeirah-islands-villa-renovation": "uae-jumeirah-islands-02",
    "emirates-hills-villa-cost": "uae-emirates-hills-01",
    "defects-liability-period-uae": "uae-dubai-hills-estate-02",
    "older-villa-mep-renovation": "uae-arabian-ranches-02",
    "survey-older-villa-before-buying-dubai": "uae-jumeirah-islands-01",
    "emaar-community-villa-renovation": "uae-arabian-ranches-03",
    "living-in-villa-during-renovation-dubai": "uae-arabian-ranches-01",
    "renovating-villa-to-sell-dubai": "uae-jumeirah-islands-02",
    # general Dubai
    "dubai-construction-calendar-villa-programme": "uae-dubai-skyline-villas-01",
    "how-to-build-a-villa-in-dubai": "uae-dubai-skyline-villas-01",
    "how-to-choose-client-side-project-manager": "uae-dubai-skyline-villas-01",
    "building-a-villa-in-dubai-from-the-uk": "uae-dubai-skyline-villas-01",
    "building-on-a-plot-from-abroad": "uae-dubai-skyline-villas-01",
    "which-dubai-authority-covers-my-villa": "uae-dubai-skyline-villas-01",
    "dubai-municipality-villa-building-permit": "uae-dubai-hills-estate-04",
    "client-side-project-manager-fees-dubai": "uae-dubai-hills-estate-04",
    "villa-snagging-checklist-dubai": "uae-dubai-hills-estate-04",
    "snagging-developer-villa-handover": "uae-dubai-hills-estate-04",
    "villa-construction-cost-dubai": "uae-dubai-hills-estate-05",
    "owners-representative-vs-project-manager-vs-consultant": "uae-dubai-hills-estate-05",
    "how-long-to-build-a-villa-dubai": "uae-dubai-hills-estate-05",
    "stalled-villa-project-dubai": "uae-palm-jumeirah-02",
    "design-build-vs-separate-architect-villa": "uae-dubai-hills-estate-02",
    "design-fees-villa-dubai": "uae-dubai-hills-estate-05",
    "owner-site-visits-villa-build": "uae-dubai-hills-estate-02",
    # the builder's view: UK photographs, captioned as P Chapman Construction's work
    "what-the-contractor-knows": "quay-house-02",
    "how-to-choose-a-villa-contractor-dubai": "gooden-heane-04",
    "villa-construction-contracts-uae": "polgreen-manor-02",
    "sourcing-materials-abroad-dubai-villa": "morvoren-03",
}

def proj_of(base):
    return PROJ[base.rsplit("-", 1)[0]]

def credit_of(base):
    """Visible credit: the UAE library credit exactly as in its manifest.json, or the UK project and photographer."""
    if B.is_uae(base):
        return B.img_credit(base)
    p = proj_of(base)
    return f'{p["name"]}, {p["place"]}' + (f' · photograph {p["photo"]}' if p["photo"] else "")

def img_alt_of(base, fallback=""):
    """Alt text: a UAE image's own description, else the given fallback (UK project name and place)."""
    return B.img_alt(base) if B.is_uae(base) else fallback

def caption_of(base):
    """Figure caption: UAE images as an illustration with their credit; UK photographs as P Chapman Construction's work."""
    if B.is_uae(base):
        return B.img_caption(base)
    p = proj_of(base)
    return f'{p["name"]}, {p["place"]}. Built by P Chapman Construction.'

# Articles about the builder's view (brief 2026-11-05, section 2): the only articles whose aside card and closing
# band may show a UK photograph, labelled as P Chapman Construction's work.
BUILDERS_VIEW = {"what-the-contractor-knows", "villa-construction-contracts-uae", "how-to-choose-a-villa-contractor-dubai"}

def uae_extra_imgs(p):
    """UAE images for an article's aside card and closing band: from the same library folder as the article's
    hero (general Dubai images for general articles), skipping the hero and the two inline images."""
    hero = post_img(p)
    used = {hero, "uae-palm-jumeirah-03"} | set(inline_imgs(hero))
    m = B.img_meta(hero)
    if m.get("uae"):
        key = next(k for k, v in B.MANIFEST.items() if m in v)
        pool = [x["base"] for x in B.MANIFEST[key] if x["w"] >= 1280] if key != "uae-general" else []
    else:
        pool = []
    # After the hero's own folder: for Dubai, other Nakheel villa communities (Nakheel heroes only), the general Dubai images and then the wider Dubai Hills and Palm
    # Jumeirah sets (a general article uses up GENERAL_DUBAI on its hero and inline images); for Abu Dhabi, other
    # Abu Dhabi images only.
    place = m.get("place", "Dubai")
    if place != "Abu Dhabi":
        # a Nakheel community article borrows other Nakheel villa communities before the general images
        nakheel = [x["base"] for k in ("uae-palm-jumeirah", "uae-jumeirah-islands") for x in B.MANIFEST[k]
                   if x["w"] >= 1280] if "Nakheel" in (m.get("credit") or "") else []
        wider = nakheel + GENERAL_DUBAI + [x["base"] for k in ("uae-dubai-hills-estate", "uae-palm-jumeirah")
                                 for x in B.MANIFEST[k] if x["w"] >= 1280]
    else:
        wider = [x["base"] for v in B.MANIFEST.values() for x in v
                 if x.get("uae") and x.get("place") == place and x["w"] >= 1280]
    out = []
    for b in pool + wider:
        if b not in used:
            used.add(b)
            out.append(b)
    return out[0], out[1]

def svc_img_for(p):
    """Image on the article's "Planning a villa in Dubai?" aside card."""
    if p["slug"] in BUILDERS_VIEW:
        alts = ["sea-glass-house-01", "owers-house-02", "the-lookout-03", "saqqara-05", "gooden-heane-03", "quay-house-05"]
        return alts[sum(map(ord, p["slug"])) % len(alts)]
    return uae_extra_imgs(p)[0]

def cta_img_for(p):
    """Closing cta-band image of an article: UAE (credited) except on builder's-view articles (UK, labelled)."""
    return None if p["slug"] in BUILDERS_VIEW else uae_extra_imgs(p)[1]

def aside_fig(base):
    """Aside-card image with its visible credit: the manifest credit for UAE images, the builder label for UK."""
    cr = B.img_credit(base) if B.is_uae(base) else B.uk_label(base)
    return f'<figure class="aside-fig">{pic(base, "", "(max-width:980px) 100vw, 30vw")}<span class="fig-credit">{esc(cr)}</span></figure>'

def post_img(p):
    """Article hero: a `hero:` base in the front matter (if it exists), else POST_IMG, else a general Dubai image."""
    if p.get("hero") in B.IMG_INDEX:
        return p["hero"]
    if p["slug"] in POST_IMG:
        return POST_IMG[p["slug"]]
    return GENERAL_DUBAI[sum(map(ord, p["slug"])) % len(GENERAL_DUBAI)]

def inline_imgs(hero):
    """Two images placed inside an article body: from the hero's own UK project, or for a UAE hero from the same
    library folder (the general images borrow a Palm and a Dubai Hills aerial)."""
    m = B.img_meta(hero)
    if m.get("uae"):
        key = next(k for k, v in B.MANIFEST.items() if m in v)
        pool = GENERAL_DUBAI if key == "uae-general" else [x["base"] for x in B.MANIFEST[key] if x["w"] >= 1280]
        return [b for b in pool if b != hero and b != "uae-palm-jumeirah-03"][:2]  # -03 is the same photo as the general image
    return [x["base"] for x in B.MANIFEST[proj_of(hero)["slug"]] if x["base"] != hero][:2]

def svc_cards(items, images=True):
    """Service cards. images=False gives text-only cards (area pages, which show UAE images only)."""
    def fig(s):
        if not images:
            return ""
        b = SVC_IMG[s["slug"]][0]
        return f'<figure>{pic(b, "", "(max-width:600px) 100vw, (max-width:980px) 50vw, 33vw")}{B.fig_credit(b)}</figure>'
    return f'<div class="svc-grid{"" if images else " svc-grid--text"}">' + "".join(
        f'<a class="svc-card" href="/services/{s["slug"]}/">{fig(s)}'
        f'<h3>{esc(s["short"])}</h3><p>{esc(s["lede"])}</p></a>' for s in items) + "</div>"

service_rows = svc_cards

def post_cards(posts):
    return '<div class="post-cards">' + "".join(
        f'<a class="post-card" href="/insights/{p["slug"]}/"><figure>{pic(post_img(p), "", "(max-width:600px) 100vw, (max-width:980px) 50vw, 33vw")}{B.fig_credit(post_img(p))}</figure>'
        f'<div class="meta">{esc(p.get("category",""))}</div><h3>{esc(p["title"])}</h3><p>{esc(p["description"])}</p></a>' for p in posts) + "</div>"

UAE_STRIP_NOTE = "For illustration. Eastbridge was not involved in the design or construction of what these images show."

# Cornish houses built by P Chapman Construction, shown across the site to evidence build quality (owner's
# direction, 5 November 2026). Same wording as the home-page strip, so existing translations apply. Pages
# rotate through the pool deterministically by path, so different pages show different houses.
UK_QUALITY_POOL = [f"{p}-0{i}" for p in ("owers-house", "quay-house", "sea-glass-house", "saqqara", "the-lookout",
                   "polgreen-manor", "trelowen", "morvoren", "blue-seas", "menwinnion", "gooden-heane", "esplanade-road")
                   for i in (1, 2, 3)]

def press_section():
    """/about/#press: articles by or quoting Philip in other publications (config.PRESS)."""
    if not getattr(C, "PRESS", None):
        return ""
    items = "".join(f'<li><span class="kicker">{esc(a["outlet"])} · {esc(a["date"])}</span><h3><a href="{a["url"]}" rel="noopener" target="_blank">{esc(a["title"])}</a></h3><p>{esc(a["summary"])}</p></li>' for a in C.PRESS)
    return f'''<section class="section--tight" id="press" aria-labelledby="press-h"><div class="wrap split"><div><h2 id="press-h">In the press</h2><p class="muted">Articles by Philip in other publications.</p></div><div class="prose"><ul class="press-list">{items}</ul></div></div></section>'''

def insights_press():
    """/insights/: Philip's articles in other publications (config.PRESS), above the article list."""
    if not getattr(C, "PRESS", None):
        return ""
    items = "".join(f'<li><span class="kicker">{esc(a["outlet"])} · {esc(a["date"])}</span><h3><a href="{a["url"]}" rel="noopener" target="_blank">{esc(a["title"])}</a></h3><p>{esc(a["summary"])}</p></li>' for a in C.PRESS)
    return f'<section class="section--tight" aria-labelledby="ins-press-h"><div class="wrap split"><div><h2 id="ins-press-h">Published elsewhere</h2><p class="muted">Philip writing for other publications.</p></div><div class="prose"><ul class="press-list">{items}</ul></div></div></section>'

def founder_uk_section(key):
    import zlib
    projs = sorted({b.rsplit("-", 1)[0] for b in UK_QUALITY_POOL})
    start = zlib.crc32(key.encode()) % len(projs)
    picks = [projs[(start + k * 5) % len(projs)] for k in range(3)]
    bases = [f"{pr}-0{1 + (zlib.crc32((key + pr).encode()) % 3)}" for pr in picks]
    return f'''<section class="section--tight founder-uk" aria-labelledby="ukbuilt-h"><div class="wrap">
<div class="head-row"><div><span class="kicker">Philip Chapman's record</span><h2 id="ukbuilt-h">Built by our founder in the UK</h2></div>
<p class="muted">UK work by P Chapman Construction, the company Philip founded and led for 21 years. <a class="link" href="/work/">See the work</a></p></div>
{strip_html(bases)}
</div></section>
'''

def strip_html(bases, note=None):
    """Image strip (one wide image and two smaller). UK photographs link to their project and carry its name;
    UAE images carry their credit, and a strip with any UAE image ends with a note that they are illustrations
    (note= replaces that general note; each UAE figure still carries its exact manifest credit)."""
    figs = []
    for i, b in enumerate(bases):
        sizes = "(max-width:760px) 100vw, 50vw" if i == 0 else "(max-width:760px) 50vw, 25vw"
        if B.is_uae(b):
            cap = f'<figcaption>{esc(B.img_credit(b))}</figcaption>'
            figs.append(f'<figure>{pic(b, B.img_alt(b), sizes)}{cap}</figure>')
            continue
        p = proj_of(b)
        figs.append(f'<figure><a href="/work/{p["slug"]}/">{pic(b, p["name"] + ", " + p["place"], sizes)}</a><figcaption>{esc(p["name"])}, {esc(p["place"])}</figcaption></figure>')
    n = len(bases)
    cls = "strip" + (f" strip--{n}" if n < 3 else "")
    note = note or (UAE_STRIP_NOTE if any(B.is_uae(b) for b in bases) else "")
    note_html = f'<p class="strip-note small muted">{esc(note)}</p>' if note else ""
    return f'<div class="{cls}">' + "".join(figs) + "</div>" + note_html

HERO_SLIDES = ["sea-glass-house-01", "owers-house-01", "saqqara-01", "quay-house-01", "the-lookout-02"]

def home(posts):
    import pages_new
    pages_new.home(posts, post_cards, stages_html, SVC_IMG)

# ---------------------------------------------------------------- services
def services_hub():
    crumbs = [("Home", "/"), ("Services", "/services/")]
    body = B.banner(crumbs, "Services for villa owners", "Client-side project management from the first budget to the end of the defects period, or just the part you need.", "sea-glass-house-01", credit_of("sea-glass-house-01")) + f'''
<section class="section--tight"><div class="wrap">{PTK.link_block("ptk-link--wide")}</div></section>
<section class="section" style="padding-top:0"><div class="wrap">{svc_cards(SERVICES)}</div></section>
<section class="section paper"><div class="wrap split"><div><h2>Where our role stops</h2></div><div class="prose">
<p>We are not a contractor and we hold no construction contracts. We are not an engineering consultancy: the statutory design, permit submissions and statutory site inspections of your villa are carried out by the registered consultant you appoint, and we represent you alongside them. We are not lawyers; where legal advice is needed, we work with your UAE-qualified lawyer. And we are not estate agents.</p>
<p>Keeping these lines clear is what lets us act for you alone.</p></div></div></section>
{B.cta_band()}'''
    schema = [{"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": B.url(f"/services/{s['slug']}/"), "name": s["name"]} for i, s in enumerate(SERVICES)]}]
    B.page("/services/", "Services for Villa Owners in Dubai & Abu Dhabi | Eastbridge",
           "Owner's representation, villa builds, renovations, plot reviews, cost control, site reports, claims, snagging and handover in Dubai and Abu Dhabi.",
           body, crumbs, schema)

# ---------------------------------------------------------------- alongside a design-and-build contractor
# Competitor brief 1.7: for owners already talking to an integrated firm. General terms only; no firm is named.
ALONGSIDE_ROWS = [
 ("Who checks the quote?", "You, usually on the headline number", "You; the firm prices its own design", "Your consultant, where it is in their scope", "We review it with you, line by line, before you sign"),
 ("Who checks variations?", "The contractor prices them; you decide", "The firm that designed the change prices it", "Your consultant, where it is in their scope", "We test each one against the contract before you instruct it"),
 ("Who checks payments?", "You, from the contractor's application", "You, from the firm's application", "Your consultant, under the terms of their appointment", "We review every application against the work on site and recommend before you pay"),
 ("Who checks quality?", "The contractor's own site team, and your registered consultant's statutory inspections", "The firm's own team and its in-house reviewer", "Your registered consultant, under their statutory duties", "We observe and record from your side; your registered consultant keeps the statutory duties"),
 ("Who do you call?", "The contractor", "The firm's project manager, who reports to the firm", "The consultant or the contractor, depending on the issue", "Philip, who works only for you"),
]

ALONGSIDE_H = "Already talking to a design-and-build firm?"

def alongside_html(split=False):
    """split=True: the section for /independence/ (heading in the left column); otherwise a block for a prose column."""
    head = "".join(f"<th scope=\"col\">{esc(h)}</th>" for h in ("", "Contractor-led", "Design-and-build", "Consultant-led", "Client-side project manager"))
    rows = "".join("<tr>" + f"<th scope=\"row\">{esc(r[0])}</th>" + "".join(f"<td>{esc(c)}</td>" for c in r[1:]) + "</tr>" for r in ALONGSIDE_ROWS)
    more = B.insight_link("design-build-vs-separate-architect-villa", "Design-and-build or a separate architect for your villa?", " Read more: ", ".")
    h = f'<h2 id="alongside">{esc(ALONGSIDE_H)}</h2>'
    body = f'''<p>Integrated design-and-build firms do some things well: one contract, one point of contact, and no gap between designer and builder for a problem to fall into. For many owners that is a sensible route. What it does not give you is a check from your side. The firm's in-house project manager may be very capable, but reports to the firm's owner, and the firm's margin sits inside the price that person is checking.</p>
<p>A client-side project manager can sit alongside your design-and-build contractor rather than replace it. We review payment applications and variations for you, run or benchmark the tender so the price is tested before you sign, keep the decision log, and advise you when things go wrong. You keep the single contract and gain someone on your side of it.{more}</p>
<div class="table-wrap"><table aria-describedby="alongside-note"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>
<p class="small muted" id="alongside-note">Who checks what under four common arrangements. Typical positions only: every appointment and contract differs.</p>'''
    if split:
        return f'<section class="section"><div class="wrap split"><div>{h}</div><div class="prose">{body}</div></div></section>'
    return h + body

def contact_href(param, slug):
    """Deep link to the contact form with the service or community pre-selected (the script reads it)."""
    return f"/contact/?{param}={slug}#brief"

def deliverables_html(slug):
    """'You receive': the documents a service produces (competitor brief 2.2)."""
    items = DELIVERABLES.get(slug)
    if not items:
        return ""
    lis = "".join(f"<li><b>{esc(n)}</b><span>{esc(d)}</span></li>" for n, d in items)
    lede = ("The full set of cost-control documents we keep for you, from the first cost plan to the final account."
            if slug == "cost-and-programme-control" else "The documents this service produces, written for you in plain English.")
    spec = ""
    if slug in SPECIMENS:
        title, rows = SPECIMENS[slug]
        dl = "".join(f"<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>" for a, b in rows)
        spec = (f'<figure class="specimen"><div class="specimen__head"><span class="specimen__tag">Illustrative</span>'
                f'<b>{esc(title)}</b></div><dl>{dl}</dl><figcaption>Illustrative layout only. The figures come from your own cost plan and contract. '
                f'Each term is defined in our <a href="/glossary/#forecast-cost-to-complete">glossary</a>.</figcaption></figure>')
    outcome = (f'<p class="doc-outcome"><span class="kicker">The outcome</span>{esc(OUTCOMES[slug])}</p>'
               if slug in OUTCOMES else "")
    return (f'<section class="section paper deliverables" id="you-receive" aria-labelledby="receive-h"><div class="wrap split">'
            f'<div><span class="kicker">The paperwork</span><h2 id="receive-h">You receive</h2>'
            f'<p class="muted">{lede} What you receive, and how often, is set out in your written scope of works before work starts.</p>{spec}</div>'
            f'<div>{outcome}<ul class="doc-list">{lis}</ul></div></div></section>')

def month_html(slug):
    """'A month on your project': an illustrative month, owners-representative page only."""
    if slug != "owners-representative":
        return ""
    return (f'<section class="section month" id="a-month" aria-labelledby="month-h"><div class="wrap">'
            f'<div class="head-row"><div><span class="kicker">Illustrative</span><h2 id="month-h">A month on your project</h2></div>'
            f'<p class="muted">What a typical month during construction looks like from your side. Your written appointment sets how often we visit and what we report.</p></div>'
            f'{B.steps_html(MONTH_ON_PROJECT)}</div></section>')

def service_enquiry_html(s):
    """Enquiry block on every service page (competitor brief 2.4): contact form with the service pre-selected, and WhatsApp."""
    return (f'<section class="section--tight enquire" aria-labelledby="enq-h"><div class="wrap"><div class="enquire-box">'
            f'<div><h2 id="enq-h" class="h-sm">Ask about this service</h2>'
            f'<p>Tell us whether it is a plot or a villa, the community, the stage you are at and when you want to start. {esc(C.RESPONSE_PROMISE)}.</p></div>'
            f'<p class="contact-actions"><a class="btn" href="{contact_href("service", s["slug"])}">Send an enquiry about this service</a>'
            f'<a class="btn btn--ghost" href="{B.wa_page_link(B.WA_TPL_SERVICE, WA_TOPIC[s["slug"]])}" rel="noopener">Ask on WhatsApp</a></p>'
            f'</div></div></section>')

# Service pages that carry the "From plot to keys" guide link (16 Nov 2026): the two main routes for a new villa, and the plot review.
PTK_LINK_PAGES = {"owners-representative", "villa-construction-project-management", "plot-due-diligence"}

def service_page(s):
    path = f"/services/{s['slug']}/"
    crumbs = [("Home", "/"), ("Services", "/services/"), (s["short"], path)]
    does = "".join(f"<li>{esc(d)}</li>" for d in s["does"])
    gets = "".join(f"<li>{esc(g)}</li>" for g in s["gets"])
    related = service_rows([SVC[r] for r in s["related"]])
    areas = [a for a in AREAS if s["slug"] in a["services"]][:6]
    area_links = ", ".join(f'<a href="/areas/{a["slug"]}/">{esc(a["name"])}</a>' for a in areas)
    area_p = f'<p class="muted small">Often needed in {area_links}.</p>' if areas else ""
    ban, strip, pslug = SVC_IMG[s["slug"]]
    pj = PROJ[pslug]
    alongside = alongside_html() if s.get("alongside") else ""
    read_more = B.insight_link(*s["insight"], before="<p>Read more: ", after=".</p>") if s.get("insight") else ""
    # Opening (conversion rebuild, 15 Nov 2026): a person reads a concrete scene first (s["scene"]), or the first
    # paragraph of the introduction; the third-person "In short" answer box (kept for AI search) follows it.
    if s.get("scene"):
        opening, intro = f'<p class="scene">{s["scene"]}</p>', s["intro"]
    else:
        cut = s["intro"].find("</p>") + 4
        opening, intro = (s["intro"][:cut], s["intro"][cut:]) if cut > 3 and ANS.answer_html(path) else ("", s["intro"])
    extra = s.get("extra", "")
    if s["slug"] == "owners-representative":
        # How the owner's decisions reach the consultant and contractor (Phil Chapman, 16 Nov 2026)
        extra += f'<div id="decisions">{ANS.decisions_html(hid="decisions-h")}</div>'
    if s["slug"] == "cost-and-programme-control" and getattr(C, "PRESS", None):
        a = C.PRESS[0]
        extra += (f'<p class="press-note">Philip wrote about how villa budgets leak, and what to ask so it does not happen to yours, '
                  f'for {esc(a["outlet"])}: <a href="{a["url"]}" rel="noopener" target="_blank">{esc(a["title"])}</a>.</p>')
    if s["slug"] == "consultant-and-contractor-selection":
        # the home page's second button lands on #quote-review: give that section its own way to act
        extra += (f'<p class="contact-actions quote-cta"><a class="btn" href="{contact_href("service", s["slug"])}">Ask for a quote review</a>'
                  f'<a class="btn btn--ghost" href="{B.wa_page_link(B.WA_TPL_SERVICE, WA_TOPIC[s["slug"]])}" rel="noopener">{B.WA_ICON}<span>Send it on WhatsApp</span></a></p>')
    body = B.banner(crumbs, esc(s["h1"]), esc(s["lede"]), ban, credit_of(ban)) + f'''
<section class="section"><div class="wrap split">
<div class="side-sticky"><dl class="facts"><div><dt>Stage</dt><dd>{esc(s["stage"])}</dd></div><div><dt>Who it's for</dt><dd>Private villa owners and investors</dd></div><div><dt>Where</dt><dd>Dubai and Abu Dhabi</dd></div></dl>{area_p}
<figure>{pic(strip[0], img_alt_of(strip[0], proj_of(strip[0])["name"] if not B.is_uae(strip[0]) else ""), "(max-width:900px) 100vw, 40vw")}<figcaption>{esc(B.img_caption(strip[0]) if B.is_uae(strip[0]) else credit_of(strip[0]))}</figcaption></figure></div>
<div class="prose">{opening}{ANS.answer_html(path)}{intro}
<h2>What we do</h2><ul>{does}</ul>
<h2>What it gives you</h2><ul>{gets}</ul>{extra}{alongside}{read_more}{PTK.link_block() if s["slug"] in PTK_LINK_PAGES else ""}</div>
</div></section>
{deliverables_html(s["slug"])}{month_html(s["slug"])}
<section class="section--tight"><div class="wrap">{strip_html([ban] + strip[1:])}</div></section>
<section class="section dark"><div class="wrap feature">
<figure>{pic(pj["slug"] + "-01", pj["name"] + ", " + pj["place"], "(max-width:900px) 100vw, 58vw")}<figcaption>{esc(pj["name"])}, {esc(pj["place"])}. Built by P Chapman Construction.</figcaption></figure>
<div><span class="kicker">From the builder's side</span><p class="statement" style="font-size:var(--s-2)">{esc(s["builder_view"])}</p><p><a class="btn btn--ghost" href="/work/{pj["slug"]}/">See {esc(pj["name"])}</a></p></div></div></section>
<section class="section"><div class="wrap split"><div><h2>Questions</h2></div><div>{B.faq_html(s["faqs"])}</div></div></section>
{service_enquiry_html(s)}
<section class="section paper"><div class="wrap"><h2>Related services</h2>{related}</div></section>
{founder_uk_section("/services/" + s["slug"] + "/")}{B.cta_band(contact=contact_href("service", s["slug"]))}{B.wa_page_msgs(B.WA_TPL_SERVICE, WA_TOPIC[s["slug"]])}'''
    B.page(path, s["title"], s["description"], body, crumbs,
           # The owner's representative page also carries the full ProfessionalService node, with the independence
           # statement in its description and ethicsPolicy (AI-visibility gap P07, 15 November 2026).
           ([B.org_schema()] if s["slug"] == "owners-representative" else []) +
           [B.service_schema(s, path, ban), B.faq_schema(s["faqs"])], og=B.og_image(ban))

# ---------------------------------------------------------------- areas
HUB_BANNER = "uae-dubai-skyline-villas-01"

def area_item(a):
    """One community on /areas/: a thumbnail of its hero (with the image credit), name, typical work and developer."""
    hero = area_images(a["slug"])[0]
    return (f'<li class="area-item"><a href="/areas/{a["slug"]}/"><span class="area-thumb">{pic(hero, B.img_alt(hero), "112px")}</span>'
            f'{esc(a["name"])}</a><span>{esc(a["tag"])} · {esc(a["developer"])}</span>'
            f'<small class="area-credit">{esc(B.img_credit(hero))}</small></li>')

def areas_hub():
    crumbs = [("Home", "/"), ("Areas", "/areas/")]
    dubai = "".join(area_item(a) for a in AREAS if a["city"] == "Dubai")
    ad = "".join(area_item(a) for a in AREAS if a["city"] == "Abu Dhabi")
    body = B.banner(crumbs, "Where we work", "We cover every community in Dubai and Abu Dhabi. Each has its own master developer, design guidelines and practical constraints; the pages below are examples of what to expect, not a list of limits.", HUB_BANNER, credit_of(HUB_BANNER)) + f'''
<section class="section--tight"><div class="wrap"><h2>Dubai</h2><ul class="area-list area-list--thumbs">{dubai}</ul></div></section>
<section class="section--tight"><div class="wrap"><h2>Abu Dhabi</h2><ul class="area-list area-list--thumbs">{ad}</ul>
<p class="strip-note small muted">Images of each community for illustration, credited to their source. Eastbridge was not involved in the design or construction of what they show.</p></div></section>
<section class="section paper"><div class="wrap split"><div><h2>Not listed?</h2></div><div class="prose"><p>We cover every community in Dubai and Abu Dhabi; the area pages above are examples, not limits. That includes Jumeirah Golf Estates, Tilal Al Ghaf, Al Wasl, Umm Suqeim and Jumeirah, and Abu Dhabi's island communities. The approach is the same: understand the master developer's rules, set a realistic budget and programme, and represent you from brief to handover.</p><p>{esc(C.COVERAGE_INTL)}</p><p><a href="/contact/">Tell us where your plot or villa is</a>.</p></div></div></section>
{B.cta_band(image="uae-palm-jumeirah-02")}'''
    B.page("/areas/", "Villa Communities We Work In: Dubai & Abu Dhabi | Eastbridge",
           "Villa build and renovation representation on Palm Jumeirah, Emirates Hills, Jumeirah Bay, District One, Dubai Hills, Al Barari, Saadiyat and more.",
           body, crumbs, og=B.og_image(HUB_BANNER), images=[HUB_BANNER])

def after_second_section(html, block):
    """Insert `block` after the second main (h2) section of a body, or at the end of a body with fewer sections."""
    parts = re.split(r'(?=<h2\b)', html)
    if len(parts) > 3:
        parts[3] = block + parts[3]
        return "".join(parts)
    return html + block

def area_page(a):
    path = f"/areas/{a['slug']}/"
    crumbs = [("Home", "/"), ("Areas", "/areas/"), (a["name"], path)]
    svc = svc_cards([SVC[s] for s in a["services"]], images=False)
    # Hero and strip from the community's own UAE library folder (owner's decision, 5 November 2026)
    img, support = area_images(a["slug"])
    others = support[:3]
    cta_img = support[3] if len(support) > 3 else (support[-1] if support else img)
    srcs = ""
    if a.get("sources"):
        items = "".join(f'<li><a href="{esc(u)}" rel="noopener">{esc(t)}</a></li>' for t, u in a["sources"])
        srcs = f'<h2>Sources</h2><ul class="small">{items}</ul>'
    owner = ""
    if a.get("owner_service"):
        o = a["owner_service"]
        # Owner-service section with one primary CTA (live audit 2026-11-01): the contact form opens with the
        # service and community pre-selected.
        owner = (f'<section class="section paper" id="{o["id"]}" aria-labelledby="{o["id"]}-h"><div class="wrap split">'
                 f'<div><span class="kicker">{esc(o["kicker"])}</span><h2 id="{o["id"]}-h">{esc(o["h2"])}</h2>'
                 f'<p><a class="btn" href="{esc(o["cta_href"])}">{esc(o["cta"])}</a></p></div>'
                 f'<div class="prose">{o["body"]}</div></div></section>\n')
    mid = B.mid_cta(f"Buying or renovating in {a['name']}?", "Send us the listing, drawing or quote on WhatsApp.",
                    B.wa_page_link(B.WA_TPL_AREA, a["name"]), contact_href("area", a["slug"]))
    area_body = after_second_section(a["body"], mid)
    body = B.banner(crumbs, esc(a["h1"]), esc(a["lede"]), img, credit_of(img)) + f'''
<section class="section"><div class="wrap split">
<div><dl class="facts"><div><dt>City</dt><dd>{esc(a["city"])}</dd></div><div><dt>Master developer</dt><dd>{esc(a["developer"])}</dd></div><div><dt>Typical work</dt><dd>{esc(a["tag"])}</dd></div></dl></div>
<div class="prose">{ANS.answer_html(path)}<p class="muted">We cover every community in Dubai and Abu Dhabi. This page is one example of how we approach a community, not a limit on where we work.</p>{area_body}{srcs}</div></div></section>
{owner}<section class="section--tight"><div class="wrap">{strip_html(others)}</div></section>
<section class="section paper"><div class="wrap split"><div><h2>Questions about {esc(a["name"])}</h2></div><div>{B.faq_html(a["faqs"])}</div></div></section>
<section class="section"><div class="wrap"><h2>Services most relevant here</h2>{svc}</div></section>
{founder_uk_section("/areas/" + a["slug"] + "/")}{B.cta_band(f"Building or renovating in {a['name']}?", image=cta_img, contact=contact_href("area", a["slug"]))}{B.wa_page_msgs(B.WA_TPL_AREA, a["name"])}'''
    schema = [B.faq_schema(a["faqs"]), {"@context": "https://schema.org", "@type": "Service",
              "name": f"Villa project management and owner's representation in {a['name']}",
              "provider": {"@id": B.ORG_ID}, "areaServed": {"@type": "Place", "name": f"{a['name']}, {a['city']}"},
              "url": B.url(path), "image": B.url(B.og_image(img))}]
    B.page(path, a["title"], a["description"], body, crumbs, schema, og=B.og_image(img), images=[img])

# ---------------------------------------------------------------- work
def work_hub():
    crumbs = [("Home", "/"), ("Work", "/work/")]
    from content.projects import RECOGNITION, TESTIMONIALS, recognition_html
    import pages_new
    rec = recognition_html(RECOGNITION[:4])
    body = B.banner(crumbs, "UK work by our founder", "Homes built by P Chapman Construction, the company Philip Chapman founded and led for 21 years: private houses, country estates, developments and hotel work.", "owers-house-02", credit_of("owers-house-02")) + f'''
<section class="section--tight"><div class="wrap"><div class="kpis kpis--text">{rec}</div><p class="small muted" style="margin-top:14px">Awards were made to the houses and the teams that designed and built them. Project teams are credited on each project page.</p></div></section>
<section class="section--tight"><div class="wrap">{work_cards(PROJECTS)}</div></section>
<section class="section band-dark"><div class="wrap"><div class="head-row"><h2>What P Chapman Construction's clients said</h2><p class="muted">Owners and developers on P Chapman Construction's work.</p></div>{pages_new.quotes_html(TESTIMONIALS[3:6])}</div></section>
<section class="section"><div class="wrap split"><div><h2>Range of work</h2></div><div><p class="muted" style="margin-top:24px">P Chapman Construction worked under traditional and design-and-build contracts, for private owners, developers, hoteliers, schools and housing associations, with particular expertise in contemporary coastal houses and eco-buildings.</p></div></div></section>
<section class="section paper" id="dubai-example" aria-labelledby="dubai-example-h"><div class="wrap split"><div><span class="kicker">In Dubai</span><h2 id="dubai-example-h">How the same discipline applies to a Dubai plot</h2></div>
<div class="prose"><p>The houses on this page were built in the UK. To show how we would approach a villa here, we have worked one through on paper: the budget, the cash flow, the tender comparison and the programme for a waterfront plot on Dubai Islands.</p>
<p><a class="btn" href="/case-studies/island-e-waterfront-villa/">A worked example for a Dubai Islands plot (illustrative)</a></p>
<p class="small muted">Read the Owers House project in detail: <a href="/work/owers-house/#case-study">UK project case study</a>.</p></div></div></section>
{B.cta_band("Bring this standard to your villa.")}'''
    B.page("/work/", "UK Work by Our Founder | P Chapman Construction",
           "Private houses, estates, developments and hotel work, some award-winning, built by P Chapman Construction, the company Philip Chapman led for 21 years.",
           body, crumbs, og=B.og_image("owers-house-02"))

def project_case_html(p):
    """A real UK project written up as a case study: brief, role, constraints, work delivered, documented outcome."""
    c = p.get("case")
    if not c:
        return ""
    li = lambda xs: "".join(f"<li>{esc(x)}</li>" for x in xs)
    src_t, src_u = c["source"]
    return f'''<section class="section stone" id="case-study" aria-labelledby="case-study-h"><div class="wrap">
<div class="head-row"><div><span class="kicker">UK project case study</span><h2 id="case-study-h">{esc(p["name"])}: the project in detail</h2></div>
<p class="muted">UK work by P Chapman Construction, as main contractor.</p></div>
<div class="split"><div class="prose">
<h3>The brief</h3><p>{esc(c["brief"])}</p>
<h3>P Chapman Construction's role</h3><p>{esc(c["role"])}</p>
<h3>Constraints</h3><ul>{li(c["constraints"])}</ul></div>
<div class="prose">
<h3>The work delivered</h3><ul>{li(c["delivered"])}</ul>
<h3>Documented outcome</h3><ul>{li(c["outcome"])}</ul>
<p class="small muted">These awards recognise the house and its project team. They are not personal awards to Philip Chapman or awards to Eastbridge. Photography: {esc(p["photo"])}. Source: <a href="{src_u}" rel="noopener">{esc(src_t)}</a>.</p>
</div></div></div></section>'''

def project_page(p):
    path = f"/work/{p['slug']}/"
    crumbs = [("Home", "/"), ("Work", "/work/"), (p["name"], path)]
    imgs = B.MANIFEST[p["slug"]]
    credit = f"Photography © {p['photo']}" if p["photo"] else "P Chapman Construction"
    figs = []
    pattern = ["full", "", "", "third", "third", "third", "full", "", ""]
    for i, m in enumerate(imgs[1:], 1):
        cls = pattern[(i - 1) % len(pattern)]
        sizes = "(max-width:760px) 100vw, " + ("1360px" if cls == "full" else "33vw" if cls == "third" else "50vw")
        figs.append(f'<figure class="{cls}">{pic(m["base"], p["name"] + ", " + p["place"] + " — view " + str(i + 1), sizes)}</figure>')
    video = ""
    if p["video"]:
        video = f'<section class="section--tight"><div class="wrap"><h2 class="sr">Film</h2>{B.video_html(p["video"][0], p["video"][1], imgs[min(1,len(imgs)-1)]["base"], p["name"] + " film")}</div></section>'
    rec_dd = ""
    if p["recognition"]:
        rec_dd = '<div><dt>Recognition</dt><dd>' + "<br>".join(
            esc(r) + (f' <a href="{esc(u)}" rel="noopener" class="small">Source</a>' if u else "") for r, u in p["recognition"]) + "</dd></div>"
    idx = [x["slug"] for x in PROJECTS].index(p["slug"])
    nxt = PROJECTS[(idx + 1) % len(PROJECTS)]
    body = B.banner(crumbs, esc(p["name"]), esc(p["summary"]), imgs[0]["base"], credit) + f'''
<section class="section"><div class="wrap split">
<div><dl class="facts"><div><dt>Location</dt><dd>{esc(p["place"])}</dd></div><div><dt>Project</dt><dd>{esc(p["type"])}</dd></div><div><dt>Built by</dt><dd>P Chapman Construction</dd></div>{('<div><dt>Project team</dt><dd>' + esc(p["team"]) + '</dd></div>') if p["team"] else ""}{('<div><dt>Photography</dt><dd>' + esc(p["photo"]) + '</dd></div>') if p["photo"] else ""}{rec_dd}</dl><p class="small muted" style="margin-top:14px">Project details: <a href="{esc(p["source"])}" rel="noopener">P Chapman Construction project page</a></p></div>
<div class="prose">{p["text"]}<h2>Why it matters for a Dubai villa</h2><p>{esc(p["dubai"])}</p></div></div></section>
{project_case_html(p)}
{video}
<section class="section--tight"><div class="wrap"><div class="gallery">{"".join(figs)}</div><p class="small muted" style="margin-top:12px">{esc(credit)}</p></div></section>
<section class="section paper"><div class="wrap split"><div><p class="muted">Next project</p><h2><a href="/work/{nxt["slug"]}/" style="text-decoration:none">{esc(nxt["name"])}</a></h2><p class="muted">{esc(nxt["type"])}, {esc(nxt["place"])}</p></div>
<a href="/work/{nxt["slug"]}/" aria-hidden="true" tabindex="-1">{pic(nxt["slug"] + "-01", "", "(max-width:880px) 100vw, 58vw")}</a></div></section>
{B.cta_band()}'''
    schema = [{"@context": "https://schema.org", "@type": "CreativeWork", "name": f"{p['name']}, {p['place']}",
               "about": p["type"], "description": p["summary"], "image": [B.url(f"/assets/img/{m['base']}-1280.webp") for m in imgs[:4]],
               "creator": {"@type": "Organization", "name": C.FOUNDER["company_uk"], "url": C.FOUNDER["company_uk_url"], "description": "Main contractor"},
               "locationCreated": {"@type": "Place", "name": p["place"]},
               "subjectOf": [{"@type": "WebPage", "url": p["source"]}] + [{"@type": "WebPage", "url": u} for _, u in p["recognition"] if u]}]
    awards = [r for r, _ in p["recognition"] if not r.startswith(("Reported", "Featured")) and "longlist" not in r]
    if awards:
        schema[0]["award"] = awards  # awarded to the house and its project team
    B.page(path, f"{p['name']}, {p['place'].replace(', Cornwall', '')} | Eastbridge Work",
           (f"{p['name']}, {p['place']}: {p['summary']} Built by P Chapman Construction." if len(p['summary']) < 105 else f"{p['name']}, {p['place']}: {p['summary']}"),
           body, crumbs, schema, og=B.og_image(imgs[0]["base"]), preload=f"/assets/img/{imgs[0]['base']}-1280.webp")

# ---------------------------------------------------------------- approach / independence / fees / about
def approach():
    crumbs = [("Home", "/"), ("How we work", "/approach/")]
    body = B.banner(crumbs, "How we work", "One programme, one budget, one decision log, and an independent firm on your side, working alongside your consultant and contractor.", "polgreen-manor-07", credit_of("polgreen-manor-07")) + f'''
<section class="section" id="one-off"><div class="wrap split"><div><h2>One person on your side of a one-off villa</h2></div><div class="prose">
<p>{esc(SV.ONE_OFF_STORY)}</p>
<p>{esc(SV.UK_RECORD)} We bring the same way of working to villas in Dubai and Abu Dhabi, alongside your registered consultant and your contractor.</p>
<p>See <a href="/services/owners-representative/">owner's representation</a> and <a href="/services/materials-and-specialist-sourcing/">materials and specialist sourcing</a>.</p></div></div></section>
<section class="section dark"><div class="wrap">{stages_html()}</div></section>
<section class="section"><div class="wrap split"><div><h2>The rhythm of a project</h2></div><div class="prose">
<p>Every project runs to the same rhythm, because rhythm is what keeps a two-year build under control.</p>
<h3>Regularly, at the frequency agreed in your scope of works</h3><ul><li>A short photo update from site</li><li>Any decisions you need to make, with a recommendation and a deadline</li></ul>
<h3>Every month</h3><ul><li>A written report: progress against programme, forecast cost to complete and forecast final cost, risks and issues</li><li>Our recommendation on the contractor's payment application</li><li>A review of variations, approved, rejected or pending</li></ul>
<h3>At every key stage</h3><ul><li>A walk-round with you, in person or by video</li><li>A check that the next stage can start without avoidable risk</li></ul>
<h3>Always</h3><ul><li>A decision log, so nothing you agree is forgotten or reopened</li><li>An issues log with owners and dates</li></ul>
<p>The exact rhythm, including how often we are on site at each stage, is agreed in writing in your appointment.</p>
</div></div></section>
<section class="section paper"><div class="wrap split"><div><h2>Who does what</h2></div><div class="prose table-wrap">
<table><thead><tr><th>Party</th><th>Their role</th></tr></thead><tbody>
<tr><td>You, the owner</td><td>Decide, approve and pay. Appoint the consultant and contractor.</td></tr>
<tr><td>Eastbridge</td><td>Represent you: brief, budget, programme, appointments advice, cost control, reporting, variations and claims, handover.</td></tr>
<tr><td>Registered consultant</td><td>Statutory design, authority submissions and the site inspection duties required by law.</td></tr>
<tr><td>Main contractor</td><td>Build the villa to the contract, manage subcontractors and site safety.</td></tr>
<tr><td>Other specialists</td><td>Quantity surveyors, engineers, testing labs and lawyers, appointed and paid by you when the project needs them.</td></tr>
<tr><td>Master developer</td><td>Review the design against the community guidelines and issue NOCs.</td></tr>
<tr><td>Permitting authority</td><td>Dubai Municipality, Trakhees or the Dubai Development Authority depending on your plot; the municipality via TAMM in Abu Dhabi.</td></tr>
</tbody></table>
<p>Read more in <a href="/insights/owners-representative-vs-project-manager-vs-consultant/">owner's representative vs project manager vs consultant</a>.</p></div></div></section>
<section class="section" id="uae-appointments"><div class="wrap split"><div><h2>How an appointment works in the UAE</h2><p class="muted">What you can expect from us on a villa in Dubai or Abu Dhabi, and where our role stops.</p></div><div class="prose">
<h3>Who leads your project</h3><p>Our founder, Philip Chapman, leads every Eastbridge appointment personally, supported by three independent, UAE-based project managers he works with, who attend site and provide cover when he is unavailable. Philip is the person you speak to from the first conversation to handover. Capacity is confirmed before an appointment is accepted.</p>
<h3>Site attendance and reporting</h3><p>How often we attend site, which meetings we attend for you and the reports you receive are agreed in writing in the scope of each appointment, before work starts. Attendance follows the stage of the project: we are on site regularly through construction, at the frequency agreed in your scope of works, planned around key stages such as waterproofing, first fix and pre-handover. Agreeing this up front means the time committed to your project is clear from the start.</p>
<h3>Consultants, quantity surveyors, engineers and specialists</h3><p>Where the project needs a registered consultant, a quantity surveyor, an engineer or another specialist, you appoint them and pay them directly. We help you define what is needed, compare proposals like-for-like and choose. We take no commission or referral fee from any of them, and money never passes through us.</p>
<h3>Our role, and where it stops</h3>
<p>We provide commercial and project management on your side of the table: the brief, budget and programme, cost reporting, review of payments and variations, commercial and contractual advice, client-side site visits and reporting, decision and issues logs, and handover.</p>
<p>We do not carry out statutory design, authority submissions or permit applications, statutory site inspection or formal approval of the works. Those duties sit with the registered consultant you appoint. We do not give legal advice; where it is needed, take advice from a UAE-qualified lawyer, and we will work alongside them.</p>
</div></div></section>
<section class="section"><div class="wrap split"><div><h2>Why a builder's background matters</h2></div><div class="prose">
<p>Many owner's representatives come from consultancy. Philip came from contracting. For 21 years our founder, Philip Chapman, ran P Chapman Construction, a premium building company whose houses have won RIBA and LABC recognition, pricing tenders, running sites, preparing and defending extension of time and variation claims under JCT contracts, and handing over houses to demanding owners and architects.</p>
<p>That background is unusual on the client side, and it is the point. We know where a contractor's price has room, where a programme has float, and which details get closed up before anyone looks. We use that knowledge fairly. Good contractors welcome an informed client, because informed clients make decisions on time and pay what is due.</p>
<p>See <a href="/insights/what-the-contractor-knows/">what a builder knows that most villa owners don't</a>.</p></div></div></section>
{B.cta_band()}'''
    B.page("/approach/", "How We Work: Villa Projects, Stage by Stage | Eastbridge",
           "Our six-stage approach to villa builds and renovations in Dubai, from brief and budget to handover, with regular written reporting.",
           body, crumbs)

def independence():
    crumbs = [("Home", "/"), ("Independence pledge", "/independence/")]
    items = [
     ("Paid only by you", "Our only income on your project is the fee you pay us. We accept no commission, referral fee, rebate, discount, gift or hospitality from any consultant, contractor, subcontractor or supplier."),
     ("We don't build", "We hold no construction contracts and have no ownership in any contracting business working on a project we represent."),
     ("We don't design", "We never act as designer or consultant of record on a project we represent, so we never review our own work."),
     ("We disclose everything", "If we have ever worked with, or know personally, anyone you are considering appointing, we tell you in writing before you decide."),
     ("You appoint, you pay", "Consultants and contractors are appointed by you and paid by you directly. Money never passes through us."),
     ("We will say no", "If you don't need us, or a project is outside what we do well, we will tell you."),
     ("Your information stays yours", "Your plans, budget and personal details are confidential. We never publish a client's name, address or project without written permission."),
    ]
    lis = "".join(f"<li><strong>{esc(t)}</strong>{esc(d)}</li>" for t, d in items)
    body = B.banner(crumbs, "Our independence pledge", "In a market where many project managers also design, build or take referral fees, independence has to be written down. This is ours, and it is written into every Eastbridge appointment. We take no commission, referral fee or discount from any contractor, consultant or supplier.", "the-lookout-09", credit_of("the-lookout-09")) + f'''
<section class="section"><div class="wrap"><ul class="pledge">{lis}</ul></div></section>
<section class="section paper"><div class="wrap split"><div><h2>Why it matters</h2></div><div class="prose">
<p>When the person checking the contractor's invoices also earns a referral fee from that contractor, the check is not independent. When a design-and-build company's in-house project manager reports to the same owner as the builders, the check is not independent. When a consultant reviews the cost of a design they produced, the check is not independent.</p>
<p>None of these arrangements is necessarily dishonest. They are simply not independent. If you want an independent check, it has to come from someone with no other stake in the project.</p>
<p>Read more: <a href="/fees/">how our fees work</a>, <a href="/approach/">how we work</a> and <a href="/why-a-client-side-project-manager/">why appoint a client-side project manager</a>.</p></div></div></section>
{alongside_html(split=True)}
<section class="section"><div class="wrap split"><div><h2>Money and working with us</h2></div><div>{B.faq_html(MONEY_FAQS)}</div></div></section>
{B.cta_band()}'''
    B.page("/independence/", "Independence Pledge: No Contractor Commissions | Eastbridge",
           "Eastbridge is paid only by the client. No commissions, referral fees or rebates from contractors, consultants or suppliers. We don't build and we don't design.",
           body, crumbs, [B.faq_schema(MONEY_FAQS)])

def partners():
    """/partners/: independent firms whose services complement ours, from C.PARTNERS. Not built when the list is empty."""
    if not C.PARTNERS:
        return
    crumbs = [("Home", "/"), ("Partners", "/partners/")]
    def card(p):
        logo = (f'<div class="partner-card__logo"><img src="{esc(p["logo"])}" alt="{esc(p["name"])} logo" height="64" loading="lazy" decoding="async"></div>'
                if p.get("logo") else "")
        host = p["url"].split("//", 1)[-1].rstrip("/")
        return (f'<li class="partner-card">{logo}<h3><a href="{esc(p["url"])}">{esc(p["name"])}</a></h3>'
                f'<p>{esc(p["desc"])}</p><p class="small muted" translate="no">{esc(host)}</p></li>')
    cards = "".join(card(p) for p in C.PARTNERS)
    body = B.page_head(crumbs, "Partners", "Eastbridge works alongside independent firms whose services complement owner-side project management on villas in Dubai and Abu Dhabi.") + f'''
<section class="section--tight"><div class="wrap"><h2>Our partners</h2><ul class="partner-cards">{cards}</ul></div></section>
<section class="section paper"><div class="wrap split"><div><h2>Recommended on merit</h2></div><div class="prose">
<p>We neither pay nor accept referral fees, so every recommendation we make is on merit. You appoint and pay any firm listed here directly, and nothing passes between us and them. See our <a href="/independence/">independence pledge</a>.</p>
<p>Firms interested in partnering with us can contact Philip at <a href="mailto:{C.EMAIL}">{C.EMAIL}</a> or through our <a href="/contact/">contact page</a>.</p>
</div></div></section>
{B.cta_band()}'''
    page_url = B.url("/partners/")
    schema = [{"@context": "https://schema.org", "@type": "WebPage", "@id": page_url + "#webpage", "url": page_url,
               "name": "Partners", "publisher": {"@id": B.ORG_ID}, "about": {"@id": B.ORG_ID},
               "mainEntity": {"@type": "ItemList", "name": "Eastbridge partner firms",
                              "itemListElement": [{"@type": "ListItem", "position": i,
                                                   "item": {"@type": "Organization", "name": p["name"], "url": p["url"],
                                                            "description": p["desc"],
                                                            **({"logo": B.url(p["logo"])} if p.get("logo") else {})}}
                                                  for i, p in enumerate(C.PARTNERS, 1)]}}]
    B.page("/partners/", "Partners | Eastbridge Strategic Partners",
           "Independent firms Eastbridge works alongside on villa projects in Dubai and Abu Dhabi. No referral fees paid or taken: every recommendation is on merit.",
           body, crumbs, schema)

# Money and working questions, shared by /faq/, /independence/ and /fees/ (FAQPage markup on each).
MONEY_FAQS = [
 ("Do you pay contractors for me?", "No. You pay your consultant, contractor and suppliers directly, and money never passes through us. We review each payment application against the work done and the contract, and recommend what to pay. We never instruct the contractor or approve a payment without your written approval."),
 ("Do you keep an approved-supplier list or take commissions?", "No. We keep no approved-supplier list: you choose and appoint your consultant, contractor and suppliers, and we help you compare them like-for-like. We are paid only by you, and take no commission or referral fee from anyone we help you appoint. See our <a href=\"/independence/\">independence pledge</a>."),
 ("Who will I deal with?", "Philip Chapman, our founder. He leads every appointment personally and is the person you speak to from the first conversation to handover. He is supported by three independent, UAE-based project managers he works with, who attend site and provide cover when he is unavailable."),
]

FEES_ARTICLE = "client-side-project-manager-fees-dubai"

def _insight_exists(slug):
    import os
    return os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "content", "insights", slug + ".md"))

def _cap(t):
    return t[:1].upper() + t[1:]

def fees():
    import pages_tools as PT
    crumbs = [("Home", "/"), ("How fees work", "/fees/")]
    show = C.PUBLISH_FEES
    def rng(level, fallback="Quoted in writing, against the agreed scope"):
        # A figure appears only when the owner has approved publishing (config.PUBLISH_FEES).
        return f"<strong>{esc(_cap(C.fee_text(level)))}</strong>" if show else fallback
    review_charge = (f"Within our Review range, <strong>{esc(C.fee_text('review'))}</strong>. The fee is confirmed in writing after the free call, before we start."
                     if show else "Quoted in writing after the free call, before we start.")
    def basis(factors):
        return (f"<p>Where a review sits within the range depends on {factors}. "
                "We confirm the scope and the fee in writing before we start.</p>")
    steps = [
        ("A free 30-minute call", "No cost and no obligation. You tell us about the plot, the villa or the project you are already in; we ask the questions a builder would ask and tell you plainly whether you need us, and which first step would help."),
        ("A written scope of works", "If we can help, we send a written scope of works: what we will do, what you will receive and the fee, priced within the published range for that level of input. We start only when you have agreed it."),
        ("Work outside the scope is quoted first", "If the project needs more than the scope covers, we tell you and quote the extra work in writing before it starts. Nothing is added without your agreement."),
    ]
    levels = [
        ("review", "A plot, design, contractor-quote or stalled-project review, with a written report.",
         "Before you buy a plot, before you sign a contract, or when a project is in difficulty."),
        ("part", "Cost, contract and payment reviews and monthly reporting, without regular site attendance.",
         "Owners with a capable team in place who want every price, payment and variation checked from their side."),
        ("full", "Everything: regular site visits through construction, every review, the decision log, handover, and sourcing trips with you for stone, joinery, lighting and fittings (travel at cost).",
         "A truly one-off villa, where one person on your side does everything with you from brief to handover. Where the fee sits depends on the input required."),
    ]
    # Top of the page (conversion rebuild, 15 Nov 2026): three cards a person can read in ten seconds. Ranges only,
    # from config.FEES: never a day rate, an hourly rate or a fixed price (Phil, 15 Nov 2026: fees depend on the
    # size of the project, the scope and the time it takes).
    cards = [
        ("review", rng("review"), "A written report on a plot, a design, a contractor's quote or a stalled project.",
         "Suits you if you are about to buy a plot or sign a contract, or your project is in difficulty.",
         "/contact/#brief", "Ask about a review"),
        ("part", "<strong>A monthly fee</strong>" if show else rng("part"),
         "Set by the time your project needs, and agreed in writing before work starts. Cost, contract and payment reviews with monthly reporting, without regular site attendance.",
         "Suits owners with a capable team in place who want every price, payment and variation checked from their side.",
         "/contact/", B.CTA_LABEL),
        ("full", rng("full"), "Everything from brief to handover: regular site visits, every review, the decision log and sourcing trips with you (travel at cost).",
         "Suits a one-off villa where you want one person on your side throughout.",
         contact_href("service", "owners-representative"), B.CTA_LABEL),
    ]
    card_html = "".join(
        f'<article class="fee-card"><h3>{esc(C.FEES[k]["name"])}</h3><p class="fee-range">{price}</p><p>{esc(what)}</p>'
        f'<p class="fee-suits">{esc(suits)}</p><p class="fee-act"><a class="btn" href="{href}">{esc(label)}</a></p></article>'
        for k, price, what, suits, href, label in cards)
    # Worked example from published figures only: the cost calculator's worked example and the Full service range,
    # drawn as two bars on one scale (the top of the contingency range is the full width).
    ex = PT.EXAMPLE
    build = PT.estimate(ex)["construction"][1]
    lo, hi = C.FEES["full"]["pct"]
    def k1000(v):
        return f"AED {round(v / 1000) * 1000:,.0f}"
    def bar(name, note, v_lo, v_hi, cls=""):
        top = build * 0.15
        w_lo, w_hi = round(v_lo / top * 100, 1), round((v_hi - v_lo) / top * 100, 1)
        return (f'<div class="fee-bar{cls}"><p class="fee-bar__lab"><b>{name}</b> <span class="muted">{note}</span></p>'
                f'<div class="fee-bar__track" aria-hidden="true"><i style="width:{w_lo}%"></i><i class="fee-bar__hi" style="width:{w_hi}%"></i></div>'
                f'<p class="fee-bar__val">About {k1000(v_lo)}–{k1000(v_hi)[4:]}</p></div>')
    example = (f'''<section class="section--tight paper fee-example" id="example" aria-labelledby="example-h"><div class="wrap">
<div class="head-row"><div><span class="kicker">A worked example</span><h2 id="example-h">The fee in proportion</h2></div>
<p class="muted"><strong>An illustration, not a quotation.</strong> The worked example in our <a href="/tools/villa-build-cost-calculator/">villa cost calculator</a> is a {ex["area"]:,} sq ft {esc(ex["tier"])} villa with a likely construction cost of {k1000(build)}.</p></div>
<div class="fee-bars">
{bar("Our full-service fee", f"{lo:g}–{hi:g}% of build cost, over the whole project", build * lo / 100, build * hi / 100)}
{bar("The contingency on the same villa", '10–15%, the allowance <a href="https://www.engelvoelkers.com/ae/en/resources/construction-cost-dubai" rel="noopener">Engel &amp; Völkers</a> calls widely recommended', build * 0.10, build * 0.15, " fee-bar--big")}
</div>
<p class="fee-example__end">A contingency is money set aside because provisional sums, variations and unforeseen work are expected on almost every build. <strong>We cannot promise a saving. We can make sure every dirham of it is checked before you pay.</strong></p>
</div></section>''') if show else ""
    faqs = [
     ("Why don't you publish a fixed price?", "Because every one-off villa is different, and a fixed price given before we understand the plot, the design and the programme would be a guess. We publish ranges by level of input instead, agree a written scope of works after the free call and price it within the range. Any work outside that scope is quoted before it starts."),
     ("What moves a fee within its range?", "How often we attend site, how much sourcing travel the project needs, how complex the design is and how long the programme runs. For a review, it is the documents to read, the stage of the project and your timetable."),
     ("What happens if the work goes beyond the agreed scope?", "We tell you before we do it. Work outside the written scope of works is quoted in writing first, and starts only when you have agreed it."),
     ("Is an owner's representative worth the fee?", "On a straightforward build with an experienced owner who lives in Dubai, perhaps not, and we will say so on the free call. On a one-off villa, the fee buys one person accountable to you from brief to handover, a review of every drawing, quote, payment and variation, regular site presence and sourcing alongside you. Set that against the exposures every owner carries: provisional sums, variations, payments ahead of progress, programme overrun and wrong or late materials. We do not promise a saving."),
     ("Can you review a contractor's quote before I sign?", "Yes. Send us the quote and the draft contract, and we review the scope gaps, provisional sums, payment schedule, variation clause and exclusions, with a written report. " + (f"It is priced within our Review range, {C.fee_text('review')}. " if show else "") + "See our <a href=\"/services/consultant-and-contractor-selection/#quote-review\">contractor quote review</a>."),
    ] + MONEY_FAQS
    reading = []
    if _insight_exists(FEES_ARTICLE):
        reading.append(f'<a href="/insights/{FEES_ARTICLE}/">Client-side project manager fees in Dubai</a>, our guide to fee models and the questions to ask any firm, including us')
    reading += ['<a href="/why-a-client-side-project-manager/">Why appoint a client-side project manager</a>',
                '<a href="/independence/">Our independence pledge</a>']
    reading_html = "".join(f"<li>{r}</li>" for r in reading)
    def fold(i, title, inner, kicker=""):
        """One collapsed section of the detail. The site script opens it when the address points at it (#limits etc.)."""
        k = f'<span class="fold__k">{esc(kicker)}</span> ' if kicker else ""
        return f'<details class="fold" id="{i}"><summary>{k}{esc(title)}</summary><div class="fold__body prose">{inner}</div></details>'
    def review_facts(rows):
        return '<dl class="facts">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows) + "</dl>"
    worth = f'''<p>Our fee is an addition to your project budget, so it should earn its place. On a truly one-off villa, what it buys is:</p>
<ul><li><strong>Everything reviewed.</strong> Every drawing, quote, payment application and variation, checked from your side before you commit or pay.</li>
<li><strong>Regular site presence.</strong> Someone who knows what was agreed, on site through construction, observing and recording progress and quality.</li>
<li><strong>Sourcing alongside you.</strong> Stone, joinery, lighting and fittings chosen with you, with samples, lead times and deliveries checked against what you chose.</li>
<li><strong>One person accountable to you</strong> from brief to handover, with a record of every decision.</li></ul>
<p>Set that against the cost exposures every owner carries on a villa build:</p>
<ul><li><strong>Provisional sums.</strong> Parts of the price that are still estimates. Each becomes a real figure later, and an allowance set too low can grow, so test what each one covers before you sign.</li>
<li><strong>Variations.</strong> Changes priced after the contract is signed, when there is no competition left to test the price.</li>
<li><strong>Payment applications ahead of progress.</strong> Money paid for work not yet done, or not done properly, is hard to recover.</li>
<li><strong>Programme overrun.</strong> Each extra month carries the contractor's time-related costs and your own rent and finance. Our <a href="/tools/delay-cost-estimator/">delay cost estimator</a> shows the monthly figure.</li>
<li><strong>Wrong or late materials.</strong> Stone, joinery or fittings that arrive late, or differ from the sample, hold up every trade that follows.</li></ul>
<p>A common argument is that a separate project manager is one more margin on the project, and that a design-and-build contract costs no more. Integrated contracts have real strengths, including one contract and no gap between designer and builder. But on any contract, someone has to check the quote, the variations and the payments from the owner's side, and an in-house reviewer reports to the contractor's owner. Our fee is the cost of that check being independent.</p>
<p>If we don't think your project needs us, we'll say so on the free call.</p>
<h3>Further reading</h3><ul>{reading_html}</ul>'''
    folds = "".join([
        fold("scope", "How it starts: a free call, then a written scope of works", f'''{B.steps_html(steps, "steps steps--compact")}
<p>Every one-off villa is different: the plot, the design, the programme, and how much of the work you want us to carry. An exact price given before we understand those would be a guess, so we don't give one. After the free call we agree a written scope of works with you and price it within the published range for the level of input you need. Any work outside that scope is quoted in writing before it starts.</p>
<p>We publish ranges by level of input, not a day rate, an hourly rate or a fixed price. That is deliberate: it is the honest way to price work that is different every time, and it means the fee you agree is the fee you pay for the scope you agreed.</p>'''),
        fold("moves", "What moves a fee within its range", '''<ul>
<li><strong>Site visits.</strong> How often we attend site, which follows the stage of the project and is agreed in your scope.</li>
<li><strong>Sourcing travel.</strong> How many sourcing trips you want us to make with you, and where.</li>
<li><strong>Design complexity.</strong> Bespoke structure, façades, basements and specialist systems all take more review.</li>
<li><strong>Programme length.</strong> A longer build means more months of reporting, payment review and site attendance.</li>
<li><strong>For a review:</strong> the documents to read, the stage of the project and the timetable you are working to.</li>
</ul>'''),
        fold("limits", "You decide; we review and recommend", '''<p><strong>We never instruct the contractor or approve a payment without your written approval.</strong></p>
<ul><li>You appoint and pay your consultant, contractor and suppliers directly. Money never passes through us.</li>
<li>Before each payment, we review the application against the work done and the contract, and recommend what to pay.</li>
<li>Variations are priced and brought to you with a recommendation before anything is instructed.</li>
<li>Statutory design, authority submissions and the consultant's statutory duties stay with your registered consultant, and legal advice with your UAE-qualified lawyer.</li></ul>''', "Limits of authority"),
        fold("first-review", "Plot and pre-purchase review", f'''{review_facts([("Who it's for", "Buyers considering a villa plot, before they commit"), ("How it's charged", review_charge), ("Timing", "Within five working days of receiving the plot documents")])}
<p class="small"><a class="link" href="/services/plot-due-diligence/">About the plot review</a></p>
<h3>Scope</h3><ul><li>The master developer's design guidelines: coverage, heights, setbacks and materials</li><li>Build-by deadlines and any penalties in the sale terms</li><li>Access, levels, neighbouring plots and practical buildability</li><li>A realistic build budget range for the house you want, and the total cost of ownership</li></ul>
<h3>You receive</h3><ul><li>A short written report you can read in fifteen minutes</li><li>A total project budget range, not just a plot price</li><li>The risks that matter, and a list of questions to put to the seller or developer</li></ul>
<h3>Not included</h3><ul><li>Legal advice on title or the sale contract: take advice from a UAE-qualified lawyer</li><li>Valuation: use a RICS or RERA-registered valuer</li><li>Design, surveys, ground investigation or authority submissions</li></ul>
<h3>How the quotation is set</h3>{basis("the number of plots you want reviewed, the documents available and the timetable you are working to")}''', "Review"),
        fold("quote-review", "Contractor quote review", f'''{review_facts([("Who it's for", "Owners holding a contractor's quote and draft contract, before they sign"), ("How it's charged", review_charge)])}
<p class="small"><a class="link" href="/services/consultant-and-contractor-selection/#quote-review">About the contractor quote review</a></p>
<h3>Scope</h3><ul><li>Scope gaps: what the drawings and specification show that the quote does not price</li><li>Provisional sums and allowances: how much of the price is still an estimate</li><li>The payment schedule, and whether payments run ahead of the work</li><li>The variation clause, and the exclusions and assumptions behind the price</li></ul>
<h3>You receive</h3><ul><li>A written report, with the questions to put to the contractor before you sign</li></ul>
<h3>Not included</h3><ul><li>Legal advice on the contract: take advice from a UAE-qualified lawyer</li></ul>
<h3>How the quotation is set</h3>{basis("the size of the quote, the number of quotes you want compared and the documents that come with them")}''', "Review"),
        fold("health-check", "Project health check", f'''{review_facts([("Who it's for", "Owners whose project is under way and stalled, late, over budget or in dispute"), ("How it's charged", review_charge), ("Timing", "We start within a week; the full picture within two to three weeks")])}
<p class="small"><a class="link" href="/services/stalled-project-rescue/">About stalled project rescue</a></p>
<h3>Scope</h3><ul><li>An independent review of progress, quality, payments and the contract position</li><li>A realistic cost and time to complete</li><li>The options: continue, renegotiate or replace the contractor</li></ul>
<h3>You receive</h3><ul><li>The full picture: where the project stands on progress, quality, payments and the contract</li><li>Clear options, each with its costs and risks</li><li>A recovery plan for the option you choose</li></ul>
<h3>Not included</h3><ul><li>Legal advice on withholding payment, termination or disputes: take advice from a UAE-qualified lawyer</li><li>Statutory site inspection, formal approval of work or engineering investigation, which remain with the registered consultant and any engineer you appoint</li><li>Running the recovery through to completion, which would be a separate scope of works if you want one</li></ul>
<h3>How the quotation is set</h3>{basis("the size and stage of the villa, the volume of contract and payment records to review, and the site visits the review needs")}''', "Review"),
        fold("included", "What is included, and what is not", '''<h3>What's included</h3><ul><li>All our time, reporting and site visits as set out in your scope of works</li><li>Travel within Dubai and to Abu Dhabi</li></ul>
<h3>What's not included</h3><ul><li>Fees of the consultant, contractor, quantity surveyors, engineers, testing labs or lawyers you appoint; you pay them directly</li><li>Authority and master developer fees</li><li>Sourcing trips and other international travel, charged at cost and agreed with you before you travel</li></ul>
<h3>What we never charge</h3><p>We never take commission, referral fees, mark-ups or rebates from anyone on your project. See our <a href="/independence/">independence pledge</a>.</p>'''),
        fold("worth-it", "Is it worth it?", worth),
    ])
    # A plain page head (no photograph), so the three cards sit on the first screen.
    body = B.page_head(crumbs, "How our fees work", "Every one-off villa is different, so we agree a written scope of works and price it within published ranges. Paid only by you.") + f'''
<section class="fee-top" id="levels" aria-labelledby="levels-h"><div class="wrap">
<h2 class="sr" id="levels-h">Published fee ranges</h2>
<div class="fee-cards">{card_html}</div>
<p class="fee-top-note muted">The free call comes first. The level, the scope and the fee are agreed in writing before any work starts.</p>
</div></section>
{example}
<section class="section--tight" id="why-fees-vary" aria-labelledby="vary-h"><div class="wrap split"><div><h2 id="vary-h">Why the fee varies</h2></div><div class="prose">
<p>No two villas ask the same of us, and the fee follows what your project requires. Some owners want us beside them at every site meeting and every decision; others want only the contract, the payments and a monthly report checked. Three things set the fee: the size of the project, the scope you want us to carry, and the time it takes, which means how often we are on site and how long the build runs. That is why we publish ranges and not a fixed price, and why the figure is agreed in a written scope of works before we start.</p>
{ANS.answer_html("/fees/")}
</div></div></section>
<section class="section--tight paper fee-detail" aria-labelledby="detail-h"><div class="wrap split"><div><span class="kicker">The detail</span><h2 id="detail-h">Scope, limits and what is included</h2><p class="muted">Open what you need. Nothing here changes the three ranges above.</p></div>
<div class="folds">{folds}</div></div></section>
<section class="section"><div class="wrap split"><div><h2>Questions about fees and money</h2></div><div>{B.faq_html(faqs)}</div></div></section>
{B.cta_band("Start with a free 30-minute call.", f"{C.RESPONSE_PROMISE} to arrange a time. We will tell you which first step, if any, would help.")}'''
    fee_desc = (f"Owner's representative fees in Dubai: review {C.FEES['review']['range']}; full service "
                f"{C.fee_text('full')}; part service a monthly fee. All agreed in a written scope." if show else
                "Fees for villa owner's representation in Dubai: a written scope of works, priced within published ranges for a review, part service or full service.")
    B.page("/fees/", "Owner's Representative Fees in Dubai | Eastbridge", fee_desc,
           body, crumbs, [B.faq_schema(faqs)] + ([fees_schema(levels)] if show else []))

def fees_schema(levels):
    """Service with the three published fee levels as offers (only figures already shown on /fees/).
    The review range is also given as a numeric price range; the other two levels are described in words."""
    import re as _re
    offers = []
    for k, covers, _who in levels:
        o = {"@type": "Offer", "name": C.FEES[k]["name"], "description": f"{_cap(C.fee_text(k))}. {covers}",
             "priceCurrency": "AED", "url": B.url("/fees/#levels")}
        m = _re.fullmatch(r"AED ([\d,]+)–([\d,]+)", C.FEES[k]["range"])
        if m:
            o["priceSpecification"] = {"@type": "PriceSpecification", "priceCurrency": "AED",
                                       "minPrice": int(m.group(1).replace(",", "")), "maxPrice": int(m.group(2).replace(",", ""))}
        offers.append(o)
    return {"@context": "https://schema.org", "@type": "Service", "@id": B.url("/fees/#service"),
            "name": "Owner's representative and client-side villa project management",
            "serviceType": "Owner's representative", "provider": {"@id": B.ORG_ID}, "areaServed": B.AREA_SERVED,
            "url": B.url("/fees/"),
            "description": "Fees are published as ranges by level of input and agreed in a written scope of works after a free 30-minute call.",
            "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Fee levels", "itemListElement": offers}}

def about():
    crumbs = [("Home", "/"), ("About", "/about/")]
    from content.projects import RECOGNITION, TESTIMONIALS, recognition_html
    import pages_new
    rec = recognition_html(RECOGNITION)
    # Career timeline: only facts already published on the site (WRITING_BRIEF.md, projects.RECOGNITION).
    # The founding year of P Chapman Construction and the licence date are not recorded, so they are not shown.
    timeline = "".join(f"<tr><td>{w}</td><td>{t}</td></tr>" for w, t in [
        ("Before Eastbridge", "Philip founded P Chapman Construction, a premium residential contractor in the UK, and led it for 21 years."),
        ("2014", "Owers House, built by P Chapman Construction, was completed. It was featured on Channel 4's Grand Designs and reported in The Times."),
        ("2016", "Owers House won a RIBA South West Award."),
        ("2018", "The Old Station Master's House, Fowey, built by P Chapman Construction, won Best Small New Housing Development in the LABC Building Excellence Awards South West."),
        ("2020", "Polgreen Manor, built by P Chapman Construction, was Highly Commended, Best Extension or Alteration to an Existing Dwelling, LABC South West."),
        ("Now", f"Philip leads {esc(C.LEGAL)}, {esc(C.LICENCE)}, working only for the owner, never the builder."),
    ])
    record = "".join(f"<div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in B.on_record_items() + [("Where we work", esc(C.COVERAGE))])
    body = B.banner(crumbs, "About Eastbridge", "A client-side practice built on 21 years running a premium building company whose houses won RIBA and LABC recognition.", "owers-house-04", credit_of("owers-house-04")) + f'''
<section class="section" id="founder"><div class="wrap feature">
<figure class="portrait">{pic("philip-chapman-01", "Philip Chapman, Founding Partner of Eastbridge Strategic Partners", "(max-width:900px) 100vw, 42vw")}</figure>
<div><span class="kicker">Founding Partner</span><h2>Philip Chapman</h2><p class="muted">British. Based in Dubai.</p><div class="prose">
<p>Philip Chapman founded <a href="{C.FOUNDER["company_uk_url"]}" rel="noopener">P Chapman Construction</a> and led it for 21 years, growing it into a premium contractor with a reputation for exceptionally demanding private houses.</p>
<p>Houses the company built have been recognised in their own right. Owers House, built by P Chapman Construction and completed in 2014, was featured on Channel 4's Grand Designs, won a RIBA South West Award in 2016 and was reported in <a href="https://www.thetimes.co.uk/article/wings-of-desire-9cgnbh3fg" rel="noopener">The Times</a>. The Old Station Master's House in Fowey won Best Small New Housing Development in the LABC Building Excellence Awards South West 2018 (<a href="https://www.acornpropertygroup.org/old-station-masters-house-wins-labc-award/" rel="noopener">source</a>), and Polgreen Manor was Highly Commended in the 2020 South West awards (<a href="https://www.labc.co.uk/news/labc-south-west-winners-amp-highly-commended-2020" rel="noopener">source</a>). These awards belong to the houses and the teams that designed and built them. Alongside one-off houses it delivered country-house restorations, multi-unit developments, hotel and spa work, and schools, under both traditional and design-and-build contracts.</p>
<p>Two decades as the builder meant pricing tenders, programming complex sites, managing subcontractors, administering JCT contracts, preparing and defending extension of time and variation claims, and handing finished homes to owners and design teams who expected them to be perfect. It also meant seeing, from the inside, exactly where owners lose money and time.</p>
<p>As well as running P Chapman Construction, Philip project-managed builds for some UK clients from their side. He sat down with each client, in person or on Teams, agreed their decisions and issued them to the team in writing in the client's name, and prepared anything the client had to sign so that it went in on time. Eastbridge works the same way: see <a href="/services/owners-representative/#decisions">how your decisions reach the team</a>.</p>
<p>In Dubai and Abu Dhabi, Philip works on the other side of the table: for the owner, never the builder. He leads every Eastbridge appointment personally, supported by three independent, UAE-based project managers he works with, who attend site and provide cover when he is unavailable, and he is the person you speak to from the first conversation to handover.</p>
<p>Away from work he is a high-altitude mountaineer, which may explain a fondness for planning, contingency and getting everyone home safely.</p>
</div></div></div></section>
{press_section()}
<section class="section stone" id="one-off"><div class="wrap split"><div><h2>One person on your side, plot to keys</h2></div><div class="prose">
<p>{esc(SV.ONE_OFF_STORY)}</p>
<p>{esc(SV.UK_RECORD)} That is the service Eastbridge offers owners of one-off villas in Dubai and Abu Dhabi, alongside the registered consultant and the contractor they appoint. Snagging and handover are one stage of it, not a separate product.</p>
<p><a href="/services/owners-representative/">Owner's representation</a> · <a href="/services/materials-and-specialist-sourcing/">Materials and specialist sourcing</a> · <a href="/approach/">How we work</a></p></div></div></section>
<section class="section--tight" id="recognition"><div class="wrap"><div class="kpis kpis--text">{rec}</div></div></section>
<section class="section" id="timeline"><div class="wrap split"><div><h2>Career timeline</h2><p class="muted">Awards belong to the houses and the teams that designed and built them.</p></div><div class="prose table-wrap">
<table><thead><tr><th scope="col">When</th><th scope="col">What</th></tr></thead><tbody>{timeline}</tbody></table></div></div></section>
<section class="section band-dark"><div class="wrap"><div class="head-row"><h2>What clients said about the work</h2><p class="muted">Clients of P Chapman Construction.</p></div>{pages_new.quotes_html(TESTIMONIALS[:3])}</div></section>
<section class="section stone"><div class="wrap split"><div><h2>Why the client's side</h2></div><div class="prose">
<p>Dubai and Abu Dhabi are building some of the most ambitious private homes in the world. The owners commissioning them are often busy, frequently abroad and rarely builders themselves. The market around them is full of capable firms, but few that act only for the owner and take nothing from anyone else.</p>
<p>That is the gap we fill. We bring the builder's knowledge to the owner's side, and we keep it there. <a href="/why-a-client-side-project-manager/">Why it matters</a>.</p></div></div></section>
<section class="section" id="on-the-record"><div class="wrap split"><div><h2>On the record</h2><p class="muted">Who we are, in plain terms.</p></div><div>
<dl class="facts">{record}</dl>
<p class="small" style="margin-top:1.2em">Our <a href="/independence/">independence pledge</a> is written into every appointment.</p></div></div></section>
<section class="section paper" id="who"><div class="wrap split"><div><h2>Who you'll deal with</h2></div><div class="prose">
<ul>
<li><strong>Philip leads.</strong> Philip leads every appointment personally and is the person you speak to from the first conversation to handover. Messages by WhatsApp, phone or email reach him, and he replies personally within one working day.</li>
<li><strong>Three independent, UAE-based project managers.</strong> Philip works with three independent project managers based in the UAE, who attend site and provide cover when he is unavailable. Capacity is confirmed before an appointment is accepted.</li>
<li><strong>Site attendance agreed in writing.</strong> How often we attend site and what we report are agreed in the scope of each appointment, before work starts.</li>
<li><strong>Specialists appointed and paid by you.</strong> Where the project needs a DM-registered consultant, a quantity surveyor, a lawyer or another specialist, you appoint and pay them directly. We help you define what is needed, compare proposals and choose, and we take no commission or referral fee from any of them.</li>
<li><strong>Where our role stops.</strong> Our role is commercial and project management on your side. Statutory design, authority submissions and statutory site inspections stay with your registered consultant, and legal advice with your UAE-qualified lawyer.</li>
</ul>
<p><strong>We never publish a client's name, address or photographs without written consent.</strong></p>
<p>More detail in <a href="/approach/#uae-appointments">how an appointment works in the UAE</a> and <a href="/fees/">how our fees work</a>.</p></div></div></section>
{B.cta_band()}'''
    B.page("/about/", "About Eastbridge and Founder Philip Chapman | Dubai",
           "Eastbridge is led by Philip Chapman, who ran P Chapman Construction, a UK builder of award-winning homes, for 21 years. Now he acts only for villa owners.",
           body, crumbs, [B.person_schema()], og=B.og_image("owers-house-02"))

# ---------------------------------------------------------------- faq / contact / legal
FAQ_ALL = [
 ("What is an owner's representative?", "An owner's representative is a professional who acts only for the person paying for a building project. On a villa, we set the budget and programme, help appoint the consultant and contractor, control cost and time, report progress, handle variations and claims, and lead handover."),
 ("Do I need an owner's representative to build a villa in Dubai?", "It isn't required by law. It is most valuable on bespoke villas, major renovations, and projects where the owner is often abroad or has not built before. We will tell you honestly if you don't need us."),
 ("How is that different from the consultant I have to appoint?", "In Dubai, a registered consultant carries the statutory design, submission and site inspection responsibilities. They owe you proper professional care in that role. We add independent coordination and commercial scrutiny alongside them, acting only for you on cost, time, decisions, contracts and quality."),
 MONEY_FAQS[2],
 ("Who attends site, and who covers when Philip is away?", "Philip leads every appointment and attends site himself. He is supported by three independent, UAE-based project managers he works with, who attend site and provide cover when he is unavailable, for example when he is travelling. How often we attend site is agreed in writing in your appointment."),
 ("How often will you be on site?", "It is agreed in writing in the scope of your appointment, before work starts. We are on site regularly through construction, at the frequency agreed in your scope of works, planned around key stages. See <a href=\"/approach/#uae-appointments\">how an appointment works in the UAE</a>."),
 ("Who appoints the quantity surveyor, engineers and other specialists?", "You do, and you pay them directly. We help you work out what is needed, compare proposals like-for-like and choose. We take no commission or referral fee from anyone we help you appoint."),
 ("Do you handle permits, statutory site inspections or legal advice?", "No. Statutory design, authority submissions and statutory site inspections are the duties of the registered consultant you appoint, and legal advice should come from a UAE-qualified lawyer. Our role is commercial and project management on your side, alongside them."),
 MONEY_FAQS[0],
 ANS.DECISIONS_FAQ,
 MONEY_FAQS[1],
 ("How do your fees work?", "The first call is free and takes about 30 minutes. Every one-off villa is different, so we then agree a written scope of works and price it within our published ranges for the level of input you need; any work outside that scope is quoted before it starts." + (f" A review (plot, design, contractor quote or stalled project) is {C.fee_text('review')}; part service, with cost, contract and payment reviews and monthly reporting, is {C.fee_text('part')}; full service is {C.fee_text('full')}, depending on the input required." if C.PUBLISH_FEES else "") + " We never publish a day rate, an hourly rate or a fixed price. See <a href=\"/fees/\">how fees work</a>."),
 ("How do I arrange the free call?", "Send the short form on our <a href=\"/contact/\">contact page</a>, message us on WhatsApp or call. Philip replies personally to agree a time that suits you; there is no automatic booking."),
 ("What does it cost to build a villa in Dubai?", "Published 2025–26 guides put construction at roughly AED 300–500 per sq ft for a standard villa, AED 900–1,400 for luxury, and AED 1,200 and above for ultra-luxury, before land, design fees, approvals, interiors and landscaping. See our <a href=\"/insights/villa-construction-cost-dubai/\">full cost guide</a>."),
 ("How long does it take?", "Market guides put plot to keys at roughly 12 to 24 months, and 24 to 36 months for custom luxury villas. See <a href=\"/insights/how-to-build-a-villa-in-dubai/\">how to build a villa in Dubai</a>."),
 ("Do you work in Abu Dhabi?", "Yes. We represent owners in Dubai and Abu Dhabi, always alongside a locally registered consultant of record."),
 ("Which areas do you cover?", f"{C.COVERAGE} Our <a href=\"/areas/\">area pages</a> are examples of communities we know well, not a limit on where we work."),
 ("Can you help if my project has already started?", "Yes. We can join at any stage, including projects that have stalled or are in dispute. See <a href=\"/services/stalled-project-rescue/\">stalled project rescue</a>."),
 ("Can you work for me if I live in the UK?", "Yes. Many Dubai villa owners live overseas. We send regular written reports with photographs, at the frequency agreed in your scope of works, in a format you can read on your phone, and bring you every decision that matters. See <a href=\"/services/overseas-owners/\">owners living overseas</a>."),
 ("Do you speak Arabic?", "We work in English. Arabic-speaking clients are very welcome to bring an interpreter or adviser to any meeting."),
 ("Is my enquiry confidential?", "Yes. We never share or publish client names, addresses or projects without written permission."),
]

def faq_page():
    crumbs = [("Home", "/"), ("Questions", "/faq/")]
    body = B.banner(crumbs, "Questions villa owners ask us", None, "quay-house-07", credit_of("quay-house-07")) + f'''
<section class="section--tight"><div class="wrap">{B.faq_html(FAQ_ALL)}</div></section>{B.cta_band("Ask us anything else.")}'''
    B.page("/faq/", "Owner's Representative FAQ: Dubai & Abu Dhabi | Eastbridge",
           "Answers to common questions about owner's representation, villa build costs, timelines, fees, independence and working with Eastbridge in Dubai and Abu Dhabi.",
           body, crumbs, [B.faq_schema(FAQ_ALL)])

def contact():
    crumbs = [("Home", "/"), ("Contact", "/contact/")]
    stages = "".join(f"<option>{esc(v)}</option>" for v in
                     ["Considering a plot", "Plot bought", "In design", "Choosing a contractor", "Under construction",
                      "Planning a renovation", "Stalled or in dispute", "Near handover", "Something else"])
    # Community dropdown: the area pages, plus Jumeirah Islands and Arabian Ranches (their area pages are being
    # added; listed here until they exist, without duplicates once they do), then "Other". Values stay in English
    # so Netlify and the sheet get the same text from every language; data-slug lets ?area=<slug> pre-select one.
    community = [(a["slug"], a["name"]) for a in AREAS]
    community += [x for x in [("jumeirah-islands", "Jumeirah Islands"), ("arabian-ranches", "Arabian Ranches")]
                  if x[0] not in {s for s, _ in community}]
    areas = "".join(f'<option value="{esc(n)}" data-slug="{sl}">{esc(n)}</option>' for sl, n in community) + '<option value="Other">Other</option>'
    # Snagging and handover is one stage of the full service, never a product on its own (competitor brief 2.3),
    # so its option says so; data-slug keeps the /contact/?service=snagging-and-handover deep link working.
    svc_label = {"snagging-and-handover": "Handover, as part of the full service"}
    services = "".join(f'<option value="{esc(svc_label.get(s["slug"], s["short"]))}" data-slug="{s["slug"]}">'
                       f'{esc(svc_label.get(s["slug"], s["short"]))}</option>' for s in SERVICES)
    tell = "".join(f"<li>{esc(t)}</li>" for t in ["Plot or villa, and the community", "The stage you are at",
                                                     "When you want to start", "The property type and size",
                                                     "Drawings, quotes or a contract, if you have them (not essential)"])
    budgets = "".join(f"<option>{esc(v)}</option>" for v in
                      ["Under AED 3m", "AED 3m–8m", "AED 8m–20m", "AED 20m–50m", "Over AED 50m", "Not sure yet"])
    based = "".join(f"<option>{esc(v)}</option>" for v in ["UAE", "United Kingdom", "Europe", "GCC", "Elsewhere"])
    methods = "".join(f'<label class="choice"><input type="radio" name="contact_method" value="{v}"{" checked" if v == "Email" else ""}> {v}</label>'
                      for v in ["Email", "Phone call", "WhatsApp"])
    opt = '<span class="opt">Optional</span>'
    req = '<span class="req">Required</span>'
    def err(i, msg):
        return f'<p class="err" id="{i}-err" hidden>{msg}</p>'
    steps = B.start_steps()
    next_steps = [("We reply within one working day", "A personal reply from Philip, by the method you choose in the form.")] + steps
    body = B.banner(crumbs, "Arrange a free 30-minute call", "Tell us a little about your project and how you would like us to reply. Philip replies personally within one working day to agree a time; the form does not book a slot automatically. Nothing you send is published, and it is shared only with the service providers named in our privacy notice.", "the-lookout-02", credit_of("the-lookout-02"),
                    # Online booking: rendered only when config.BOOKING_URL is set; with it empty the page is unchanged.
                    B.booking_button(wrap='<p class="actions booking-actions">{}</p>')) + f'''
<section class="section--tight"><div class="wrap split contact-grid">
<div class="contact-side">
{B.booking_button(wrap='<h2 class="h-sm">Pick a time yourself</h2><p class="contact-actions">{}</p>')}<h2 class="h-sm">Prefer to talk?</h2>
<p class="contact-actions"><a class="btn" href="{B.wa_link()}" rel="noopener">Message us on WhatsApp</a><a class="btn btn--ghost" href="tel:{C.PHONE_E164}">Call {C.PHONE_DISPLAY}</a></p>
<p>Email <a href="mailto:{C.EMAIL}">{C.EMAIL}</a></p>
<p class="muted small">{esc(C.HOURS)}. UK and European clients are welcome to arrange calls in their own time zone.</p>
<p class="muted small">{esc(C.COVERAGE)}</p>
<h2 class="h-sm">What to tell us</h2>
<ul class="tell-list">{tell}</ul>
<h2 class="h-sm">What happens next</h2>
{B.steps_html(next_steps, "steps steps--compact")}
<p class="small"><a class="link" href="/fees/">How fees work</a></p>
</div>
<form class="form" id="brief" name="brief" method="POST" action="/contact/thanks/" data-netlify="true" netlify-honeypot="company_site" data-enquiry data-attr>
<input type="hidden" name="form-name" value="brief">{B.attribution_inputs()}
<p class="hp"><label>Leave this empty <input name="company_site" tabindex="-1" autocomplete="off"></label></p>
<p class="form-prefill small" data-prefill="service" hidden>You are asking about: <b></b>. <a href="#f-service">Change</a></p>
<p class="form-prefill small" data-prefill="area" hidden>Community: <b></b>. <a href="#f-area">Change</a></p>
<div class="row"><div class="field"><label for="f-name">Your name {req}</label><input id="f-name" name="name" autocomplete="name" required aria-describedby="f-name-err">{err("f-name", "Please tell us your name.")}</div>
<div class="field"><label for="f-email">Email {req}</label><input id="f-email" name="email" type="email" autocomplete="email" inputmode="email" required aria-describedby="f-email-err">{err("f-email", "Please enter an email address we can reply to, such as name@example.com.")}</div></div>
<div class="field"><label for="f-phone">Phone or WhatsApp number <span class="opt ph-opt">Optional</span><span class="opt ph-req" hidden>Needed for a call or WhatsApp</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" minlength="7" pattern="\\+?[0-9][0-9 \\(\\)\\-]{{6,}}" aria-describedby="f-phone-hint f-phone-err"><p class="hint" id="f-phone-hint">Include the country code, for example +971 or +44.</p>{err("f-phone", "Please enter a phone number with its country code, for example +971 50 123 4567.")}</div>
<div class="field"><label for="f-msg">Tell us about the project {req}</label><textarea id="f-msg" name="message" required minlength="10" aria-describedby="f-msg-hint f-msg-err"></textarea><p class="hint" id="f-msg-hint">Plot or villa, community, stage, when you want to start, and anything that is worrying you.</p>{err("f-msg", "Please add a few words about your project.")}</div>
<details class="form-more" id="f-more" data-form-more><summary><span class="form-more__t">Optional details</span> <span class="form-more__d">Service, community, project stage, property type and size, budget and where you are based</span></summary><div class="form-more__body">
<div class="field"><label for="f-service">Which service are you asking about? {opt}</label><select id="f-service" name="service"><option value="">Not sure yet</option>{services}</select></div>
<div class="row"><div class="field"><label for="f-stage">Project stage {opt}</label><select id="f-stage" name="stage"><option value="">Choose a stage</option>{stages}</select></div>
<div class="field"><label for="f-area">Community {opt}</label><select id="f-area" name="area" aria-describedby="f-area-hint"><option value="">Choose a community</option>{areas}</select><p class="hint" id="f-area-hint">We cover every community in Dubai and Abu Dhabi. Not listed? Choose Other.</p></div></div>
<div class="field"><label for="f-property">Property type and size {opt}</label><input id="f-property" name="property" maxlength="200" aria-describedby="f-property-hint"><p class="hint" id="f-property-hint">For example: a plot, or a villa with its number of bedrooms and approximate size in sq ft or m².</p></div>
<div class="field"><label for="f-budget">Approximate construction budget {opt}</label><select id="f-budget" name="budget" aria-describedby="f-budget-hint"><option value="">Choose a range</option>{budgets}</select><p class="hint" id="f-budget-hint">A rough band is enough. It helps us judge the scale, and is never published.</p></div>
<div class="field"><label for="f-based">Where are you based? {opt}</label><select id="f-based" name="based"><option value="">Choose</option>{based}</select></div>
</div></details>
<div class="field"><label class="consent" for="f-mkt"><input id="f-mkt" name="marketing_opt_in" type="checkbox" value="yes"> <span>Optional: also send me Eastbridge notes for villa owners by email, no more than once a month. Leaving this unticked does not affect your enquiry. Unsubscribe at any time by replying to any note or writing to {C.EMAIL}.</span></label></div>
<div class="reassure"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true" focusable="false"><rect x="5" y="10.5" width="14" height="10" rx="1"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/></svg>
<p><b>Confidential.</b> Read personally by Philip and used to reply to you (and, if you tick the box above, to send our notes). We never share or publish client names, addresses or projects without written permission. See our <a href="/privacy/">privacy notice</a>.</p></div>
<p class="submit-row"><button class="btn" type="submit">Send your enquiry</button><span class="small muted">{esc(C.RESPONSE_PROMISE)}. We never pass your details to contractors or suppliers.</span></p>
</form></div></section>'''
    schema = [{"@context": "https://schema.org", "@type": "ContactPage", "url": B.url("/contact/"), "about": {"@id": B.ORG_ID}}]
    B.page("/contact/", "Contact Eastbridge: Arrange a Free 30-Minute Call | Dubai",
           "Arrange a free 30-minute call about your villa build or renovation in Dubai or Abu Dhabi. Philip replies personally within one working day, by email, phone or WhatsApp.",
           body, crumbs, schema)

    thanks_steps = [
        ("Philip reads your brief", f"{esc(C.RESPONSE_PROMISE)}, by the method you chose. Our hours are {esc(C.HOURS)}, so a brief sent at the weekend is normally answered on the next working day."),
        ("A free 30-minute call", "At a time that suits you, including UK and European hours. If you have drawings, plot details or contractor quotes, have them to hand; they are not essential."),
        ("A written next step", "If we can help, a written scope of works and fee for the first stage. If we can't, we will say so and, where we can, point you to someone who can."),
    ]
    reads = [("/why-a-client-side-project-manager/", "Why a client-side project manager", "What the role is, and where it adds value."),
             ("/case-studies/island-e-waterfront-villa/", "Island E: worked project example", "A hypothetical example of how we would manage an Island E villa, from plot to keys."),
             ("/insights/villa-construction-cost-dubai/", "What it costs to build a villa in Dubai", "Published 2026 build costs, tier by tier.")]
    read_html = "".join(f'<li><a href="{u}"><b>{esc(t)}</b><span>{esc(d)}</span></a></li>' for u, t, d in reads)
    tcrumbs = [("Home", "/"), ("Contact", "/contact/"), ("Thank you", "/contact/thanks/")]
    # One page serves both forms: the newsletter posts to /contact/thanks/#notes and the script
    # swaps the blocks marked data-thanks. Without JavaScript the brief version shows.
    B.page("/contact/thanks/", "Thank you | Eastbridge", "Your brief has been received.",
           f'''{B.conversion_marker("enquiry_success", "brief")}<section class="page-head"><div class="wrap">{B.crumbs_html(tcrumbs)}<h1>Thank you.</h1>
<p class="lede" data-thanks="brief">Your brief is with us. {esc(C.RESPONSE_PROMISE)}. Here is what happens next.</p>
<p class="lede" data-thanks="notes" hidden>You are on the list. Our notes for villa owners arrive no more than once a month: build costs, approvals and what is moving in the market. To unsubscribe at any time, reply to any note or write to <a href="mailto:{C.EMAIL}">{C.EMAIL}</a>.</p></div></section>
<section class="section--tight thanks"><div class="wrap">
<div data-thanks="brief">{B.steps_html(thanks_steps)}</div>
<div class="split thanks-more"><div><h2 class="h-sm" data-thanks="brief">If it is urgent</h2><h2 class="h-sm" data-thanks="notes" hidden>Planning a villa now?</h2><p class="contact-actions"><a class="btn" href="{B.wa_link()}" rel="noopener">Message us on WhatsApp</a><a class="btn btn--ghost" href="tel:{C.PHONE_E164}">Call {C.PHONE_DISPLAY}</a></p></div>
<div><h2 class="h-sm">While you wait</h2><ul class="read-list">{read_html}</ul></div></div>
</div></section>''',
           tcrumbs, noindex=True)

def legal():
    crumbs = [("Home", "/"), ("Privacy", "/privacy/")]
    # Wording follows the systems actually in place: Netlify Forms stores submissions; the optional
    # submission-created function sends acknowledgements and can log to a Google Sheet; analytics and
    # the background film appear only when switched on in config.py. Final wording: owner/legal review.
    if C.GA4_ID:
        # Matches build.py analytics() and consent_banner(): Google Consent Mode v2 with everything denied by
        # default; gtag.js loads only after "Accept analytics"; ad storage stays denied.
        analytics = ("<p>With your agreement, we use Google Analytics, with IP anonymisation, to see how the site is used: pages visited, "
                     "device type, approximate location and whether a form was sent successfully. If you arrive from a link that "
                     "carries campaign details (such as utm_source or a Google Ads click identifier), we keep those details for your "
                     "visit and send them with any form you complete, so that we know which campaign led to your enquiry. "
                     "Google Analytics and these campaign details are used only after you choose Accept analytics.</p>")
        cookies = ("<p>When you first visit, a banner at the bottom of the page asks whether you accept analytics cookies. "
                   "Until you choose Accept analytics, Google Analytics does not run and sets no cookies; if you choose Decline, it "
                   "stays off. We store your choice in your browser so that we do not ask again on every page. You can change "
                   "your choice at any time with Cookie settings at the foot of each page; declining after accepting stops "
                   "Google Analytics and removes its cookies from this site.</p>"
                   "<p>This site uses no advertising cookies. A video provider may set its own cookies once you choose to play a film.</p>")
    else:
        analytics = "<p>This site does not currently use analytics, advertising or tracking tools. If that changes, we will update this notice first.</p>"
        cookies = "<p>This site sets no analytics or advertising cookies. A video provider may set its own cookies once you choose to play a film.</p>"
    film = (" On larger screens the home page may also load a muted background film from Vimeo automatically."
            if C.HERO_VIDEO else "")
    body = B.page_head(crumbs, "Privacy notice", None) + f'''<section class="section--tight"><div class="wrap prose">
<p>Last updated {esc(getattr(C, "PRIVACY_UPDATED", "1 November 2026"))}.</p>
<p>{esc(C.LEGAL)} ("Eastbridge", "we") is licensed in the Meydan Free Zone, Dubai ({esc(C.LICENCE)}). This notice explains how we handle personal data collected through this website, consistent with the UAE Personal Data Protection Law (Federal Decree-Law No. 45 of 2021) and, for visitors in the UK and EU, the UK and EU GDPR.</p>
<h2>What we collect</h2>
<ul>
<li><b>Project enquiries.</b> What you enter in the enquiry form: your name, email, how you would like us to reply and, if you give them, your phone number, where you are based, your project stage, location and budget band, and your message. The same applies to anything you send us by email, phone or WhatsApp.</li>
<li><b>Checklist requests.</b> Your name, your email and, if you choose one, your project stage.</li>
<li><b>Calculator estimates.</b> If you send us an estimate from our cost calculator: your name, your email, the calculator inputs and result, a link to the estimate and, if you give them, your phone number, plot location and notes.</li>
<li><b>Our notes.</b> Your email address, if you subscribe or tick the optional box on the enquiry, checklist or estimate form, and a record of that choice.</li>
<li><b>Technical data.</b> Our website host processes technical data, such as your IP address, to deliver the site and to filter spam from form submissions.</li>
</ul>
{analytics}
<h2>How we use it</h2>
<ul>
<li><b>Enquiries:</b> to reply to you by the method you choose, to prepare a proposal if you ask for one, and to deliver our services if you appoint us.</li>
<li><b>Calculator estimates:</b> for Philip to review the estimate and reply to you. We never pass your details to contractors or suppliers.</li>
<li><b>Checklist requests:</b> to give you the download and keep a record of the request. Asking for the checklist does not add you to our notes.</li>
<li><b>Confirmation emails:</b> when you send a form, we may send an automatic email confirming that it reached us. It contains no marketing unless you have asked for our notes.</li>
<li><b>Our notes (marketing):</b> occasional emails for villa owners, no more than once a month. We send them only to people who subscribe or who tick the optional box on a form. Leaving the box unticked never affects an enquiry, an estimate or a checklist request.</li>
</ul>
<p>We do not sell your data, publish it or use it for unrelated marketing.</p>
<h2>Unsubscribing from our notes</h2>
<p>You can stop our notes at any time: reply to any note with "unsubscribe", or write to <a href="mailto:{C.EMAIL}">{C.EMAIL}</a>. We handle these requests by hand, and keep a short record of the request so that we do not email you again.</p>
<h2>Who we share it with</h2>
<p>Service providers that process data on our behalf:</p>
<ul>
<li>Netlify, our website host, which receives and stores form submissions;</li>
<li>our email providers, for our business mailbox and for sending confirmation emails and our notes;</li>
<li>Google, when we use Google Sheets to keep our log of enquiries and requests.</li>
</ul>
<p>Some of these providers process data outside the UAE. If you contact us on WhatsApp, WhatsApp handles those messages under its own terms. Films on our project pages are hosted by Vimeo or YouTube and load only when you press play; the provider then receives technical data such as your IP address.{film}</p>
<p>We share project information with third parties, such as a consultant or contractor, only with your agreement.</p>
<h2>How long we keep it</h2><p>We review our records each month and delete enquiries, estimate requests and checklist requests that don't lead to an appointment within 24 months. Notes subscriptions are kept until you unsubscribe. Client records are kept for the period required by law.</p>
<h2>Your rights</h2><p>You can ask to see, correct or delete your data, object to how we use it, or withdraw your agreement to our notes at any time, by emailing <a href="mailto:{C.EMAIL}">{C.EMAIL}</a>.</p>
<h2>Cookies</h2>{cookies}
</div></section>'''
    B.page("/privacy/", "Privacy Notice | Eastbridge Strategic Partners", "How Eastbridge Strategic Partners handles personal data collected through this website.", body, crumbs)
    crumbs = [("Home", "/"), ("Terms", "/terms/")]
    body = B.page_head(crumbs, "Website terms", None) + f'''<section class="section--tight"><div class="wrap prose">
<p>This website is operated by {esc(C.LEGAL)}, {esc(C.LICENCE)}, {esc(C.ADDRESS["street"])}, {esc(C.ADDRESS["locality"])}, {esc(C.ADDRESS["country_name"])}.</p>
<h2>About the information on this site</h2><p>Articles and guides on this site are general information, not advice for your specific project. Costs, timelines and regulations change; figures are drawn from the sources cited and should be checked for your circumstances. Nothing on this site is legal, financial, valuation or engineering advice.</p>
<h2>Our role</h2><p>Eastbridge acts as an owner's representative and adviser. It is not a contractor, an engineering consultancy office, a law firm or a real estate broker. Statutory design, authority submissions and statutory site inspections are carried out by registered consultants appointed by the client.</p>
<h2>Projects shown</h2><p>Projects shown on this site were delivered in the United Kingdom by P Chapman Construction, the company established and led by our founder, acting as main contractor. Photographs are credited to their photographers and used with permission.</p>
<h2>Liability</h2><p>Our services are provided only under a written appointment, which sets out our scope, fees and liability. To the extent permitted by law, we accept no liability for reliance on information on this website.</p>
<h2>Law</h2><p>These terms are governed by the laws of the Emirate of Dubai and the federal laws of the UAE.</p>
</div></section>'''
    B.page("/terms/", "Website Terms | Eastbridge Strategic Partners", "Terms of use for the Eastbridge Strategic Partners website.", body, crumbs)

# ---------------------------------------------------------------- insights
def guide_cta(p=None):
    """The free-guide CTA at the end of an article: the snagging guide for handover articles, else the pre-construction one."""
    import pages_guides
    if p and p.get("category") == "Handover":
        return pages_guides.snag_cta_block()
    return pages_guides.cta_block()

def ARTICLE_MID_CTA():
    """Mid-article call to action (after the second main section): reuses the service WhatsApp template."""
    return B.mid_cta("Have a quote or contract you are unsure about?", "Send it to us on WhatsApp.",
                     B.wa_page_link(B.WA_TPL_SERVICE, "a quote or contract"))

def insights(posts):
    crumbs = [("Home", "/"), ("Insights", "/insights/")]
    items = "".join(f'<li><a href="/insights/{p["slug"]}/"><div><h3>{esc(p["title"])}</h3><p>{esc(p["description"])}</p></div><div class="meta">{esc(p.get("category",""))}<br>{datetime.date.fromisoformat(str(p["date"])).strftime("%-d %b %Y")}</div></a></li>' for p in posts)
    body = B.banner(crumbs, "Insights", "Straight answers for villa owners in Dubai and Abu Dhabi: costs, approvals, contracts and choosing a team, written from the builder's side of the table. New to the jargon? Start with our <a href=\"/glossary/\">villa construction glossary</a>.", "quay-house-04", credit_of("quay-house-04")) + f'''
{insights_press()}<section class="section"><div class="wrap">{post_cards(posts)}</div></section>{B.cta_band()}'''
    B.page("/insights/", "Villa Building Insights: Dubai & Abu Dhabi | Eastbridge",
           "Guides for villa owners in Dubai and Abu Dhabi: build costs, approvals, contractors, contracts, snagging and renovation, from the builder's side.",
           body, crumbs)
    for i, p in enumerate(posts):
        path = f"/insights/{p['slug']}/"
        c = [("Home", "/"), ("Insights", "/insights/"), (p["title"], path)]
        pillar = bool(p.get("pillar"))      # a generated guide lays out its own key points, stage menu and mid-page call to action
        kp = "" if pillar else "".join(f"<li>{esc(k)}</li>" for k in p.get("keypoints", []))
        faqs = [(f["q"], f["a"]) for f in p.get("faqs", [])]
        srcs = "".join(f'<li><a href="{esc(s["url"])}" rel="{"nofollow noopener" if s.get("nofollow") else B.rel_for(s["url"])}">{esc(s["title"])}</a></li>' for s in p.get("sources", []))
        heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', p["html"])
        toc = ("<nav class=\"toc\" aria-label=\"In this article\"><strong>In this article</strong><ol>" +
               "".join(f'<li><a href="#{h}">{t}</a></li>' for h, t in heads) + "</ol></nav>") if len(heads) > 2 and not pillar else ""
        d = datetime.date.fromisoformat(str(p["date"]))
        u = datetime.date.fromisoformat(str(p.get("updated", p["date"])))
        mins = max(3, round(p["words"] / 230))
        ranked = related.ranked(p, posts, SVC, AREA)        # src/related.py: first three in "Related reading"
        rel = ranked[3:6] if len(ranked) >= 6 else ranked[:3]
        rel_html = "".join(f'<li><a href="/insights/{q["slug"]}/"><div><h3>{esc(q["title"])}</h3><p>{esc(q["description"])}</p></div><div class="meta">{esc(q.get("category",""))}</div></a></li>' for q in rel)
        upd = f" · Updated {u.strftime('%-d %B %Y')}" if u != d else ""
        hero_img = post_img(p)
        body_html = p["html"]
        inline = inline_imgs(hero_img)
        parts = [body_html] if pillar else re.split(r'(?=<h2 id=)', body_html)
        for k, ins in zip((2, 5), inline):
            if len(parts) > k:
                alt = img_alt_of(ins, "" if B.is_uae(ins) else f'{proj_of(ins)["name"]}, {proj_of(ins)["place"]}')
                parts[k] = f'<figure>{pic(ins, alt, "(max-width:760px) 100vw, 720px")}<figcaption>{esc(caption_of(ins))}</figcaption></figure>' + parts[k]
        if pillar:
            pass
        elif len(parts) > 3:
            parts[3] = ARTICLE_MID_CTA() + parts[3]
        else:
            parts.append(ARTICLE_MID_CTA())
        body_html = "".join(parts)
        meta = f'{esc(p.get("category",""))} · {d.strftime("%-d %B %Y")}{upd} · {mins} min read · By <a href="/about/#founder">{esc(C.FOUNDER["name"])}</a>'
        body = "<article>" + B.banner(c, esc(p.get("h1") or p["title"]), None, hero_img, credit_of(hero_img), f'<p class="article-meta">{meta}</p>') + f'''
<section class="section--tight"><div class="wrap article-grid"><div class="prose{" ptk" if pillar else ""}">
{ANS.answer_html(path)}{('<div class="keypoints"><h2>Key points</h2><ul>' + kp + '</ul></div>') if kp else ""}
{toc}
{body_html}
{related.block_html(p, posts, SVC, AREA, esc)}
<div class="author"><img class="mono" src="/assets/img/philip-chapman-thumb.webp" width="52" height="52" alt="" loading="lazy"><div><b>{esc(C.FOUNDER["name"])}, {esc(C.FOUNDER["role"])}</b><span class="small muted">Founded and ran P Chapman Construction, a UK builder of award-winning homes, for 21 years. Now represents villa owners in Dubai and Abu Dhabi. <a href="/about/#founder">About Philip</a></span></div></div>
{('<h2 id="faq">Questions</h2>' + B.faq_html(faqs)) if faqs else ""}
{('<h2 id="sources">Sources</h2><ol class="small">' + srcs + '</ol>') if srcs else ""}
{guide_cta(p)}
<p class="small muted" style="margin-top:2em">This article is general information, not advice for your specific project. Figures are from the sources cited and change over time.</p>
</div>
<aside class="article-aside" aria-label="Talk to us"><div class="aside-card">{aside_fig(svc_img_for(p))}<div><h3>Planning a villa in Dubai?</h3><p>Talk it through with Philip. The first conversation is free and confidential.</p><a class="btn" href="/contact/">{esc(B.CTA_LABEL)}</a></div></div>
<div class="aside-links"><b>Services</b>{"".join(f'<a href="/services/{x}/">{esc(SVC[x]["short"])}</a>' for x in ("owners-representative","villa-construction-project-management","villa-renovation-project-management","plot-due-diligence"))}</div></aside>
</div></section></article>
<section class="section paper"><div class="wrap"><h2>Read next</h2>{post_cards(rel)}</div></section>
{founder_uk_section(path)}{B.cta_band(image=cta_img_for(p))}'''
        art = {"@context": "https://schema.org", "@type": "BlogPosting", "@id": B.url(path) + "#article",
               "headline": p["title"], "description": p["description"], "url": B.url(path),
               "datePublished": d.isoformat(), "dateModified": u.isoformat(), "author": {"@id": B.PERSON_ID},
               "publisher": {"@id": B.ORG_ID}, "mainEntityOfPage": B.url(path), "inLanguage": "en-GB",
               "image": B.url(B.og_image(hero_img)), "wordCount": p["words"],
               "about": p.get("category", ""), "citation": [s["url"] for s in p.get("sources", [])]}
        sch = [art] + ([B.faq_schema(faqs)] if faqs else [])
        B.page(path, p["title"] + (" | Eastbridge" if len(p["title"]) <= 47 else ""), p["description"], body, c, sch, og_type="article",
               og=B.og_image(hero_img), images=[hero_img])
    # insights/feed.xml is written by build.write_feed()

# ---------------------------------------------------------------- 404, misc
def misc(posts):
    B.page("/404.html", "Page not found | Eastbridge", "This page could not be found.",
           B.page_head([("Home", "/")], "We can't find that page.", "It may have moved. Try the services, our insights, or get in touch.") +
           '<section class="section--tight"><div class="wrap"><p><a class="btn" href="/">Home</a> <a class="btn btn--ghost" href="/services/">Services</a> <a class="btn btn--ghost" href="/contact/">Contact</a></p></div></section>',
           noindex=True)
    # llms.txt and llms-full.txt are written by build.write_llms()

def build_all(posts):
    import pages_new, pages_tools, pages_glossary, pages_guides
    home(posts)
    pages_new.why_page()
    pages_new.case_hub()
    pages_new.case_page()
    services_hub()
    for s in SERVICES: service_page(s)
    areas_hub()
    for a in AREAS: area_page(a)
    work_hub()
    for p in PROJECTS: project_page(p)
    approach(); independence(); partners(); fees(); about(); faq_page(); contact(); legal()
    insights(posts)
    pages_tools.build_tools()
    pages_glossary.glossary_page()
    pages_guides.build_all()
    misc(posts)
