"""Area pages. Each one says something specific to the community. Authority routes are stated as
'depending on your plot' — the master developer comes first, then Dubai Municipality, Trakhees or DDA."""
from config import fee_text as _fee_text, PUBLISH_FEES as _SHOW_FEES

# Island E owner-service section on /areas/dubai-islands/ (live audit, 1 November 2026: a clear conversion route for
# the Island E ads). Facts only from the repo: the plot review deliverables and five-working-day commitment
# (WRITING_BRIEF.md, services.py), the Review fee range from config.FEES, and the worked example, which is
# HYPOTHETICAL and must never be described as completed work. No further Nakheel rules are asserted here.
_REVIEW_FEE = (f"A plot review is priced within our Review range, {_fee_text('review')}, depending on the documents available "
               "and your timetable. The scope and fee are confirmed in writing after the free call, before we start."
               if _SHOW_FEES else
               "A plot review is quoted in writing after the free call, before we start.")
ISLAND_E_OWNERS = {
 "id": "island-e",
 "kicker": "Island E plot owners",
 "h2": "Buying or building on an Island E plot",
 "cta_href": "/contact/?service=plot-due-diligence&area=dubai-islands#brief",
 "cta": "Ask about an Island E plot review",
 "body": f"""<p><strong>Who it is for.</strong> Buyers and owners of an Island E villa plot, where you appoint your own designer and contractor and build your own house. If you are buying a villa or townhouse that the developer builds for you, this is not the review you need: the paragraph on developer-built homes above applies instead.</p>
<p><strong>Get the plot documents first.</strong> Before you rely on any access date, floor-area allowance or build deadline, obtain the current documents for your plot in writing: the sale terms and the development controls that apply to it. Brochures and plot maps are not enough, and the Island E controls used in our worked example were a draft.</p>
<h3>What the review produces</h3>
<ul>
<li>A written plot review report: a plain answer on whether the numbers work, and why.</li>
<li>A summary of the design rules for the plot: coverage, heights, setbacks and materials.</li>
<li>Notes on the sale terms, including build-by deadlines and any penalties, flagged for your lawyer.</li>
<li>A realistic build budget range for the house you want, and the total cost around it.</li>
<li>A short list of questions to put to the seller or developer.</li>
</ul>
<p>We deliver it within five working days of receiving the plot documents. {_REVIEW_FEE} See <a href="/fees/">how fees work</a>.</p>
<h3>Already bought your plot?</h3>
<p>Send us the documents you received at purchase. The same review then tests the house you want against the plot's rules and your contract's dates, and sets out a realistic budget and the next steps for design and approvals. If you want us to, we can then represent you from brief to handover.</p>
<p>To see how we approach a plot like this, read our <a href="/case-studies/island-e-waterfront-villa/">Island E worked project example</a>. It is a hypothetical illustration of our method, with assumed figures and invented events, not a completed project.</p>""",
}

