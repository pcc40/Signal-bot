# Eastbridge: where we are (single status file)

**Purpose.** One file that every session, scheduled task and Master Control sweep reads first, so they all know the current state of the Eastbridge business and website. It lives at the root of `pcc40/eastbridge-website` (branch `main`).
Raw URL for Master Control: `https://raw.githubusercontent.com/pcc40/eastbridge-website/main/STATUS.md` (if the repo is private, read it with the GitHub connector or `gh`).

**Who updates it.**
- The daily SEO engine updates the *Website* and *SEO* sections on each run.
- Any Code session that changes the site or sends outreach updates the relevant section and the *Last updated* line.
- Master Control does not edit this file. It mirrors it into tracker B7 (see the last section).

Last updated: 29 November 2026 (~23:40 UAE), live session with Phil: published "Dubai's contractor law: what villa owners should check" (/insights/dubai-contractor-law-7-2025-villa-owners/, English only: ar/ru/zh/hi show English until the next SEO engine run translates it via the Languages steps; audit 615 pages 0 errors) as the landing page for the 30 Nov LinkedIn post; linked from the contractor and stalled-project articles. Earlier: 29 November 2026, daily SEO engine (Sunday, no publishing; audit 610 pages 0/0; live checks all 200, www 301; Search Console 561 indexed, 7-day 4 clicks / 269 impressions; first website lead on 28 Nov, a villa owner checklist download). Earlier: 28 November 2026, daily SEO engine (Saturday run: published "Villa design fees in Dubai: what's normal" in 5 languages, built on Dubai Municipality's guidance consultancy contract, linked from 3 articles; audit 610 pages 0/0; Search Console 561 indexed, 7-day 4 clicks / 269 impressions). Earlier: 27 November 2026, daily SEO engine (Friday, no publishing; audit 605 pages 0/0; live checks all 200, www 301; Google indexed 561, up 19; competitor watch: Tanmu holds position 1 for "owner's representative dubai"). Earlier: 26 November 2026, daily SEO engine (Thursday run: published "Renovating a Dubai villa to sell: where the budget should go" in 5 languages, linked from 3 renovation articles; audit 605 pages 0/0; IndexNow 8 URLs; competitor watch: DMDC and Residual.ae launched a renovate-to-resell villa model, Khaleej Times). Earlier: 24 November 2026, daily SEO engine (Tuesday run: published "Living in your villa during a renovation in Dubai" in 5 languages; passed over dubai-islands-plot-guide, building-on-a-plot-from-abroad and who-to-hire-villa-renovation-dubai as overlapping existing pages; audit 595 pages 0/0). Earlier: 23 November 2026, daily SEO engine (Monday run: Al Barari area page deepened in 5 languages with sourced villa stock, plot builds, approval route and 6 FAQs; audit 590 pages 0/0; Tilal Al Ghaf page not started, developer images still to source). Earlier: 22 November 2026, daily SEO engine (no publishing; audit 590 pages 0/0; live checks all 200; Google Ads verification rejected again 21 Nov, deadline 29 Nov). Earlier: 21 November 2026, daily SEO engine (new article /insights/survey-older-villa-before-buying-dubai/ in 5 languages; /why-a-client-side-project-manager/ retitled away from the job-search term; villa extension article retitled to "Villa extension in Dubai" with 3 new internal links; audit 590 pages 0/0). Earlier: 20 November 2026, daily SEO engine (no publishing; audit 585 pages 0/0; live checks all 200). Earlier: 19 November 2026, daily SEO engine (new article /insights/snagging-developer-villa-handover/ in 5 languages; audit 585 pages 0/0). Earlier: 18 November 2026, daily SEO engine (no publishing day; audit 580 pages 0/0; live checks all 200). Earlier: 17 November 2026, daily SEO engine (new article /insights/dubai-construction-calendar-villa-programme/ in 5 languages; audit 580 pages 0/0). Earlier: 16 November 2026, daily SEO engine (District One page deepened in 5 languages; audit 575 pages 0/0). Earlier: 15 November 2026, conversion rebuild of the website approved by Phil (home first screen, proof strip, fees cards, navigation, team wording; audit 570 pages 0/0).

---

## 1. Business in one paragraph
Eastbridge Strategic Partners L.L.C-FZ (Meydan Free Zone licence 2540153.01) is an independent client-side project manager and owner's representative for one-off private villas in Dubai and Abu Dhabi. Philip Chapman leads every appointment and is supported by three project managers. He was previously founder of P Chapman Construction, a UK builder, for 21 years.
- **Fees:** Review AED 9,500–15,000 per review. Part service is a monthly fee agreed in the written scope, with no published minimum. Full service is typically 1.75–3% of build cost. No day rate, hourly rate or fixed price is published.
- **Contact:** philip@eastbridgestrategicpartners.com · +971 56 744 0057 · https://eastbridgestrategicpartners.com
- **Status:** no client yet. The priority is winning the first appointment.

## 2. Website (live)
| Item | State |
|---|---|
| Live site | https://eastbridgestrategicpartners.com. The .ae and www addresses redirect to it with a 301, and so does the old Netlify preview address. |
| Code | `pcc40/eastbridge-website`, branch `main`. Netlify builds every push automatically (Python 3.11). Backup copy: `pcc40/Signal-bot`, branch `claude/eastbridge-website-automation-veh823`. |
| Size | 102 pages × 5 languages (English, Arabic, Russian, Chinese, Hindi), all returning 200. 41 insight articles (latest: /insights/dubai-construction-calendar-villa-programme/, 17 Nov). 4 tools: cost calculator, renovate or rebuild, stage payment planner, delay cost estimator. 2 free PDF guides. 14 service pages. 12 area pages. |
| Brand | Keystone-arch logo (chosen 5 Nov). The Outlook signature is in `business/email-signature.html`. |
| Images | UAE developer images, with credits, on area pages and place-based articles. The "Built by our founder in the UK" strip of Cornish houses appears on home, area, service and article pages. |
| Conversion rebuild (15 Nov) | Home opens on one photograph of a house P Chapman Construction built, a proof strip (Grand Designs house, 21 years, The Times, one client quote) and "New to Dubai. Not new to building." with Philip's portrait. Menu: Work (includes the Island E worked example) and Fees. `/fees/` leads with three cards; ranges only, no fixed price. Team wording: three independent, UAE-based project managers. `BOOKING_URL` in `src/config.py` is empty until Phil supplies a booking link. Details: `HANDOFF.md`, "Conversion rebuild". |
| Checks | `python3 build.py && python3 tools/i18n.py apply && python3 tools/seo_audit.py` must report 0 errors and 0 warnings. Last run: 580 pages, 0/0 (17 Nov). |
| Forms | Netlify Forms: `brief` (contact), `estimate`, `checklist` and `notes`. Only the English pages register the forms. Success events fire only on the thank-you pages. There is a cookie banner, and GA4 runs only after the visitor consents. |
| Rules | See `src/content/WRITING_BRIEF.md` and `HANDOFF.md`:<br>• never supervise, certify, turnkey or "on your behalf"<br>• no UAE projects or clients claimed<br>• no architect names, no turnover, no team names (only "three independent, UAE-based project managers")<br>• Island E is hypothetical |

## 3. SEO and automation
| Item | State |
|---|---|
| Daily SEO engine | Scheduled task "Eastbridge SEO engine", 06:38 Dubai daily, playbook `AUTOMATION.md`. It publishes 3 articles a week (Tuesday, Thursday and Saturday), deepens one page every Monday and adds a new area page every second Monday, and writes the visibility log in `reports/visibility.csv`. |
| Indexing | Google first showed impressions on 3 Nov 2026; Search Console, 7 days to 8 Nov: 1 click, 29 impressions, average position 22.3 (queries incl. villa renovation cost dubai, villa renovation emirates hills, villa construction cost; first Russian query); request indexing 10 Nov for Emaar article, Jumeirah Bay, ru Hudayriyat, zh FAQ; page indexing (11 Nov): 452 indexed, 8 not — 1 noindex (calculator embed, intended), 1 canonical alternate (contact ?area= link, intended), 4 crawled-not-indexed (ar/ru renovation guide, hi timeline, feed.xml), 2 discovered (ru Hudayriyat, zh FAQ). Sitemap resubmitted 9 Nov. GA4 6–7 Nov: first Google organic visits (3) and first ChatGPT referral (1). Search Console is verified (GSC_VERIFICATION in `src/config.py`). The sitemap has 460 URLs and 215 image entries. IndexNow resubmitted all 460 URLs on 6 Nov. |
| LinkedIn | Company pages live 10 Nov: Eastbridge (/company/eastbridge-strategic-partners/, in SOCIAL sameAs) and DealDeed (/company/dealdeed/). Personal-profile posts now carry the link in the first comment (scheduled task adds it at 09:04 UK). |
| Analytics | GA4 G-120XT9N6XB, consent-gated. Key events fixed 12 Nov: `generate_lead` unmarked; `enquiry_success`, `estimate_request_success` and `checklist_request_success` are key events. 28 days to 11 Nov: 32 users, 4m 31s average engagement, 3 from ChatGPT, 2 Google organic, 0 enquiries. |
| Next topics | See `src/content/TOPICS.md` (top of the backlog). Published 12 Nov: /insights/owner-site-visits-villa-build/ (all 5 languages). The first four unticked topics (Jumeirah Islands renovation, developer-villa snagging, Dubai Islands plot guide, building from abroad) overlap existing pages heavily, so they were skipped to avoid competing with our own pages; Phil to confirm whether to drop them. Backlinks (12 Nov): Search Console shows 0 external links, Bing 0; plan and pitches in the Claude Docs "Eastbridge backlink plan". 12 Nov (keyword gap): 4 more articles published in all 5 languages (villa extension, kitchen and bathroom costs, villa fit-out, choosing a renovation company); area page titles now target 'villa project management'; indexing requested in Search Console for the 5 new English articles (464 indexed, 6 not indexed). Next article Sat 14 Nov. 13 Nov: Russian renovation titles switched to 'ремонт' (the word Russian searchers use); Search Console 7 days to 10 Nov: 3 clicks, 88 impressions, avg position 28.1, top queries Russian renovation-cost/remodelling (pos 50–70); indexing 464 indexed, 6 not (2 canonical alternate, 1 noindex, 3 crawled-not-indexed). Visibility 13 Nov: 0 of 6 target queries in top 10. 14 Nov: published /insights/is-an-owners-representative-worth-it-villa/ (5 languages; linked from the fees, choosing-a-PM and owner's-rep-vs-PM articles); visibility 0 of 6. Next article Tue 17 Nov. 15 Nov Search Console (7 days to 12 Nov): 5 clicks, 136 impressions, CTR 3.7%, avg position 22 (was 3 / 88 / 28.1 to 10 Nov); 21 queries now, new ones in English from the 12 Nov guides (villa extension in dubai 94, villa renovation cost dubai 106, villa renovation emirates hills 65, dubai municipality villa design cost warnings 58); indexing unchanged 464 / 6. 15 Nov: visibility 0 of 6 (recruiters hold 'client-side project manager dubai villa'; Property Finder, Algedra, Rady Interior hold cost/fit-out terms); Partners page now lists partners first. 14 Nov (pm): every page now has a 1200x630 JPG share image (og:image) with size tags, because LinkedIn does not reliably show WebP previews; queued LinkedIn links carry utm_source=linkedin so GA4 stops filing app clicks under direct. Homepage: founder track-record strip (21 years, RIBA, LABC, Grand Designs) reinstated directly under the hero, at Phil's request for a stronger first impression. New daily cloud task 'Eastbridge daily link and mention watch' (11:41 Dubai, read-only). Mumsnet thread was removed by Mumsnet (no link). Expat.com account sign-up waiting on Phil (password/terms); daily read-only thread check scheduled 13:17 Dubai. 15 Nov (competitor guide gap, at Phil's request): compared sitemaps of Tanmu, Algedra, Smart Renovation, Rady Interior, Real Estate Club Dubai, Rawda Al Aqsa and askbaily against ours; 15 missing guides recorded in TOPICS.md under 'Competitor guide gap'; first two published in 5 languages (DM over-design warning, already getting impressions at position 58; changing a villa layout and approvals). Then villa-renovation-abu-dhabi and villa-exterior-changes-dubai , springs-meadows-lakes-villa-renovation and refresh-refit-or-full-villa-renovation (5 languages); Emirates Hills and Al Barari area pages retitled for renovation searches; overlapping gap topics marked in TOPICS.md rather than published as competing pages. Sitemap (535 URLs, all 6 new guides in 5 languages) resubmitted in Search Console 15 Nov; indexing requested for the 6 new English guides; IndexNow sent for all language versions. Remaining: villa-fit-out-timeline-dubai, emirates-hills-villa-renovation, al-barari-villa-renovation. 16 Nov (Monday run): District One area page deepened in all 5 languages (launch figures dated 2014, developer wording now Meydan and Nakheel; no published alteration guidelines found). New area page (Tilal Al Ghaf) not started: developer images still to source. Search Console (7 days to 13 Nov): 4 clicks, 144 impressions, avg position 20.1; indexing 500 indexed, 7 not (3 canonical alternate, 1 noindex, 1 redirect, 2 crawled-not-indexed). Visibility 0 of 6. AI visibility web-search proxy: Eastbridge 0/40, Tanmu in 29/40. Tanmu: no new posts since June. 17 Nov (Tuesday run): published /insights/dubai-construction-calendar-villa-programme/ (Ramadan hours, Eid, midday break; 2027 dates; 5 languages; linked from how-long, renovation-timeline and how-to-plan articles). Jumeirah Islands renovation article deliberately not written: /areas/jumeirah-islands/ was deepened 1 Nov and covers the same search; revisit only with a distinct angle (e.g. lake-plot case). |
| AI visibility | 40 fixed buyer prompts in `reports/ai-visibility/` (method and weekly Claude Desktop prompt in its README). Baseline 7 Nov 2026, web-search proxy only: Eastbridge in 0 of 40; Tanmu named in 25 of 40. Proxy rerun 15 Nov 2026: Eastbridge still 0 of 40 (no eastbridgestrategicpartners.com result, even for a branded search); Tanmu 26 of 40. Gap fixes published 15 Nov (approved by Phil): independence statement and ProfessionalService schema on /services/owners-representative/ (P07); fees article now opens with our published fees for Dubai and Abu Dhabi and a fee-model table (P39/P40); new guide /insights/contractor-quote-review-villa-dubai/ and a stronger 'Independent contractor quote review' section with an 'In short' answer on /services/consultant-and-contractor-selection/ (P34/P36). AI platforms (ChatGPT, Gemini, Perplexity, Google AI Mode) are run by Claude Desktop every Sunday from 8 Nov; the SEO engine reruns the proxy every Monday and adds monthly rates to section 8. |

## 4. Outreach (partner referrals)
Emails are sent from philip@eastbridgestrategicpartners.com through Bird (sending domain verified 5 Nov: DKIM, DMARC, return path). Each email is BCC'd to Philip, and replies arrive in his Eastbridge Outlook.

| Batch | Sent | Result | Files |
|---|---|---|---|
| 1 | Late Oct, sent by Phil | 8 firms (ANARCHITECT, CK, SAOTA, Bluehaus, Kat Black, Shawa, Unique Properties, Hadef) | `business/outreach-drafts-ready.md` |
| 2 | 5 Nov 2026, 20:31 UTC | 20 sent; Galadari bounced (spam filter), the rest delivered or retrying | `business/outreach-batch-2.md`, `business/outreach-batch-2-log.md` |
| 3 | 6 Nov 2026, 07:16 UTC | 23 sent, 23 delivered (architecture and design firms from the research doc) | `business/outreach-batch-3.md`, `business/outreach-batch-3-log.md` |
| 4 | 6 Nov 2026 (#1–2); 9 Nov 2026, 03:45 UTC (#3–20) | 20 sent, 20 delivered (Abu Dhabi studios and agents, Dubai villa agencies, relocation and private-client advisers, Dubai studios, QS) | `business/outreach-batch-4.md`, `business/outreach-batch-4-log.md` |
| 5 | 9 Nov 2026, 03:52 UTC | 7 sent, 7 delivered (construction law, landscape and pool, UK interiors with Dubai villas, relocation) | `business/outreach-batch-5.md`, `business/outreach-batch-5-log.md` |
| 6 | 10 Nov 2026 | 24 sent, 24 delivered (UAE villa studios and agencies incl. Abu Dhabi; UK interiors with Dubai villas; wealth, family office, relocation; law; QS; landscape and pool). Primo Capital dropped on Phil's instruction (do not contact) | `business/outreach-batch-6a.md`, `business/outreach-batch-6b.md`, `business/outreach-batch-6-log.md` |
| 7 | 11 Nov 2026 | 49 sent, 49 delivered, no BCC. **First short-style batch** (55–85 words, no link, one question) for comparing reply rates with batches 2–6. UAE studios and agencies, UK practices, wealth and family offices, law, QS, landscape, mortgage brokers, holiday-home operators, smart-home and lighting, kitchens, inspectors | `business/outreach-batch-7a.md`, `7b.md`, `7c.md`, `business/outreach-batch-7-log.md` |
| 8 | 12 Nov 2026 | 45 sent (5 dropped by Phil on review); 43 delivered, #21 V. Concept deferred (retrying), #50 KLG awaiting confirmation; no bounces. Short style, no BCC. Inspectors, villa maintenance, conveyancers, UAE studios and agencies, UK practices, mortgage brokers, holiday homes, specialists | `business/outreach-batch-8a.md`, `8b.md`, `8c.md`, `business/outreach-batch-8-log.md` |
| 9 | 13 Nov 2026 | 32 sent (36 researched, 4 dropped on checks); 27 delivered, 4 deferred by Office 365, 1 hard bounce (Halo Property Inspections). Inspectors, villa maintenance, valuers, 2 UAE studios, UK interiors, family office, insurance brokers, mortgage, holiday homes, kitchens, smart home, landscape. **UAE villa studios and agencies now close to exhausted** | `business/outreach-batch-9a.md`, `9b.md`, `9c.md`, `business/outreach-batch-9-log.md` |

**Totals (13 Nov):** 228 firms contacted (8 by Phil, 220 via Bird); 2 bounces (Galadari; Halo Property Inspections); replies (from forwarded inbox, 14 Nov): 2 positive (Fedari, Capital Zone), 1 neutral (Chartered Conveyancing), 1 not now (Aparna Kaushik), 1 no (AES), 1 sales pitch (LuxuryProperty.com), 3 auto-replies; plus 1 inbound partner (MM Studio+, Mattia Michelon, met 13 Nov). See business/replies.md. Eastbridge mail is forwarded to Phil's Gmail from 14 Nov, so replies are now checked automatically. The approved week of daily runs ended Fri 13 Nov; next week's plan needs Phil's approval.

**Follow-ups:** created as Outlook drafts by the Claude Desktop chat (Chrome), as replies to Phil's BCC copies. Phil reviews and sends them. They go only to firms that have not replied, bounced or opted out.
| Batch | Day-4 drafts | Day-10 (final) drafts |
|---|---|---|
| 2 | Mon 9 Nov, 09:20 Dubai | Mon 16 Nov, 09:20 Dubai |
| 3 | Tue 10 Nov, 09:20 Dubai | Mon 16 Nov, 09:20 Dubai |
| 4 and 5 | Fri 13 Nov (not yet scheduled) | Thu 19 Nov (not yet scheduled) |
| 6 | Mon 16 Nov (not yet scheduled) | Fri 20 Nov (not yet scheduled) |
| 7 | Mon 16 Nov, via Bird (no BCC copies; not yet scheduled) | Fri 20 Nov, via Bird (not yet scheduled) |
| 8 | Tue 17 Nov, via Bird (not yet scheduled) | Mon 23 Nov, via Bird (not yet scheduled) |
| 9 | Wed 18 Nov, via Bird (not yet scheduled) | Tue 24 Nov, via Bird (not yet scheduled) |

**Replies so far:**
- 6 Nov: **Aparna Kaushik Design Group** (batch 2, #2). Polite holding reply from Nupur Kapoor, EA to Ms. Kaushik: they will review and come back if there is an opportunity. Status: *replied, not now*. No follow-ups; one light check-in in about three months (early Feb 2027).
- 11 Nov: **Fedari Building Inspection** (batch 7, #47, short style). Khalid Gaddur, Managing Director, phoned and then emailed the same day: wants a two-way referral partnership and mutual website listings, and mentioned a possible introduction to an owner in Al Barari planning a small renovation. Status: *warm, first possible project*. Reply drafted 11 Nov (no referral fees either way; our listing details sent; asks for theirs and for the Al Barari introduction). To do once Fedari sends its logo and text: add a Fedari listing to the website. No follow-up emails to Fedari from the sequence.
- 16 Nov: first follow-ups sent to batches 4–6: 50 sent, 48 delivered; Engel & Völkers Dubai and Prime by betterhomes blocked by Bird as suppressed (probable unsubscribes, now do-not-contact). Log: business/outreach-log-16-20-nov.md. Call list: business/call-list.md.
- 16 Nov (pm): **Saif Elite QS** (Mudassir Saif) replied to the follow-up: wants to meet at Phil's office (draft #7). **fäm Properties** passed the follow-up to fäm Interiors (Mazen Abdoh) and tried to phone Phil (draft #8).
- 17 Nov: first follow-ups sent to batch 7: 47 sent, 46 delivered; SHH Architecture & Interiors blocked by Bird as suppressed (probable unsubscribe, now do-not-contact). Next: Wed 18 Nov (day-wed.json, 50).
- 17 Nov: **Construction Week** accepted the op-ed "Why villa budgets leak"; going live this week; asked for Phil's LinkedIn (draft #9). Daily publication watch scheduled 13:23 Dubai.
- 18 Nov: follow-ups to batches 8–9 plus 7 new (batch 10): 50 sent, 47 delivered, 1 deferred (Luca Armo); Conveyance.ae and Kelly Hoppen blocked as suppressed (now do-not-contact). Next: Thu 19 Nov (day-thu.json, 36).
- 18 Nov (pm): **fäm Interiors** meeting set: Mazen Abdoh, Thu 19 Nov 14:30, Bay Square 1, Office 207. **Khidmah** customer care asked the meeting's purpose (draft #11). **Luca Armocida** (DaZERO Design Lab, interior architect, Italy) replied positively and asked for a call (draft #12).
- 19 Nov: follow-ups to batch 9 plus 6 new (batch 11): 36 sent, 34 delivered; Host and Stay bounced (dead address); Gargash Insurance blocked as suppressed (now do-not-contact). Next: Fri 20 Nov (day-fri.json, 39).
- 19–20 Nov: **fäm Interiors** meeting held Thu 19 Nov 14:30 (outcome not yet logged). **Luca Armocida** (DaZERO) looking for projects, may visit Dubai in December (draft #14). **Laura Jiménez** (Villa 169) never built (draft #13). **Maison Vendôme**, a contractor, asked about tenders (draft #15). Inspectors.ae holding reply; Khidmah chased (send draft #11).
- 20 Nov: batch 12 first emails (developers, schools, business councils, UK agents, expat advisers, engineers): 39 sent, 36 delivered, 1 deferred (MERKA); Tritium and Structural Designs bounced. **Week 16–20 Nov: 222 sent, 211 delivered.** The week's plan is complete; next week's outreach needs a new plan and Phil's approval.
**Next batch:** the daily run (07:41 Dubai, Tue 10 – Fri 13 Nov) researches and sends up to 25 new firms a day, excluding everyone above.

## 5. Open items for Phil
1. Google Business Profile: finish verification (copy is in `business/offsite-authority-kit.md`).
2. GA4 key event: switch to `enquiry_success`.
3. Lawyer review of the privacy notice and opt-in wording.
4. Decision D8: may we use the wording "we take no commissions from contractors, consultants or suppliers on your project"?
5. Search Console: request indexing for the new key pages.
6. Send test submissions from the contact, estimate and checklist forms, and check that each arrives in Netlify Forms and by email.
7. Native-speaker check of the Russian and Chinese place names.
8. Create the third-party profiles in `business/authority-profiles.md` (LinkedIn page, Bing Places, Apple Business, Houzz, 2GIS, Yellow Pages UAE first) The three press pitches in its section 10 were SENT on 7 Nov 2026 (Construction Week to julianne.tolentino@itp.com cc shehzin.shaikh@itp.com; Gulf News readers@; Khaleej Times letters@ cc news@). One follow-up each on 14 Nov if no reply, then stop.
9. Start the weekly AI visibility run: paste the prompt in `reports/ai-visibility/README.md` (section 3) into Claude Desktop each Sunday.
10. Quay House case study: send the facts (scope, dates, role of P Chapman Construction, authorised photographs) so it can be written.

## 6. What can and cannot be automated (and who does it)
| Job | Done by | Notes |
|---|---|---|
| Site content, SEO, translations, IndexNow | Daily SEO engine (cloud scheduled task) | Fully automatic, pushes to `main`. |
| Sending new outreach | Code session (cloud) via Bird | Needs Phil's go-ahead per batch. |
| Reading replies and drafting answers and follow-ups | Claude Desktop on Phil's Mac (Chrome, Outlook as philip@) | The cloud cannot read the Eastbridge inbox. Desktop creates drafts; Phil sends. |
| Master Control board | Triage sweep v2 on Phil's Mac | Reads this file and mirrors it into B7 (below). |

## 7. For Master Control (Triage sweep v2): mirror into B7
On each sweep:
1. Read this file (raw URL above).
2. Update or add these B7 rows in place. Newest fact first, 300 characters or fewer, re-stamp `⟨upd⟩`.
   - "Eastbridge website": section 2 (key line: live, 460 URLs, audit 0/0, last change).
   - "Eastbridge SEO engine": section 3 (last article published, impressions or indexing news).
   - "Eastbridge outreach": section 4 (totals, replies, next follow-up date).
   - "Eastbridge open items": section 5 (count and the top item).
3. Open Outlook (philip@) in Chrome and list new replies from any firm in batches 1–3, plus any website enquiries (Netlify notifications). For each genuine reply, draft an answer in Outlook (never send) and record it in the B7 outreach row. Put follow-up draft dates in the diary.
4. Feeds master line for B7 (40 words or fewer): "Eastbridge: site live; 228 partner firms contacted (1 bounce); daily runs ended 13 Nov; follow-up drafts 9, 10 and 16 Nov; replies: 1 (Aparna Kaushik, not now). Next: Phil sends follow-ups, answer replies within a day, verify the Google Business Profile."

## 8. 30/60/90-day plan and KPIs
Set 7 November 2026 from the AI search visibility audit (items 1, 2, 4 and 5 approved by Phil). **Targets are goals, not claims or forecasts.** Baselines are what was measured or known on 7 November 2026; "not measured" means nobody has the number yet, not zero.

**Milestones**
| By | Milestones |
|---|---|
| **7 Dec 2026 (30 days)** | Google Business Profile verified. LinkedIn company page, Bing Places and Apple Business live (copy in `business/authority-profiles.md`). Weekly AI visibility runs started on all four AI platforms (first run 8 Nov). Three press pitches sent (Construction Week, Gulf News, Khaleej Times). GA4 key event switched to `enquiry_success` and one labelled test enquiry seen end to end. Quay House facts received from Phil. Search Console baseline recorded in this table. |
| **6 Jan 2027 (60 days)** | Houzz, 2GIS, Yellow Pages UAE and ProTenders live; Meydan FZ asked about a listing; decision on Dubai Chambers and British Chamber membership. Quay House case study published (P Chapman Construction's UK work, clearly labelled). At least one press piece or quoted comment published. Second outreach follow-up round complete. Monthly AI rates added below for November and December. |
| **5 Feb 2027 (90 days)** | All section 9 profiles in `authority-profiles.md` live and listed in `SOCIAL`. Second press piece. Three months of weekly AI data, with the trend reported per platform. Review which prompts still show no Eastbridge mention and plan content for them (Island E, Saadiyat, stalled projects and fees were open gaps in the baseline). |

**KPIs**
| KPI | Source | Baseline (7 Nov 2026) | Goal by 7 Dec | Goal by 6 Jan | Goal by 5 Feb |
|---|---|---|---|---|---|
| Search Console impressions (28 days) | GSC, Performance | Not measured in this session; first impressions seen 3 Nov | Record baseline | 2x the 7 Dec figure | 4x the 7 Dec figure |
| Non-branded clicks (28 days; queries without "eastbridge") | GSC, Performance, query filter | Not measured | Record baseline | 10 | 30 |
| Enquiries (`enquiry_success` events) | GA4 (after the key-event switch) | 0 recorded; no client yet | Tracking verified | 2 cumulative | 5 cumulative |
| Outreach replies | `business/outreach-batch-*-log.md`, section 4 | 53 emails sent (1 bounce), 1 reply (not now) | 4 replies | 8 replies | 12 replies |
| Outreach meetings or calls held | Outlook / diary | 0 | 1 | 3 | 5 |
| AI mention rate, 40 prompts, per platform | `reports/ai-visibility/tracking.csv` | web_search_proxy 0/40 (0%); ChatGPT, Gemini, Perplexity, Google AI Mode: first run 8 Nov | Baselines recorded on all four AI platforms; proxy at least 2/40 | At least 4/40 (10%) on two or more platforms | At least 8/40 (20%) on two or more platforms |
| AI recommendation rate, per platform | same | web_search_proxy 0/40 (0%) | Baselines recorded | At least 1/40 on one platform | At least 4/40 (10%) on one platform |
| AI citation rate (link to our site), per platform | same | web_search_proxy 0/40 (0%) | Baselines recorded | At least 2/40 on one platform | At least 4/40 (10%) on two platforms |
| Live third-party profiles | tracker in `business/authority-profiles.md` | 1 (Instagram) | 4 | 8 | 10 |
| Press pieces published or quoted | links logged here | 0 | 3 pitches sent | 1 | 2 |
| Google Business Profile verified | GBP dashboard | No | Yes | Yes | Yes |
| Quay House case study published | site | No (pending Phil's facts) | Facts received | Published | Published |

**Monthly AI rates** (added by the SEO engine on the first run of each month; see `AUTOMATION.md` step 10a)
| Month | Platform | Runs | Mention | Recommendation | Citation |
|---|---|---|---|---|---|
| Nov 2026 (baseline, 7 Nov) | web_search_proxy | 1 | 0/40 (0%) | 0/40 (0%) | 0/40 (0%) |