AREAS = [
 {
  "slug": "palm-jumeirah",
  "name": "Palm Jumeirah",
  "city": "Dubai",
  "developer": "Nakheel",
  "tag": "Frond villa renovations, extensions and rebuilds",
  "title": "Palm Jumeirah Villa Renovation & Project Management",
  "description": "Renovating, extending or rebuilding a Palm Jumeirah villa? Client-side project management covering Nakheel NOCs, budget, contractors and handover.",
  "h1": "Palm Jumeirah villas: renovations, extensions and rebuilds",
  "lede": "The fronds were largely built around twenty years ago. Today most serious work on the Palm is the transformation of an existing villa, and that brings a particular set of risks.",
  "image": "quay-house-02",
  "body": """<h2>What makes Palm Jumeirah different</h2>
<p>Palm Jumeirah is a reclaimed island built by Nakheel, and the villas on its fronds were delivered as a small number of standard types: Signature Villas, Garden Homes and Canal Cove townhouses. Neighbouring houses therefore started life almost identical, and much of what you see on the fronds today is the result of twenty years of owners changing them.</p>
<p>That history shapes every project here in three ways. First, almost all serious work is a change to an existing house rather than a build on a fresh plot, so what the villa is today matters as much as what you want it to become. Second, Nakheel controls how far a standard type can move from its original form, and it looks at each application on its own merits. Third, the island sets the working conditions: narrow frond roads, neighbours close on both sides, strict community rules on hours and deliveries, and the sea a few metres from the back wall.</p>
<p>The setting is also the technical challenge. Salt air, wind-blown sand, humidity and groundwater close to the surface work on twenty-year-old waterproofing, metalwork and services. On the contractor's side, we learned on coastal houses that the price is built from the outside in: the envelope and the water first, the finishes last. A Palm villa is no different, and the budgets that fail are usually the ones that started with the kitchen.</p>
<h2>Renovate, extend or rebuild?</h2>
<p>Owners on the Palm usually arrive with one of four briefs, and each puts the project on a different approval path with a different risk profile.</p>
<ul>
<li><strong>Interior renovation.</strong> Kitchens, bathrooms, floors, joinery and lighting. Nakheel's guidance is that owners may make changes that do not affect the external façade or structure, but an NOC from its Urban Planning team is still needed before any alteration. Once walls, wet areas or services move, the scope stops being cosmetic: see <a href="/insights/changing-villa-layout-dubai-approvals/">which layout changes need approval</a>.</li>
<li><strong>Renovation with external work.</strong> Larger openings to the water, a new pool, shading, terraces and landscaping. These change how the villa looks from the frond and the beach, so they sit squarely within Nakheel's review and need an authority permit as well.</li>
<li><strong>Extension.</strong> Adding built-up area on the ground or at roof level. This is where the Palm's arrangements for additional area and roof-level work apply, covered below. Our <a href="/insights/villa-extension-dubai/">villa extension guide</a> sets out the approvals and the budget items for any Dubai community.</li>
<li><strong>Rebuild.</strong> Demolishing the original house and building new. When the brief already needs new structure, a new envelope and new services, you are paying for most of a new house without the freedom of a new design. A rebuild takes longer and needs a full design and approval cycle, but it deserves to be priced alongside the renovation, not dismissed.</li>
</ul>
<p>The comparison only works with real inputs: a condition survey with opening-up, a design developed far enough to price, and a programme that includes approvals and the cost of living elsewhere while the work is done. Our <a href="/tools/villa-build-cost-calculator/">build and renovation cost calculator</a> gives a sourced first range for both routes, and our guides to <a href="/insights/villa-renovation-cost-dubai/">renovation costs</a> and <a href="/insights/villa-construction-cost-dubai/">construction costs</a> explain where the published figures come from.</p>
<h2>How approvals work on the Palm</h2>
<p>Palm Jumeirah is a Nakheel community, so the master developer comes first. Nakheel asks owners to obtain an NOC from its Urban Planning team before making any alterations, requested online or through the My Nakheel app. Gulf News reported Nakheel's position that modification applications are assessed case by case, that various costs apply, that work must be carried out by approved contractors, and that owners with unpaid service charges are not permitted to modify their villas. With the NOC in hand, your registered consultant applies for the building permit from Dubai Municipality, Trakhees or the Dubai Development Authority, depending on where your plot sits, through Dubai's unified permit window.</p>
<p>Approval is not the same as access. Before a contractor starts, Nakheel requires a security deposit, a Site Access Permit and a PVC site fence, and it charges AED 52.50 per person for long-term workforce access permits on construction, modification and extension work. Our guide to the <a href="/insights/nakheel-noc-villa-renovation/">Nakheel NOC</a> sets out the sequence in detail. Your appointed consultant or licensed contractor prepares and submits the applications. We keep the programme honest, so that the contractor's start date follows approvals in hand rather than the date the contract was signed.</p>
<h2>The Villa Status Report: start from what is really there</h2>
<p>Many Palm villas have already been altered, some with approval and some without: a covered terrace, an enclosed courtyard, a room on the roof. Before new work is considered, the question is how the villa as it stands compares with what Nakheel approved. Owners and agents usually call the inspection that answers it the Villa Status Report. Nakheel's own customer guidance confirms that for a completed villa an inspection report is required before an NOC for transfer can be requested, so the same question arises when you buy and when you sell.</p>
<p>The mechanism matters more than the name. Where the inspection finds built area or structures that do not match the approved drawings, those items generally have to be regularised or removed, and the cost falls on whoever owns the villa at the time. In another Nakheel community, Gulf News reported owners discovering unapproved work when they came to sell, and then paying a fine and a charge for the extra space. If you are buying a Palm villa that has been extended, ask the seller for the NOC and approved drawings for every change and have the house compared with them before you commit. If you already own the villa, establish its status before design starts, not after the drawings are finished.</p>
<h2>Buying additional area</h2>
<p>On the Palm, adding floor area is a commercial question with Nakheel as well as a design and permit question. Nakheel has sold additional land to Palm villa owners who wanted larger gardens, assessing each application individually, and owners extending villas in Nakheel communities have reported charges linked to the area added, on top of NOC and authority fees. Nakheel confirms the fees that apply when it reviews a request, and rates have changed over the years, so we do not publish a figure here. For your budget, the point is simple: have the charge confirmed in writing for your specific proposal before the design is fixed, and carry it as its own line in the cost plan rather than leaving it to the contingency.</p>
<h2>Roof-level restrictions</h2>
<p>The roof looks like the obvious place to add space: a roof terrace, a pergola, a gym or a full additional floor. What is permitted at roof level depends on the guidelines for your villa type, the height and coverage limits that apply to your plot, and how the change affects neighbours' views and privacy along the frond. Nakheel decides what it will accept, and the authority permit follows. Some sales listings advertise extra floors and roof rooms; a listing is not evidence of approval. Ask for the NOC and approved drawings for anything above the original roofline, and put any roof-level idea to Nakheel early, before money is spent on detailed design.</p>
<p>Roofs are also where water gets in. Any work at roof level is the moment to replace failed waterproofing properly, flood-test it and record the result, rather than building a new terrace on an old membrane.</p>
<h2>Where Palm projects go wrong</h2>
<ul>
<li><strong>Water.</strong> Waterproofing that may be original, salt-laden air and high water tables. Roofs, terraces, wet rooms and basements are worth opening up and testing before the price is agreed, not after.</li>
<li><strong>Services.</strong> Original air conditioning, plumbing and electrical installations may not be worth keeping through a serious renovation. Have them surveyed before the budget assumes they can be reused.</li>
<li><strong>Access and logistics.</strong> Fronds are narrow, neighbours are close and community rules on working hours and deliveries are strict. Contractors who have not worked on the Palm often under-price this.</li>
<li><strong>Inherited alterations.</strong> Earlier work without approval, discovered after you have bought, designed and priced, can stop a project until it is resolved.</li>
</ul>
<h2>How we help on the Palm</h2>
<p>We start by establishing what you actually own: the villa's approval history, a condition review arranged through the right specialists, and a straight renovate-or-rebuild comparison. Then we set a budget with a contingency matched to the age of the villa, help you choose a contractor experienced in occupied, tightly ruled communities, and represent you through the works and the defects period. Our <a href="/insights/palm-jumeirah-villa-renovation/">Palm Jumeirah renovation guide</a> covers the process in more detail.</p>""",
  "faqs": [
   ("Do I need a Nakheel NOC to renovate my Palm Jumeirah villa?", "Nakheel's guidance is that an NOC from its Urban Planning team is needed before any alteration. Extensions, façades, pools and structural changes also need a building permit from Dubai Municipality, Trakhees or the Dubai Development Authority, depending on where your plot sits."),
   ("What is a Villa Status Report?", "It is the name owners and agents usually give to the inspection that compares a villa as it stands with what Nakheel approved. Nakheel requires an inspection report before an NOC for transfer on a completed villa, and unapproved alterations found this way generally have to be regularised or removed before new work goes ahead."),
   ("Can I add a floor or a roof terrace to my Palm villa?", "Possibly, but it is Nakheel's decision. What is allowed at roof level depends on the guidelines for your villa type, the height and coverage limits for your plot and the effect on neighbours. Put the idea to Nakheel before detailed design, and treat sales listings of extra floors as claims, not approvals."),
   ("How much does Nakheel charge to extend a Palm villa?", "Nakheel confirms the fees when it reviews a request, and owners extending villas in Nakheel communities have reported charges linked to the area added. Rates have changed over time, so get the charge for your proposal confirmed in writing before the design is fixed."),
   ("How much does a Palm Jumeirah rebuild or renovation cost?", "It depends on scope, size and specification. For a rebuild, Engel & Völkers puts luxury construction at AED 900 to 1,400 per sq ft, and Knight Frank put high-end villas at about AED 11,000 per square metre in Q2 2025, before design, approvals, interiors and landscaping. For a first range on your own villa, use our <a href='/tools/villa-build-cost-calculator/'>cost calculator</a> and <a href='/insights/villa-renovation-cost-dubai/'>renovation cost guide</a>."),
   ("Is it better to renovate or rebuild a Palm Jumeirah villa?", "If you are changing most of the house, a rebuild is worth costing properly. It often produces a better house at a similar or lower cost per square foot of finished space, though it takes longer and needs a full design and approval cycle."),
  ],
  "sources": [
   ("Nakheel: customer FAQs (NOCs, inspection report before transfer, access permits, contractor requirements)", "https://www.nakheel.com/en/contact-us"),
   ("Gulf News: Reptiles OK but no poultry in villas (Emaar and Nakheel community rules, 2018)", "https://gulfnews.com/uae/reptiles-ok-but-no-poultry-in-villas-1.1174994"),
   ("Gulf News: Jumeirah Islands owners prevented from modifying villas without approval (2018)", "https://gulfnews.com/news/gulf/uae/jumeirah-islands-owners-prevented-from-modifying-villas-without-approval-1.1172089"),
   ("Middle East Construction News: Nakheel offers villa owners on The Palm more land", "https://meconstructionnews.com/1694/nakheel-offers-villa-owners-on-the-palm-more-land/amp"),
   ("Dubai Municipality: Dubai launches single window for building permits", "https://www.dm.gov.ae/dubai-launches-single-window-for-building-permits/"),
   ("Engel & Völkers: construction cost in Dubai (December 2025)", "https://www.engelvoelkers.com/ae/en/resources/construction-cost-dubai"),
   ("Gulf Construction: Knight Frank villa construction costs, Q2 2025", "https://gulfconstructiononline.com/ArticleTA/436847"),
  ],
  "services": ["villa-renovation-project-management", "owners-representative", "snagging-and-handover"],
 },
 {
  "slug": "emirates-hills",
  "name": "Emirates Hills",
  "city": "Dubai",
  "developer": "Emaar",
  "tag": "Plot-to-mansion builds and major remodels",
  "title": "Emirates Hills Villa Renovation & Project Management",
  "description": "Renovating, remodelling or building a mansion in Emirates Hills? Independent owner\'s representation from brief and budget through approvals to handover.",
  "h1": "Emirates Hills: building and remodelling at the top of the market",
  "lede": "Large plots, long sightlines over the golf course and some of the most ambitious private houses in the city. The scale is what makes control difficult.",
  "image": "owers-house-02",
  "body": """<h2>What makes Emirates Hills different</h2>
<p>Emirates Hills was laid out by Emaar as a community of private plots around the Montgomerie golf course and its lakes, sold to owners to build the house they wanted. That makes it unlike most Dubai villa communities. There is no single standard villa type to work from; the streets mix original houses, remodelled houses and new mansions on cleared plots; and Emaar has continued to bring land to market here, with AGBI reporting a release of plots in 2022.</p>
<p>The plots are large, and so are the projects: deep basements, several wings, staff accommodation, pools and landscaped grounds facing the fairways or the water. Many owners appoint architects and interior designers from overseas, and specify stone, glass, joinery and lighting from several countries. Scale is what makes control difficult. A house of this size has more specialists, more long-lead items, more interfaces between architecture, structure, services and interiors, and more decisions waiting on the owner.</p>
<p>On the contractor's side, the largest houses we built were rarely lost on one big mistake. They were lost on hundreds of small, late decisions, each one priced as a variation and each one moving the programme a few days. The owner who controls the cost of an Emirates Hills house is usually the one who made decisions early and kept a record of them.</p>
<h2>New build or remodel?</h2>
<p>Owners here face one of three projects, and the right choice depends on the house you have and the house you want.</p>
<ul>
<li><strong>Building on a cleared plot.</strong> A full design and approval cycle, then a long build. The freedom is greatest and so is the owner's exposure: every specification decision is yours, and the design must be developed far enough to price properly before you sign a building contract. Under the UAE Civil Code (Federal Decree-Law No. 25 of 2025, in force from 1 June 2026), the contractor and the designing engineer are jointly liable for structural defects for ten years from delivery, and that liability cannot be excluded by contract. It is still worth knowing exactly who designed what before you sign.</li>
<li><strong>Remodelling an original house.</strong> You inherit a structure, services and an approval history. A condition survey with opening-up comes first; services that look serviceable need testing before you rely on them, and a remodel that moves walls, openings and floor levels can approach the cost of new structure without its freedom.</li>
<li><strong>Demolish and rebuild.</strong> Where the original house no longer fits the brief, a rebuild often gives a better result for a similar outlay once the remodel's true scope is priced. It adds demolition, a full approval cycle and time, so the comparison has to include the programme and the cost of living elsewhere.</li>
</ul>
<p>At this level, published guides put luxury construction at AED 900 to 1,400 per sq ft (Engel &amp; Völkers, December 2025), and Knight Frank put high-end villas at about AED 11,000 per square metre in Q2 2025, roughly AED 1,020 per sq ft. Those figures exclude land, design fees, interiors and landscaping, and the most ambitious houses here sit above any published band. Our <a href="/tools/villa-build-cost-calculator/">villa build cost calculator</a> gives a sourced first range, and our <a href="/insights/villa-construction-cost-dubai/">construction cost guide</a> explains what the bands include and what they leave out.</p>
<h2>Approvals and community rules</h2>
<p>Emirates Hills is an Emaar community, and Emaar's consent comes first. Emaar's Emirates Living community guidelines apply across Emirates Living, which includes Emirates Hills alongside the Springs, the Meadows and the Lakes. Gulf News reported Emaar's position that all home improvements need the consent of the community manager, that owners must submit plans and specifications before building, altering or improving a villa, and that significant improvements also need the authority's approval. Today owners apply for a home modification NOC through Emaar Community Management's online portal, and appointed contractors register and apply for community entry permits separately.</p>
<p>Emaar says its home modification guidelines exist to control the appearance of the community and preserve its design and architectural quality. In practice, the questions arise at the edges of the house: external appearance and materials, boundary walls, pergolas and shade structures, pools and landscaping. Gulf News reported, for example, that pergolas and exterior shades in Emirates Living must match the approved design. With Emaar's NOC in hand, your registered consultant applies for the building permit from Dubai Municipality, Trakhees or the Dubai Development Authority, depending on where your plot sits.</p>
<p>For a new house, Emaar's design review is a substantial stage, not a formality. Ask Emaar Community Management for the current guidelines for your plot before design starts; guidelines change, and summaries that circulate online may be out of date. Your consultant prepares and submits each stage. We track the comments, keep the decision log and make sure the programme allows for at least one round of revisions on a house of this size.</p>
<h2>What matters most on a project this size</h2>
<ul>
<li><strong>A fixed brief.</strong> On large houses, late changes multiply. A wing redesigned after structure is in place is an expensive decision, in money and in months.</li>
<li><strong>Interior integration.</strong> Joinery, lighting, automation, art and furniture are a large share of the total on houses like these. They need designing alongside the architecture, not after it, or the structure and services will be in the wrong place.</li>
<li><strong>Procurement strategy.</strong> Whether to split shell-and-core from fit-out, and how to package specialist work, changes both cost and risk. Each package boundary is a place where scope can fall between two contracts.</li>
<li><strong>Long-lead items.</strong> Stone, large-format glazing, lifts and bespoke joinery can take many months to make and ship. Late ordering is one of the most common causes of delay on large houses.</li>
<li><strong>Cost visibility.</strong> With many specialists and long lead items, a monthly forecast final cost, built from what has been paid and what is still to be spent, is the clearest way to know where you really are.</li>
</ul>
<h2>Building next to neighbours, and being the neighbour</h2>
<p>Because Emirates Hills is built out plot by plot, there is often construction on one side of a house while a family lives on the other. Expect community rules on working hours, deliveries, site fencing and protection of the roads and verges, and price them into the contract rather than discovering them on site. If your plot backs on to the course or a lake, protecting that edge during construction is part of the job.</p>
<h2>How we help in Emirates Hills</h2>
<p>We represent you from the brief through to the end of the defects period: setting a budget that includes everything, coordinating the design and approvals programme with your consultant, helping you compare bids like-for-like and choose the right builders, and keeping cost, time and quality in front of you every month. For an existing house, we start with the remodel-or-rebuild comparison.</p>""",
  "faqs": [
   ("How much does it cost to build a mansion in Emirates Hills?", "It depends on size and specification. Engel & Völkers puts luxury construction at AED 900 to 1,400 per sq ft, and Knight Frank put high-end villas at about AED 11,000 per square metre in Q2 2025, before land, design fees, interiors and landscaping. The most ambitious houses sit above any published band. Our <a href='/tools/villa-build-cost-calculator/'>cost calculator</a> gives a sourced first range."),
   ("Who approves building work in Emirates Hills?", "Emaar first: owners apply for a home modification NOC through Emaar Community Management, and work is reviewed against the community guidelines. The building permit then comes from Dubai Municipality, Trakhees or the Dubai Development Authority, depending on where your plot sits. Your appointed consultant prepares and submits each stage."),
   ("Do I need Emaar approval for a pergola, pool or landscaping?", "Expect to. Emaar has said all home improvements need the community manager's consent, and Gulf News reported that pergolas and exterior shades in Emirates Living must match the approved design. Check the current guidelines with Emaar Community Management before you design external work."),
   ("Should I remodel or rebuild an older Emirates Hills villa?", "If the brief needs new structure, new services and a new envelope, price a rebuild alongside the remodel. Include demolition, the approval cycle, the longer programme and the cost of living elsewhere. Our <a href='/insights/villa-construction-cost-dubai/'>construction cost guide</a> explains the published cost bands."),
   ("Who is responsible for structural defects in a new villa?", "Under the UAE Civil Code (Federal Decree-Law No. 25 of 2025), the contractor and the designing engineer are jointly liable for structural defects for ten years from delivery, and that liability cannot be excluded by contract. Take advice from a UAE-qualified lawyer on how it applies to your contracts."),
  ],
  "sources": [
   ("Gulf News: Reptiles OK but no poultry in villas (Emirates Living guidelines, 2018)", "https://gulfnews.com/uae/reptiles-ok-but-no-poultry-in-villas-1.1174994"),
   ("Emaar Community Management: new home modification guidelines", "https://www.ecm.ae/en/news/new-home-modification-guidelines"),
   ("AGBI: Emaar releases land plots in Emirates Hills (2022)", "https://www.agbi.com/articles/emaar-releases-11m-land-plots-in-beverly-hills-of-dubai/"),
   ("Mayer Brown: examining the new UAE Civil Code, muqawala contracts (June 2026)", "https://www.mayerbrown.com/en/insights/publications/2026/06/examining-the-new-uae-civil-code-part-2-muqawala-contracts"),
   ("Engel & Völkers: construction cost in Dubai (December 2025)", "https://www.engelvoelkers.com/ae/en/resources/construction-cost-dubai"),
   ("Gulf Construction: Knight Frank villa construction costs, Q2 2025", "https://gulfconstructiononline.com/ArticleTA/436847"),
   ("Dubai Municipality: Dubai launches single window for building permits", "https://www.dm.gov.ae/dubai-launches-single-window-for-building-permits/"),
  ],
  "services": ["villa-construction-project-management", "design-and-approvals", "cost-and-programme-control"],
 },
 {
  "slug": "jumeirah-bay",
  "name": "Jumeirah Bay Island",
  "city": "Dubai",
  "developer": "Meraas (Dubai Holding)",
  "tag": "Ultra-prime plot builds",
  "title": "Jumeirah Bay Villa Project Management | Eastbridge",
  "description": "Building on Jumeirah Bay Island? Plot values, build costs, approvals and island logistics, with independent client-side project management from brief to handover.",
  "h1": "Jumeirah Bay Island: ultra-prime, plot by plot",
  "lede": "A small island of private plots and some of the highest land values in Dubai. When the plot costs this much, the house has to be delivered exactly as intended.",
  "image": "saqqara-02",
  "body": """<h2>What makes Jumeirah Bay different</h2>
<p>Jumeirah Bay Island sits just off the Jumeirah coastline, reached by a bridge, and is a Meraas master development that also holds the Bulgari resort, residences and marina. The villa land is sold as private plots: 128 of them, according to Dubai Sotheby's International Realty. Each owner builds their own house, so there is no standard villa type. You get a series of one-off houses, many designed by internationally known architects and interior designers.</p>
<p>Land values set the tone. In April 2023 Knight Frank sold a 24,500 sq ft plot on the island for AED 125 million, about AED 5,100 per sq ft, and said that at Jumeirah Bay a sum of that size "only buys you the sand". In March 2025 Dubai Sotheby's reported the sale of a villa on a 26,895 sq ft plot at the island's tip for AED 330 million. When the land costs that much, a few percent overrun on the build is still a very large number, and so is a year's delay.</p>
<h2>New build or remodel</h2>
<p>Most work on the island is either a new house on a vacant plot or a remodel of a completed villa for a new owner. A new build gives you a free hand within the community guidelines, but the programme runs from design through the developer's review and the authority permit before construction starts. A remodel is quicker to start but brings its own unknowns: what the original approvals cover, how the services were installed, and how far the new design can move from the approved one. For a completed house, we start with a straight remodel-or-rebuild comparison, and our <a href="/insights/older-villa-mep-renovation/">guide to rewiring and replumbing</a> sets out what to survey first.</p>
<h2>The approval route</h2>
<p>Meraas is the master developer, and its approval of the design comes before any building permit. Your DM-registered consultant of record prepares the submissions and confirms which authority issues the permit for your plot and what the community guidelines require, such as setbacks, heights and the treatment of the waterfront. Ask for the guidelines before the architect starts sketching: a design that has to be reworked after the developer's review costs months.</p>
<h2>Particular considerations</h2>
<ul>
<li><strong>Island logistics.</strong> One access route, limited laydown space and strict community rules affect cost and programme. Deliveries, working hours, crane positions and the protection of neighbouring plots need to be priced, not discovered.</li>
<li><strong>International design teams.</strong> Architects and designers based overseas need a local registered consultant of record and close coordination. Gaps between the two are where cost and time are lost.</li>
<li><strong>Long-lead materials.</strong> Stone, glazing and bespoke joinery from overseas can take many months. Late ordering is a common cause of delay; set order dates in the programme from the start.</li>
<li><strong>Waterfront exposure.</strong> Coastal plots demand careful waterproofing, corrosion protection and façade detailing. Specify for salt air from day one rather than replacing fittings after the first summer.</li>
<li><strong>Building next to a working site.</strong> With houses going up plot by plot, you may build beside a finished home or have a site start next to yours. Dust, noise and access rules belong in the contract.</li>
</ul>
<h2>What it costs to build</h2>
<p>Published construction rates are a starting point, not a budget. Engel &amp; Völkers puts luxury construction in Dubai at AED 900 to 1,400 per sq ft, and Knight Frank put high-end villas at about AED 11,000 per square metre in Q2 2025, in both cases before land, design fees, interiors and landscaping. The most ambitious houses on the island sit above any published band. Our <a href="/tools/villa-build-cost-calculator/">villa build cost calculator</a> gives a sourced first range you can test against your brief.</p>
<h2>How we help on Jumeirah Bay</h2>
<p>We represent you between the international design team, the local consultant of record and the contractor, keeping a single programme, a single budget and a single decision log. That means a budget that includes everything, a design and approvals programme your consultant can deliver, like-for-like comparison of bids, and independent client-side site visits and reporting through to the end of the defects period. We have spent two decades building waterside houses with demanding architects and complex finishes in the UK, and we bring that discipline to your project.</p>""",
  "faqs": [
   ("Who is the master developer for Jumeirah Bay Island?", "Meraas, part of Dubai Holding. Expect the developer to review your design against the community guidelines before the building permit; your DM-registered consultant confirms the route for your plot."),
   ("How many villa plots are there on Jumeirah Bay Island?", "Dubai Sotheby's International Realty puts the total at 128 plots. Each is sold as land for the owner to build their own house."),
   ("How much do plots on Jumeirah Bay Island cost?", "Very little land changes hands, so prices vary. Knight Frank sold a 24,500 sq ft plot for AED 125 million in April 2023, about AED 5,100 per sq ft, and Dubai Sotheby's reported a villa on a 26,895 sq ft plot selling for AED 330 million in March 2025."),
   ("How much does it cost to build a villa on Jumeirah Bay Island?", "It depends on size and specification. Engel &amp; Völkers puts luxury construction at AED 900 to 1,400 per sq ft, and Knight Frank put high-end villas at about AED 11,000 per square metre in Q2 2025, before land, design fees, interiors and landscaping. Our <a href='/tools/villa-build-cost-calculator/'>cost calculator</a> gives a sourced first range."),
   ("Can I use an overseas architect for my Jumeirah Bay villa?", "Yes, many owners do. You will also need a locally registered consultant to act as consultant of record for submissions and statutory duties. Coordinating the two well is critical."),
   ("What makes building on an island harder?", "Access, space and neighbours. One route in, little room to store materials and strict community rules all affect cost and programme, so the contractor should price them at tender rather than discover them on site."),
  ],
  "sources": [
   ("Khaleej Times: Dubai plot sold for a record Dh125 million on Jumeirah Bay Island (April 2023)", "https://www.khaleejtimes.com/business/property/dubai-plot-sold-for-a-record-dh125-million-on-jumeirah-bay-island"),
   ("Zawya: Dubai Sotheby's International Realty sale of AED 330mln villa on Jumeirah Bay Island", "https://www.zawya.com/en/press-release/companies-news/dubai-sothebys-international-realty-breaks-all-records-with-sale-of-aed-330mln-villa-on-jumeirah-bay-island-yjtqkpuv"),
   ("Gulf Today: A villa on Dubai's Jumeirah Bay Island sells for Dhs330 million (March 2025)", "https://www.gulftoday.ae/business/2025/03/06/a-villa-on-dubais-jumeirah-bay-island-sells-for-dhs330-million"),
   ("Meraas: Jumeira Bay master development", "https://meraas.com/en/master-development/jumeriah-bay-island"),
   ("Engel & Völkers: construction cost in Dubai (December 2025)", "https://www.engelvoelkers.com/ae/en/resources/construction-cost-dubai"),
   ("Gulf Construction: Knight Frank villa construction costs, Q2 2025", "https://gulfconstructiononline.com/ArticleTA/436847"),
  ],
  "services": ["owners-representative", "design-and-approvals", "site-visits-and-reporting"],
 },
 {
  "slug": "district-one",
  "name": "District One, MBR City",
  "city": "Dubai",
  "developer": "Meydan and Nakheel",
  "tag": "Lagoon-front plots and contemporary mansions",
  "title": "District One Villa Project Management | Eastbridge",
  "description": "Building or fitting out a villa in District One, MBR City? Independent owner\'s representation on budget, team, quality and handover.",
  "h1": "District One: contemporary villas around the lagoon",
  "lede": "Large contemporary villas, lagoon frontage and the Downtown skyline. Many owners here are customising, extending or completing houses to a far higher standard than delivered.",
  "image": "sea-glass-house-02",
  "body": """<p>This page sets out what is particular to District One. It is one example of where we work, not a limit: we cover every community in Dubai and Abu Dhabi.</p>
<h2>What makes District One different</h2>
<p>District One sits in Mohammed Bin Rashid City and is built around a Crystal Lagoons lagoon. A 2014 report on the original project gave the lagoon as 90 acres of water, with a three-metre boardwalk and an eight-metre beach, and described 1,500 villas of four to eight bedrooms, in more than 18 floor plans and three design themes: Contemporary, Modern Arabic and Mediterranean (<a href="https://www.worldconstructionnetwork.com/projects/mohammad-bin-rashid-city-district-one-dubai/" rel="noopener">World Construction Network, 2014</a>). Treat those as the launch figures. The community has been added to since, so check the current plan with the master developer before you rely on them.</p>
<p>It was launched as a Meydan Sobha project. Today Nakheel lists District One among its developments, with villas, mansions, waterfront residences and bespoke plots where owners build their own homes (<a href="https://www.nakheel.com/en/developments/nakheel-collections/district-one" rel="noopener">Nakheel</a>), and the District One West site presents Meydan as the development company with Nakheel managing the project (<a href="https://west.district1.com/" rel="noopener">District One West</a>). In practice that means more than one name may appear on your title, your handover pack and your consent letters, and the first job is to find out which party you deal with for design review and for alterations.</p>
<p>What sets it apart is the scale of the houses and the water. Many owners are not building from nothing: they are changing a developer villa or mansion to a far higher standard than the one delivered, or completing a shell. The big glazed elevations that make the lagoon views also decide how the work is detailed.</p>
<h2>Plot, shell or finished villa: new build versus renovation</h2>
<ul>
<li><strong>Building on a plot.</strong> A full design and approval cycle, then a build of a year or more. Engel &amp; Völkers says most villas take 12 to 24 months from approval to completion, and puts luxury construction at AED 900 to 1,400 per sq ft before land, design, approvals and interiors (<a href="https://www.engelvoelkers.com/ae/en/resources/construction-cost-dubai" rel="noopener">Engel &amp; Völkers, December 2025</a>). Our guide to <a href="/insights/how-to-build-a-villa-in-dubai/">how to build a villa in Dubai</a> sets out the stages.</li>
<li><strong>Completing a shell-and-core villa.</strong> Establish exactly what was delivered, what was tested and which warranties came with it. The joint between the developer's work and your fit-out contractor's is where responsibility for a defect is hardest to pin down.</li>
<li><strong>Renovating a developer villa or mansion.</strong> Changing finishes is straightforward. Moving services, enlarging openings or adding floor area is not, and should be priced with that in mind. Our <a href="/tools/renovate-or-rebuild/">renovate-or-rebuild tool</a> and <a href="/tools/villa-build-cost-calculator/">villa build and renovation cost calculator</a> give a sourced first range for each route.</li>
</ul>
<h2>The approval route: master developer first</h2>
<p>Design and alteration work in a master-planned community is normally reviewed against the community's guidelines before the authority permit. We have not found the District One alteration guidelines published, so ask the master developer in writing which guidelines and which application route apply to your property, and keep the reply. Once you have consent, your registered consultant applies for the building permit from Dubai Municipality, Trakhees or the Dubai Development Authority, depending on where your plot sits, through Dubai's <a href="https://www.dm.gov.ae/dubai-launches-single-window-for-building-permits/" rel="noopener">unified permit window</a>. We review the applications with you and keep the contractor's start date tied to approvals in hand. Our guide to <a href="/insights/which-dubai-authority-covers-my-villa/">which Dubai authority covers your villa</a> explains why the authority is set plot by plot.</p>
<h2>Typical villa stock, and what to investigate</h2>
<p>The stock is large contemporary villas and mansions, many with lagoon frontage, plus plots for private builds. None of the points below is a diagnosis of any house; they are the things worth checking before a price is agreed.</p>
<ul>
<li><strong>Glass and heat.</strong> Large glazed façades facing the lagoon bring real solar gain. Glazing specification and cooling capacity need to be designed together, and any added load checked against the existing supply.</li>
<li><strong>Waterproofing and drainage.</strong> Test terraces, roofs and wet rooms where you plan to build over or open them up, and record the result.</li>
<li><strong>What has already been changed.</strong> If you are buying a villa a previous owner has altered, ask for the consent and drawings for each change. Unapproved work becomes the new owner's problem.</li>
<li><strong>Handover records.</strong> As-built drawings, warranties and the defects history tell you what you are working with. If they are missing, ask the developer or seller early.</li>
<li><strong>The garden and pool.</strong> External works need consent as well. Optimal Engineering Consultants' 2026 guide puts a basic fibreglass pool at AED 80,000 to 120,000 and a standard concrete villa pool at AED 150,000 to 250,000 (<a href="https://www.optimal.ae/blog/cost-to-build-a-villa-in-dubai" rel="noopener">Optimal, 2026</a>). Give outdoor works their own drawings, approval and place in the programme.</li>
</ul>
<h2>Where District One projects go wrong</h2>
<ul>
<li><strong>Scope creep.</strong> A kitchen becomes the ground floor, which becomes the whole house. Decide scope and budget together, and record every later change with its cost and time.</li>
<li><strong>Quotes that are not comparable.</strong> One contractor allows for new cooling, another assumes the old system stays. On the contractor's side, a low price built on assumptions is usually recovered later in variations. Our guide to <a href="/insights/how-to-choose-a-villa-contractor-dubai/">choosing a villa contractor</a> shows how to compare quotes like-for-like.</li>
<li><strong>Designing before the guidelines are read.</strong> A detailed design that is then refused is wasted fees and months.</li>
</ul>
<p>Our article on <a href="/insights/villa-renovation-mistakes-dubai/">villa renovation mistakes in Dubai</a> covers these from the builder's side.</p>
<h2>How we help in District One</h2>
<p>Whether you are building on a plot or reworking a completed villa, we set the budget, help you compare contractor quotes like-for-like and choose, track the approvals against the programme, observe and record progress on site, and review every payment application and variation before you pay. You appoint the consultant and contractor and pay them directly; we review and recommend. Our background is contemporary, heavily glazed houses, which is exactly where detailing and coordination matter most.</p>""",
  "faqs": [
   ("Can I modify a developer-built villa in District One?", "Usually yes, subject to the community's guidelines, the master developer's consent and an authority permit for anything beyond interior finishes. We have not found the alteration guidelines published, so ask the master developer in writing which apply. Work that moves services or changes structure needs careful pricing."),
   ("Who is the master developer of District One?", "It was launched as a Meydan Sobha project. Nakheel now lists District One among its developments, and the District One West site presents Meydan as the development company with Nakheel managing the project. Confirm which party handles consents for your property."),
   ("How big is the District One lagoon?", "A 2014 report on the original project gave the Crystal Lagoons lagoon as 90 acres of water. Check the current master plan for the latest figure."),
   ("Do you handle fit-out of shell-and-core villas?", "Yes. We represent you through interior design, fit-out procurement and delivery, alongside your designer and contractor."),
   ("How long does it take to build a villa on a District One plot?", "Engel & Völkers says most villas take 12 to 24 months from approval to completion. Design and the developer and authority approvals come first. Our guide to <a href=\"/insights/how-long-to-build-a-villa-dubai/\">how long it takes to build a villa in Dubai</a> sets out each stage."),
  ],
  "sources": [
   ("World Construction Network: Mohammed Bin Rashid City District One (2014)", "https://www.worldconstructionnetwork.com/projects/mohammad-bin-rashid-city-district-one-dubai/"),
   ("Nakheel: District One", "https://www.nakheel.com/en/developments/nakheel-collections/district-one"),
   ("District One West", "https://west.district1.com/"),
   ("Engel & Völkers: construction cost in Dubai (December 2025)", "https://www.engelvoelkers.com/ae/en/resources/construction-cost-dubai"),
   ("Optimal Engineering Consultants: cost to build a villa in Dubai (2026)", "https://www.optimal.ae/blog/cost-to-build-a-villa-in-dubai"),
   ("Dubai Municipality: Dubai launches single window for building permits", "https://www.dm.gov.ae/dubai-launches-single-window-for-building-permits/"),
  ],
  "services": ["villa-renovation-project-management", "villa-construction-project-management", "cost-and-programme-control"],
 },
 {
  "slug": "dubai-hills-estate",
  "name": "Dubai Hills Estate",
  "city": "Dubai",
  "developer": "Emaar with Meraas",
  "tag": "Plot builds and family villa renovations",
  "title": "Dubai Hills Estate Villa Project Management | Eastbridge",
  "description": "Building on a Dubai Hills Estate plot, fitting out a shell-and-core villa or renovating? Emaar approvals, sourced costs and client-side project management.",
  "h1": "Dubai Hills Estate: plots and family villas",
  "lede": "A large, popular community with private plots and thousands of developer villas. Owners are building new, extending and personalising.",
  "image": "gooden-heane-02",
  "body": """<p>This page sets out what is particular to Dubai Hills Estate. It is one example of where we work, not a limit: we cover every community in Dubai and Abu Dhabi.</p>
<h2>What makes Dubai Hills Estate different</h2>
<p>Dubai Hills Estate is a joint venture between Emaar Properties and Meraas, announced in June 2013 as the first phase of Mohammed Bin Rashid City: more than 11 million square metres around an 18-hole championship golf course (<a href="https://www.khaleejtimes.com/business/meraas-in-jv-with-emaar" rel="noopener">Khaleej Times, 2013</a>). In 2016 Emaar described a total green area of over 2.2 million square metres, including the golf course and a central park, and said investors could buy land plots and design villas of their choice, setting the community alongside its earlier Emirates Hills (<a href="https://www.zawya.com/en/press-release/dubai-hills-estate-a-smart-green-city-comes-to-life-nxottlao" rel="noopener">Emaar press release, March 2016</a>).</p>
<p>What sets it apart is that very different projects sit side by side in one community. The same 2016 release described the first golf villas in the Fairways and Parkways communities as shell-and-core, for owners to complete to their own design, alongside developer-built townhouses and villas such as Maple, and later Sidra, which Emaar released with three to five bedrooms from 3,102 to 4,283 sq ft (<a href="https://invest-gate.me/news/emaar-launches-second-phase-of-sidra-villas" rel="noopener">Invest-Gate, December 2016</a>). So one owner here is designing a house from an empty plot, a second is finishing a shell, and a third is renovating a family villa that is barely ten years old. Each starts from a different point, with different paperwork and different risks.</p>
<p>The community is also young compared with the Palm or Jumeirah Islands. Most of its villas are still in their first decade, which changes the questions: less about twenty-year-old services, more about what the developer handed over, what a previous owner has already changed, and how far the house can now be taken.</p>
<h2>Plot, shell or finished villa: new build versus renovation</h2>
<ul>
<li><strong>Building on a plot.</strong> A full design and approval cycle, then a build of a year or more. Engel &amp; Völkers says most villas take 12 to 24 months from approval to completion, and puts luxury construction at AED 900 to 1,400 per sq ft before land, design, approvals and interiors (<a href="https://www.engelvoelkers.com/ae/en/resources/construction-cost-dubai" rel="noopener">Engel &amp; Völkers, December 2025</a>). The freedom is greatest and so is the owner's exposure, so the brief and budget need fixing before design goes far. Our guide to <a href="/insights/how-to-build-a-villa-in-dubai/">how to build a villa in Dubai</a> sets out the stages.</li>
<li><strong>Completing a shell-and-core villa.</strong> The structure and envelope are in place; the owner commissions the fit-out. "Shell and core" means different things on different contracts, so the first job is to establish exactly what was delivered, what was tested and which warranties came with it. The joint between the developer's work and your fit-out contractor's is where responsibility for a defect can be hardest to pin down.</li>
<li><strong>Renovating a developer villa.</strong> The most common project here. Property Finder's September 2025 guide gives AED 250,000 to 400,000 and 60 to 90 days of works for a three-bedroom townhouse, naming Maple as an example, and AED 900,000 to 1,400,000 and 120 to 150 days for a five-bedroom villa, naming Sidra (<a href="https://www.propertyfinder.ae/blog/villa-renovation-dubai/" rel="noopener">Property Finder, 2025</a>). Those are contractor prices and works durations; design, approvals, contingency and any rent while you are out of the house come on top.</li>
</ul>
<p>On a villa this young, demolishing and rebuilding is rarely the question. The real decision is how far to change the house you have, and whether a larger or different house is better bought than built. Our <a href="/tools/renovate-or-rebuild/">renovate-or-rebuild tool</a> and <a href="/tools/villa-build-cost-calculator/">villa build and renovation cost calculator</a> give a sourced first range for each route.</p>
<h2>The approval route: Emaar first</h2>
<p>Dubai Hills Estate is an Emaar community developed with Meraas, and the master developer's consent comes before any authority permit. For alterations to existing homes in Emaar communities, owners apply for a home modification NOC through Emaar Community Management's online portal, and appointed contractors register and apply for community entry permits separately (<a href="https://www.ecm.ae/en/news/new-home-modification-guidelines" rel="noopener">Emaar Community Management</a>). Guidelines differ between sub-communities, and a private plot build is reviewed against design guidelines for the plot rather than treated as a home modification, so ask Emaar which route and which guidelines apply to your property before design starts.</p>
<p>With the developer's consent in hand, your registered consultant applies for the building permit from Dubai Municipality, Trakhees or the Dubai Development Authority, depending on where your plot sits, through Dubai's <a href="https://www.dm.gov.ae/dubai-launches-single-window-for-building-permits/" rel="noopener">unified permit window</a>. Your appointed consultant or licensed contractor prepares and submits the applications. We review them with you, track them, and keep the contractor's start date tied to approvals in hand. Our guide to <a href="/insights/which-dubai-authority-covers-my-villa/">which Dubai authority covers your villa</a> explains why the authority is set plot by plot.</p>
<h2>Typical villa stock, and what to investigate</h2>
<p>Most homes here are developer-built townhouses and villas in clusters of repeated types, with golf-front villas and private plots at the top of the range. Because neighbouring houses share a design, the developer's guidelines are written to keep the street consistent, and the scope of a project is often decided as much by what is allowed outside as by what the owner wants inside. None of the points below is a diagnosis of any house; they are the things worth checking before a price is agreed.</p>
<ul>
<li><strong>What has already been changed.</strong> If you are buying a villa that a previous owner has extended or remodelled, ask for the NOC and drawings for each change. Unapproved work becomes the new owner's problem.</li>
<li><strong>Cooling and electrical capacity.</strong> An enclosed terrace, a new room or a pool adds load. Check that the air conditioning and electrical supply can take it before the design assumes they can.</li>
<li><strong>Roofs, terraces and wet rooms.</strong> Even on a young villa, test the waterproofing where you plan to build over it or open it up, and record the result.</li>
<li><strong>Handover records.</strong> As-built drawings, warranties and the defects history tell you what you are working with. If they are missing, ask the developer or seller for them early.</li>
<li><strong>The garden.</strong> Pools, pergolas, outdoor kitchens and landscaping are external works and need the developer's consent. Optimal Engineering Consultants' 2026 guide puts a basic fibreglass pool at AED 80,000 to 120,000 and a standard concrete villa pool at AED 150,000 to 250,000 (<a href="https://www.optimal.ae/blog/cost-to-build-a-villa-in-dubai" rel="noopener">Optimal, 2026</a>). Give outdoor works their own drawings, approval and place in the programme.</li>
</ul>
<h2>Where Dubai Hills projects go wrong</h2>
<ul>
<li><strong>Scope creep.</strong> A kitchen becomes the ground floor, which becomes the whole house. Decide scope and budget together, and record every later change with its cost and time.</li>
<li><strong>Quotes that are not comparable.</strong> One contractor allows for new air conditioning, another assumes the old system stays. On the contractor's side, we learned that a low price built on assumptions is usually recovered later in variations. Our guide to <a href="/insights/how-to-choose-a-villa-contractor-dubai/">choosing a villa contractor</a> shows how to compare quotes like-for-like.</li>
<li><strong>Designing before the guidelines are read.</strong> A garden room or roof terrace drawn in detail and then refused is wasted fees and months.</li>
<li><strong>Treating a plot like a renovation.</strong> A house on an empty plot needs a full design team, a ground investigation and a programme measured in years, not months.</li>
</ul>
<p>Our article on <a href="/insights/villa-renovation-mistakes-dubai/">villa renovation mistakes in Dubai</a> covers these from the builder's side.</p>
<h2>How we help in Dubai Hills Estate</h2>
<p>For plot builds, we represent you from the first budget to the end of the defects period, alongside the registered consultant and the contractor you appoint. For shell-and-core villas and renovations, we establish what you are starting from, set a written scope and budget, help you compare contractor quotes like-for-like and choose, track the Emaar and authority approvals against the programme, observe and record progress on site, and review every payment application and variation before you pay. You appoint the consultant and contractor and pay them directly; we review and recommend.</p>""",
  "faqs": [
   ("Can I build my own villa in Dubai Hills Estate?", "Yes, on plots released for private villas. Emaar said in 2016 that investors could buy land plots in Dubai Hills Estate and design villas of their choice. The house is reviewed against the plot's design guidelines first, then needs a building permit from Dubai Municipality, Trakhees or the Dubai Development Authority, depending on where your plot sits."),
   ("Do I need Emaar's approval to renovate or extend my Dubai Hills villa?", "For alterations, expect to. In Emaar communities owners apply for a home modification NOC through Emaar Community Management's portal, and contractors need a community entry permit. Extensions and external changes also need an authority permit. Check the guidelines for your sub-community before design starts."),
   ("How much does a Dubai Hills villa renovation cost?", "Property Finder's September 2025 guide gives AED 250,000 to 400,000 for a three-bedroom townhouse, with Maple as an example, and AED 900,000 to 1,400,000 for a five-bedroom villa, with Sidra as an example. Design, approvals and contingency are extra. Our <a href=\"/tools/villa-build-cost-calculator/\">cost calculator</a> gives an indicative range for your own villa."),
   ("What should I check before fitting out a shell-and-core villa?", "Exactly what was delivered and tested, which warranties came with it, and the as-built drawings. Then make sure your fit-out design and the existing structure and services work together before a fit-out price is agreed. The boundary between the developer's work and your contractor's is where disputes about defects start."),
   ("How long does it take to build a villa on a Dubai Hills plot?", "Engel & Völkers says most villas take 12 to 24 months from approval to completion. Design and the developer and authority approvals come first, so plan the whole programme from the brief. Our guide to <a href=\"/insights/how-long-to-build-a-villa-dubai/\">how long it takes to build a villa in Dubai</a> sets out each stage."),
  ],
  "sources": [
   ("Khaleej Times: Meraas in JV with Emaar (June 2013)", "https://www.khaleejtimes.com/business/meraas-in-jv-with-emaar"),
   ("Emaar press release via Zawya: Dubai Hills Estate, a smart green city comes to life (March 2016)", "https://www.zawya.com/en/press-release/dubai-hills-estate-a-smart-green-city-comes-to-life-nxottlao"),
   ("Invest-Gate: Emaar launches second phase of Sidra villas (December 2016)", "https://invest-gate.me/news/emaar-launches-second-phase-of-sidra-villas"),
   ("Emaar Community Management: new home modification guidelines", "https://www.ecm.ae/en/news/new-home-modification-guidelines"),
   ("Property Finder: villa renovation in Dubai (September 2025)", "https://www.propertyfinder.ae/blog/villa-renovation-dubai/"),
   ("Engel & Völkers: construction cost in Dubai (December 2025)", "https://www.engelvoelkers.com/ae/en/resources/construction-cost-dubai"),
   ("Optimal Engineering Consultants: cost to build a villa in Dubai (2026)", "https://www.optimal.ae/blog/cost-to-build-a-villa-in-dubai"),
   ("Dubai Municipality: Dubai launches single window for building permits", "https://www.dm.gov.ae/dubai-launches-single-window-for-building-permits/"),
  ],
  "services": ["villa-renovation-project-management", "villa-construction-project-management", "consultant-and-contractor-selection"],
 },
 {
  "slug": "al-barari",
  "name": "Al Barari",
  "city": "Dubai",
  "developer": "Al Barari",
  "tag": "Landscape-led renovations and plot builds",
  "title": "Al Barari Villa Renovation & Project Management",
  "description": "Renovating a villa or building on a plot in Al Barari? Approvals, typical villa stock, garden-led detailing and client-side project management.",
  "h1": "Al Barari: homes that sit inside the landscape",
  "lede": "A low-density community in Dubailand where the gardens came first. Large villas, big plots and mature planting make the landscape as much a part of the project as the house.",
  "image": "quay-house-03",
  "body": """<p>This page sets out what is particular to Al Barari. It is one example of where we work, not a limit: we cover every community in Dubai and Abu Dhabi.</p>
<h2>What makes Al Barari different</h2>
<p>Al Barari was planned around its planting. In 2012 The National reported the whole development at 14.2 million sq ft, with about 80 per cent of the first phase given over to greenery, around four million plants and 189 villas in that phase (<a href="https://www.thenationalnews.com/lifestyle/home/dubai-s-eco-conscious-al-barari-development-bucks-housing-trends-1.359832" rel="noopener">The National, 2012</a>). Bayut's current area guide gives different figures, about 18 million sq ft with around 60 per cent green space, which reflects later phases such as The Nest and the Seventh Heaven and Ashjar apartments (<a href="https://www.bayut.com/area-guides/al-barari" rel="noopener">Bayut</a>). Whichever figure you take, the gardens dominate, and the community sits in Dubailand off Sheikh Mohammed Bin Zayed Road.</p>
<p>Three things follow for a building project. The plots are large and the houses are big, so services, glazing and outdoor works are a bigger share of the budget than in a typical villa. Mature planting around and between plots has to be protected while you build. And the house is designed to open onto the garden, so the junctions between inside and outside carry more risk than usual.</p>
<h2>Typical villa stock</h2>
<ul>
<li><strong>The Residences.</strong> The original 189 villas. Bayut lists the Acacia and Bromellia types as six-bedroom houses from about 13,858 sq ft of living space, and Camellia and Dahlia as five-bedroom houses of about 12,713 sq ft.</li>
<li><strong>The Reserve.</strong> In 2013 The National described 28 six-bedroom villas on plots of 30,000 to 75,000 sq ft (<a href="https://www.thenationalnews.com/business/the-reserve-homes-in-dubai-s-wilderness-1.658951" rel="noopener">The National, 2013</a>).</li>
<li><strong>The Nest.</strong> Bayut lists 55 four-bedroom villas on plots of about 9,000 to 15,000 sq ft.</li>
<li><strong>Plots.</strong> Residential plots are offered for sale on Fountain Drive and elsewhere in the community, for owners who want to build their own house.</li>
</ul>
<p>The earliest villas are now well over a decade old. That says nothing certain about any one house, but it tells you where to look before agreeing a price: roofs and terraces, pool plant and pipework, the air conditioning and controls, irrigation and garden drainage, and the large sliding doors and their thresholds.</p>
<h2>Renovate, or build on a plot?</h2>
<p>Most owners of existing villas here are renewing a large house: new kitchens, bathrooms and finishes, services replacement, and garden, pool and outdoor-room remodels. On houses of this size, the services and the envelope can cost more than the interiors, so test them first. A condition survey and a few targeted openings in roofs, wet rooms and ceiling voids turn a contractor's allowance into a price.</p>
<p>An owner with a plot is starting a full new build: brief, design, approvals, tender and construction. The work is the same as on any Dubai plot, with more weight on landscape and on keeping the site tidy within a planted community. Our <a href="/tools/villa-build-cost-calculator/">villa build and renovation cost calculator</a> gives indicative ranges with every source listed, and our <a href="/insights/renovate-or-rebuild-villa-dubai/">renovate or rebuild guide</a> helps when an older house might be better replaced.</p>
<h2>The approval route</h2>
<p>As in other Dubai master communities, the master developer's no-objection certificate comes before the authority permit, and the authority depends on where the plot sits. Ask the community's management for its current design guidelines and modification process before design work goes far, and confirm in writing which authority your consultant will submit to. External changes, <a href="/insights/villa-extension-dubai/">extensions</a>, pools, pergolas and landscape works are the items most likely to need review. Your registered consultant or licensed contractor makes the applications; we review the submissions with you and keep the programme honest about how long they take.</p>
<h2>What to plan for</h2>
<ul>
<li><strong>Landscape as a package.</strong> Design and budget the landscape from the start, not as a provisional sum for the end. On a garden-led house it is a major part of the cost.</li>
<li><strong>Protecting what is there.</strong> Mature trees, planting and neighbouring gardens need protecting during the works. That affects access, storage, deliveries and cost, so put it in the tender.</li>
<li><strong>Indoor-outdoor detailing.</strong> Level thresholds, large sliding glass and covered terraces look effortless and are unforgiving if detailed poorly. Water and heat get in through the junctions.</li>
<li><strong>Irrigation and drainage.</strong> Garden levels, irrigation runs and storm drainage need designing with the house, so water is kept away from the building.</li>
</ul>
<h2>How we help in Al Barari</h2>
<p>Several of the houses in our founder's UK portfolio were built into wooded and landscaped sites, with green roofs, timber decks and structures designed to sit quietly in their setting. We bring the same attention to the junction between house and garden. We sit on your side of the table from brief to the end of the defects period: an early condition review or plot appraisal, a clear scope and budget, a like-for-like comparison of contractor quotes, the approvals tracked alongside the works, regular site visits to observe and record progress, and a properly run handover. You appoint the consultant and contractor and pay them directly; we review and recommend.</p>""",
  "faqs": [
   ("Do Al Barari projects need developer approval?", "Expect the master developer's no-objection certificate before any authority permit for external changes, extensions, pools and landscape works. Ask the community's management for its current guidelines and process, and confirm in writing which authority your consultant will submit to."),
   ("What villas are there in Al Barari?", "Bayut lists The Residences, 189 villas of five and six bedrooms, and The Nest, 55 four-bedroom villas. The National described The Reserve in 2013 as 28 six-bedroom villas on plots of 30,000 to 75,000 sq ft. Residential plots are also offered for owners who want to build."),
   ("How should I budget for landscaping in Al Barari?", "As its own package from the start. Published guides put landscaping at roughly AED 100 to 500 per sq ft of garden, and garden-led houses here tend towards the upper end. Our cost calculator gives an indicative range for the house itself."),
   ("What should I check before buying an older Al Barari villa?", "Roofs and terraces, pool plant and pipework, the air conditioning and controls, irrigation and garden drainage, the large sliding doors and their thresholds, and whether every alteration has the approvals behind it. Our <a href=\"/insights/survey-older-villa-before-buying-dubai/\">guide to surveying an older villa before you buy</a> sets out the steps."),
   ("Can I build my own villa on a plot in Al Barari?", "Yes, plots are offered for sale. A plot build runs through brief, design, the master developer's approval, the authority permit, tender and construction. Check the plot's design guidelines and permitted area before you buy."),
   ("Do you only work in Al Barari and the other communities listed?", "No. We cover every community in Dubai and Abu Dhabi. The area pages are examples of what is particular to each place."),
  ],
  "sources": [
   ("The National: Dubai's eco-conscious Al Barari development (June 2012)", "https://www.thenationalnews.com/lifestyle/home/dubai-s-eco-conscious-al-barari-development-bucks-housing-trends-1.359832"),
   ("The National: The Reserve homes in Dubai's wilderness (March 2013)", "https://www.thenationalnews.com/business/the-reserve-homes-in-dubai-s-wilderness-1.658951"),
   ("Bayut: Al Barari area guide", "https://www.bayut.com/area-guides/al-barari"),
   ("Property Finder: land for sale in Al Barari, Fountain Drive", "https://www.propertyfinder.ae/en/plp/buy/land-for-sale-dubai-al-barari-fountain-drive-65577890.html"),
  ],
  "services": ["villa-renovation-project-management", "villa-construction-project-management", "design-and-approvals"],
 },
 {
  "slug": "dubai-islands",
  "name": "Dubai Islands",
  "city": "Dubai",
  "developer": "Nakheel",
  "tag": "New villa plot releases",
  "title": "Dubai Islands Villa Plots & Project Management",
  "description": "Buying or building on a Dubai Islands villa plot? Plot review, realistic build budgets and client-side project management to handover.",
  "h1": "Dubai Islands: building on a new plot",
  "lede": "New plot releases are selling quickly. The decisions that decide whether a plot is a good purchase are rarely the ones in the brochure.",
  "image": "saqqara-03",
  "body": """<p>This page sets out what is particular to Dubai Islands. It is one example of where we work, not a limit: we cover every community in Dubai and Abu Dhabi.</p>
<h2>What makes Dubai Islands different</h2>
<p>Dubai Islands, formerly Deira Islands, is a Nakheel master plan of five islands covering 17 square kilometres off Dubai's northern coastline, with more than 20 kilometres of beaches and about two square kilometres of parks and open space (<a href="https://www.nakheel.com/media-centre/press-release/news-detail/2022/08/21/nakheel-unveils-master-plan-vision-for-dubai-islands" rel="noopener">Nakheel, August 2022</a>). Here, villa plots are being created on new islands rather than released inside an established community.</p>
<p>That makes it the opposite of the Palm or Jumeirah Islands. There is no twenty-year-old house to survey and no approval history to unpick. Instead, almost everything an owner relies on is still in the future: the roads and utilities that will reach the plot, the neighbours who will build on either side, and in some cases the final version of the rules the house must meet. There are also few completed private villas here yet to benchmark against, so evidence on actual build costs and timelines is thin. The questions that decide whether a plot is a good purchase are rarely the ones in the brochure.</p>
<h2>Developer-built homes and private plots</h2>
<p>Not every buyer here is building their own house. Nakheel's first villa sales on Dubai Islands, reported by Gulf News in February 2024, were off-plan townhouses and waterfront villas, with 20% of the price due on handover (<a href="https://gulfnews.com/business/property/nakheel-owned-dubai-islands-launches-its-first-villa-sales---and-buyer-rush-is-on-1.1708486333060" rel="noopener">Gulf News, 2024</a>). That launch, Bay Villas on Dubai Islands B, comprised waterfront villas, garden villas, semi-detached residences and townhouses (<a href="https://www.nakheel.com/media-centre/press-release/news-detail/2024/02/21/nakheel-announces-launch-of-bay-villas-on-dubai-islands-b" rel="noopener">Nakheel, February 2024</a>), and in August 2025 Nakheel awarded an AED 2.6 billion contract to build its 636 homes (<a href="https://mediaoffice.ae/en/news/2025/august/18-08/nakheel-awards-new-over-aed-2-billion-contract-to-develop" rel="noopener">Dubai Media Office, 2025</a>). For owners of developer-built homes, the handover inspection and the first year in the house matter more than design guidelines, and any later alterations go through Nakheel's NOC process before an authority permit. Our <a href="/insights/villa-snagging-checklist-dubai/">villa snagging checklist</a> shows what to check at handover.</p>
<p>Private plots are the other half of the market. In October 2026 Nakheel launched Bay Estate, a gated waterfront community of about 360 three- and four-bedroom homes alongside a selection of beachfront and waterfront plots, in a master plan of 653,709 square metres with 2.4 kilometres of beachfront and 6.5 kilometres of waterfront (<a href="https://tradearabia.com/News/487481/Nakheel-unveils-Bay-Estate-new-gated-community-at-Dubai-Islands" rel="noopener">TradeArabia, October 2026</a>). A plot buyer appoints their own designer, registered consultant and contractor, and carries every design, cost and programme decision that a developer would otherwise make.</p>
<h2>New build versus buying a developer home</h2>
<p>A finished developer villa gives you a known house and a handover date in your contract. A plot gives you the house you want, at the price of time and risk. Engel &amp; Völkers says most villas take 12 to 24 months from approval to completion and puts luxury construction at AED 900 to 1,400 per sq ft, before land, design, approvals and interiors (<a href="https://www.engelvoelkers.com/ae/en/resources/construction-cost-dubai" rel="noopener">Engel &amp; Völkers, December 2025</a>). Optimal Engineering Consultants puts permit issuance for straightforward villa projects at four to eight weeks from complete drawings, with construction typically 12 to 18 months (<a href="https://www.optimal.ae/blog/cost-to-build-a-villa-in-dubai" rel="noopener">Optimal, 2026</a>). Design and the developer's review come before any of that.</p>
<p>The comparison only works with every cost on the table: plot, registration, design, approvals, construction, a basement if you want one, pool and landscaping, interiors, contingency and VAT. Our <a href="/tools/villa-build-cost-calculator/">villa build cost calculator</a> gives a sourced first range for the house, and our guide to <a href="/insights/buying-a-villa-plot-in-dubai-checks/">checks before buying a villa plot</a> covers the rest.</p>
<h2>The approval route: Nakheel first</h2>
<p>Dubai Islands is a Nakheel community, so the master developer comes first. On a plot, the house is designed to the development controls for that plot (coverage, height, setbacks and materials) and reviewed by Nakheel before your registered consultant applies for the building permit from Dubai Municipality, Trakhees or the Dubai Development Authority, depending on where your plot sits. Allow for at least one round of Nakheel comments in the programme. For later changes to a completed home, Nakheel's guidance is that an NOC from its Urban Planning team is needed before any alteration, and before a contractor starts it requires a security deposit, a Site Access Permit and a PVC site fence (<a href="https://www.nakheel.com/en/contact-us" rel="noopener">Nakheel customer FAQs</a>). Our guide to the <a href="/insights/nakheel-noc-villa-renovation/">Nakheel NOC</a> sets out that sequence. Your appointed consultant or licensed contractor prepares and submits each application; we track them and keep the programme realistic.</p>
<h2>What to investigate on a new island plot</h2>
<p>A new plot has no history, but it does have risks. None of the points below is a finding about any plot; they are questions to answer before you commit.</p>
<ul>
<li><strong>The ground.</strong> These islands are reclaimed land by the sea. A ground investigation tells your engineers what the foundations and any basement must deal with, including groundwater, and a basement brings dewatering and waterproofing costs of its own.</li>
<li><strong>Salt, wind and sun.</strong> Coastal plots need façade, metalwork and glazing specified for the exposure from the start, not upgraded later.</li>
<li><strong>Services and access.</strong> When roads, water, power and drainage will reach your plot, and on what terms. A house finished before its connections is a house you cannot live in.</li>
<li><strong>The rules in force.</strong> Whether the development controls you were given are final or draft, and what happens if they change.</li>
<li><strong>Neighbours.</strong> On a new island most neighbouring plots will be under construction before, during and after yours, which affects access, deliveries and protection of your finished work.</li>
</ul>
<h2>Before you buy</h2>
<ul>
<li><strong>Design guidelines.</strong> Coverage, height, setbacks and material rules decide the house you can actually build.</li>
<li><strong>Build-by deadlines.</strong> Check the sale terms for any obligation to start or complete construction, and what happens if you don't. Take advice from a UAE-qualified lawyer.</li>
<li><strong>Total cost.</strong> Plot price plus design, approvals, construction, interiors and landscaping. Our <a href="/services/plot-due-diligence/">plot review</a> sets this out before you commit.</li>
<li><strong>Infrastructure timing.</strong> Roads, utilities and neighbouring construction will affect your programme.</li>
</ul>
<p>To see how these questions play out on one plot, read our <a href="/case-studies/island-e-waterfront-villa/">Island E worked project example</a>. It is a hypothetical illustration of our method, with assumed figures and invented events, not a completed project.</p>
<h2>How we help on Dubai Islands</h2>
<p>We review plots before purchase, then represent owners from the brief to the end of the defects period, alongside the registered consultant and contractor you appoint. On a new island, a realistic programme that matches infrastructure delivery is as important as the design itself. For owners of developer-built homes, we cover handover as one stage of a wider appointment, for example alongside upgrade work.</p>""",
  "faqs": [
   ("Who is the master developer of Dubai Islands?", "Nakheel. Its 2022 master plan describes five islands over 17 square kilometres, formerly known as Deira Islands. Building work is reviewed against Nakheel's guidelines before the authority permit."),
   ("Can I build my own villa on Dubai Islands?", "Yes, on a plot sold for a private villa. Nakheel's Bay Estate launch in October 2026 included beachfront and waterfront plots alongside developer-built homes. The house must meet the plot's development controls and Nakheel's review before a building permit from Dubai Municipality, Trakhees or the Dubai Development Authority, depending on where your plot sits."),
   ("Are there deadlines to build on Dubai Islands plots?", "Plot sale terms can include obligations about when building must start or finish. Check your contract carefully and take advice from a UAE-qualified lawyer."),
   ("How long does it take to build a villa on a Dubai Islands plot?", "Engel & Völkers says most villas take 12 to 24 months from approval to completion, and design and approvals come first. On a new island, the date services reach your plot can matter as much as the build itself. See <a href=\"/insights/how-long-to-build-a-villa-dubai/\">how long it takes to build a villa in Dubai</a>."),
   ("Is your Island E example a real project?", "No. It is a hypothetical worked example of how we would manage a waterfront villa on Island E, with assumed figures and invented events. It shows our method, not a completed project or a result."),
  ],
  "sources": [
   ("Nakheel: Nakheel unveils master plan vision for Dubai Islands (August 2022)", "https://www.nakheel.com/media-centre/press-release/news-detail/2022/08/21/nakheel-unveils-master-plan-vision-for-dubai-islands"),
   ("Gulf News: Nakheel-owned Dubai Islands launches its first villa sales (February 2024)", "https://gulfnews.com/business/property/nakheel-owned-dubai-islands-launches-its-first-villa-sales---and-buyer-rush-is-on-1.1708486333060"),
   ("Nakheel: Nakheel announces launch of Bay Villas on Dubai Islands B (February 2024)", "https://www.nakheel.com/media-centre/press-release/news-detail/2024/02/21/nakheel-announces-launch-of-bay-villas-on-dubai-islands-b"),
   ("Dubai Media Office: Nakheel awards new AED 2.6 billion contract (August 2025)", "https://mediaoffice.ae/en/news/2025/august/18-08/nakheel-awards-new-over-aed-2-billion-contract-to-develop"),
   ("TradeArabia: Nakheel unveils Bay Estate, new gated community at Dubai Islands (October 2026)", "https://tradearabia.com/News/487481/Nakheel-unveils-Bay-Estate-new-gated-community-at-Dubai-Islands"),
   ("Nakheel: customer FAQs (NOCs and contractor requirements)", "https://www.nakheel.com/en/contact-us"),
   ("Engel & Völkers: construction cost in Dubai (December 2025)", "https://www.engelvoelkers.com/ae/en/resources/construction-cost-dubai"),
   ("Optimal Engineering Consultants: cost to build a villa in Dubai (2026)", "https://www.optimal.ae/blog/cost-to-build-a-villa-in-dubai"),
  ],
  "services": ["plot-due-diligence", "villa-construction-project-management", "development-advisory"],
  "owner_service": ISLAND_E_OWNERS,
 },
 {
  "slug": "palm-jebel-ali",
  "name": "Palm Jebel Ali and Jebel Ali Village",
  "city": "Dubai",
  "developer": "Nakheel",
  "tag": "New developer villas: handover and upgrades",
  "title": "Palm Jebel Ali Villa Handover & Upgrades | Eastbridge",
  "description": "Taking over a Palm Jebel Ali or Jebel Ali Village villa? What phased handover means, what to check, and how to plan upgrades with Nakheel's approval.",
  "h1": "Palm Jebel Ali and Jebel Ali Village",
  "lede": "Two Nakheel communities being handed over now: a new island of large beachfront villas, and a rebuilt hillside village of family homes.",
  "image": "the-lookout-02",
  "body": """<p>This page sets out what is particular to Palm Jebel Ali and Jebel Ali Village. It is one example of where we work, not a limit: we cover every community in Dubai and Abu Dhabi.</p>
<h2>What makes these two communities different</h2>
<p>Almost every villa here is new and built by the developer. That changes the owner's job. On an older community the questions are about condition and renovation. Here they are about what you are handed, what surrounds it while the rest is finished, and what you may change afterwards.</p>
<p>Palm Jebel Ali is very large. When Nakheel released the first villas in September 2023, Khaleej Times reported the island at 13.4 sq km, about twice the size of Palm Jumeirah, with seven islands and 16 fronds planned (<a href="https://www.khaleejtimes.com/business/property/dubai-first-villas-for-sale-announced-on-new-palm-jebel-ali-island" rel="noopener">Khaleej Times, 2023</a>). Jebel Ali Village is an inland, 80-hectare gated community that Nakheel launched in November 2021 on the site of the original village (<a href="https://www.mediaoffice.ae/en/news/2021/november/02-11/nakheel-reimagines-jebel-ali-village" rel="noopener">Dubai Media Office, 2021</a>).</p>
<h2>Typical villa stock</h2>
<ul>
<li><strong>Palm Jebel Ali, Beach Collection.</strong> Five- and six-bedroom beachfront villas of roughly 7,500 to 8,500 sq ft.</li>
<li><strong>Palm Jebel Ali, Coral Collection.</strong> Six- and seven-bedroom villas of roughly 11,500 to 12,500 sq ft. Nakheel's August 2026 release of 44 villas on Frond F offered ten architectural designs across the two collections (<a href="https://www.nakheel.com/en/media-centre/press-releases/news-detail/2026/08/20/nakheel-unveils-limited-collection-of-44-beachfront-villas-on-palm-jebel-ali-s-frond-f" rel="noopener">Nakheel, August 2026</a>).</li>
<li><strong>Jebel Ali Village.</strong> Four- and five-bedroom villas and townhouses. The National reported average villa plots of 641 sq m for four bedrooms and 706 sq m for five, and townhouses of 268 to 315 sq m (<a href="https://thenationalnews.com/business/property/2026/08/17/nakheel-starts-handover-of-892-homes-at-redeveloped-jebel-ali-village" rel="noopener">The National, August 2026</a>).</li>
</ul>
<p>These are large houses with a lot of glass, long spans and pools close to the sea. On houses like that, the expensive problems are rarely in the finishes you can see. They are in waterproofing, drainage falls, glazing seals, air conditioning and pool plant.</p>
<h2>A phased opening, not one handover date</h2>
<p>In June 2026 Nakheel said the first homes would be handed over by the end of the year, and that Palm Jebel Ali "will not open on a single handover date, with the island set to come to life in phases" (<a href="https://www.nakheel.com/media-centre/press-release/news-detail/2026/06/16/dubai-s-palm-jebel-ali-villas-head-for-first-handovers-this-year" rel="noopener">Nakheel, June 2026</a>). In August it said a phased handover of the first villas would begin in late 2026 and continue through 2027, with villa construction under way on all 12 residential fronds: 728 villas on Fronds K to P in finishing, and 544 on Fronds A to F at structure and services stage.</p>
<p>For an owner that has practical consequences:</p>
<ul>
<li><strong>Your villa may be ready before its surroundings.</strong> Roads, landscaping, utilities and neighbouring villas can still be under construction, so expect site traffic, dust and restricted access for a period.</li>
<li><strong>Your date is your own.</strong> The date that binds is the one in your sale and purchase agreement and Nakheel's notices to you, not a headline.</li>
<li><strong>Upgrades need access.</strong> If you plan work after handover, ask early how contractors reach your frond while the island is still a construction site.</li>
</ul>
<p>At Jebel Ali Village, Nakheel began handing over 892 homes in August 2026 (<a href="https://www.nakheel.com/media-centre/press-release/news-detail/2026/08/17/nakheel-begins-handover-of-892-homes-at-jebel-ali-village" rel="noopener">Nakheel, August 2026</a>). The same advice applies on a smaller scale.</p>
<h2>What to check at handover</h2>
<p>From the builder's side, handover is the day the contractor wants a signature and the owner wants to move in. That is exactly when defects get waved through. Before you sign:</p>
<ol>
<li>Check the villa against your sale and purchase agreement and its specification, room by room.</li>
<li>Test under load: run every air conditioning unit, fill every bath, flood-test terraces and showers, run the pool plant.</li>
<li>Look hardest at the coast-facing side: glazing seals, external metalwork, balcony drainage and anything that will meet salt air.</li>
<li>Collect the documents: warranties, as-built drawings, operating manuals and test certificates.</li>
<li>Record every defect in writing with dated photographs, and report it inside the defects period your contract sets.</li>
</ol>
<p>Our guide to <a href="/insights/snagging-developer-villa-handover/">snagging a developer villa before you accept it</a> and the free <a href="/guides/villa-snagging-checklist/">snagging checklist</a> set this out in full. The <a href="/insights/defects-liability-period-uae/">defects liability period</a> guide explains what to test in the first year.</p>
<h2>Upgrading a new villa: order matters</h2>
<p>Many owners plan changes before they move in: a different kitchen, a pool enclosure, a pergola, smart home systems, landscaping. Three points decide whether that goes well.</p>
<ul>
<li><strong>Finish the defects first, or record them.</strong> If your contractor alters something before a defect is logged, the developer may say the fault is yours. Get the defects list agreed in writing before work starts, and read what your agreement says about alterations during the defects period.</li>
<li><strong>Approval comes before work.</strong> Nakheel reviews alterations against its guidelines before any authority permit. Our guide to the <a href="/insights/nakheel-noc-villa-renovation/">Nakheel NOC</a> explains the route.</li>
<li><strong>Price it properly.</strong> Our <a href="/tools/villa-build-cost-calculator/">build and renovation cost calculator</a> gives a first range for upgrade work, which you can then test against quotes.</li>
</ul>
<h2>Plots and custom builds</h2>
<p>Nakheel's releases for both communities describe finished villas and townhouses, not land for owners to build on. Plots on the fronds are sometimes advertised on the resale market. If you are offered one, confirm with Nakheel in writing what may be built, by when and under which guidelines before you pay a deposit; our <a href="/services/plot-due-diligence/">plot review</a> covers those checks.</p>
<h2>Approvals</h2>
<p>Both are Nakheel communities. Work is reviewed against Nakheel's guidelines first, then permitted by the relevant authority for your plot; our guide to <a href="/insights/which-dubai-authority-covers-my-villa/">which Dubai authority covers your villa</a> explains how to confirm it. Your registered consultant or licensed contractor prepares the submissions. We track them and keep the programme realistic.</p>
<h2>How we help</h2>
<p>We are on the owner's side only. For new villas, <a href="/services/snagging-and-handover/">handover and the defects period</a> are one stage of our wider service, usually alongside customisation or upgrade work: we check what you receive against what you paid for, agree the defects list, then help you scope, price and manage the upgrades with the right approvals in place. You appoint the consultant and contractor; we represent you alongside them.</p>""",
  "faqs": [
   ("When will Palm Jebel Ali villas be handed over?", "Nakheel said in June 2026 that the island will open in phases rather than on one date, with the first homes due by the end of 2026, and in August 2026 that the phased handover would continue through 2027. Your own date is the one in your sale and purchase agreement and Nakheel's notices."),
   ("Can you help with handover of my new Palm Jebel Ali villa?", "Yes, as one stage of a wider appointment, for example where we also represent you through customisation or upgrade work. That covers checking the villa against the contract and specification, commissioning and documents, and following defects through the defects period. We do not offer stand-alone snag reports or a snagging-only fee. For a first pass on a developer villa, our free <a href=\"/guides/villa-snagging-checklist/\">snagging checklist</a> will help."),
   ("Can I change my Palm Jebel Ali villa after handover?", "Usually, with approval. Nakheel reviews alterations against its community guidelines, and structural or services changes also need a permit from the relevant authority through a registered consultant. Read your sale and purchase agreement first: it may restrict alterations, and changes made before defects are recorded can weaken a later defects claim."),
   ("How big are Palm Jebel Ali villas?", "Nakheel's August 2026 release describes Beach Collection villas with five or six bedrooms at roughly 7,500 to 8,500 sq ft, and Coral Collection villas with six or seven bedrooms at roughly 11,500 to 12,500 sq ft."),
   ("What is being handed over at Jebel Ali Village?", "Nakheel began handing over 892 homes in August 2026. The National reported them as four- and five-bedroom villas and townhouses in an 80-hectare community, built on the site of the original village, whose 290 homes were demolished in 2022."),
   ("Can I build my own villa on Palm Jebel Ali or in Jebel Ali Village?", "Nakheel's published releases describe developer-built homes, not plots for owners to build on. If you are offered a plot on the resale market, confirm with Nakheel in writing what may be built and by when before you commit."),
  ],
  "sources": [
   ("Nakheel: Palm Jebel Ali villas head for first handovers this year (16 June 2026)", "https://www.nakheel.com/media-centre/press-release/news-detail/2026/06/16/dubai-s-palm-jebel-ali-villas-head-for-first-handovers-this-year"),
   ("Nakheel: limited collection of 44 beachfront villas on Palm Jebel Ali's Frond F (20 August 2026)", "https://www.nakheel.com/en/media-centre/press-releases/news-detail/2026/08/20/nakheel-unveils-limited-collection-of-44-beachfront-villas-on-palm-jebel-ali-s-frond-f"),
   ("Nakheel: handover of 892 homes begins at Jebel Ali Village (17 August 2026)", "https://www.nakheel.com/media-centre/press-release/news-detail/2026/08/17/nakheel-begins-handover-of-892-homes-at-jebel-ali-village"),
   ("The National: Nakheel starts handover of 892 homes at redeveloped Jebel Ali Village (17 August 2026)", "https://thenationalnews.com/business/property/2026/08/17/nakheel-starts-handover-of-892-homes-at-redeveloped-jebel-ali-village"),
   ("Khaleej Times: first villas for sale announced on new Palm Jebel Ali island (18 September 2023)", "https://www.khaleejtimes.com/business/property/dubai-first-villas-for-sale-announced-on-new-palm-jebel-ali-island"),
   ("Dubai Media Office: Nakheel reimagines Jebel Ali Village (2 November 2021)", "https://www.mediaoffice.ae/en/news/2021/november/02-11/nakheel-reimagines-jebel-ali-village"),
  ],
  "services": ["snagging-and-handover", "plot-due-diligence", "villa-construction-project-management"],
 },
 {
  "slug": "saadiyat",
  "name": "Saadiyat Island",
  "city": "Abu Dhabi",
  "developer": "Aldar",
  "tag": "Plot builds in Abu Dhabi's cultural district",
  "title": "Saadiyat Island Villa Project Management | Eastbridge",
  "description": "Building a villa on a Saadiyat Island plot in Abu Dhabi? Plot review and independent owner\'s representation from design to handover.",
  "h1": "Saadiyat Island: building in Abu Dhabi",
  "lede": "Beaches, the cultural district and Aldar plot communities. Building in Abu Dhabi follows a different rulebook from Dubai, and that matters from day one.",
  "image": "sea-glass-house-03",
  "body": """<h2>Abu Dhabi is not Dubai</h2>
<p>Owners who have built or renovated in Dubai sometimes assume the process is the same in Abu Dhabi. It isn't. Abu Dhabi permits are issued by the municipality through the TAMM platform under the Department of Municipalities and Transport, with their own private villa regulations, which were amended in 2025. Plot communities such as those on Saadiyat also have Aldar's design guidelines to satisfy first.</p>
<p>Our guide to <a href="/insights/abu-dhabi-villa-permit-tamm/">villa permits in Abu Dhabi</a> sets out the TAMM and municipality route step by step, and how it differs from Dubai. For work on an existing villa, our guide to <a href="/insights/villa-renovation-abu-dhabi/">renovating a villa in Abu Dhabi</a> explains the minor works route and when a full permit applies.</p>
<h2>What to plan for</h2>
<ul>
<li><strong>Two layers of approval.</strong> Aldar's design review, then the municipal permit through your consultant.</li>
<li><strong>Coastal conditions.</strong> Beachfront and near-beach plots need careful thought about groundwater, corrosion, wind and glare.</li>
<li><strong>A realistic programme.</strong> New plot communities build out over years. Neighbouring construction, access and utility connections affect your timeline.</li>
</ul>
<h2>Taking over a developer-built villa</h2>
<p>Not every Saadiyat owner is building on a plot. Aldar's Saadiyat Lagoons, launched in October 2022 with four- to six-bedroom villas, was reported by Gulf News at launch to have handovers expected from the second quarter of 2026. For an owner taking a villa from the developer, the handover inspection and the defects period that follows decide more about the house than any finish selection. Before you sign the handover documents, check the villa against your sale and purchase agreement and its specification, and make sure the warranties, as-built drawings and operating manuals are actually handed over. Then test what can only be tested in use: water on terraces, roofs and wet rooms, air conditioning under summer load, and drainage after the first heavy rain. Report every defect in writing, with photographs and dates, inside the defects period your contract sets, and keep the developer's acknowledgements. Longer-term structural defects are a separate question: the UAE Civil Code (Federal Decree-Law No. 25 of 2025) makes the contractor and the designing engineer jointly liable for ten years from delivery, and how that reaches you as a buyer depends on your contract, so take advice from a UAE-qualified lawyer. Handover is one stage of our wider service rather than a stand-alone snag report; our <a href="/insights/villa-snagging-checklist-dubai/">villa snagging checklist</a> shows what we look for.</p>
<h2>How we help</h2>
<p>We review plots before purchase, then represent owners through design, approvals coordination, contractor selection, construction and handover. We work alongside an Abu Dhabi-registered consultant of record appointed by you.</p>""",
  "faqs": [
   ("Who issues building permits in Abu Dhabi?", "The municipality, through the TAMM platform, under rules set by the Department of Municipalities and Transport. Master developer design approval comes first in plot communities."),
   ("Do you work in Abu Dhabi as well as Dubai?", "Yes. We represent owners in both, always alongside a locally registered consultant of record."),
  ],
  "sources": [
   ("Gulf News: Aldar launches Saadiyat Lagoons (October 2022)", "https://gulfnews.com/amp/gulfnews/business/property/abu-dhabis-aldar-launches-saadiyat-lagoons-starting-from-dh61m-1.91475551"),
   ("Department of Municipalities and Transport: amendments to private villa regulations", "https://www.dmt.gov.ae/en/Media-Centre/News/Department-of-Municipalities-and-Transport-Announces-Amendments-to-Private-Villas-Regulations"),
   ("Mayer Brown: examining the new UAE Civil Code, muqawala contracts (June 2026)", "https://www.mayerbrown.com/en/insights/publications/2026/06/examining-the-new-uae-civil-code-part-2-muqawala-contracts"),
  ],
  "services": ["plot-due-diligence", "owners-representative", "villa-construction-project-management"],
 },
 {
  "slug": "hudayriyat",
  "name": "Hudayriyat Island",
  "city": "Abu Dhabi",
  "developer": "Modon",
  "tag": "New residential plots in Abu Dhabi",
  "title": "Hudayriyat Villa Plots & Project Management | Eastbridge",
  "description": "Bought or considering a Hudayriyat Island villa plot? Plot review, realistic build budgets and independent client-side project management from design to handover.",
  "h1": "Hudayriyat Island: from plot to villa",
  "lede": "Modon's residential plot releases on Hudayriyat have brought a large new supply of villa plots to Abu Dhabi. Most buyers will build in the same few years, which shapes everything.",
  "image": "trelowen-02",
  "body": """<h2>A new plot community</h2>
<p>Modon launched its first residential plots community on Hudayriyat Island with more than 1,700 plots for four to six-bedroom villas, according to industry reporting. That means many owners designing, seeking approvals and building at the same time, competing for the same consultants, contractors and materials.</p>
<h2>What that means for your project</h2>
<ul>
<li><strong>Book the team early.</strong> Good consultants and contractors fill up quickly when a community builds out at once.</li>
<li><strong>Design to the guidelines.</strong> Modon's design guidelines come first, then the municipal permit through TAMM.</li>
<li><strong>Price for a busy market.</strong> Demand affects prices and lead times. Budgets need a realistic allowance.</li>
<li><strong>Think about neighbours.</strong> Construction next door, before and after yours, affects access, programme and finish protection.</li>
</ul>
<h2>Developer villas: handover and the first year</h2>
<p>Alongside the plots, Modon is delivering its own villa communities on the island. Gulf News reported in March 2024 that Modon had launched Nawayef, with 19 villa types from 350 to 2,700 square metres, and Al Naseem, a low-density cluster of villas from 490 to 620 square metres. When many villas are handed over in the same months, the developer's and contractor's aftercare teams are stretched, and defects reported late or informally tend to wait. Agree the handover inspection date in writing, attend it with the specification and the sale and purchase agreement in hand, and do not treat the keys as the end of the contract. Record meter readings and the condition of every room on the day, then log defects in writing as they appear through the defects period your contract sets: leaks after the first rain, air conditioning that cannot hold temperature in August, and cracking as the structure settles. Keep the developer's acknowledgements, because the end of the defects period is a deadline for you as much as for them. For structural defects beyond that period, the UAE Civil Code (Federal Decree-Law No. 25 of 2025) sets ten-year liability on the contractor and designing engineer; take advice from a UAE-qualified lawyer on how it applies to a purchase from a developer. We cover handover as one stage of a wider appointment, not as a one-visit report.</p>
<p>For the approvals sequence after Modon's design review, see our guide to <a href="/insights/abu-dhabi-villa-permit-tamm/">villa permits in Abu Dhabi through TAMM and the municipality</a>. Later changes to a finished villa follow the route in our guide to <a href="/insights/villa-renovation-abu-dhabi/">renovating a villa in Abu Dhabi</a>.</p>
<h2>How we help</h2>
<p>We help Hudayriyat owners turn a plot into a realistic project: total budget, brief, team selection and a programme that reflects the market. Then we represent you through construction and handover, alongside your Abu Dhabi-registered consultant.</p>""",
  "faqs": [
   ("How many plots are there on Hudayriyat Island?", "Industry reporting on Modon's launch described more than 1,700 residential plots for four to six-bedroom villas in the first plots community."),
   ("When should I appoint a team for my Hudayriyat plot?", "As early as possible. With many owners building at once, the best consultants and contractors will be committed early."),
  ],
  "sources": [
   ("Middle East Construction News: Modon launches its first residential plots community on Hudayriyat Island", "https://meconstructionnews.com/63729/modon-launches-its-first-residential-plots-community-on-hudayriyat-island"),
   ("Gulf News: Modon Properties launches freehold communities on Hudayriyat Island (March 2024)", "https://gulfnews.com/business/property/in-abu-dhabi-modon-properties-launches-freehold-communities-hudayriyat-island-1.1710482671780"),
   ("Mayer Brown: examining the new UAE Civil Code, muqawala contracts (June 2026)", "https://www.mayerbrown.com/en/insights/publications/2026/06/examining-the-new-uae-civil-code-part-2-muqawala-contracts"),
  ],
  "services": ["plot-due-diligence", "consultant-and-contractor-selection", "villa-construction-project-management"],
 },
 {
  "slug": "jumeirah-islands",
  "name": "Jumeirah Islands",
  "city": "Dubai",
  "developer": "Nakheel",
  "tag": "Lakeside villa renovations and extensions",
  "title": "Jumeirah Islands Villa Renovation & Project Management",
  "description": "Renovating or extending a Jumeirah Islands villa? The Nakheel NOC route, typical scope, sourced cost and time ranges, and client-side project management.",
  "h1": "Jumeirah Islands villas: renovations and extensions",
  "lede": "Lakeside villas built in clusters on 46 man-made islands, now about twenty years old. Most serious work here is the renewal of an existing house, and it starts with Nakheel.",
  "image": "menwinnion-11",
  "body": """<p>This page sets out what is particular to Jumeirah Islands. It is one example of where we work, not a limit: we cover every community in Dubai and Abu Dhabi.</p>
<h2>What makes Jumeirah Islands different</h2>
<p>Jumeirah Islands is a Nakheel community, which Nakheel describes as a collection of 46 islands set around scenic lakes, with homes that have large private gardens, verandas and roof terraces (<a href="https://www.nakheel.com/en/developments/nakheel-projects/jumeirah-islands" rel="noopener">Nakheel</a>). When Nakheel announced in 2004 that the community had sold out, it described 736 four- and five-bedroom villas across 46 clusters, sixteen individually styled villas to a cluster, each with a private pool and garden, in four architectural themes: Oasis, Islamic, European and Mediterranean (<a href="https://www.asiatraveltips.com/travelnews04/189-Nakheel.shtml" rel="noopener">Nakheel announcement, September 2004</a>).</p>
<p>Three things follow from that history. The villas are of the same generation, so many roofs, waterproofing systems and services are of a similar age. That makes their condition a risk to investigate on every house, not a diagnosis: some will have been renewed or well maintained, others will not. The cluster themes mean the outside of each house is part of a set, which is why the master developer takes a close interest in façades, roofs and extensions. And the plots sit around lakes and landscaped edges, so access for materials, skips and plant is tighter than the size of the houses suggests.</p>
<h2>What owners here are usually doing</h2>
<ul>
<li><strong>A full interior renewal.</strong> New kitchens, bathrooms, floors, joinery and lighting, often with walls moved to open up the ground floor to the garden and the water.</li>
<li><strong>Services replacement.</strong> Air conditioning, plumbing, electrics and controls installed when the villas were built. When the ceilings come down for a new layout, it is the moment to test whether the old systems are worth reconnecting.</li>
<li><strong>Roofs, terraces and wet areas.</strong> Waterproofing on flat roofs, roof terraces, balconies and showers that may be original. This is where expensive surprises often sit, so test it before the price is agreed.</li>
<li><strong>Extensions and outdoor works.</strong> Added rooms, enclosed terraces, pergolas, pool and garden remodels. These need Nakheel's agreement first and, depending on the scope, an authority permit.</li>
</ul>
<h2>Typical villa stock, and what to investigate</h2>
<p>The original stock is a single generation of four- and five-bedroom villas, sixteen individually styled houses to a cluster in the four themes, each with its own pool and garden. Nakheel was awarding villa construction contracts for the clusters in 2004 (<a href="https://www.asiatraveltips.com/travelnews04/276Jumeirah.shtml" rel="noopener">June 2004 report</a>), so most houses are now around twenty years old. Age alone tells you nothing certain about a particular villa. It does tell you where to look before a price is agreed:</p>
<ul>
<li><strong>The approval history.</strong> Compare the house as it stands with the approved drawings. Enclosed terraces, roof rooms and garden buildings added by earlier owners may or may not have Nakheel's NOC. As the 2018 Gulf News report below shows, the cost can fall on whoever owns the villa when it comes to light.</li>
<li><strong>Roofs and terraces.</strong> Flat roofs and roof terraces where the membrane may be original. Flood-test before you build over them.</li>
<li><strong>The pool.</strong> Shell, tiling, pipework and plant of the same age as the house. A leak found after the new terrace is laid is an expensive one.</li>
<li><strong>Services behind the ceilings.</strong> Air conditioning, wiring, distribution boards and plumbing. A condition survey tells you whether they can be kept, adapted or must be replaced, and that answer moves the budget more than any finish.</li>
<li><strong>Garden levels and drainage.</strong> On a lake plot, where water goes in a storm matters to the house and to the lake edge.</li>
</ul>
<h2>Renovate, extend or rebuild?</h2>
<p>Most Jumeirah Islands owners renovate, and many want to extend. A full rebuild is a different proposition here: each villa belongs to a themed cluster of sixteen, so any new house has to satisfy Nakheel on how it sits within that set, and a design that departs from the theme may not be accepted. If the brief needs new structure, a new envelope and new services, price a rebuild alongside the renovation all the same, but put the principle to Nakheel before paying for a design. The comparison has to include demolition, the longer approval cycle, the cost of living elsewhere and the build programme. Our <a href="/tools/renovate-or-rebuild/">renovate-or-rebuild tool</a> and <a href="/insights/renovate-or-rebuild-villa-dubai/">guide to renovating or rebuilding a Dubai villa</a> set out how to compare the two honestly.</p>
<h2>The approval route: Nakheel first</h2>
<p>Nakheel's own guidance is that owners may make changes as long as they do not affect the external façade and structure of the property, and that an NOC must be obtained from its Urban Planning team before any alterations, requested through Nakheel Online Services or the My Nakheel app (<a href="https://www.nakheel.com/en/contact-us" rel="noopener">Nakheel customer FAQs</a>). Anything touching the façade, structure or footprint needs Nakheel to confirm it is permitted at all before design work goes far. After the NOC, building work beyond the minor needs a permit from Dubai Municipality, Trakhees or the Dubai Development Authority, depending on where your plot sits. Your registered consultant or licensed contractor prepares and makes those applications. We review the submissions with you, track them and keep the programme honest about how long they take.</p>
<p>Nakheel also sets conditions before a contractor can start: a security deposit, a Site Access Permit, a PVC site fence, and workforce access permits, which it charges at AED 52.50 per person for construction, modification and extension work (<a href="https://www.nakheel.com/en/contact-us" rel="noopener">Nakheel</a>). None of this is large, but each item takes time, and a contractor who has not allowed for it will be standing at the gate.</p>
<p>Building first and asking later is expensive here. In 2018 Gulf News reported Jumeirah Islands owners being charged for added floor area, about AED 300 per square foot by their account, and an owner penalised when unapproved work came to light on sale; Nakheel said applications are assessed case by case and that various costs apply (<a href="https://gulfnews.com/news/gulf/uae/jumeirah-islands-owners-prevented-from-modifying-villas-without-approval-1.1172089" rel="noopener">Gulf News, 2018</a>). Treat those as reported figures from 2018 and get current charges from Nakheel in writing before you fix the design. Our <a href="/insights/nakheel-noc-villa-renovation/">guide to the Nakheel NOC</a> sets out the process in more detail.</p>
<h2>How much does it cost, and how long does it take?</h2>
<p>Property Finder's September 2025 guide to villa renovation in Dubai gives AED 900,000 to 1,400,000 and 120 to 150 days of works for a full upgrade of a five-bedroom older villa, naming Jumeirah Islands as one of its examples. For a luxury villa with structural work and premium materials it gives AED 1.5 million to 3.5 million or more, and 150 to 210 days (<a href="https://www.propertyfinder.ae/blog/villa-renovation-dubai/" rel="noopener">Property Finder, 2025</a>). Those are contractor prices and works durations. Design, the Nakheel NOC, any authority permit, contingency and the cost of living elsewhere sit on top, before and alongside the works.</p>
<p>For your own figure, our <a href="/tools/villa-build-cost-calculator/">villa build and renovation cost calculator</a> gives indicative low, likely and high ranges with every source listed, and our <a href="/insights/villa-renovation-cost-dubai/">villa renovation cost guide</a> explains why an older villa's real cost depends on what is behind its walls. We do not publish a separate rate per square foot for Jumeirah Islands, because no published source supports a premium or discount by community.</p>
<h2>Where Jumeirah Islands renovations go wrong</h2>
<ul>
<li><strong>Pricing before opening up.</strong> On the contractor's side, the first thing we priced on any refurbishment was the risk we could not see. A few targeted openings in roofs, wet rooms and ceiling voids before the price is agreed turn a contractor's guess into a number.</li>
<li><strong>Designing before Nakheel has agreed the principle.</strong> An extension or façade change drawn in full and then refused is wasted fees and months.</li>
<li><strong>Starting the clock too early.</strong> A contract that starts on signature, rather than on approvals and access permits in hand, pays for a crew waiting at the gate.</li>
<li><strong>Logistics on a lake plot.</strong> Narrow frontages, neighbours close by and community rules on hours and deliveries. They belong in the price and the programme, not in a variation later.</li>
</ul>
<p>Our article on <a href="/insights/villa-renovation-mistakes-dubai/">villa renovation mistakes in Dubai</a> covers these and others from the builder's side.</p>
<h2>How we help in Jumeirah Islands</h2>
<p>We sit on your side of the table from the first idea to the end of the defects period. That means an early condition review with the right specialists, a clear scope and budget with a contingency matched to the age of the villa, a like-for-like comparison of contractor quotes, the Nakheel and authority programme tracked alongside the works, regular site visits to observe and record progress, and a properly run handover. You appoint the consultant and contractor and pay them directly; we review and recommend.</p>""",
  "faqs": [
   ("Do I need a Nakheel NOC to renovate my Jumeirah Islands villa?", "Nakheel says an NOC from its Urban Planning team must be obtained before any alterations, and its customer FAQ allows changes as long as they do not affect the external façade and structure. Anything beyond that, such as an extension, needs Nakheel's agreement in principle first; confirm the scope with Nakheel in writing before work starts, and allow for an authority permit as well on anything beyond minor works."),
   ("Can I extend a villa in Jumeirah Islands?", "Possibly, but only if Nakheel agrees the principle first. An extension changes the façade and footprint of a house that is part of a themed cluster. In 2018 Gulf News reported owners being charged for added floor area, so get Nakheel's current position and charges in writing before you commission full designs. Our <a href=\"/insights/villa-extension-dubai/\">villa extension guide</a> sets out the approvals and budget."),
   ("How much does a Jumeirah Islands villa renovation cost?", "Property Finder's September 2025 guide puts a full upgrade of a five-bedroom older villa, with Jumeirah Islands as an example, at AED 900,000 to 1,400,000, and luxury work with structural change at AED 1.5 million or more. Design, approvals and contingency are extra. Our <a href=\"/tools/villa-build-cost-calculator/\">cost calculator</a> gives an indicative range for your own villa."),
   ("How long does a Jumeirah Islands villa renovation take?", "The same Property Finder guide gives 120 to 150 days of works for a full upgrade of a five-bedroom older villa, and 150 to 210 days for luxury work with structural change. The Nakheel NOC, any authority permit and contractor access permits come first, so plan the overall programme from the first design meeting, not from the contractor's start."),
   ("What does Nakheel require before my contractor starts?", "Nakheel's customer guidance lists a security deposit, a Site Access Permit and a PVC site fence before construction begins, and workforce access permits charged at AED 52.50 per person for construction, modification and extension work."),
   ("Do you only work in Jumeirah Islands and the other communities listed?", "No. We cover every community in Dubai and Abu Dhabi. The area pages are examples of what is particular to each place."),
  ],
  "sources": [
   ("Nakheel: Jumeirah Islands", "https://www.nakheel.com/en/developments/nakheel-projects/jumeirah-islands"),
   ("Nakheel announcement: Jumeirah Islands sold out (September 2004)", "https://www.asiatraveltips.com/travelnews04/189-Nakheel.shtml"),
   ("Jumeirah Islands villa construction contract (June 2004)", "https://www.asiatraveltips.com/travelnews04/276Jumeirah.shtml"),
   ("Nakheel: customer FAQs (NOCs, access permits, contractor requirements)", "https://www.nakheel.com/en/contact-us"),
   ("Gulf News: Jumeirah Islands owners prevented from modifying villas without approval (2018)", "https://gulfnews.com/news/gulf/uae/jumeirah-islands-owners-prevented-from-modifying-villas-without-approval-1.1172089"),
   ("Property Finder: villa renovation in Dubai (September 2025)", "https://www.propertyfinder.ae/blog/villa-renovation-dubai/"),
  ],
  "services": ["villa-renovation-project-management", "cost-and-programme-control", "consultant-and-contractor-selection"],
 },
 {
  "slug": "arabian-ranches",
  "name": "Arabian Ranches",
  "city": "Dubai",
  "developer": "Emaar",
  "tag": "Family villa renovations and upgrades",
  "title": "Arabian Ranches Villa Renovation & Project Management",
  "description": "Renovating an Arabian Ranches villa? The Emaar home modification NOC, typical scope, sourced cost and time ranges, and client-side project management.",
  "h1": "Arabian Ranches villas: renovations and upgrades",
  "lede": "A large Emaar golf and family villa community from the mid-2000s, now in its renovation years. The house can change a great deal inside; the outside largely cannot.",
  "image": "polgreen-manor-07",
  "body": """<p>This page sets out what is particular to Arabian Ranches. It is one example of where we work, not a limit: we cover every community in Dubai and Abu Dhabi.</p>
<h2>What makes Arabian Ranches different</h2>
<p>Arabian Ranches is an Emaar community, managed by Emaar Community Management and laid out as a series of sub-communities around a golf course, among them Alvorada, Mirador, Palmera, Saheel and Savannah (<a href="https://www.ecm.ae/en/communities/arabian-ranches/discover/communities-arabian-ranches" rel="noopener">Emaar Community Management</a>). Its villas and townhouses were released in phases from the mid-2000s. Gulf News reported in 2006, for example, that Emaar first released the Alvorada villas in May 2005, in six types from 3,566 to 4,844 sq ft with three to five bedrooms (<a href="https://gulfnews.com/business/property/emaar-to-release-new-cluster-of-villas-at-arabian-ranches-1.230071" rel="noopener">Gulf News, 2006</a>).</p>
<p>Two features shape any project here. The houses were built to a set of standard types, so most owners are working within a known plan and a known structure, which makes early scoping easier than on a one-off house. And the community's look is protected: Emaar's rules are written to keep the street scene consistent, so the scope of work is defined as much by what the guidelines allow as by what the owner wants.</p>
<h2>What owners here are usually doing</h2>
<ul>
<li><strong>Kitchens, bathrooms and the ground floor.</strong> Opening up the original layout, new kitchens and wet rooms, new floors and joinery. This is the most common project, and the one most prone to creeping scope.</li>
<li><strong>Services and comfort.</strong> Replacing original air conditioning, upgrading electrics and lighting controls, and improving the glazing and roofs.</li>
<li><strong>Gardens and outdoor living.</strong> Pools, pergolas, outdoor kitchens and landscaping. These are external works and need Emaar's approval before they start.</li>
<li><strong>Full refurbishment before a sale or a long stay.</strong> Everything at once, which is when a properly sequenced programme and a fixed scope pay for themselves.</li>
</ul>
<h2>Typical villa stock, and what to investigate</h2>
<p>The stock is a set of standard villa and townhouse types repeated across the sub-communities. The Alvorada release is typical: six types of three to five bedrooms, from 3,566 to 4,844 sq ft. Many of the earliest houses are now around twenty years old, and owners have changed them to different degrees since. None of the points below is a diagnosis of any house; they are the things worth checking before a contractor's price is agreed.</p>
<ul>
<li><strong>What earlier owners changed.</strong> Covered terraces, garden rooms and converted garages may or may not have an Emaar NOC. If you are buying, ask the seller for the NOC and drawings for each change; if you own the villa, establish its status before design starts.</li>
<li><strong>Air conditioning and controls.</strong> Original systems may be near the end of their working life, and a more open ground floor changes the cooling the house needs. Survey them before the budget assumes they can be kept.</li>
<li><strong>Roofs and wet areas.</strong> Waterproofing on flat roofs, terraces, balconies and showers, opened up and tested where the new design builds over or around them.</li>
<li><strong>Plumbing and electrics.</strong> Pipework, distribution boards and capacity for what you are adding: a pool, an outdoor kitchen, a car charger, more cooling.</li>
<li><strong>Garden structures.</strong> Pergolas, boundary walls and paving laid by earlier owners, and the drainage under them.</li>
</ul>
<h2>Renovate or rebuild?</h2>
<p>In most communities we would price a rebuild alongside a deep renovation. In Arabian Ranches the guidelines narrow that choice: Emaar's guidance is that external modifications that change the look of the villas are not permitted, so a new house of a different design is unlikely to be accepted, and rebuilding the same house rarely makes sense. Put any idea of demolition to Emaar before spending on it. The practical decision is how deep to go inside the existing shell, and that rests on a condition survey: if the services, waterproofing and wet areas all need replacing, plan the work as one properly sequenced project rather than a series of small ones. Our <a href="/insights/renovate-or-rebuild-villa-dubai/">renovate-or-rebuild guide</a> explains how to make that judgement on the numbers.</p>
<h2>The approval route: Emaar's home modification NOC</h2>
<p>Emaar Community Management's guidance for Arabian Ranches is that any alteration to the villa has to be approved by Emaar, applied for as a home modification NOC through the community portal. External modifications that change the look of the villas are not permitted, while interior painting and regular maintenance do not need an NOC, although the contractor still needs an entry permit to the community (<a href="https://www.ecm.ae/en/communities/arabian-ranches/lifestyle/faqs/home-modifications-arabian-ranches/" rel="noopener">Emaar Community Management, Arabian Ranches FAQs</a>). Read the current Home Modification Guidelines for your sub-community before design starts: they decide whether a pergola, a pool or a change to a terrace is possible, and on what terms.</p>
<p>After Emaar's NOC, structural work and other significant changes need a building permit from Dubai Municipality, Trakhees or the Dubai Development Authority, depending on where your plot sits. Your registered consultant or licensed contractor prepares and makes those applications. We review them with you, track them, and make sure the contractor's start date waits for approvals in hand.</p>
<h2>How much does it cost, and how long does it take?</h2>
<p>Property Finder's September 2025 guide to villa renovation in Dubai gives AED 600,000 to 850,000 and 90 to 120 days of works for the interior and landscaping of a four-bedroom independent villa, naming the Ranches as one of its examples. For a three-bedroom townhouse with interior, kitchen and bathroom work it gives AED 250,000 to 400,000 and 60 to 90 days (<a href="https://www.propertyfinder.ae/blog/villa-renovation-dubai/" rel="noopener">Property Finder, 2025</a>). Those are contractor prices and works durations. Design, the Emaar NOC, any authority permit, contingency and the cost of living elsewhere come on top.</p>
<p>For your own figure, our <a href="/tools/villa-build-cost-calculator/">villa build and renovation cost calculator</a> gives indicative low, likely and high ranges with every source listed, and our <a href="/insights/villa-renovation-cost-dubai/">villa renovation cost guide</a> explains how to budget for an older villa. We do not publish a separate rate per square foot for Arabian Ranches, because no published source supports a premium or discount by community.</p>
<h2>Where Arabian Ranches renovations go wrong</h2>
<ul>
<li><strong>Scope creep.</strong> A kitchen becomes the ground floor, which becomes the whole house. Decide the scope and the budget together, before quotes, and record every later change with its cost and time.</li>
<li><strong>Quotes that are not comparable.</strong> One contractor includes the air conditioning, another assumes it can be reused, a third leaves it as a provisional sum. In our years as the builder, a low price built on assumptions was usually recovered later in variations. Our guide to <a href="/insights/how-to-choose-a-villa-contractor-dubai/">choosing a villa contractor</a> explains how to compare them like-for-like.</li>
<li><strong>Outdoor works treated as an afterthought.</strong> Pools and pergolas need their own approval, their own drawings and their own place in the programme.</li>
<li><strong>Living in during the works.</strong> Staying in the house saves rent but costs time, and contractors price the disruption. Weigh both before you decide.</li>
</ul>
<p>Our article on <a href="/insights/villa-renovation-mistakes-dubai/">villa renovation mistakes in Dubai</a> covers these and others from the builder's side.</p>
<h2>How we help in Arabian Ranches</h2>
<p>We represent you from the first scope to the end of the defects period: a written scope and budget, a like-for-like comparison of contractor quotes, the Emaar and authority approvals tracked against the programme, regular site visits to observe and record progress, review of every payment application and variation before you pay, and a careful handover with the <a href="/insights/villa-snagging-checklist-dubai/">snag list</a> closed before retention is released. You appoint the consultant and contractor and pay them directly; we review and recommend.</p>""",
  "faqs": [
   ("Do I need Emaar's approval to renovate my Arabian Ranches villa?", "For alterations, yes. Emaar Community Management says any alteration to the villa has to be approved by Emaar through a home modification NOC applied for on the community portal. Interior painting and regular maintenance do not need an NOC, but the contractor still needs an entry permit."),
   ("Can I change the outside of my Arabian Ranches villa?", "Emaar's guidance is that external modifications that change the look of the villas are not permitted. Some outdoor works, such as pergolas or terrace changes, may be possible within the Home Modification Guidelines, so check the guidelines for your sub-community and get the NOC before work starts."),
   ("How much does an Arabian Ranches villa renovation cost?", "Property Finder's September 2025 guide puts the interior and landscaping of a four-bedroom independent villa, with the Ranches as an example, at AED 600,000 to 850,000, and a three-bedroom townhouse interior with kitchen and bathrooms at AED 250,000 to 400,000. Design, approvals and contingency are extra. Our <a href=\"/tools/villa-build-cost-calculator/\">cost calculator</a> gives an indicative range for your own villa."),
   ("How long does an Arabian Ranches villa renovation take?", "The same guide gives 90 to 120 days of works for a four-bedroom independent villa and 60 to 90 days for a three-bedroom townhouse. The Emaar NOC and any authority permit come before the works, so the overall programme is longer than the contractor's time on site."),
   ("Who prepares the drawings and applications?", "Your registered consultant or licensed contractor prepares the drawings and makes the applications to Emaar and, where needed, the authority. We review them with you, track them and keep the programme realistic."),
   ("Do you only work in Arabian Ranches and the other communities listed?", "No. We cover every community in Dubai and Abu Dhabi. The area pages are examples of what is particular to each place."),
  ],
  "sources": [
   ("Emaar Community Management: Arabian Ranches communities", "https://www.ecm.ae/en/communities/arabian-ranches/discover/communities-arabian-ranches"),
   ("Emaar Community Management: home modifications, Arabian Ranches FAQs", "https://www.ecm.ae/en/communities/arabian-ranches/lifestyle/faqs/home-modifications-arabian-ranches/"),
   ("Gulf News: Emaar to release new cluster of villas at Arabian Ranches (2006)", "https://gulfnews.com/business/property/emaar-to-release-new-cluster-of-villas-at-arabian-ranches-1.230071"),
   ("Property Finder: villa renovation in Dubai (September 2025)", "https://www.propertyfinder.ae/blog/villa-renovation-dubai/"),
  ],
  "services": ["villa-renovation-project-management", "consultant-and-contractor-selection", "snagging-and-handover"],
 },
]

BY_SLUG = {a["slug"]: a for a in AREAS}
