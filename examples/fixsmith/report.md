# VentureForge Report: Fixsmith, an AI home-repair assistant

_Generated 2026-12-09 · model `claude-opus-5-5` · depth `standard` · 44 web searches · est. cost $16.89_

> AI-generated research. Figures marked as estimates are assumptions, and sources should be checked before you commit money.

## The idea

Source: I was doing some repair jobs around the house this week…it’s painfully obvious that I need this.
❌ Problem:
Things break - that’s kinda just how life goes. In fact, everything seems to be breaking right now (flights being grounded, Microsoft outages, everything getting hacked and so on). Fun times, eh?
But the breaks I’m talking about are a lot closer to home - a dishwasher breaking down, a suitcase wheel breaking, a zip breaking on a jacket. How often do we throw out perfectly good products because of one small problem with them? Here’s the idea.
✅ Solution:
Launch Fixsmith, an AI repair assistant. Upload photos, add the model number and describe the problem. It asks for another angle where needed, suggests what might be wrong and walks you through suitable repairs.
Need a part? Find original, compatible or second-hand replacements, with links to buy them. If nothing exists, help arrange a custom 3D-printed replacement for simple parts like knobs, covers and clips, with measurements and a maker’s design check.

## Contents

- [Idea Framing](#idea-framing)
- [Market Analysis](#market-analysis)
- [Competitive Landscape](#competitive-landscape)
- [Customer & Demand Signals](#customer--demand-signals)
- [Business Model & Unit Economics](#business-model--unit-economics)
- [Risks & Regulatory](#risks--regulatory)
- [Viability Verdict](#viability-verdict)
- [Strategy & Go-to-Market](#strategy--go-to-market)
- [Implementation Plan](#implementation-plan)

## Viability Verdict

**Verdict: PIVOT** · **Score: 39/100** · Confidence: medium

> The pitch as written, a broad AI repair assistant for everything from zips to dishwashers with 3D-printed parts, already exists in iFixit FixBot (free tier) and loses money on paid acquisition, so it should narrow to a technician-verified, right-first-time part service for out-of-warranty washers, dishwashers and dryers (plus non-sealed fridge faults), sold per repair and to small landlords; that version should only proceed if a $5-8k concierge test clears hard accuracy and conversion gates, and even then it is most likely a ~$300k-capital small business, with venture scale only via B2B triage.

| Dimension | Score (1-10) | Weight | Rationale |
|---|---|---|---|
| Market size and growth | 4 | 12% | Spend at stake is real: $4.7-7.4bn/yr in US appliance repair (IBISWorld $7.4bn 2026; Metastat $4.68bn 2024). It grows only 2.6-2.8% a year, and 58% of owners replace rather than repair. Fixsmith's own revenue pool is much smaller: consumer SAM is ~$30-90M/yr (~$50-150M with non-sealed fridge faults), year-3 consumer SOM is ~$0.5-2.5M, and B2B triage is ~$90-150M (estimate). Appliance CPI fell 4.1% YoY in July 2026 despite tariffs, which works against repair. |
| Problem severity and demand | 5 | 16% | The pain is acute and costly: ~$100 minimum technician fee, $180-275 average jobs, 3-7 day waits. People already pay $49-149 for human-backed advice (TruePro, Frontdoor). But each household hits the problem only 0.25-0.4 times a year, stated DIY intent shrinks from 89% to 38% when people actually plan a repair, and willingness to pay for AI-only software is $0-10. FixBot has only 257 US App Store ratings a year after launch. Most of the demand evidence is stated intent from surveys paid for by parts sellers. |
| Competitive landscape | 3 | 10% | There are 6+ AI repair apps priced from free to $49.99/mo. The leader is iFixit FixBot, with a free tier (14 messages and 10 photos a day), an $8.99/mo paid tier, and a white-label/API Enterprise tier that aims at both consumer and B2B. Parts retailers (PartSelect, RepairClinic) own the traffic and the data and could license FixBot within months. The B2B triage channel is already contested by Frontdoor/AHS video triage, Asurion+D&G, Bernard (YC) and Latchel/Haven for landlords. Free ChatGPT and Gemini anchor price at $0. |
| Differentiation and moat | 3 | 12% | The AI itself is no moat, since every competitor uses the same foundation models. The defensible gaps are narrow and copyable: a right-part guarantee, price comparison across retailers including used parts, published third-party appliance accuracy, one-off pricing, and repair-vs-replace maths. The only potential lasting asset is a proprietary outcome dataset (photo + model + part ordered + confirmed fix), which does not exist yet and needs consented data collection at scale. Parts data sits with retailers and distributors who can also copy the idea. |
| Unit economics and profitability | 3 | 16% | Gross profit per started diagnosis is ~$0.77 with affiliate links only and ~$1.31 with 70% drop-ship (estimate). Paid acquisition costs $2.86-7.14 per start on Google and ~$8.12 on Apple Ads, giving LTV:CAC of 0.1-0.38, so it never pays back. Consumer 3-year LTV is only ~$14.50-18.40. Only SEO (LTV:CAC 2.1-4.6) and creators (2.4-3.7) work, and both are unproven at volume. Blended gross margin falls to 19-21% once parts are booked at full value. Without a distributor deal at 18% or better, the business probably does not work. |
| Capital efficiency | 4 | 8% | Validation is cheap: a $5-8k concierge test with revenue from about day 14. Scaling is not: the lean case needs ~$300k and breaks even only at months 34-36 with ~$14k net in year 3. Base needs ~$1.3-1.5M and breaks even around months 42-48. Conservative loses ~$1.1M by year 3. Most of the capital buys a slow climb to a marginal small business. |
| Execution feasibility | 5 | 10% | An MVP is feasible ($15-30k if the founder codes, $60-120k outsourced), and the concierge test is simple to run. The hard parts are operational: licensing model-to-part data rather than scraping it, winning drop-ship terms from consolidating distributors (Marcone, Reliable, Encompass), sourcing technician reviewers, handling wrong-part disputes, and building SEO/creator distribution against PartSelect, RepairClinic and YouTube. The pitch also spreads across consumer, B2B, marketplace and 3D printing, which is the biggest self-inflicted risk. |
| Regulatory and external risk | 4 | 6% | The company carries liability for its AI's advice (Moffatt v. Air Canada; Garcia rejected a threshold First Amendment defence). Flood, shock and fire incidents invite insurer subrogation. FTC substantiation risk applies to any accuracy or guarantee claim (DoNotPay order). Selling parts directly adds seller product liability, technician escalation adds California BHGS and AB5 questions, and 3D printing adds IP and heat risk. Externally, search AI answers may cut clicks, the business depends on LLM APIs and affiliate terms, and replacement bias persists. Right-to-repair laws are a mild, slow tailwind. |
| Timing | 4 | 5% | Multimodal inference is now cheap and right-to-repair coverage is spreading (25.75% of Americans; California SB 244 covers appliances). But the AI repair category was claimed a year ago by FixBot (Dec 2025), a wave of wrapper apps has already flooded it, new-appliance prices are falling despite tariffs, and B2B appliance protection is consolidating (Asurion/D&G closed Oct 2026). The founder is late to generic AI repair and early only on proven appliance accuracy. |
| Founder fit | 5 | 5% | Unknown. All we know is that the founder personally felt the pain doing home repairs. The research gives no evidence of appliance-technician, AI-engineering, parts e-commerce or B2B sales experience, or of runway or location (the 'zip' spelling hints at the UK, which would shrink SAM to ~$6-18M). Fit depends on whether the founder can code (it cuts MVP cost 4x) and can recruit technicians and distributor partners. |

### Profitability snapshot
- **Revenue model:** Free AI quick diagnosis that earns through parts links. A $14.99 one-off Fix Pass (verified part, cross-retailer cheapest source, guided repair, technician chat, Right-Part Guarantee that refunds the Pass plus up to $10 shipping, never the part). Parts revenue, starting with affiliate links (6-7%) and moving to drop-ship (~20% margin) once a distributor deal exists. Landlord plan at $29/mo for up to 20 units. Enterprise triage pilots (about $5 per case plus $25 per avoided dispatch) only after accuracy data exists. 3D printing kept as a partner feature at most.
- **Gross margin:** Estimates by line: Fix Pass ~52% ($7.84 on $14.99 after fees, inference, technician escalation and guarantee); affiliate ~90%; drop-ship parts ~14%; landlord SaaS ~75%. Blended margin is ~41-61% in year 1 while parts volume is small, and falls to ~19-21% once drop-shipped parts are booked at full sale value. Gross profit per started diagnosis is ~$0.77 (affiliate only) to ~$1.31 (70% drop-ship).
- **LTV:CAC:** Consumer 3-year LTV is ~$14.50-18.40 (1.3 repairs). LTV:CAC is 0.12-0.38 on Google search ads and ~0.1-0.14 on Apple Search Ads, so paid channels never pay back. SEO is ~2.1-4.6, repair creators ~2.4-3.7, and founder-led Reddit has near-zero cash cost but doesn't scale. Landlord LTV is ~$435-725 against $150-300 CAC, giving 1.5-4.8 with 7-14 month payback. All are estimates pending real data.
- **Break-even:** Lean bootstrap (founder codes plus contractors, ~85% organic traffic): ~34-36 months. Optimistic: ~28-30 months. Base (team of 8 by year 3): ~42-48 months. Conservative (no distributor deal, 3.5% conversion): never; ~$1.1M cumulative loss by year 3.
- **Capital to start:** $5-8k for the 6-week concierge test, which is the only spend to commit now. $15-30k for an MVP if the founder codes ($60-120k outsourced). ~$300k total for the lean path to break-even. ~$1.3-1.5M for the base plan, justified only after at least 70% first-part-right is proven and a B2B pilot is paid.

### Key strengths
- The cost gap is concrete. A technician visit runs ~$100 minimum and $180-275 on average, while a DIY part ($20-120) plus a $14.99 Fix Pass sits under the ~15%-of-new-price amount US consumers think a repair is worth (NIM 2025).
- There is a validated price slot between free AI tools ($0-10) and human-backed advice ($49-149). A ~$15-29 technician-verified right-part offer that nobody currently sells exactly fits there.
- FixBot looks weak on appliances (it couldn't locate a thermal fuse; its parts come from iFixit's shallow appliance store). This leaves an opening for appliance depth and price comparison across PartSelect, RepairClinic, AppliancePartsPros, eBay and OEM sites.
- One-off pricing with a guarantee stands apart from the subscription-heavy field and from JustAnswer's trust problem (1.6 stars, hidden memberships).
- Validation is cheap and fast. A 50-case concierge test costs ~$5-8k and can earn revenue from about day 14, and it produces the first-part-right and visit-avoided data that B2B buyers would pay for.
- There is a credible B2B upside and possible exit. Warranty companies already pay to avoid dispatches (Frontdoor claims ~70% fewer unnecessary visits), and parts retailers and distributors are natural acquirers.

### Key risks
- Free substitutes are 'good enough' (FixBot free tier, ChatGPT/Gemini, YouTube), pushing Fix Pass conversion below the ~5-6% of starts the model needs.
- Paid acquisition is structurally unprofitable (LTV:CAC 0.1-0.38), so survival depends entirely on organic SEO and creators, at the same time as search AI answers are likely eroding clicks on symptom queries.
- The parts margin is the profit engine, and it depends on distributors in a consolidating supply chain. Affiliate-only (6-7%) requires ~520k starts a year to break even in the lean case.
- A parts retailer could add photo diagnosis via FixBot Enterprise white-label within ~6-12 months, which would erase the differentiation and the traffic.
- Many appliance faults (control boards, sensors, intermittent faults, connected-appliance failures at 87 per 100 units) can't be seen in photos, and LLMs can invent part numbers. Accuracy may stall below the 70% first-part-right needed for the guarantee to make economic sense.
- Liability for AI-generated advice: one flood, shock or fire incident traced to Fixsmith instructions could end the company. Disclaimers are unlikely to shield personal-injury claims.
- Demand is episodic with no retention flywheel. Brand memory must survive 3-5 years between breakdowns, and the 58% replacement default is reinforced by falling appliance prices.
- Scope creep across consumer app, landlord SaaS, enterprise API, parts marketplace and 3D-print network before any one of them is proven.
- Even success is small. The lean case reaches ~$2.5M revenue and ~$14k net in year 3, and the base case still loses ~$386k in year 3, so the outcome may not justify the founder's time unless B2B works.
- Geography is unresolved. If the founder is UK-based, the addressable market is roughly one-fifth the size, and US parts and affiliate infrastructure may not transfer.

### Kill criteria (stop or pivot if...)
- Concierge test (50 real washer, dishwasher or dryer cases, technician-reviewed): first-part-right rate below 70%. Stop the consumer product and the guarantee.
- Blind 30-case benchmark against FixBot Free, ChatGPT and homemd: Fixsmith not at least 15 percentage points ahead on correct fault plus correct part number. Stop positioning on accuracy; the product has no edge.
- Smoke test after $1-2k of search spend: fewer than 5% of diagnosis starts (or of landing visitors offered a $19 verified-part match) pre-pay. Treat the consumer app as lead generation only and pivot to landlord or B2B, or stop.
- Google Keyword Planner on 20 brand x symptom seed queries: median CPC above $3, or total symptom-query volume below 500k a month. Paid and SEO demand is too thin or too expensive.
- No written drop-ship terms at 18% or better net margin from at least one distributor (Marcone, Reliable Parts, Encompass) by the end of month 3. Do not build toward the lean plan on affiliate economics alone.
- By month 9: fewer than 10k diagnosis starts a month from SEO and creators, or blended cost per start above $0.50. Stop consumer spend.
- Fewer than 60% of Fix Pass payers, or fewer than 10% of all starts, buy the part through Fixsmith links during the concierge test and the first 3 months.
- Right-Part Guarantee payouts above 20% of Fix Pass revenue for two consecutive months.
- Fewer than 3 of 10 self-managing landlords (3-25 units) agree to a paid pilot at $29/mo. Drop the landlord segment.
- Any safety incident (shock, fire, gas, flood) causally linked to Fixsmith instructions. Halt that repair category immediately pending counsel and insurer review. If two occur in 12 months, stop guided repairs altogether.
- Founder interviews: fewer than 40% of 20 recent appliance-failure owners bought a wrong or unneeded part. The core 'right part first time' pain is not real enough.

### Assumptions to validate first
| Assumption | Cheapest test | Success threshold |
|---|---|---|
| Photos plus model number plus description give an accurate enough diagnosis and part match for out-of-warranty washers, dishwashers and dryers. | Concierge test: founder plus a contract technician ($40-60/hr, 8-15 minutes a case, ~$1.3k total) handle 50 real cases from r/appliancerepair, local Facebook groups and friends, then confirm outcomes 7-14 days later. | At least 70% first-part-right confirmed by the user after the repair; at least 80% of cases have a readable model number. |
| Fixsmith is materially better than free alternatives on appliance cases. | Blind benchmark: run 30 of the concierge cases through FixBot Free, ChatGPT, homemd and the Fixsmith prototype, with a technician scoring correct fault plus exact part number. | Fixsmith at least 15 percentage points ahead of the best free tool on correct fault plus part number. |
| Users will pay a one-off fee for a verified part match and guarantee rather than use free tools. | Landing page plus $1-2k of Google search ads on brand x symptom queries, offering a $14.99 Fix Pass and a $19 technician-verified match, with a $39-49 video tier alongside. | At least 5% of diagnosis starts pre-pay at $14.99 or more; cost per paid customer under $40 in the test. |
| Search demand is large and cheap enough at the moment of breakage. | Google Keyword Planner and Google Trends pull for 20 seed queries (brand x not draining, won't start, error code, not spinning, not heating), 1-2 days. | More than 500k monthly searches across the query set, with median CPC below $2. |
| A distributor will drop-ship OEM parts at a margin that makes parts the profit engine. | Email and call partnership teams at Marcone, Reliable Parts and Encompass, plus the PartSelect and RepairClinic affiliate programs, requesting written terms and data-feed access. | At least one written drop-ship offer at 18% or better net margin with a product data feed, and affiliate approval from at least 2 retailers at 6% or better. |
| Diagnosed users will actually buy the part through Fixsmith and complete the DIY repair. | Track the concierge cohort: tagged affiliate links plus a follow-up survey at day 14. | At least 60% of payers buy through Fixsmith links, and at least 25% of all diagnosed users report a successful self-repair. |
| Low-cost organic channels (fault-code SEO pages, repair YouTubers) can deliver starts at under $0.50 each. | Publish 50 model and fault-code pages, and pitch 10 appliance-repair YouTubers on a 30% revenue share; measure over 90 days. | At least 2k starts a month by day 90, trending to 10k a month by month 9, at under $0.50 per start. |
| Small landlords will pay a subscription for tenant photo triage. | 10 discovery calls with self-managing landlords from r/Landlord and BiggerPockets, closing on a paid 3-month pilot at $29/mo. | At least 3 of 10 sign a paid pilot; at least 1 documented avoided technician visit per pilot within 90 days. |

## Idea Framing

*Assumptions: US market, USD, as of December 2026. Your wording ("zip" rather than "zipper") suggests you may be in the UK. If so, tell me, because the parts suppliers, regulations and price figures below would all change. Figures marked **[unverified]** come from my prior knowledge, not from a source I checked in this session. Confirm them before you rely on them.*

### 1. One-sentence pitch and job-to-be-done

**Pitch (sharpened):** Fixsmith tells US homeowners what is broken in an out-of-warranty appliance from photos and the model number. It then gets them the right part on the first try, so they can fix it themselves for much less than a service call.

**Job-to-be-done:** *"When something I own breaks, help me decide quickly whether it's worth fixing. If it is, get it working again for the least money, time and risk, and tell me honestly when I should call a pro or replace it."*

**What changed from the raw idea:** the raw idea covers dishwashers, suitcase wheels and jacket zips. Those differ in value by about 100x. A broken zip costs about $15 at a tailor. A dishwasher service visit costs hundreds of dollars. Willingness to pay depends on two things: the cost of the professional alternative, and the cost of replacing the item. I would start where both are high and the parts data is well structured. That means major appliances, where model numbers map to exploded parts diagrams. Soft goods and 3D-printed parts are later experiments, not the launch.

### 2. Target customer

**Beachhead:** US owner-occupiers with an out-of-warranty dishwasher, washer or dryer who are willing to do a 30–60 minute repair if someone tells them exactly what to do.

| | Estimate | Arithmetic / assumption |
|---|---|---|
| Owner-occupied US households | ~86M | ~132M households × ~65% homeownership **[unverified Census figures]** |
| Repair-worthy failures per year, these 3 appliance types (estimate) | ~21M | 86M × 3 appliances ÷ ~12-year life × ~1 repair-worthy failure per lifetime **[assumption]** |
| DIY-willing share (estimate) | 20–30% | **[assumption, which the test needs to establish]** |
| **Beachhead DIY repair events per year (estimate)** | **~4–6M** | 21M × 20–30% |

**How they buy today:** at the moment something breaks, they search Google or YouTube for the symptom (e.g. "Bosch dishwasher not draining E24"). They then use a parts retailer's model-number lookup (PartSelect, RepairClinic, AppliancePartsPros, Sears PartsDirect) and pay per part, usually $20–$150 **[unverified range]**. Buying is driven by intent and is episodic. Nobody shops for a repair app before something breaks.

**Adjacent segments, in rough order:**
1. **Small landlords and property managers.** They pay for every technician visit, and tenants already send photos. B2B, with a clear ROI of visits avoided.
2. **Home-warranty companies, appliance makers and retailers' protection plans.** They pay technicians per dispatch, so photo triage before dispatch is directly worth money. This is the likeliest scaling path.
3. **Owners of discontinued or vintage appliances who need "unfindable" plastic parts.** This is where 3D printing fits.
4. **Consumer electronics.** iFixit's home turf, so avoid it.
5. **Soft goods** (luggage, zips, outdoor gear). Low value per repair, and brand warranties and local cobblers or tailors already cover much of it.

### 3. The problem

- **Pain:** high, but short-lived. A broken dishwasher or washer disrupts daily life, and the decision has to be made in days.
- **Frequency:** low per household. My estimate is about 0.25–0.4 appliance failures per household per year (same arithmetic as above). That is good for intent and bad for retention or subscriptions.
- **Cost today (estimates):** a technician visit is typically $150–$400 including the call-out fee **[unverified, based on Angi/HomeAdvisor-type ranges]**. The DIY part is often $20–$120. A new mid-range dishwasher is roughly $600–$1,000 **[unverified]**. The hidden costs are 2–7 days without the appliance and the risk of ordering the wrong part.

**How they solve it now:**

| Option | What it does well | Where it fails |
|---|---|---|
| Google / YouTube | Free; covers common faults | Hard to tell which video matches *your* model and fault |
| PartSelect / RepairClinic model lookup | Accurate parts for each model, how-to videos | You have to diagnose the fault yourself; no photo triage **[unverified, so check their current features]** |
| ChatGPT / Gemini with photos | Free, multimodal, already in people's pockets | Not grounded in manuals; may suggest made-up part numbers |
| **iFixit FixBot** | Grounded AI, with photos, parts and guides | See below. This is the main competitive threat |
| Call a technician / home warranty | Little risk to the owner | $150–$400 per visit (estimate), days of waiting |
| Replace the item | Fast, certain | Expensive; throws away a working machine |

**The competitive fact that changes the framing:** iFixit launched FixBot in December 2025. It identifies the device from a photo, diagnoses the problem, and links to parts and guides. It is [built on iFixit's 125k repair manuals](https://www.ifixit.com/News/114700/introducing-fixbot). iFixit says it [supports more than 72,000 products](https://9to5mac.com/2025/12/09/ifixit-launches-fixbot-ai-repair-helper-with-free-and-paid-versions/), and it markets FixBot as covering [everything from appliances to vehicles](https://www.trendwatching.com/innovations/with-its-new-fixbot-ifixit-turns-to-ai-to-scale-community-expertise).

The pricing sources disagree:
- Launch coverage said the paid tier would be [$4.99/month](https://www.macrumors.com/2025/12/09/ifixit-ios-app/).
- A 2026 comparison page lists [$8.99/month or $79.99/year](https://www.stork.ai/alternatives/ifixit) on top of a free tier.
- Checking iFixit's current pricing page would settle it.

Either way, the generic "AI repair assistant" already exists from the most trusted brand in repair. Fixsmith needs a narrower edge than that.

### 4. Value proposition and why now

**Value proposition for the beachhead:** "Right diagnosis, right part, first time, or we tell you to call a pro." The measurable promise is about $100–$300 saved per successful repair (technician visit minus part cost, both estimates) and a fix within 2–4 days instead of a week. The possible edge over iFixit, which still needs testing, is depth in appliances: symptom → fault-code → part matching across the parts distributors. iFixit's strength has historically been phones and laptops **[my read, not verified for FixBot's appliance accuracy]**.

**Why now:**
- **Technology:** multimodal models now do usable visual triage at a cost of cents per session **[unverified cost; benchmark it]**. The catch is that iFixit and the general-purpose assistants have the same models, so this is not a moat.
- **Regulation (US):** electronics right-to-repair laws are spreading. About [25.75% of Americans were covered by Jan 2026](https://pirg.org/articles/more-than-one-quarter-of-americans-covered-by-right-to-repair-come-jan-1/), and [Texas's law took effect in September 2026](https://www.wastedive.com/news/right-to-repair-bills-2026-electronics-automotbiles-wheelchairs/809993/). California's SB 244 [covers electronics *and appliances*](https://plainregwatch.com/guides/right-to-repair/), requiring parts, tools and documentation. But coverage of appliances is patchy: some state laws [exclude refrigerators, ovens, AC units and similar](https://appliancenews.org/right-to-repair-state-update-appliances/). More available manuals and parts improve Fixsmith's data and supply over time.
- **Regulation (EU/UK, if relevant):** the EU Right to Repair Directive had to be [transposed into national law by 31 July 2026](https://repair.eu/news/the-right-to-repair-directive/), and an [EU online repair platform is expected in 2027](https://fixfirst.io/blog/eu-right-to-repair-directive-explained). That platform could be a channel or a free competitor.
- **Cost pressure:** tariffs on steel and appliances since 2025 have reportedly raised prices for new appliances **[unverified, check current CPI data for appliances]**. That would make repairing look relatively better.

### 5. Candidate business models

| Model | How money flows | Estimated revenue per repair | Verdict |
|---|---|---|---|
| **A. Free diagnosis → parts commerce** | Affiliate commission at first, then your own margin via a drop-ship distributor | Affiliate: $60 average order × 3–8% = **$2–5**. Own margin: $60 × ~25% = **~$15** (all assumptions) | **Start here**, in a hybrid with B |
| **B. Paid "Fix Pass" per repair** | $9.99–14.99 for one repair: diagnosis, part verification, guided fix, escalation to a human technician by video | ~$10–15 | Charging per repair fits how rarely people need this. Subscriptions don't (iFixit already sells one) |
| **C. B2B triage API / white-label** | Home-warranty companies, property managers and appliance makers pay per resolved case or per visit avoided | Maybe $20–40 per case avoided, if a visit costs them $150–300 **[estimate]** | Best economics, but needs proven accuracy data first. This is the 12–24 month target |
| *(D. 3D-print marketplace)* | Take rate on custom parts | ~$3–8 on a $25 part (estimate) | Not a standalone business. Keep it as a feature for retention and PR |

**Recommendation:** start with A + B for dishwashers, washers and dryers only. The aim of the consumer phase is not mainly revenue. It is to produce the two numbers a B2B buyer will pay for: **first-part-right rate** and **visit-avoided rate**.

The consumer ceiling matters. At about $15 per repair, $10M a year in revenue needs about 667k paid repairs ($10M ÷ $15). That is about 13% of the ~5M beachhead DIY events, which is an implausible share for a new app. So a consumer-only Fixsmith is most likely a small business. Venture scale probably requires model C.

### 6. Riskiest assumptions, ranked

| # | Assumption | Why it could fail | Cheapest test / kill signal |
|---|---|---|---|
| 1 | **Users will pick Fixsmith over free ChatGPT/Gemini and iFixit FixBot** | Same underlying models; iFixit has the brand and 125k guides | Blind comparison on 50 real appliance cases. Kill if Fixsmith isn't clearly better on correct diagnosis + correct part |
| 2 | **Photos + model number + description give an accurate enough diagnosis** | Many appliance faults are electrical or intermittent and invisible in photos; the wrong part means returns and lost trust | Concierge test: 30–50 real cases with a technician reviewing. Target ≥70% first-part-right (my threshold, adjustable) |
| 3 | **Diagnosed users will actually do the repair themselves** | Fear of mains power, gas or water; time; tools | Of diagnosed users, the % who order a part and report success. Kill if <25% |
| 4 | **Revenue per repair can cover the cost of acquiring a user** | Need is episodic, there is no repeat use, affiliate rates are thin | Pre-sell the Fix Pass and measure conversion; compare with paid-search cost per click on "[brand] dishwasher not draining" queries |
| 5 | **Users can be reached cheaply at the moment of breakage** | SEO is dominated by PartSelect, RepairClinic and YouTube; AI answers in search are cutting click-through | Run $1–2k of search ads plus Reddit/YouTube-comment seeding; measure cost per started diagnosis |
| 6 | **Model-to-parts data and affiliate/drop-ship access are available** | Parts distributors may not license diagrams or may offer poor affiliate terms | Contact 3–5 parts sellers/distributors **[e.g. Marcone, Encompass, Reliable Parts, unverified as willing]** |
| 7 | **3D-printed parts can fit and survive at an acceptable price and speed** | Dimensions from photos are imprecise; PLA softens at around 60°C (so it can fail inside a dishwasher); food-contact and liability issues | 10 real knob/clip jobs via a maker network or Craftcloud. Need >80% fit first time, <$30, <7 days |
| 8 | **Liability stays manageable** | Advice that leads to a shock, gas leak or flood | Legal review; exclude gas, refrigerant and mains-wired repairs at launch |

### 7. Clarifying questions for you

1. **Where are you based, and where would you launch?** US, UK and EU differ on parts suppliers, right-to-repair rules and the EU platform coming in 2027.
2. **What is your edge?** Are you an appliance technician, an AI engineer, someone who has run e-commerce or a parts business, or something else? This decides whether the moat can be data, distribution or operations.
3. **In your own repairs this week, which step hurt most:** diagnosing, finding the part, or doing the fix? Which items were they?
4. **Venture-scale company or profitable small business?** The consumer-only path probably tops out low. The B2B path is slower but bigger.
5. **Is the 3D-printing piece the thing you're actually excited about?** If so, the beachhead becomes "unfindable plastic parts," which is a different customer, a different risk ranking and a different business.
6. **Budget and runway** before you need revenue, and are you willing to do a manual concierge test (you plus a technician answering cases) for 4–6 weeks?
7. **Do you have access to any of these:** appliance technicians, a home-warranty company, property managers, or a maker network?

## Market Analysis

*Basis: US market, USD, as of December 2026. **[unverified]** marks figures from my prior knowledge that I could not check in a source. "Estimate" marks my own arithmetic. Every input is listed so you can change it and redo the math.*

### 1. What counts as "the market"

Fixsmith doesn't sell repairs. It sells the **diagnosis, the decision and the part** that come before a repair. Two numbers are often mixed up here, so I keep them separate:

- **Spend at stake:** what Americans pay to deal with broken appliances. This is large.
- **Fixsmith's revenue pool:** what a diagnosis-and-parts layer can actually charge. This is much smaller, and it is the number that matters.

**Anchor facts:**

| Fact | Figure | Source / age |
|---|---|---|
| US appliance repair industry revenue | $7.4bn (2026) | [IBISWorld, 2026 edition](https://www.ibisworld.com/united-states/industry/appliance-repair/1710/) |
| Same industry, earlier edition | $6.5bn (2024), with a forecast *decline* | [IBISWorld, earlier edition](https://www.ibisworld.com/industry-trends/market-research-reports/other-services-except-public-administration/repair-maintenance/appliance-repair.html) |
| US home appliance repair **and parts** | $4.68bn (2024) → $5.62bn by 2031, 2.6% CAGR | [Metastat via openPR](https://www.openpr.com/news/3698635/us-home-appliance-repair-and-parts-market-size-to-rake-usd-5-623-3) (press-release grade, ~2 years old) |
| US home warranty providers | $4.6bn (2025), +1.8% that year, 3.9% 5-year CAGR | [IBISWorld](https://www.ibisworld.com/united-states/industry/home-warranty-providers/4785/) |
| Appliance repair businesses | 37,453; no firm holds more than 5% share | [IBISWorld 2026](https://www.ibisworld.com/united-states/industry/appliance-repair/1710/) |

**Where the sources conflict:**
- The IBISWorld industry code (NAICS 81141) also covers lawnmowers, garden equipment and commercial clients, so it **overstates** household appliance repair.
- The Metastat figure is lower but comes from a weaker source.
- I use **$4.7–7.4bn** as the range for spend at stake. Buying the IBISWorld product-segment breakdown (household washers, dryers and refrigerators only) would narrow it.

### 2. TAM, SAM, SOM

**Shared inputs:**

| Input | Value | Basis |
|---|---|---|
| US households | ~132M | **[unverified Census]** |
| Owner-occupied share | ~65% | **[unverified Census]** |
| Households with a large appliance that stopped working | 60% within 5 years, so ≥12% per year | Consumer Reports survey via [Bozmanfix](https://bozmanfix.com/appliance-repair-statistics/) (secondary source; survey date not stated) |
| Of those: replaced / repaired | 58% / 36% | same |
| Share of pro repair calls: washer / dishwasher / dryer / fridge | 23.5% / 13.9% / 10.6% / 36.0% | [Bozmanfix, 68,864 calls, 2023–Oct 2026](https://bozmanfix.com/appliance-repair-statistics/) (Southeast-heavy, so a proxy only) |
| Share who would DIY | 29–38% | 38% of US respondents planning a repair said they would DIY ([TWICE survey, ~late 2024](https://www.twice.com/product/appliances/survey-americans-appliance-preventative-maintenance)); 29.2% of Canadians who repair do it themselves ([Équiterre, cited in an FTC filing](https://downloads.regulations.gov/FTC-2022-0061-0033/attachment_2.pdf)) |
| Fixsmith revenue per paid repair | $20–30 (estimate) | $10–15 Fix Pass plus ~$10–15 parts margin. Affiliate-only would be $2–5 |
| Take rate for a diagnosis/parts layer | 10% (assumption) | My marketplace-style assumption. Change it freely |

**Correction to the framing stage.** The framing estimated ~21M repair-worthy events per year for just three appliance types. Consumer Reports implies about **16M households per year with any large-appliance failure** (132M × 60% ÷ 5). I now use **16–25M failure events per year across all large appliances**. The upper end allows for households with more than one failure and for recall bias. **This cuts the beachhead roughly in half.**

| Layer | Bottom-up (buyers × price × frequency) | Top-down (cited spend × share) | Estimate to use |
|---|---|---|---|
| **TAM**: all US large-appliance failures, consumer | 16–25M events/yr × $20–30 = **$320M–$750M** | $4.7–7.4bn repair spend × 10% take = **$470M–$740M** | **~$0.3–0.75bn/yr** |
| **SAM**: washer, dishwasher and dryer failures in owner-occupied homes, DIY-willing | 16–25M × 48% (3 types) × 65% owners × 29–38% DIY = **1.4–3.0M events** × $20–30 = **$29M–$89M** | $4.7–7.4bn × 48% × 65% = $1.5–2.3bn segment spend; × 30% DIY = $0.44–0.69bn; × 10% take = **$44M–$69M** | **~$30–90M/yr** |
| SAM if fridges are added (non-sealed-system faults only: ice makers, defrost, fans) | Same math at 84% share = **2.5–5.2M events** → **$50M–$156M** | | **~$50–150M/yr** |
| **SOM**: year 3, consumer only | 1–3% of 1.4–3.0M SAM events = 14k–90k paid repairs × $20–30 = **$0.3M–$2.7M** | $44–69M × 1–3% = **$0.4M–$2.1M** | **~$0.5–2.5M/yr** |
| **B2B triage TAM** (separate pool) | Home warranty: $4.6bn × 55% loss ratio × 40% appliance share ÷ $300 per claim ≈ 3.4M claims. At $5 screening fee + 15% avoided visits × $30 ≈ **$32M**. Landlords: ~46M renter households × 12% failures × $10–20 ≈ **$55–110M**. All inputs except the $4.6bn are assumptions | n/a | **~$90–150M/yr**, plus appliance-maker warranty service (not sized) |

**How to read this:**
- The 1–3% SOM share is an assumption. It is plausible for a new app competing with free LLMs and iFixit FixBot. It is not a prediction.
- **The single most important finding is the fridge row.** Fridges are 36% of pro repair calls, the largest single category. Many fridge faults (ice makers, defrost heaters, fan motors) involve no refrigerant. Including them at launch roughly doubles the SAM.

### 3. Growth, maturity, drivers and headwinds

**Maturity:** the underlying category is **mature, fragmented and slow-growing**.
- Repair services grew at a [2.8% CAGR from 2021 to 2026](https://www.ibisworld.com/united-states/industry/appliance-repair/1710/). Repair and parts together are forecast at [2.6% a year](https://www.openpr.com/news/3698635/us-home-appliance-repair-and-parts-market-size-to-rake-usd-5-623-3).
- DIY parts e-commerce is also mature. Repair Clinic lists 4M+ parts and PartSelect 2M+ across 175+ brands ([Liberty Home Guard, 2026](https://www.libertyhomeguard.com/blog/home-maintenance/top-websites-for-buying-appliance-replacement-parts/)).
- Only the **AI-diagnosis layer** is new, and iFixit's FixBot launched in it in Dec 2025.

**Drivers:**

| Driver | Evidence | Strength |
|---|---|---|
| Repair is too expensive at pro prices, and DIY closes the gap | US consumers consider a repair reasonable at about **15% of the new price** ([NIM, 7-country survey, Feb–Mar 2025](https://www.nim.org/en/studies/detail/repair-or-buy-new)). For a $700 dishwasher that is ~$105. The median pro dishwasher job is **$245** ([Bozmanfix, 2023–2026](https://bozmanfix.com/appliance-repair-statistics/)). A DIY part ($20–120, unverified) plus a $10–15 Fix Pass fits under the threshold | **Strong. This is the core thesis** |
| Paying for the diagnosis visit is the pain point | Pro jobs average about [$180 nationally, with ~$100 minimum fees](https://www.angi.com/articles/should-i-repair-or-replace-my-broken-appliance.htm). Washers cost [$180–250](https://www.angi.com/articles/how-much-washing-machine-repair-costs.htm) (Angi, 2026). A $99 diagnostic fee is standard ([Bozmanfix](https://bozmanfix.com/appliance-repair-statistics/)) | Strong |
| Connected appliances break more | 87 problems per 100 connected units vs 63 for non-connected (JD Power, Sept 2025, via [Bozmanfix](https://bozmanfix.com/appliance-repair-statistics/)) | Mixed: more failures, but control-board faults are harder to diagnose from photos |
| Tariffs push up new-appliance prices | Six makers raised prices 3.5–12% in June–Aug 2026, citing a 25% Section 232 tariff ([Yale Appliance](https://blog.yaleappliance.com/appliance-prices-2026)) | **Weak so far** (see headwinds) |
| Right to repair | [~25.75% of Americans covered by Jan 2026](https://pirg.org/articles/more-than-one-quarter-of-americans-covered-by-right-to-repair-come-jan-1/). California's SB 244 [covers appliances](https://plainregwatch.com/guides/right-to-repair/). Some states [exclude major appliances](https://appliancenews.org/right-to-repair-state-update-appliances/) | Slow and long-term; mainly improves manual and parts data |

**Headwinds:**
- **Replacement bias.** 58% of people replace a broken large appliance. The top reasons are "too old" (43%) and "replacing is cheaper" (42%) ([via Bozmanfix](https://bozmanfix.com/appliance-repair-statistics/)).
- **Prices for new appliances are not actually rising.** Despite the tariffs, major-appliance CPI was **down 4.1% year on year in July 2026** ([Appliance News, Aug 2026](https://appliancenews.org/major-appliance-prices-july-2026-cpi-tariffs/)). Laundry was up only [0.3%](https://appliancenews.org/appliance-prices-tariffs-ai-chip-demand/). So the "tariffs make repair win" story has not shown up in the data yet. Promotions on new appliances work against repair.
- **Sustainability barely motivates US buyers.** NIM found environmental reasons are [much less important in the US](https://www.nim.org/en/studies/detail/repair-or-buy-new) than in Germany, Austria or France. Marketing should lead with cost, not green messaging.
- **Free substitutes.** General LLMs, YouTube, and FixBot at [$4.99/month or $50/year](https://www.pcworld.com/article/3002716/dropped-it-smashed-it-ifixits-new-ai-powered-app-can-help-you-repair-it.html) set the price anchor near zero.
- **Searchers may never reach the site.** AI answers in search are probably reducing clicks on repair queries **[unverified]**.

### 4. Key changes in the last 24 months (Dec 2024 – Dec 2026)

- **Dec 2025:** iFixit launches FixBot, which does photo diagnosis linked to its guides and parts. It is the first branded consumer AI repair assistant at scale.
- **Sept 2025:** JD Power publishes its first US appliance reliability study, giving the first public benchmark for failure rates in connected appliances.
- **2025–26:** EU Ecodesign Regulation takes effect June 2025 ([NIM](https://www.nim.org/en/studies/detail/repair-or-buy-new)). The deadline to transpose the EU Repair Directive was [31 July 2026](https://repair.eu/news/the-right-to-repair-directive/). An EU repair platform is [expected in 2027](https://fixfirst.io/blog/eu-right-to-repair-directive-explained).
- **2026:** Texas's right-to-repair law takes effect ([Sept 2026](https://www.wastedive.com/news/right-to-repair-bills-2026-electronics-automotbiles-wheelchairs/809993/)). Section 232 appliance tariffs bring list-price increases, but shelf prices fall anyway.
- **Technology:** multimodal models are now cheap enough to run per session. Every competitor has the same models, so this is not a moat.

### 5. Customer segments

| Segment | Size (estimate) | Willingness to pay | Accessibility | Priority |
|---|---|---|---|---|
| **DIY owner-occupiers: washer, dishwasher, dryer (+ fridge non-sealed faults)** | 1.4–3.0M events/yr (2.5–5.2M with fridges) | Low to medium: $10–15 per repair, inside a total budget of ~15% of the new price | Hard. Demand is episodic, and SEO is dominated by parts retailers and YouTube | **Beachhead** (proves accuracy data) |
| Owner-occupiers who would otherwise replace | Part of the 58% who replace; maybe 3–5M events/yr | Low. They first need persuading that repair is worth it | Hard | Upside if a "repair or replace" verdict converts them |
| Small landlords / property managers | ~5.5M renter-unit failures/yr (46M renter households **[unverified]** × 12%) | Medium: they pay the ~$180–280 visit themselves | Medium. Reachable through property management software and landlord forums | **First B2B test** |
| Home-warranty companies | ~3.4M appliance claims/yr (estimate) in a $4.6bn industry | High per avoided dispatch ($20–40, estimate) | Low. Long sales cycles, and buyers need accuracy proof | Year 2+ |
| Appliance makers / retailer protection plans | Not sized; in-warranty dispatch volume unknown | High | Very low until accuracy data exists | Year 3+ |
| Independent repair technicians | 37,453 businesses | Medium. A diagnosis or parts tool saves truck rolls | Medium. Trade groups and forums | **Overlooked.** Worth a test as a pro tool |
| Vintage / discontinued parts (3D printing) | Small; not sized | High per part, few cases | Niche communities | Feature, not a market |

### 6. Geography

- **US:** largest pool, with big parts retailers that already have model-number lookups. Right to repair for appliances is patchy. The founder's best choice *if* the concierge test can run here.
- **UK:** in the UK, as in the US, large appliances are [by far the most-repaired category](https://www.nim.org/en/studies/detail/repair-or-buy-new), and willingness to pay for repair is also ~15% of the new price. The market is roughly a fifth the size of the US: ~28M households **[unverified]**, so SAM would be about $6–18M by the same math. The EU directive does not apply post-Brexit.
- **EU:** strongest regulatory tailwind. But the official 2027 EU repair platform could become a free competitor, and there are many languages and parts ecosystems.

**Recommendation:** launch wherever you can personally run the concierge test with local technicians and buy parts. Your spelling suggests that may be the UK. The UK is acceptable for proving the first-part-right and visit-avoided rates, which carry over to other countries. But the US is the market that makes the revenue numbers work, so plan the parts integrations to work in both.

### 7. Bottom line

- **The spend at stake is real:** $4.7–7.4bn a year in US appliance repair, with a clear pricing gap. DIY plus guidance fits under the ~15% of new price that consumers will pay, and pro repair doesn't.
- **The reachable consumer market is small:** SAM of ~$30–90M (up to ~$150M with fridges) and a year-3 SOM of about **$0.5–2.5M in revenue**. That supports a profitable small business at best. It cannot support a venture-scale company, and it is about half what the framing stage implied.
- **Venture scale depends on B2B:** the triage pool for landlords, home-warranty companies and appliance makers is ~$90–150M+ (estimate). It needs proof of accuracy first.
- **What would settle it:**
  1. A 50-case concierge test showing a first-part-right rate of at least 70%.
  2. A conversation with one home-warranty or property-management buyer to confirm their dispatch volumes and what an avoided visit is worth.
  3. Buying the IBISWorld segment breakdown to confirm the household share of the $7.4bn.

If you want a venture-scale company, treat the consumer app as the way to collect accuracy data, not as the business itself.

## Competitive Landscape

*Scope: US consumers and USD. Prices were checked in December 2026 unless noted. Items marked **[unverified]** come from my prior knowledge or a secondhand source, so confirm them before acting on them. Arithmetic marked **(estimate)** shows its inputs so you can change them.*

### Bottom line

- **Building a "photo → diagnosis → repair steps" AI is now easy, and that alone won't set Fixsmith apart.** I found at least six AI repair assistants aimed at consumers, priced from free to $49.99/month. The strongest is iFixit's, and it has a free tier.
- **The asset that's hard to copy is appliance parts data plus the buyer's intent at the moment of purchase.** PartSelect, RepairClinic and similar retailers hold it, along with distributors that are consolidating (Marcone, Reliable Parts). None of them has a well-known AI diagnosis front-end yet **[unverified; check each site]**. That makes them both the biggest threat and the likeliest buyer.
- **The B2B path from the framing (triage for warranty companies and landlords) is already contested.** iFixit sells a white-label Enterprise tier. Frontdoor runs expert video triage. Asurion has just bought Domestic & General. A YC startup is building AI for appliance servicers.
- **The gaps I can see are narrower than "AI repair assistant":** a guaranteed first-time-right part across all retailers, one-off per-repair pricing, published appliance accuracy data, and repair-vs-replace maths.

### Who's in the market

**Direct: AI repair assistants**
1. **iFixit FixBot.** The main threat.
2. **Appliance Repair AI** (Appliance Repair Academy). The only one I found that focuses only on appliances.
3. **homemd.ai.** Matches parts at Home Depot; covers the whole home.
4. **EzFix.ai.** Cheap one-shot diagnosis.
5. **Toolbox Repair.** Takes video input and grades safety risk.
6. **Fix It – Repair Anything w/ AI.** A generic iOS app.
7. **ChatGPT / Gemini.** General-purpose, free, and already on people's phones.

**Indirect: other ways to get the same job done**
8. **Parts retailers with model-number lookup:** PartSelect, RepairClinic, AppliancePartsPros, Sears PartsDirect.
9. **Frontdoor app** (American Home Shield, built on Streem). Live video calls with a human expert.
10. **JustAnswer.** Paid Q&A with appliance experts.
11. **Protection plans and home warranties:** Asurion (now including D&G), American Home Shield and others.
12. **Hint.** An AI home-management platform, adjacent to this space.

**Substitutes**
13. **YouTube, Reddit and appliance forums.** Free, but you have to work out which video matches your model.
14. **Local technician, booked direct or through Angi/Thumbtack.** A service call typically costs [$150–$300 before parts or labour](https://homemd.ai/guides/best-ai-home-repair-tools). That figure comes from a competitor's blog.
15. **Replace the item, or live with it broken.** This is the real default, and I found no data on how often people choose it.

### Comparison table

| Company | Positioning | Target customer | Pricing | Funding / size signals | Strengths | Weaknesses |
|---|---|---|---|---|---|---|
| **iFixit FixBot** | AI repair helper built on iFixit's guides | DIYers; repair shops and enterprises via FixBot Pro | Free tier, then Enthusiast at [$8.99/mo or $79.99/yr](https://www.ifixit.com/go/fixbot). Team plans at [$30/user/mo; Enterprise custom with white-label and API](https://fixbot.pro). Free tier allows [14 messages and 10 photos a day](https://www.ifixit.com/Info/FixBot_Pro) | Private. Team billing runs through a separate "iFixit Diagnostics" entity ([source](https://www.ifixit.com/Info/FixBot_Pro)). Revenue and funding not found | Most trusted repair brand; app on web, iOS and Android; photo and voice; covers appliances; already selling to B2B | Reviewers found it thin on appliances; parts come from the iFixit store, whose appliance range is shallow **[unverified]**; price rose ~80% from the [$4.99/mo launch price](https://www.pcworld.com/article/3002716/dropped-it-smashed-it-ifixits-new-ai-powered-app-can-help-you-repair-it.html) |
| **Appliance Repair AI** | Appliance-only AI with model-tag scan and an error-code table | Trainee technicians and DIYers | [$49.99/mo, $299.99/yr, or $9.99 for a 24-hour pass](https://apps.apple.com/us/app/appliance-repair-ai/id6780178224) | Bundled with a [$949 technician course](https://www.appliancerepairacademy.org/blog/ai-diagnostic-adoption-is-changing-appliance-repair); [100+ Android downloads since July 2026](https://www.appbrain.com/app/appliance-repair-ai/org.appliancerepairai.app) | Deep appliance focus; claims >90% accuracy on 163 test scenarios (self-graded); has a one-off pass | Tiny traction; expensive subscription; no parts commerce found |
| **homemd.ai** | Whole-home AI diagnosis with parts matched at Home Depot | Homeowners; small landlords via email triage | Free; Plus $7.99/mo; Pro $19.99/mo, per [its own comparison page](https://homemd.ai/guides/best-ai-home-repair-tools) (Apr 2026) | Not found | Links to parts with prices; rates repairs as DIY or call a pro; tenant-email triage for landlords | Parts from Home Depot only; no native app; Home Depot carries few appliance OEM parts **[unverified]** |
| **EzFix.ai** | Free one-shot diagnosis | Cost-sensitive homeowners | Free (10 a day); Pro $2.99/wk or $4.99/mo ([secondhand, via homemd](https://homemd.ai/guides/best-ai-home-repair-tools)) | Not found | Generous free tier; refers users to Angi and Thumbtack | No follow-up chat, no parts, no safety triage |
| **Toolbox Repair** | Video, photo or text input, graded green/amber/red for safety | Homeowners | 2 free, then $9.99/mo or $89.99/yr ([secondhand](https://homemd.ai/guides/best-ai-home-repair-tools)) | Early access | Video input; clear route to a pro | No parts matching; little track record |
| **Fix It – Repair Anything w/ AI** | Generic photo-annotated fixes | Consumers | Not checked | [iOS app](https://apps.apple.com/us/app/fix-it-repair-anything-w-ai/id6745745255); size unknown | Broad scope | Typical model-wrapper app; no data advantage visible |
| **ChatGPT / Gemini** | General assistant | Everyone | Free tiers; ChatGPT Plus about $20/mo | Hundreds of millions of users **[unverified]** | Zero friction; already installed; vision keeps improving | No model-to-part data; can invent part numbers |
| **PartSelect** (and RepairClinic, AppliancePartsPros, Sears PartsDirect) | Model-number lookup, exploded diagrams, OEM parts, how-to videos | DIYers ready to order a part | Pay per part; no subscription **[unverified range $20–$150]** | Large, established retailers; [thousands of Trustpilot reviews](https://www.trustpilot.com/review/www.partselect.com) | The parts data, the traffic and the margin | The user has to diagnose the fault first; photo AI not confirmed **[check]** |
| **Frontdoor app** | Live video with a human expert, AR annotation | Homeowners; real-estate gifting | First video chat free; [Unlimited $149/yr](https://www.frontdoor.com/membership/frontdoor-unlimited) (was [$99/yr Prime in 2022](https://blog.streem.com/frontdoor-new-app-that-makes-homeowners-lives-easier)) | Owned by Frontdoor (public; parent of American Home Shield) | A real human; captures brand, model and serial; feeds its home-warranty business | Needs scheduling; no help buying parts; claim of 70% fewer visits only [secondhand](https://homemd.ai/guides/best-ai-home-repair-tools) |
| **JustAnswer** | Paid chat with "experts" | People who want a human answer now | Small trial fee that turns into a monthly membership; complaints cite [$37–$89/mo](https://www.consumeraffairs.com/online/justanswer_com.html?page=35) | Large, private **[unverified]** | Human answers at any hour, any brand | Severe trust problem with its subscription model (see below) |
| **Asurion / home warranties** | Pay up front, someone else fixes it | Risk-averse owners; appliance retailers' customers | Plans vary **[unverified]** | Asurion [completed the D&G acquisition on Oct 8, 2026](https://www.prnewswire.com/news-releases/asurion-completes-acquisition-of-domestic--general-to-expand-technology-care-across-the-connected-home-302902478.html) | Embedded at the point of sale; runs dispatch networks | Slow; covers only items under a plan |
| **Hint** | AI home manager that catches problems before things break | Homeowners | Not checked | [$10M seed led by Slow Ventures, May 2026](https://fortune.com/2026/05/13/exclusive-martha-stewart-ai-startup-hint-seed-funding-slow-ventures/) | Celebrity distribution (Martha Stewart); acts as the home's record of everything | Not a repair tool today; could add one |

### What customers praise and complain about

**iFixit FixBot**
- *Praise:* a hands-on reviewer fixed a car headlight and a home appliance with it, and noted that it looks for similar models when there's no exact guide ([Yahoo/ZDNet](https://currently.att.yahoo.com/att/repaired-car-home-appliance-ifixits-174650665.html)).
- *Complaint, and the most useful evidence for Fixsmith:* on an appliance thermal-fuse repair, Android Authority said "we couldn't get any real info about where to locate the fuse" ([Android Authority](https://www.androidauthority.com/ifixit-fixbot-3623365/)).
- Gizmodo noted that iFixit has no guide for every appliance ([Gizmodo](https://gizmodo.com/ifixit-made-an-ai-assistant-to-help-you-fix-your-gadgets-and-its-free-for-now-2000697275)). Even iFixit's CEO has admitted FixBot "sometimes gets things wrong" ([Hackster](https://www.hackster.io/news/ifixit-launches-a-mobile-app-for-on-the-go-repair-work-37b15144a9f3)).

**PartSelect**
- *Praise:* Trustpilot summaries highlight exploded diagrams for each model, OEM parts that fit, and helpful videos. One reviewer said the dryer schematic is what set PartSelect apart.
- *Complaint:* the same reviewer had a part lost in shipping and wrote "26 days later, I still haven't received a refund" ([Trustpilot](https://www.trustpilot.com/review/www.partselect.com)).
- *Lesson:* customers trust the parts data. The pain is in diagnosis and fulfilment, not in finding the catalogue.

**JustAnswer**
- *Complaint:* one reviewer said that if you pay the $5 to ask a question, "you unknowingly join JustAnswer at $46 dollars a month" ([ConsumerAffairs](https://www.consumeraffairs.com/online/justanswer_com.html?page=35)).
- On PissedConsumer it is rated [1.6 stars from 845 reviews, with 13% saying they would recommend it](https://justanswer.pissedconsumer.com/review.html).
- *Lesson:* consumers will pay for an answer at the moment of breakage, and they hate subscriptions they didn't knowingly sign up for. That supports clear one-off pricing.

**Appliance Repair AI:** I found no user reviews. With about 100 Android downloads ([AppBrain](https://www.appbrain.com/app/appliance-repair-ai/org.appliancerepairai.app)), it has no visible consumer traction yet.

**Evidence gap:** I couldn't pull Reddit threads (r/appliancerepair, r/fixit) or app-store review text for FixBot or Frontdoor in this session. **To settle it:** read the last 6 months of r/appliancerepair posts that mention "ChatGPT", "FixBot" or "wrong part". Count how often an AI or forum diagnosis led to the wrong part.

### Recent entries, exits, acquisitions and funding, and what they signal

| Date | Event | Signal |
|---|---|---|
| Dec 2025 → 2026 | FixBot launched at $4.99/mo ([PCWorld](https://www.pcworld.com/article/3002716/dropped-it-smashed-it-ifixits-new-ai-powered-app-can-help-you-repair-it.html)). It is now $8.99/mo, and a **FixBot Pro** team/Enterprise tier offers white-label and API ([fixbot.pro](https://fixbot.pro)) | iFixit is going after both of Fixsmith's planned paths: consumer and B2B white-label |
| 2025–2026 | A wave of small AI repair apps (homemd, EzFix, Toolbox Repair, Fix It, Appliance Repair AI). A ["Top 6 AI tools for appliance repair businesses"](https://servicebusinessacademy.org/top-6-ai-tools-for-appliance-repair-businesses-in-2026/) list now exists | Barriers are low and prices are falling toward $3–10/mo. Nobody I found has broken out |
| May 2026 | Hint raises a [$10M seed](https://fortune.com/2026/05/13/exclusive-martha-stewart-ai-startup-hint-seed-funding-slow-ventures/) | Investors are funding the **home record and maintenance layer**, not single-purpose repair bots |
| 2026 | **Bernard** (YC S2026), [AI employees for appliance servicers that work across warranty feeds](https://www.ycombinator.com/companies/industry/Home%20Services) | The warranty-to-servicer workflow is being automated from the servicer's side. That competes with Fixsmith's planned B2B triage |
| 2026 | Clickie (Argentina) raises a [$150k seed for AI home repair](https://app.dealroom.co/news/note/clickie-raises-150k-seed-to-scale-ai-home-repair-platform-across-latin-america) | Same idea appearing elsewhere; small checks |
| Oct 2026 | Asurion completes its [Domestic & General acquisition](https://www.prnewswire.com/news-releases/asurion-completes-acquisition-of-domestic--general-to-expand-technology-care-across-the-connected-home-302902478.html). D&G framed the deal as making Asurion the ["CTO of the home"](https://www.domesticandgeneral.com/corporate/news/news-update) | Appliance protection is consolidating into giants that will build their own triage |
| 2021–2025 | Marcone bought by [Genstar/Harvest (2021)](https://mergr.com/transaction/genstar-capital-acquires-marcone-appliance-parts), then expanded into [plumbing](https://www.plumbingwebconnection.com/news21/professional_plumbing_group.html). Reliable Parts bought [AMRE Supply Canada (Sept 2025)](https://www.1888pressrelease.com/reliable-parts-and-amre-supply-join-forces-as-reliable-parts-pr-757237.html) | Parts supply is concentrating, so distributors hold the bargaining power on affiliate and drop-ship terms. They are also plausible acquirers |
| Exits | No exits of consumer AI repair apps found. Shapeways (3D-printing marketplace) went bankrupt in 2024 **[unverified]** | Consumer repair AI has no proven exit route yet. 3D printing on demand has been a tough business |

### Barriers to entry and switching costs

**Barriers, from low to high:**
1. **AI capability: low.** Every competitor uses the same foundation models. Five-plus wrapper apps prove it.
2. **Safety and liability: medium.** Everyone says to call a pro for gas or mains-wired work. One bad incident is enough to sink a small brand.
3. **Data: high.** This means mapping model number → parts diagram → part number, plus fault codes and symptoms. Retailers and OEM service manuals hold it. iFixit's Professional tier already advertises OEM service manuals ([fixbot.pro](https://fixbot.pro)). Fixsmith would have to license, scrape or build this data, and scraping carries legal risk.
4. **Distribution: high.** Owners search by symptom at the moment something breaks, and parts retailers and YouTube already own those results **[unverified; check SERPs]**. iFixit has brand traffic. Frontdoor and Asurion sit at the point of sale.
5. **Getting parts to the customer: medium-high.** Affiliate commissions are thin. Drop-ship arrangements need distributor goodwill, and distributors are consolidating.

**Switching costs:**
- **For consumers: close to zero.** Repairs are episodic, and each break is a fresh Google search. Brand recall is the only "lock-in".
- **The price anchor is effectively $0 (estimate).** FixBot Enthusiast at $79.99/yr divided by 0.25–0.4 appliance failures per household per year (framing estimate) works out to **~$200–$320 per repair** for a subscriber. So most people will stay on free tiers. FixBot Free's 14 messages and 10 photos a day probably cover one diagnosis. That assumes a diagnosis takes about 6–12 messages and 2–4 photos, which is my assumption and needs testing.
- **For B2B: real but winnable.** Once triage is built into a warranty company's dispatch system or a property-management system (AppFolio, Yardi), switching is costly. That cuts both ways: it protects whoever gets there first. FixBot Enterprise, Frontdoor (in-house) and Bernard are already trying.

### White space a newcomer could own

1. **A guaranteed first-time-right part.** No competitor I found promises an outcome. "If our diagnosis sends you the wrong part, we pay return shipping and refund the Fix Pass" turns accuracy into the product. It only works if the concierge test shows about 70% or better first-part-right.
2. **Parts search across all retailers, including used.** FixBot sends buyers to the iFixit store, and homemd only to Home Depot. Nobody compares PartSelect, RepairClinic, AppliancePartsPros, eBay and OEM sites on price and stock for the exact part number. **(Check that none of these have added this since.)**
3. **Published accuracy for appliances.** Only Appliance Repair AI publishes a test, and it is self-graded with n=163. A third-party benchmark, say 200 real cases checked by technicians and broken down by brand and fault, would be credible marketing and a B2B sales asset.
4. **Clear one-off pricing.** Every AI rival sells a subscription. JustAnswer's reviews show how much people resent subscriptions sold at the moment of need. A $9.99–14.99 Fix Pass suits a once-every-few-years event.
5. **Repair-vs-replace maths.** "Part $68 + 45 minutes, versus technician ~$250, versus new machine ~$700, for a 9-year-old machine" is the actual decision. No competitor I reviewed makes it a headline feature.
6. **Small landlords (1–20 units).** Enterprise property-management tools such as Latchel and Haven AI [target larger portfolios](https://homemd.ai/guides/best-ai-home-repair-tools). Only homemd's email triage serves the small end, and it has no appliance parts depth.
7. **Discontinued plastic parts (knobs, clips, covers).** None of the AI tools reviewed offers custom fabrication. It is defensible but small, and the economics of 3D printing on demand have a poor track record. Treat it as a feature, not the business.

### How incumbents would respond if Fixsmith worked

- **PartSelect / RepairClinic (most dangerous).** They would add photo diagnosis on top of their own diagrams, either built in-house or licensed. FixBot Enterprise's white-label offer makes licensing quick. They already own the traffic, the trust and the parts margin, and could undercut a Fix Pass by making diagnosis free. *Likely timing: 6–12 months after they see demand (estimate).* They are also Fixsmith's most realistic acquirer.
- **iFixit.** It would partner with appliance-parts retailers for affiliate links, deepen appliance guides, and publish its own accuracy figures. Its cost of responding is low, and its free tier already sets the price.
- **Frontdoor / Asurion.** They would put AI triage in front of their human experts and technicians, and build it in-house for their own claims volume. They would only buy Fixsmith if it had accuracy data they lacked.
- **OpenAI / Google.** Better vision and built-in shopping features would keep improving the free option, without targeting Fixsmith directly.
- **Bernard-type B2B startups.** They would add triage for homeowners to their servicer-side products.

**Implication:** Fixsmith's defensible position is **appliance parts accuracy plus fulfilment**, not the AI. Build toward a dataset nobody else has: cases with photos, the part ordered, and the confirmed outcome. Expect parts retailers to see Fixsmith either as a partner to license from or as a target to copy.

### What would settle the open questions

- **Run a blind 30-case appliance test of FixBot Free, ChatGPT, homemd and a Fixsmith prototype**, scored on correct fault plus correct part number. This is the single most important competitive fact, and nobody has published it.
- **Check PartSelect and RepairClinic for photo or AI diagnosis**, and ask what affiliate terms they offer.
- **Pull app-store review counts and ratings for FixBot, Frontdoor and homemd**, plus 6 months of Reddit threads, to measure how many people are dissatisfied with current AI answers for appliances.

## Customer & Demand Signals

*Scope: US market, USD, as of December 2026. Each source is dated where the date is known. Figures marked **[estimate]** are my own arithmetic. Figures marked **[unverified]** come from prior knowledge and weren't checked in this session. My search budget ran out before I could pull Reddit threads, keyword volumes or Google Trends data. Below I separate what I verified from what still needs checking, and say how to close each gap.*

### 1. Where target customers talk about this, and what they say

**Verified in this session**

| Source | What it shows | Signal |
|---|---|---|
| iFixit app, US App Store reviews | 4.8/5 from only **257 ratings** when I checked, about a year after the December 2025 launch. One reviewer says FixBot diagnosed their water heater from a photo and a few questions. Another says it "hallucinates when you ask it anything related to graphical related issues" ([App Store](https://apps.apple.com/us/app/ifixit/id6755199743?see-all=reviews&platform=iphone)) | Users like it when it works. But the best-known repair brand has a modest number of app ratings. That is weak evidence that consumers aren't strongly drawn to standalone AI repair apps |
| r/appliancerepair | It exists as a help forum for people repairing major household appliances ([mirror, ~6 yrs old](https://libredd.it/r/appliancerepair)). I couldn't verify its current member count | This is where your beachhead customers ask for help |
| HomeMD.ai's comparison of AI repair tools (April 2026; written by a competitor) | Says most tools are thin ChatGPT wrappers and "the space is flooded with low-effort apps" ([HomeMD](https://homemd.ai/guides/best-ai-home-repair-tools)) | Many products are being supplied. That proves builders believe in the market, not that customers are buying |

**Still to mine (activity levels [unverified]).** Spend 3–4 hours on these and record exact quotes:
- **r/appliancerepair, r/fixit, r/HomeImprovement, r/homeowners.** Search "wrong part", "ordered the", "is it worth fixing", "error code" and "ChatGPT".
- **r/Landlord, r/PropertyManagement.** Search "washer", "appliance tech", "tenant photo".
- **ApplianceBlog forums, FixYa, and JustAnswer's appliance category.** Each is a public log of real fault questions.
- **Part reviews on PartSelect, RepairClinic and Amazon.** Phrases like "didn't fix it" or "wrong part" tell you how often parts are misdiagnosed. That number is the core of your value proposition.
- **YouTube comments on the top "[brand] dishwasher not draining" videos.** Look for "mine has a different pump" or "my model looks different". These are the failures that come from matching the wrong model.

Track three things in every thread: (a) how often the poster already had the model number, (b) how often the first part they bought was wrong, and (c) whether anyone mentions ChatGPT or FixBot. If (c) is common and nobody complains about it, free tools are good enough. That would be a negative signal for you.

### 2. Search-interest and behavioral signals

**Survey behavior (verified, with caveats)**

| Finding | Source and date | How much weight |
|---|---|---|
| 89% would try to fix an appliance themselves if an easy video walked them through it. 61% have urgently needed a replacement part during the holidays | [PartSelect survey, n>1,000, Nov 2024](https://www.businesswire.com/news/home/20241118126035/en/New-Survey-Finds-67-of-Americans-Have-Had-a-Kitchen-Appliance-Break-Down-While-Preparing-a-Holiday-Meal) | Low. A parts seller paid for it, and it measures stated intent |
| Same survey: only 38% *planned* to DIY a repair, 28% would call a service and 35% said it depends | [TWICE, ~Dec 2024](https://www.twice.com/product/appliances/survey-americans-appliance-preventative-maintenance) | Comparing 89% and 38% shows how much stated intent shrinks |
| 7 in 10 focus on repair cost when deciding. 43% consider whether they could do it themselves | [Consumer Reports, ~Nov 2024](https://innovation.consumerreports.org/cost-considerations-drive-consumer-repair-decisions/) | Medium |
| About 3 in 4 homeowners always try to fix things themselves first. **17% have damaged their home or appliance trying, average cost $599** | [PA Realtors, ~mid-2025](https://www.parealtors.org/blog/how-confident-are-americans-about-diy-home-repairs/) | Medium. The 17% figure is both a key objection and a reason to position on safety |

The surveys put DIY intent anywhere from 38% to 89%, which matches the 20–30% **actual** DIY assumption in the framing only loosely. Use 20–30% until your own funnel data replaces it.

**Keyword demand [estimate, not measured]**
- Beachhead DIY events: ~4–6M a year (from the framing).
- Searches per event: about 3–5 (symptom, error code, part, how-to video) **[assumption]**.
- Total: ~12–30M searches a year, or **~1–2.5M a month**, spread across thousands of long-tail queries like "Whirlpool WDT730 E1 F9".

**Settle it in an hour:**
1. In Google Keyword Planner, pull volume and CPC for 20 seed queries: brand × {not draining, won't start, error code, not spinning, not heating}.
2. In Google Trends, compare 5-year US trends for "appliance repair", "appliance parts" and "how to fix dishwasher".

Kill signal: CPC above ~$3 on symptom queries. At the framing's $10–15 revenue per repair, you would then need more than ~25% of clicks to convert to a paid repair just to break even **[estimate: $3 ÷ $12.50 ≈ 24%]**.

**Behavior you can see in the market (verified):**
- **At least five AI repair products** are competing: iFixit FixBot, HomeMD.ai, EzFix.ai, Toolbox Repair and ChatGPT ([HomeMD](https://homemd.ai/guides/best-ai-home-repair-tools)).
- **Human video triage is a funded category.** Frontdoor, part of the American Home Shield ecosystem, reportedly claims a 70% reduction in unnecessary service visits ([HomeMD](https://homemd.ai/guides/best-ai-home-repair-tools)). This is the strongest B2B signal: warranty companies already pay to avoid sending technicians.
- **Property-management triage tools exist.** Haven AI (YC-backed), Latchel and askporter target landlords ([HomeMD](https://homemd.ai/guides/best-ai-home-repair-tools)). That validates the landlord persona, and it also means that segment is contested.
- **Job postings:** not checked. Search Frontdoor, Asurion, Sears Home Services, Whirlpool and Assurant for "remote diagnostics", "virtual technician" and "AI triage". Open roles would confirm that buyers are spending on the B2B path.

### 3. Willingness to pay: what people already spend

| Option | Price | Source |
|---|---|---|
| ChatGPT, YouTube, EzFix free tier (10 diagnoses/day) | $0 | [HomeMD](https://homemd.ai/guides/best-ai-home-repair-tools) |
| AI apps | EzFix $2.99/wk or $4.99/mo. iFixit $4.99/mo or $50/yr. HomeMD $7.99–19.99/mo. Toolbox Repair $9.99/mo or $89.99/yr | [HomeMD](https://homemd.ai/guides/best-ai-home-repair-tools), [PCWorld](https://www.pcworld.com/article/3002716/dropped-it-smashed-it-ifixits-new-ai-powered-app-can-help-you-repair-it.html). One source lists iFixit at [$8.99/mo](https://www.eesel.ai/blog/ai-for-it-troubleshooting), so its price is still unsettled |
| JustAnswer (text chat with an expert) | $10–100 per answer. A competitor says it costs $36+/mo as a subscription | [JustAnswer](https://www.justanswer.com/appliance/eime8-does-cost-technician-answer.html), [TruePro](https://trueprohome.com/consult/vs-justanswer/) |
| TruePro (live video with a 35-year technician) | **$49** for a 15-min diagnosis with parts list and fix-vs-replace advice. **$79** for a 30-min guided repair. "Can't diagnose it? You don't pay." | [TruePro](https://trueprohome.com/consult/vs-justanswer/) |
| Frontdoor Unlimited video chat | **$149/yr**, first chat free | [Frontdoor](https://www.frontdoor.com/expert-solutions/appliance-repair) |
| Technician visit | Minimum fee ~$100. Average appliance repair $180. Washer ~$220. Fridge $275 (range $150–400) | [Angi, 2026](https://www.angi.com/articles/should-i-repair-or-replace-my-broken-appliance.htm), [Angi washer](https://www.angi.com/articles/how-much-washing-machine-repair-costs.htm), [Angi fridge](https://www.angi.com/articles/how-much-does-refrigerator-repair-cost.htm) |

**What the prices say:** willingness to pay splits into two groups.
- **Software alone sells for about $0–10.** There are many substitutes, including free ones.
- **A human-backed answer sells for $49–180.** TruePro and Frontdoor charge more because a person stands behind the diagnosis.

There's an empty slot at about $19–29: "AI diagnosis, plus a technician checks the part number before you order." Nobody I found sells exactly that. It fits the framing's first-part-right promise, and it would bring in the technician-reviewed accuracy data a B2B buyer wants. **This is a hypothesis to test, not evidence that demand exists.**

### 4. Customer personas

**A. "Weekend Fixer" Dan, beachhead**
- **Who:** 35–60, owns a home and basic tools. His dishwasher or washer is 6–10 years old and out of warranty. He has done a YouTube repair before.
- **Trigger:** an error code or a machine that won't drain, plus a ~$100 minimum fee and a 3–7 day wait for a technician.
- **Objections:** "ChatGPT and YouTube are free." "Last time I bought the wrong part and paid to return it." "Why pay per repair when iFixit costs $5 a month?"
- **Decision maker:** Dan. His partner can veto because of water or electrical risk.
- **WTP [estimate]:** $0–15 for software, but $20–120 for the part without hesitation. Likely to pay for a guarantee ("right part or refund") but not for a chat.

**B. Self-managing small landlord Priya**
- **Who:** 3–25 units, no property manager. Her handyman is the default fix.
- **Trigger:** a tenant texts "washer's broken" with a blurry photo. Every truck roll costs $100–250, and the tenant wants it fixed within 48 hours.
- **Objections:** "I won't let tenants repair things themselves (liability)." "My handyman already handles it." "Latchel or HomeMD already does triage."
- **Decision maker:** the owner. The handyman influences the decision and may see the tool as a threat.
- **WTP [estimate]:** $10–30 per case, or $2–5 per unit per month, if it shows the visit was avoided or the technician arrived with the right part.

**C. "Just tell me if it's worth it" Maya**
- **Who:** a time-poor parent who won't open the machine.
- **Trigger:** a technician quotes $350 to fix a 9-year-old washer, and she doesn't know whether to fix it, replace it, or suspect she's being overcharged.
- **Objections:** fear of flooding or shock (17% of DIYers cause damage), and no time.
- **Decision maker:** a joint household decision.
- **WTP:** fits the $49 TruePro-style second opinion. She is buying **decision confidence, not DIY**. This persona argues for a fix-vs-replace verdict and a quote check as features. Neither needs her to do the repair.

*(Persona D, an owner of a discontinued appliance who needs an unfindable plastic part, is the 3D-printing customer. Test it with question 9 below before building it into a persona.)*

### 5. Interview guide: 10 questions

Ask about past behavior, not hypotheticals. Recruit people who had an appliance fail in the last 6 months.

1. Tell me about the last time an appliance broke. What was it, how old was it, and what happened first?
2. Walk me through every step from noticing the problem to it working (or being replaced). Which tools, sites or people did you use, in what order?
3. How did you work out what was wrong? How sure were you before spending money?
4. Did you buy a part? Where, how did you find the right one, and was it right the first time? If not, what did that cost you in time and money?
5. Have you used ChatGPT, Gemini, iFixit or any repair app for this? What did it get right, and where did you stop trusting it?
6. What did the whole episode cost: parts, technician, days without the appliance, takeout, laundromat?
7. At what point did you decide whether to fix it yourself, call someone or replace it? What tipped the decision, and who else was involved?
8. Have you ever paid for repair advice, such as JustAnswer, a video call or a diagnostic visit? How much, and was it worth it?
9. Has anything you own been fine except for one small broken plastic part you couldn't find? What did you do? *(This tests 3D printing.)*
10. If something had guaranteed the right part on the first order, what would it have been worth to you on that repair? Would you pay before the diagnosis, or only after it worked?

*For landlords, add:* how many appliance calls you had last year, what each truck roll cost, and how often the technician had to come back with a part.

Close each call by asking whether they'll send the next broken appliance to you for a free concierge diagnosis. The share who say yes is your first real demand metric.

### 6. Verdict: **moderate demand for the job; unproven (leaning weak) for Fixsmith as a consumer app**

**Why the job is real:**
- The cost to avoid is concrete: $100–275 per technician visit ([Angi](https://www.angi.com/articles/should-i-repair-or-replace-my-broken-appliance.htm)).
- Most homeowners try DIY first.
- People already pay $49–149 for human repair advice ([TruePro](https://trueprohome.com/consult/vs-justanswer/), [Frontdoor](https://www.frontdoor.com/expert-solutions/appliance-repair)).
- Warranty companies have built businesses around avoiding technician visits.

**Why Fixsmith's demand is unproven:**
1. The software slot is crowded and priced at $0–10, and free ChatGPT is "good enough" for many users.
2. The market leader's app has only a few hundred US ratings, which suggests weak consumer pull for AI-only repair tools.
3. The demand data I verified is mostly stated intent from parties with a commercial interest.
4. I haven't measured keyword volume, CPC or community complaint rates.

**What would settle it within ~3 weeks** (my thresholds; adjust as you like):
- **Keyword Planner and Trends pull.** Positive if symptom queries total >500k a month with CPC <$2.
- **20 interviews.** Positive if ≥40% bought a wrong or unneeded part on a recent repair, and ≥30% have paid for repair advice before.
- **Smoke test.** Spend $1–2k on search ads for a landing page offering a "$19 technician-verified part match". Positive if ≥5% of visitors pre-pay. Run a $49 human tier alongside it to see where demand is strongest.
- **Landlords.** 10 calls. Positive if ≥3 agree to a paid pilot.

If the smoke test turns up only free-tier sign-ups, the consumer app is a lead-generation channel, not a business. In that case, move straight to the B2B triage path.

## Business Model & Unit Economics

*Basis: US market, USD, December 2026. **[unverified]** means a figure from my own knowledge that I did not check in a source this session. **(estimate)** means my own arithmetic, with the inputs shown so you can change them. All projections are estimates.*

### Bottom line

- **Fixsmith can be profitable only as a lean, organically grown parts business.** The plan has to be founder plus contractors, with traffic from SEO and repair creators. In the lean case it breaks even around month 34–36, needs about **$300k** in total, and reaches roughly $2.5M revenue and $0.45M gross profit in year 3. That is a small business.
- **Paid acquisition doesn't work.** Each started diagnosis earns about **$0.77–$1.31 in gross profit** (estimate). Getting one started through Google search costs about $2.86–$7.14, and through Apple Ads about $8 (estimates built on cited benchmarks below). Every paid start loses money.
- **Profitability depends on the margin on parts, not the AI.** The deciding question is whether you can sell parts drop-shipped at about 20% margin rather than earning 6–7% affiliate commission. Next comes the share of users who buy a part through Fixsmith.
- **The consumer business is not venture-scale.** In the base case, 84% of year-3 revenue is low-margin parts passed through to the customer. A VC case would need proof of B2B triage, as the earlier sections said.

### 1. Revenue model and pricing

**Competitor price benchmarks:**

| Benchmark | Price |
|---|---|
| iFixit FixBot | Free tier; [$8.99/mo or $79.99/yr](https://www.ifixit.com/go/fixbot); teams [$30/user/mo](https://fixbot.pro) |
| Appliance Repair AI | [$9.99 for a 24-hour pass, or $49.99/mo](https://apps.apple.com/us/app/appliance-repair-ai/id6780178224) |
| homemd | [$7.99 / $19.99 per month](https://homemd.ai/guides/best-ai-home-repair-tools) |
| JustAnswer | Complaints cite [$37–$89/mo](https://www.consumeraffairs.com/online/justanswer_com.html?page=35) |
| Frontdoor | [$149/yr](https://www.frontdoor.com/membership/frontdoor-unlimited) |
| Technician diagnostic visit | Typically a [$99 fee](https://bozmanfix.com/appliance-repair-statistics/); median dishwasher job [$245](https://bozmanfix.com/appliance-repair-statistics/) |
| What consumers think a repair is worth | About [15% of the new price](https://www.nim.org/en/studies/detail/repair-or-buy-new), so about $105 for a $700 machine |

**Recommended tiers:**

| Tier | Price | What's included | Reasoning |
|---|---|---|---|
| **Free Quick Diagnosis** | $0 | Ranked likely faults, candidate part numbers with buy links, and "call a pro" flags. Runs on a cheaper model with a photo limit | FixBot's free tier and free ChatGPT set the anchor at $0. Free users earn money through the parts links |
| **Fix Pass** | **$14.99 per repair**, one-off, valid 30 days, no auto-renewal | Part verified against model and serial; cheapest in-stock source across retailers (used included); step-by-step guide for your model; repair-vs-replace maths; technician chat if you get stuck; **Right-Part Guarantee** (Pass refunded plus up to $10 return shipping if the diagnosis picked the wrong part) | Above Appliance Repair AI's $9.99 pass because of the guarantee. Far below the $99 diagnostic fee. Pass plus a ~$65 part stays under the ~15%-of-new-price threshold |
| **Fix Pass + Video** (test only, not in projections) | $39 | Adds a 20-minute live video call with a technician | Undercuts JustAnswer and Frontdoor without a subscription trap |
| **Landlord** | **$29/mo for up to 20 units** ($290/yr); $1.50 per extra unit | Photo-intake link for tenants, triage, unlimited Fix Passes for the owner or handyman, part ordering | Same level as FixBot Pro at $30/user/mo; each technician visit avoided (~$180) pays for about 6 months |
| **Enterprise triage** (years 2–3, pilots) | About $5 per case screened plus $25 per dispatch avoided (assumption) | API or white-label for warranty companies and property managers | Only sellable once accuracy data exists |

**Two design choices:**

1. **No consumer subscription.**
   - A household has only 0.25–0.4 appliance failures a year (framing estimate).
   - RevenueCat's 2026 data shows only [27–28% of annual subscribers are retained after one year](https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026), and AI apps [churn 36% faster than non-AI apps](https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026).
2. **Sell on the web first.** That avoids Apple's 15–30% in-app commission **[unverified]**. People search on the web at the moment something breaks anyway.

### 2. Unit economics

**Per Fix Pass sold (estimate, $14.99 price):**

| Line | $ | Assumption |
|---|---|---|
| Price | 14.99 | |
| Card fees | −0.73 | 2.9% + $0.30 **[unverified Stripe standard rate]** |
| AI inference for a paid session | −0.80 | About 20 turns, ~350k input and 20k output tokens on [Gemini 3.8 Flash at $1.50/$7.50 per 1M tokens from 1 Jan 2027](https://ai.google.dev/gemini-api/docs/pricing), plus a few grounding calls at [$14 per 1,000](https://ai.google.dev/gemini-api/docs/pricing). Roughly double this if a frontier model ([$3/$15](https://ai.google.dev/gemini-api/docs/pricing)) is needed |
| Technician escalation | −2.00 | 25% of passes × $8 (about 10 minutes of a ~$48/hr contractor) |
| Right-Part Guarantee | −3.12 | 25% wrong part (first-part-right rate 75%) × 50% claim it × ($14.99 + $10) |
| Support | −0.50 | |
| **Gross profit on the Pass** | **7.84 (52%)** | |
| Parts gross profit, 85% of passes buy through Fixsmith | +3.32 if affiliate / +7.65 if drop-ship | ~$65 order **[unverified average]**. Affiliate: RepairClinic pays [6%](https://getlasso.co/affiliate/repairclinic/) and PartSelect [7%](https://linkclicky.com/affiliate-program/partselect/) (2023 listing), so $3.90 per order. Drop-ship: 20% margin **[unverified distributor terms]** minus $4 handling/returns, so $9.00 per order |
| **Gross profit per paying customer, first repair** | **$11.15 (affiliate) / $14.18 (70% drop-ship)** | |

**Per started diagnosis (all users, free and paid). This is the number to manage (estimate):**

- Inputs:
  - **Conversion:** 6% of starts buy a Pass. That sits between RevenueCat's medians of [2.1% for freemium and 10.7% for hard paywalls](https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026), on the assumption that urgent intent lifts it. **This is an assumption, and the concierge test must measure it.**
  - **Parts attach:** 15% of starts buy a part through Fixsmith links (assumption).
  - **Free-session inference:** $0.30 each (about 120k input tokens at the 2027 Flash rate).
- **Gross profit per start = $0.77 with affiliate links only, $1.31 with 70% drop-ship.**
- Rule of thumb: **acquiring a start must cost less than ~$0.80–$1.30.**

**Customer acquisition cost (CAC) by channel (estimate):**

| Channel | Benchmark | Cost per start | CAC per paying customer (at 6%) | LTV:CAC | Payback |
|---|---|---|---|---|---|
| Google search ads | Home-services average CPC is [$7.85](https://localiq.com/blog/home-services-search-advertising-benchmarks/) for hire-a-pro intent. DIY symptom searches are probably cheaper; I assume $1.00–2.50 **[unverified]**. 35% of landing visits start a diagnosis (assumption) | $2.86–7.14 | $48–119 | 0.12–0.38 | Never |
| Apple Search Ads | US cost per install is [$4.06](https://www.apptweak.com/en/aso-blog/apple-ads-benchmarks). 50% of installs start a diagnosis (assumption) | $8.12 | $135 | ~0.1–0.14 | Never |
| SEO pages built from model numbers and fault codes | $60–100k a year of content and engineering ÷ 170–425k starts (base, years 2–3) | $0.24–0.40 | $4–7 | 2.1–4.6 | First purchase |
| Repair YouTubers and creators | 30% of the Pass ($4.50) plus a share of parts commission | n/a (cost is per sale) | $5–6 | 2.4–3.7 | First purchase |
| Reddit and forums, led by the founder | Founder's time | ~$0 cash | ~$0 | n/a | Doesn't scale |
| Landlords (forums, rent-collection and property-software partners) | Assumption: $150–300 **[unverified]** | n/a | $150–300 | 1.5–4.8 | 7–14 months |

**Lifetime value (LTV) and retention:**

- **Consumers buy one repair at a time, so there is no churn in the usual sense.** I assume a customer comes back for 30% of their future breakdowns, which is about 0.3 extra repairs over 3 years (assumption).
- **3-year consumer LTV = $11.15–14.18 × 1.3 ≈ $14.50–18.40** (estimate).
- **Landlord LTV:** $29 × 75% gross margin ÷ 3–5% monthly churn **[unverified SMB range]** = **$435–725**.

**Blended gross margin is misleading.** Once drop-shipped parts are booked at full sale value, blended margin falls to about 19–21%. By line it is roughly:

| Revenue line | Gross margin |
|---|---|
| Fix Pass | ~52% |
| Affiliate commission | ~90% |
| Drop-ship parts | ~14% |
| Landlord SaaS | ~75% (assumption) |

### 3. Cost structure

| Type | Item | Notes |
|---|---|---|
| **Variable** | Inference on free sessions | Hidden driver. At 500k starts, $0.30 vs $0.10 per session is a $100k a year difference |
| Variable | Guarantee refunds, technician escalation | Shrink as the first-part-right rate rises |
| Variable | Drop-shipped parts (80% of sale), handling and returns | Largest cost of goods in dollars |
| Variable | Card fees, creator revenue share | |
| **Fixed** | People | 70–80% of operating costs in every scenario |
| Fixed | SEO content, parts and diagram data feeds, tools, hosting | Affiliate networks usually supply product feeds **[unverified]**. Licensing diagrams is a separate cost and has not been priced |
| Fixed | Legal and insurance | Terms of service and safety exclusions; general plus professional liability insurance about $2–5k a year **[unverified]** |

**Startup costs (estimate):**

| Phase | If the founder writes code | If development is outsourced |
|---|---|---|
| Concierge test, weeks 0–6: 50 cases reviewed by a technician (~$1.3k), $1.5k ads, $2–3k legal, no-code intake form | $5–8k | $5–8k |
| MVP, months 2–4: photo intake, model-number-to-part matching, LLM pipeline, guarantee flow, affiliate links | $15–30k | $60–120k |
| First revenue | Day ~14: charge for Fix Passes during the concierge test | Same |

### 4. Three-year projections (estimate; $k unless noted)

| Scenario | Yr | Starts | Passes | Parts orders | Landlords (end of year) | Revenue | of which parts | Gross profit (GM) | Operating costs | Net income | Cumulative |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Conservative** | 1 | 20k | 700 | 2,000 | 15 | 21 | 8 | 9 (41%) | 200 | −191 | −191 |
| | 2 | 80k | 2,800 | 8,000 | 80 | 90 | 31 | 39 (43%) | 450 | −411 | −603 |
| | 3 | 150k | 5,250 | 15,000 | 200 | 186 | 58 | 86 (46%) | 600 | −514 | **−1,116** |
| **Base** | 1 | 40k | 2,000 | 6,000 | 40 | 60 | 23 | 33 (54%) | 220 | −187 | −187 |
| | 2 | 200k | 11,000 | 30,000 | 250 | 1,249 | 1,034 | 261 (21%) | 690 | −429 | −616 |
| | 3 | 500k | 30,000 | 75,000 | 700 | 4,175 | 3,500 | 814 (19%) | 1,200 | −386 | **−1,002** |
| **Optimistic** | 1 | 60k | 3,600 | 10,800 | 80 | 110 | 42 | 67 (61%) | 250 | −183 | −183 |
| | 2 | 400k | 30,000 | 80,000 | 500 | 3,845 | 3,245 | 813 (21%) | 900 | −87 | −270 |
| | 3 | 1.0M | 75,000 | 200,000 | 1,500 | 12,278 | 10,556 | 2,382 (19%) | 1,700 | **+682** | +412 |
| **Lean** (bootstrap) | 1 | 30k | 1,500 | 4,500 | 30 | 45 | 18 | 25 | 120 | −95 | −95 |
| | 2 | 120k | 6,600 | 18,000 | 150 | 750 | 620 | 157 | 300 | −143 | −238 |
| | 3 | 300k | 18,000 | 45,000 | 400 | 2,466 | 2,100 | 464 | 450 | **+14** | −224 |

**Assumptions** (all scenarios: $14.99 Pass, $65 parts order, $29/mo landlord plan, $0.30 free and $0.80 paid inference per session):

| Assumption | Conservative | Base / Lean | Optimistic |
|---|---|---|---|
| Starts → paid Pass | 3.5% | 5% → 6% | 6% → 7.5% |
| Starts that buy a part through Fixsmith | 10% | 15% | 18–20% |
| Share of parts orders drop-shipped (yr 2 / yr 3) | 0 / 0 (no distributor deal) | 50% / 70% | 60% / 80% |
| First-part-right rate | 65% | 75% | 82% |
| Enterprise revenue in yr 3 | $0 | $60k (base) / $0 (lean) | $250k |
| Team | Founder plus contractors throughout | Base: about 2 → 5 → 8 people. Lean: founder who codes plus contractors | About 2 → 6 → 10 people |

Traffic in every scenario is about 85% organic or from partners. Paid ads are limited to tests.

**Sanity check on volume:** base year-3 passes of 30k are about 1–2% of the 1.4–3.0M serviceable repair events a year from the market section. That is in line with the market section's SOM estimate.

### 5. Break-even and capital required

**Break-even formula (estimate):** starts needed per year ≈ (operating costs − landlord and enterprise gross profit) ÷ gross profit per start ($0.77–1.31).
- $450k of operating costs needs about **290k starts a year** with drop-ship margin.
- $1.2M of operating costs needs about **850k starts a year**.

| Scenario | Break-even | Capital required (peak cash need plus ~6 months buffer) | Best fit |
|---|---|---|---|
| Lean | ~Month 34–36 | **~$300k** | Bootstrap plus a small angel round |
| Base | Year 4: full year about break-even at ~750k starts and $1.35M costs, so roughly month 42–48 | **~$1.3–1.5M** | Angels or pre-seed, and only if B2B is the plan |
| Optimistic | ~Month 28–30 | ~$400k | Angels. Could become a VC case if enterprise triage takes off |
| Conservative | Not reached | $1.1M lost by year 3 | Shut down at the first checkpoint |

**Funding fit:**
- **Bootstrap or angel:** the consumer business fits a lean, ≤$300k plan.
- **Venture capital:** VC money makes sense only after the concierge test shows a first-part-right rate of at least 70% and one warranty company or property manager pays for a pilot. Even the optimistic consumer case of about $2.4M gross profit in year 3 is not a VC-grade outcome on its own.

### 6. Sensitivity: change in base year-3 net income (−$386k)

| Assumption (low / high) | Impact ($k) |
|---|---|
| **1. Organic traffic volume, i.e. CAC** (starts ×0.5 / ×1.5) | **−327 / +327** |
| **2. Parts margin** (drop-ship margin 12% / 28%; or affiliate only) | **−273 / +273; −268 if affiliate only** |
| **3. Parts attach rate** (10% / 20% of starts) | **−187 / +187** |
| Operating costs ±20% (a choice you control, not an assumption) | ∓240 |
| Free-session inference ($0.60 / $0.10) | −141 / +94 |
| Pass price ($9.99 / $19.99, conversion held constant) | ∓127 |
| Pass conversion (4% / 8%) | ∓81 |
| First-part-right rate (60% / 90%) | ∓56 directly. The real effect is larger: it drives conversion, reviews and every B2B sale |

### 7. What decides profitability, and the checkpoints

1. **Concierge test, weeks 0–6.**
   - Continue if: at least 5% of starts buy a Fix Pass at $14.99, at least 70% first-part-right, and at least 60% of payers buy the part through Fixsmith links.
2. **Distributor terms, before building the MVP.**
   - Get written drop-ship terms from at least one distributor (Marcone, Reliable Parts, Encompass) at 18% or better net margin.
   - If none will offer that, the business runs on affiliate links only. The lean case then needs about 520k starts a year to break even, and the business probably doesn't work.
3. **Organic traffic, by month 9.**
   - Continue if: 10k or more starts a month from SEO and creators, at under $0.50 per start.

**Verdict:** profitable only as a lean, organic-traffic, parts-margin business at about $300k of capital, and it is a small business.

## Risks & Regulatory

*US market, USD, as of December 2026. **[unverified]** means the point comes from my prior knowledge and I did not check it against a source in this session, so confirm it before acting on it. "Estimate" means my own arithmetic, with the inputs shown. This is not legal advice. Items marked **counsel** are questions to take to a lawyer. If you launch in the UK, see §1.3.*

### Bottom line

- **Unit economics is the likeliest thing to kill Fixsmith, not a regulator.** Free substitutes, demand that is episodic with almost no repeat use, and paid acquisition that costs more than the $20–30 earned per repair (see §2.6).
- **The biggest legal exposure is that you are responsible for what your AI says.** A British Columbia tribunal [held Air Canada liable for negligent misrepresentation](https://en.wikipedia.org/wiki/Moffatt_v._Air_Canada) over its chatbot's answer and rejected the argument that the bot was a separate legal entity. In the US, a federal court in *Garcia v. Character Technologies* [rejected the argument that the First Amendment protects chatbot output as a threshold matter](https://techjusticelaw.org/cases/garcia-v-character-technologies-google-and-character-ai-co-founders-daniel-de-frietas-and-noam-shazeer/), and that case is [still being fought](https://disputeindex.com/cases/character-ai-first-amendment-chatbot-lawsuit-garcia). For Fixsmith, the risk is a wrong instruction that leads to a shock, a fire or a flood.
- **Each step up the business model adds margin and also adds legal exposure:**
  1. Advice only
  2. Affiliate links (disclosure rules)
  3. Selling parts yourself (you become a seller in the product chain)
  4. Arranging technicians (licensing in states such as California)
  5. 3D-printed parts (manufacturer liability plus IP risk)

  Go up one step at a time, and only after the step below has data behind it.
- **Every headline claim must be backed by testing.** That includes "first-part-right guarantee", "X% accurate" and "save $200". The FTC [finalized an order against DoNotPay](https://www.ftc.gov/legal-library/browse/cases-proceedings/donotpay-timeline-item-2025-02-11) over its "AI lawyer" claims after [alleging it never tested them](https://www.ciopages.com/ai-casebook/donotpay-ftc-robot-lawyer).

---

### 1. Legal, regulatory and compliance

#### 1.1 Rules that apply from day one

| Area | What the rule says | When it applies to Fixsmith | What to do |
|---|---|---|---|
| **Negligence and misrepresentation from AI advice** | See *Moffatt* and *Garcia* above. *Moffatt* is Canadian, so it persuades US courts but does not bind them. Section 230 protects hosting other people's content. Advice your own model generates is probably your own speech, so it likely isn't covered. US law here is still unsettled **[unverified]**. Many states won't enforce disclaimers against personal-injury claims **[unverified; varies by state]** | Every diagnosis and repair step | Lock down the categories in 1.2. Require power and water isolation before any step that opens a panel. Log every session. Buy tech E&O plus general liability insurance before launch |
| **Subrogation by insurers** | After a homeowner's insurer pays a water or fire claim, it can sue whoever caused the loss **[unverified as applied to repair apps; it is standard insurance practice]** | A dishwasher or washer leaks after a guided repair. This is likely the most common serious incident | Tell users to leak-test with a towel underneath and to watch the first cycle. Get insurance that covers third-party property damage |
| **FTC Act §5: AI and performance claims** | Claims need "competent and reliable" evidence before you make them (see DoNotPay) | Accuracy percentages, "guaranteed right part", savings claims, "technician-verified" | Keep a file of evidence for each claim, such as the 50-case concierge test. Only publish numbers you have measured, with sample size and date |
| **Affiliate links and reviews** | FTC Endorsement Guides require clear disclosure of material connections. The FTC rule on fake reviews and testimonials has been in force since Oct 2024 and carries civil penalties **[unverified]** | Ranking parts while earning commission on them; showing "verified fix" testimonials | Disclose next to each link. Rank by fit, price and stock, not by commission, and document how ranking works |
| **Subscriptions and auto-renewal** | ROSCA requires clear terms, consent and easy cancellation. The FTC's "click-to-cancel" rule was vacated by the 8th Circuit in 2025 **[unverified]**. State auto-renewal laws, such as California's amended law, still apply **[unverified]**. JustAnswer shows how this goes wrong: reviewers report a $5 question that [turned into a $46/month membership](https://www.consumeraffairs.com/online/justanswer_com.html?page=35) | Any recurring plan | Use the one-off Fix Pass. If you add a subscription, make it opt-in with cancellation in one click |
| **Guarantees and service contracts** | Advertised guarantees must state their terms (FTC guarantee guides, 16 CFR 239) **[unverified]**. A promise to pay for repair failure or damage may count as a *service contract* or insurance, which states regulate **[unverified; counsel]** | A "right part or your money back" promise | Limit it to refunding the Fix Pass plus return shipping. Never promise to cover damage or replace the appliance unless counsel approves |
| **Privacy: photos taken inside homes** | Photos can capture faces, children, mail with names, and EXIF GPS data. About 20 states have comprehensive privacy laws **[unverified count]**. CCPA applies above roughly $25M revenue, 100k consumers, or 50% of revenue from selling or "sharing" data. Ad pixels count as sharing **[unverified]**. Illinois BIPA applies if you extract face geometry **[unverified]**. The FTC has ordered companies to delete AI models built on improperly used data (Everalbum, Rite Aid) **[unverified]**. COPPA applies to users under 13 | Uploading, storing and training on case photos. **That dataset is your intended moat, so this matters** | Strip EXIF data when photos are uploaded. Get explicit consent to use photos for training at the moment of collection, never added later. Avoid face-template blurring in Illinois. Set a retention limit. Gate the app to 13+ |
| **IP: parts data and repair content** | Facts such as which model takes which part number are not copyrightable (*Feist*). Exploded diagrams, manuals and videos are. Scraping in breach of a site's terms creates contract liability: hiQ lost on breach of contract in 2022 **[unverified]**. iFixit guides are licensed CC BY-NC-SA, which bars commercial reuse **[unverified]** | Building the model→part map; using diagrams or guides inside a paid product | License the data, or link out to it. Build your own map from outcome data. Do not ingest iFixit content into a paid product without permission |
| **IP: brand names** | Nominative fair use allows "fits Whirlpool WDT780…". You may not imply endorsement or call a part "OEM" unless it is **[unverified]** | Part listings, marketing | Label each part as OEM, compatible or used, accurately |
| **Right-to-repair laws (help you)** | California SB 244 [covers appliances](https://plainregwatch.com/guides/right-to-repair/), but some states [exclude major appliances](https://appliancenews.org/right-to-repair-state-update-appliances/). Access duties run to owners and repair providers, not necessarily to an app that reuses manuals commercially **[unverified; counsel]** | Getting access to manuals | Don't assume these laws give you a right to redistribute manuals |
| **Magnuson-Moss Warranty Act (helps you, with limits)** | Manufacturers generally can't make a warranty conditional on using branded parts or authorized service. Damage caused by DIY work can still be excluded **[unverified]** | Users whose appliance is still in warranty | Send in-warranty cases to the manufacturer first. Never tell users "this won't void your warranty" |

#### 1.2 Repair categories to exclude or restrict at launch

| Category | Why | Rule |
|---|---|---|
| **Sealed refrigerant systems** (compressor, leaks, recharging) | [Only EPA-certified technicians may buy refrigerants](https://www.epa.gov/section608/refrigerant-sales-restriction), with limited exceptions. Many newer US fridges use R-600a isobutane, which is flammable **[unverified]** | Hard stop. Send to a pro. Non-sealed fridge faults (ice maker, defrost, fans), which are part of the SAM upside, remain allowed |
| **Gas** (gas dryers, gas ranges) | Carbon monoxide and explosion risk. Many jurisdictions require a licensed fitter or a permit to work on gas connections **[unverified; varies locally]** | Hard stop on anything that touches a gas valve, line or igniter assembly |
| **Microwave internals** | The high-voltage capacitor can hold a lethal charge after the unit is unplugged **[unverified but widely documented]** | Hard stop beyond external parts (door, handle, turntable) |
| **240V appliances and hard-wired dishwashers** | Electric dryers run on 240V, and many dishwashers are hard-wired **[unverified share]** | **Correction to the framing stage:** "exclude mains-wired" would remove much of the beachhead. Instead, require confirmation that the breaker is off, plus a non-contact voltage test, before any step that opens a panel. Never give instructions for testing a live circuit |
| **Water connections** | Floods are the likely high-frequency incident | Make a leak test and a supervised first cycle mandatory steps |

**Landlord segment, an extra issue:** some jurisdictions require licensed contractors for work in rental units, and habitability law makes the landlord liable for a botched repair **[unverified; counsel per state]**. Never tell tenants to repair appliances the landlord owns.

#### 1.3 Licensing and liability that start when the model expands

| Expansion | New obligation |
|---|---|
| **Selling parts yourself** (the ~25% margin path) | Most states apply strict product liability to *sellers* in the distribution chain, not just manufacturers. California courts held Amazon liable as a seller in *Bolger* (2020) **[unverified]**. Consumer Product Safety Act §15(b) requires distributors and retailers to report defects **[unverified]**. Counterfeit parts are a known problem, e.g. fridge water filters **[unverified]**. *Mitigation:* drop-ship only from authorized distributors, require indemnity in the contract, and add product liability cover |
| **"Escalate to a technician"** | California's [Electronic and Appliance Repair Dealer Registration Law](https://bhgs.dca.ca.gov/laws/ear_regs2023.pdf) requires annual BHGS registration for any [service dealer performing appliance repairs](https://blog.service.works/service-business/appliance-repair/appliance-repair-license-california/). Whether a platform that arranges paid video help counts as a "service dealer" is a **counsel** question. Paying technicians as contractors raises California AB5 classification risk **[unverified]** |
| **3D-printed parts** | Fixsmith becomes part of the manufacturing chain, so it carries strict liability for defects. Knobs and covers can be protected by design patents and trademarks. Copyright protection is weak for functional "useful articles" (*Star Athletica*). The Federal Circuit's *LKQ v. GM* (2024) made design patents on auto parts easier to challenge **[all unverified]**. On materials, PLA softens at about 60°C, and dishwasher cycles run hotter. Parts that touch food raise FDA food-contact questions **[unverified]** |
| **UK/EU launch** | EU: the new Product Liability Directive treats software, including AI, as a "product" subject to strict liability, applying from late 2026 **[unverified]**. The General Product Safety Regulation imposes duties on online marketplaces **[unverified]**. The AI Act's transparency duties also apply **[unverified dates]**. UK: UK GDPR, plus the DMCC Act 2024 subscription rules **[unverified commencement]**. The EU repair directive is a tailwind, but the [2027 EU platform](https://repair.eu/news/the-right-to-repair-directive/) may become a free competitor |

---

### 2. Business risks

#### 2.1 Market
- **People default to replacing.** 58% replace a broken large appliance and 36% repair it ([Bozmanfix](https://bozmanfix.com/appliance-repair-statistics/)). New-appliance prices aren't helping repair: major-appliance CPI was [down 4.1% year on year in July 2026](https://appliancenews.org/major-appliance-prices-july-2026-cpi-tariffs/) despite tariffs.
- **Sustainability messaging won't help much.** NIM found environmental reasons matter [much less in the US](https://www.nim.org/en/studies/detail/repair-or-buy-new).
- **The need is rare and episodic.** That means no retention flywheel. Brand memory has to last 3–5 years between breakdowns (estimate, from 0.25–0.4 failures per household per year).

#### 2.2 Competition
- **iFixit already covers the basics for free.** FixBot's free tier allows [14 messages and 10 photos a day](https://www.ifixit.com/Info/FixBot_Pro), which is probably enough for one diagnosis. Its Enterprise tier offers [white-label and API access](https://fixbot.pro), so a parts retailer could add photo diagnosis within months without building it.
- **The B2B channels are consolidating.** Asurion has [closed its D&G acquisition](https://www.prnewswire.com/news-releases/asurion-completes-acquisition-of-domestic--general-to-expand-technology-care-across-the-connected-home-302902478.html). Bernard (YC) is [automating servicer workflows](https://www.ycombinator.com/companies/industry/Home%20Services).

#### 2.3 Technology
- **Many faults can't be seen in a photo.** Control boards, sensors and intermittent faults show nothing visible. Connected appliances log [87 problems per 100 units versus 63](https://bozmanfix.com/appliance-repair-statistics/) for non-connected ones, so the hardest category is growing.
- **Part numbers are a trap.** Models with revision suffixes map to different parts, and an LLM can invent a plausible part number **[unverified frequency]**. Even iFixit's CEO says FixBot ["sometimes gets things wrong"](https://www.hackster.io/news/ifixit-launches-a-mobile-app-for-on-the-go-repair-work-37b15144a9f3).
- **Model updates can change accuracy.** A new version from an upstream model provider can silently change results. You need a frozen regression test set.

#### 2.4 Platform dependency

| Dependency | Risk |
|---|---|
| LLM API (OpenAI, Anthropic, Google) | Price changes, model deprecation, content-policy refusals on electrical topics |
| Google search | AI answers reduce clicks on symptom queries **[unverified magnitude]**, and that is the moment of intent you need to catch |
| Apple and Google app stores | 15–30% commission on in-app purchases. US rules on linking out to web payment have loosened **[unverified]** |
| Parts retailers and distributors | Affiliate terms can be cut or ended. Supply is consolidating ([Marcone](https://mergr.com/transaction/genstar-capital-acquires-marcone-appliance-parts), [Reliable Parts](https://www.1888pressrelease.com/reliable-parts-and-amre-supply-join-forces-as-reliable-parts-pr-757237.html)), and the same companies are your likeliest copycats |

#### 2.5 Execution
- **The concierge phase is operationally heavy.** Technicians must review cases, and you must handle wrong-part disputes and parts fulfilment, where even PartSelect reviewers report [slow refunds](https://www.trustpilot.com/review/www.partselect.com).
- **Running too many things at once is the biggest self-inflicted risk.** The idea as pitched covers consumer, B2B, a parts marketplace and a 3D maker network together.

#### 2.6 Financial: unit economics (all inputs are estimates you can change)

**Cost to acquire a paying user:**

| Input | Best case | Worst case |
|---|---|---|
| Cost per click on symptom queries **[unverified; check Keyword Planner]** | $2 | $5 |
| Share of clicks that start a diagnosis (assumption) | 50% | 30% |
| Share of diagnoses that become paid (assumption) | 20% | 10% |
| **Acquisition cost per paid repair** = CPC ÷ (start rate × pay rate) | $2 ÷ 0.10 = **$20** | $5 ÷ 0.03 = **$167** |
| Revenue per paid repair (market stage) | $20–30 | $20–30 |

Only the best-case corner breaks even, and there are almost no repeat purchases. Paid acquisition alone won't work. You need organic, partner or B2B distribution.

**Cost of the guarantee:**
- Expected cost per repair = (1 − first-part-right rate) × (Fix Pass refund $10–15 + return shipping ~$8–12 **[unverified]**).
  - At 70% first-part-right: 0.3 × $18–27 = **$5.40–8.10**, which is 18–40% of revenue.
  - At 85%: **$2.70–4.05**.
- **If the guarantee also refunds the part**, e.g. an $80 average part that is often non-returnable once installed **[unverified]**: 0.3 × $80 = **$24**, which wipes out the revenue. **Never refund the part unless measured accuracy is above ~90%.**

**Other costs (estimates):**
- AI inference: roughly $0.02–0.10 per session (~10 turns, ~4 images). This is minor; benchmark it.
- Technician review during the concierge test: $40–60/hr × 8–15 minutes = **$5–15 per case**.
- Insurance (tech E&O, general liability, product liability): perhaps $3–10k/yr at seed stage **[unverified; get quotes]**.

---

### 3. Risk register

| # | Risk | Likelihood | Impact | Mitigation | Early warning sign |
|---|---|---|---|---|---|
| 1 | Users stay with free FixBot, ChatGPT or YouTube; no willingness to pay | H | H | Charge only for outcomes (verified part plus guarantee); make the repair-vs-replace verdict free | Fix Pass conversion <5% of completed diagnoses |
| 2 | Acquisition cost exceeds $20–30 revenue per repair | H | H | Partner channels (parts retailers, landlords), SEO on fault-code pages, B2B | Paid cost per acquisition above $40 after $2k test spend |
| 3 | First-part-right below 70% | M | H | Model-number gate; ask for another photo before naming a part; technician review; publish only measured accuracy | Concierge test result <70%; wrong-part returns >15% |
| 4 | Safety incident (shock, fire, gas, flood) traced to Fixsmith instructions | L–M | H (could end the company) | Exclusions in §1.2; isolation checks; leak test; insurance; session logs | Users skip safety confirmations; any near-miss report |
| 5 | FTC or state action over accuracy, savings or guarantee claims | L–M | M–H | Evidence file for each claim; dated, sample-sized numbers | Marketing copy runs ahead of test data |
| 6 | A parts retailer (PartSelect, RepairClinic) adds AI diagnosis, e.g. via FixBot white-label | M–H | H | Search across retailers (they won't compare competitors); pitch them as a partner or licensee early | AI features or job posts for "ML/computer vision" on retailer sites |
| 7 | Affiliate terms cut or data access refused | M | M–H | Several retailers plus a distributor drop-ship agreement; own the outcome dataset | Commission cuts; blocked crawlers; rejected applications |
| 8 | Breach of terms or copyright from scraped diagrams or guides | M | M | License or link out; build the parts map from outcomes | Cease-and-desist letter; IP blocks |
| 9 | Privacy failure (leaked home photos; training without consent) | L–M | H | Strip EXIF; explicit training consent; encryption; retention limits; no face templates | Requests to delete data; a vendor security incident |
| 10 | Seller product liability once parts are sold directly | M | M–H | Authorized sources only; contractual indemnity; product liability cover | Counterfeit or quality complaints on a SKU |
| 11 | Technician escalation triggers licensing or worker-classification exposure | M | M | Counsel review; refer to licensed businesses, don't employ technicians | Launch of a paid technician feature in California |
| 12 | 3D-printed part fails (heat or fit) or infringes a design patent or trademark | M | M | Restrict to non-thermal, non-food parts without logos; partner with a maker who carries insurance; IP takedown process | Fit rate <80%; return requests; letters from manufacturers |
| 13 | LLM provider price change, deprecation or policy change | M | M | Abstraction across several models; frozen regression set | Accuracy drift after a model update |
| 14 | Search AI answers cut organic traffic | H | M | Rely less on SEO; get embedded in partner flows | Impressions rise while clicks fall in Search Console |
| 15 | Replacement bias and cheap new appliances shrink demand | M | M | Lead with cost; show repair-vs-replace maths honestly | Share of sessions ending in "replace" >50% |
| 16 | B2B buyers (warranty companies, Asurion) build triage themselves | M–H | H (for the venture path) | Arrive with third-party-validated accuracy data; target small landlords first | Long pilots with no paid conversion |
| 17 | Founder spread across consumer, B2B, parts and 3D | H | M–H | One beachhead (washer, dishwasher, dryer), one revenue line for 6 months | More than one roadmap active before the concierge test is done |
| 18 | Guarantee costs eat the margin | M | M | Refund the Fix Pass only, not the part | Guarantee cost >20% of revenue |

---

### 4. Case studies: similar companies that failed or struggled

| Company | What happened | Why | Lesson for Fixsmith |
|---|---|---|---|
| **DoNotPay** ("robot lawyer") | FTC [final order in Feb 2025](https://www.ftc.gov/legal-library/browse/cases-proceedings/donotpay-timeline-item-2025-02-11) banning deceptive AI claims, with monetary relief and notice to subscribers | FTC [alleged it never tested](https://www.ciopages.com/ai-casebook/donotpay-ftc-robot-lawyer) whether its output matched professional quality | "Technician-grade diagnosis" is the same kind of claim. Test before you advertise |
| **Air Canada chatbot** | [Found liable](https://en.wikipedia.org/wiki/Moffatt_v._Air_Canada) for wrong information its bot gave | Its argument that the bot was "a separate legal entity" was rejected | Disclaimers don't move responsibility off you. Design out dangerous answers |
| **JustAnswer** | Survives, but rated [1.6 stars from 845 reviews](https://justanswer.pissedconsumer.com/review.html) | Low-cost trial at the moment of need turns into a membership | Converting at the moment of need works, but trust collapses with hidden subscriptions. Use one-off pricing |
| **Appliance Repair AI** | About [100 Android downloads since July 2026](https://www.appbrain.com/app/appliance-repair-ai/org.appliancerepairai.app), despite focusing only on appliances | Expensive subscription ([$49.99/mo](https://apps.apple.com/us/app/appliance-repair-ai/id6780178224)); no distribution | Depth in appliances doesn't attract users by itself. Distribution is the bottleneck |
| **iFixit FixBot** | Price went from [$4.99/mo at launch](https://www.pcworld.com/article/3002716/dropped-it-smashed-it-ifixits-new-ai-powered-app-can-help-you-repair-it.html) to [$8.99/mo](https://www.ifixit.com/go/fixbot); a reviewer [couldn't locate a thermal fuse](https://www.androidauthority.com/ifixit-fixbot-3623365/) | Even the strongest repair brand is still working out pricing and appliance depth *(my interpretation)* | There is an opening on appliances, but consumer monetization is unproven even for the leader |
| **Shapeways** | Filed for bankruptcy in 2024 **[unverified]** | Thin margins in on-demand 3D printing; high costs **[unverified]** | Keep 3D printing as a partner feature, never as your own operation |
| **Homejoy** (home-services marketplace) | Shut down in 2015 after raising roughly $40M **[unverified]** | Worker-classification lawsuits, plus discount-driven acquisition with weak retention **[unverified]** | Avoid employing or classifying technicians. Don't buy low-frequency customers with discounts |
| **Enjoy Technology** (in-home tech service) | Went public via SPAC in 2021, bankrupt in 2022 **[unverified]** | Labour-heavy in-home service model with negative unit economics **[unverified]** | Keep humans as an escalation tier you charge for, not as the core product |
| **HomeAdvisor** | FTC order (2023) over how it marketed leads to service pros, with up to $7.2M in relief **[unverified]** | Overstated lead quality to the trades businesses paying for it **[unverified]** | If you sell referrals to technicians later, don't overstate lead quality |

---

### 5. Checks and protections to put in place before launch

1. **A 2–3 hour session with counsel** on five questions:
   - Is Section 230 or the First Amendment any defence for generated repair advice in your state?
   - Can the guarantee be worded so it isn't a service contract?
   - Does California's BHGS registration apply to technician escalation?
   - What does seller liability look like on the drop-ship path?
   - What should the terms of service and training-consent wording say?
2. **Insurance quotes** for tech E&O plus general liability now, and product liability before you sell any part.
3. **Turn the exclusions in §1.2 into hard-coded refusals.** Red-team them with 50 adversarial prompts and log the results.
4. **Start an evidence file now.** Every number in marketing should trace back to a dated test with a stated sample size.
5. **Read the terms of every data source** (PartSelect, RepairClinic, iFixit). Assume you will license or link, not scrape, until a source says otherwise in writing.

**Open evidence gaps:**
- The actual cost per click on appliance-symptom queries. Two days with Google Keyword Planner would settle it.
- Whether PartSelect or RepairClinic has already added AI diagnosis.
- A broker's insurance quote, which also tells you how underwriters rate this risk.

## Strategy & Go-to-Market

*US market, USD, December 2026. I couldn't run new searches for this section, so links point to sources already checked in earlier stages. **[unverified]** marks anything new that comes from my own knowledge. **(estimate)** marks my arithmetic, with inputs shown so you can change them.*

**The verdict was PIVOT, so this strategy is built for the pivoted business, not the original pitch.** Fixsmith stops being a general "AI repair assistant for everything". It becomes a **"right part, first time" service for out-of-warranty washers, dishwashers and dryers**, adding fridge faults that don't touch the refrigerant system in month 3–4. A technician checks every part match, you pay per repair, and the same tool is sold to small landlords. B2B triage is the venture option for later. Suitcases, zips, electronics and running your own 3D-printing operation are dropped. 3D printing survives only as a referral to a partner.

---

### 1. Positioning, differentiation and wedge

**Positioning statement**
> For US homeowners whose out-of-warranty washer, dishwasher or dryer just stopped working, **Fixsmith tells you if it's worth fixing and gets you the exact right part on the first order, checked by a real technician, for one $19 fee, or your money back.** iFixit FixBot and ChatGPT give you a plausible guess. A technician visit costs a [$99 diagnostic fee](https://bozmanfix.com/appliance-repair-statistics/) before any repair. Fixsmith puts a guarantee behind the answer.

**Where Fixsmith differs, and why each point is hard or easy to copy**

| Differentiator | Competitor gap it targets | How hard to copy |
|---|---|---|
| **Technician-verified part number** (model + serial + revision) | FixBot is thin on appliances; a reviewer [couldn't locate a thermal fuse](https://www.androidauthority.com/ifixit-fixbot-3623365/). LLMs can invent part numbers | Medium. It takes a technician network and a workflow, not just a model |
| **Right-Part Guarantee** (refunds the $19 plus up to $10 return shipping, never the part) | No competitor I found promises an outcome | Medium. You can only afford it if you know your accuracy |
| **Cross-retailer cheapest in-stock part** (PartSelect, RepairClinic, AppliancePartsPros, eBay, OEM) | FixBot sends people to the iFixit store, homemd to Home Depot, and each retailer shows only its own stock | Easy for an independent to copy, hard for a retailer (they won't list competitors) |
| **Repair-vs-replace verdict in dollars** | No one makes it a headline feature | Easy, so it's a feature, not a moat |
| **Outcome data: "what actually fixed this model"** | Retailers know what sold, not what fixed the problem | **Hard. This is the moat** (see §6) |

**The wedge: "wrong-part insurance" on high-intent fault-code searches.**
- Enter on the moment just before money is spent. That is a specific model number plus a specific error code or symptom, e.g. "[model] E24 not draining".
- At that moment the user has two choices. They can order a $40–120 part on a guess **[unverified range]**, or pay a [~$100 minimum](https://www.angi.com/articles/should-i-repair-or-replace-my-broken-appliance.htm) for a visit.
- A $19 verified answer with a guarantee is easy to understand at that price point. "AI repair assistant" is not.

**Order of attack by appliance**, using share of pro repair calls from [Bozmanfix](https://bozmanfix.com/appliance-repair-statistics/) as a proxy:
1. Washers (23.5%) and dishwashers (13.9%) first. Common faults (drain pumps, door locks, inlet valves) can be seen or isolated by symptom **[unverified share]**.
2. Electric dryers (10.6%) next.
3. Fridge faults that don't touch the refrigerant system (ice makers, defrost, fans) in month 3–4. Fridges are 36% of calls, so this roughly doubles SAM.
4. Never: gas, sealed refrigerant systems, microwave internals (risk register §1.2).

---

### 2. Beachhead and path to adjacent segments

| Phase | Segment | Entry condition (gate from the verdict) | Why this order |
|---|---|---|---|
| **0. Weeks 0–6** | "Weekend Fixer" homeowners; washers, dishwashers, electric dryers; concierge-run | None. This is the test | Cheapest way to measure first-part-right rate, conversion and parts attach |
| **1. Months 2–9** | Same customers + non-refrigerant fridge faults + "Is this quote fair?" second opinion (the "Maya" persona) | ≥70% first-part-right; ≥5% of starts pay | Same engine. Fridges double SAM. The second opinion serves people who won't DIY |
| **2. Months 4–12** | **Self-managing landlords, 3–25 units**, and their handymen | ≥3 of 10 landlords sign a paid pilot | Each avoided visit (~$180) pays for ~6 months of the plan. The handyman uses it to "arrive with the right part" rather than repair it himself. Tenants never repair landlord-owned appliances |
| **3. Months 6–18** | **Independent technicians** as supply partners and pro users | Technician network of ≥10 reviewers | Of [37,453 repair businesses](https://www.ibisworld.com/united-states/industry/appliance-repair/1710/), none has >5% share. Fixsmith sends them pre-diagnosed "call a pro" jobs, and they supply the verification labor |
| **4. Months 12–24** | B2B triage: mid-size property managers, regional home-warranty firms, **parts retailers licensing the verification engine** | ≥200 technician-confirmed outcomes per top-20 model family; published accuracy | Buyers pay for proven accuracy. Small regional warranty firms before Frontdoor or Asurion, who build in-house |
| Dropped | Soft goods, electronics, 3D-printing operations | n/a | Low value per repair, iFixit's home turf, and [the on-demand printing model has a poor track record](https://homemd.ai/guides/best-ai-home-repair-tools) **[Shapeways bankruptcy unverified]**. For discontinued plastic parts, refer to a print partner (e.g. Craftcloud) and track demand |

**If you're in the UK:** keep the same sequence, but swap the parts partners (e.g. eSpares, Partmaster **[unverified]**) and expect a SAM about one-fifth the size (~$6–18M). The US remains where the revenue scales.

---

### 3. Pricing and packaging

**Principles:**
1. Charge for the outcome (a verified part and a guarantee), not for chat.
2. No consumer subscriptions. Households hit this only 0.25–0.4 times a year, and [AI apps churn 36% faster](https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026).
3. Check out on the web, not in-app, to avoid the 15–30% store commission **[unverified]**.
4. Anchor every price against the $99 diagnostic fee.

| Tier | Price | Included | Job it does |
|---|---|---|---|
| **Free: "Worth fixing?"** | $0 | Ranked likely faults, a repair-vs-replace verdict, and candidate parts labelled *unverified*, with affiliate links. Capped at 3 photos | Matches FixBot's free tier ([14 messages and 10 photos a day](https://www.ifixit.com/Info/FixBot_Pro)). Earns through parts links and feeds SEO |
| **Verified Fix** (core) | **$19 per repair**, one-off, valid 30 days | Technician checks the part against model, serial and revision; cheapest in-stock source across retailers; model-specific steps with mandatory safety gates (breaker off, voltage test, leak test); 30 days of technician chat; **Right-Part Guarantee** | Fills the empty $19–29 slot between AI tools ($0–10) and human-backed advice ($49–149) |
| **Fix + Video** (test) | $49 | Adds a 20-minute video call with a technician, or a second opinion on a pro's quote | Same price as [TruePro's $49](https://trueprohome.com/consult/vs-justanswer/). Serves people who won't DIY |
| **Landlord** | $29/mo for up to 20 units ($290/yr), +$1.50 per extra unit; or $19 per case with no plan | Tenant photo-intake link, unlimited Verified Fixes, appliance register (model, serial, age, repair log) per unit, handyman access | Priced like [FixBot Pro's $30/user](https://fixbot.pro). The appliance register creates switching costs |
| **Enterprise** (pilots, year 2+) | ~$5 per screened case + $25 per avoided dispatch (assumption) | API / white-label, accuracy reporting | Only after published accuracy exists |

**Why $19 and not the economics stage's $14.99** (estimate; inputs as in the economics section):

| Per Verified Fix | Launch (every case reviewed, 75% first-part-right) | Month 6+ (40% of cases reviewed, 85% first-part-right) |
|---|---|---|
| Price | $19.00 | $19.00 |
| Card fees (2.9% + $0.30) | −0.85 | −0.85 |
| AI inference | −0.80 | −0.80 |
| Technician review ($48/hr) | −8.00 (10 min × 100%) | −1.92 (6 min × 40%) |
| Guarantee (wrong rate × 50% claim × $29) | −3.63 | −2.18 |
| Support | −0.50 | −0.50 |
| **Gross profit** | **$5.22 (27%)** | **$12.75 (67%)** |

At $14.99 with full technician review, gross profit at launch would be ~$1.21. That's too thin to survive. Run $14.99, $19 and $29 as separate arms of the smoke test. Lock in the price that maximizes paying customers × gross profit, not conversion alone.

**Packaging rules:**
- **Refund the fee, never the part.** At 70% accuracy, refunding an $80 part costs ~$24 per repair and wipes out revenue (risk section).
- **Bundle experiment once drop-ship exists:** "$19, or $9 if you buy the part through Fixsmith." A drop-shipped order earns ~$9 gross profit **[unverified 20% margin]**, so the discount roughly pays for itself if it lifts parts attach from 15% to ≥25% of starts. Test it; don't assume it.
- **Show the savings maths on the checkout page**, e.g. "Part $68 + $19 = $87 vs ~$245 median pro dishwasher job ([Bozmanfix](https://bozmanfix.com/appliance-repair-statistics/))." Only show dollar figures you can source (FTC substantiation).

---

### 4. Go-to-market

**Paid search is a measurement tool, not a channel.** On cited benchmarks, its LTV:CAC is 0.12–0.38. Spend $1–2k once on the smoke test, then turn it off.

#### The three channels that matter

| # | Channel | Tactics | Expected cost (estimate) | Why it fits |
|---|---|---|---|---|
| **1** | **Outcome-based fault-code pages (SEO + AI-answer citations)** | One page per model family × error code or symptom. Each page carries **your own outcome data**, e.g. "14 owners of this model with this code: 10 fixed by the drain pump, 3 by the filter, 1 by the control board." Start with 50 pages from concierge cases, then 200 by month 6, then 1,000+ by month 12, but **only for model families with ≥5 confirmed outcomes** (no thin AI-written pages). Add structured data and a plain summary block so Google AI answers and LLMs cite the page. Link out to diagrams rather than copying them | $60–100k/yr content and engineering ÷ 170–425k starts = **$0.24–0.40 per start; $4–7 per paying customer** (economics stage) | Dan searches by model and code at the moment something breaks. Retailers rank with catalogue pages; nobody has "what actually fixed it" data. That survives AI answers better than generic how-to content, because it is new information worth citing |
| **2** | **Appliance-repair YouTubers (revenue share + comment answering)** | Pitch 30, sign 5–10. Terms: 30% of each Verified Fix (**$5.70**) plus a share of parts commission, through a tracked link and a pinned comment reading "Not sure it's your model? Get the exact part checked." Offer to answer the "my model looks different" comments under their top videos (with permission and disclosed affiliation). Each creator gets a dashboard of their viewers' outcomes | **$6–7 per paying customer**, cost per sale only | YouTube is the default repair manual. Creators' parts-affiliate income is ~$4.55 per $65 order at [PartSelect's 7%](https://linkclicky.com/affiliate-program/partselect/), so $5.70 per Verified Fix on top roughly doubles their earnings per viewer who acts |
| **3** | **Founder-led community help, then partner embeds** | Months 0–6: answer appliance questions publicly and for free in r/appliancerepair, r/fixit, r/HomeImprovement, local Facebook and Nextdoor groups. Offer the Verified Fix only in DMs or where the rules allow, always disclosing affiliation (check each subreddit's rules **[unverified]**). Months 6+: replace this with embeds in landlord tools and parts-retailer partnerships (§5) | ~$0 cash; ~1 hour of founder time per paying customer (~$50 implied) for the first 100. Landlord CAC via partners: **$150–300** against $435–725 LTV | Early adopters live there, as does the raw material for channel 1 (real cases and photos). It doesn't scale, which is why it ends by month 6 |

**Blended targets (estimate):**
- Year 1: CAC **≤$8 per paying consumer**, against $11–14 first-repair gross profit (economics stage).
- Year 1: cost per start **≤$0.50**.
- Month 9: **≥10k starts a month** from channels 1–2. If not, stop consumer spend (kill criterion).

#### Playbook for the first 100 paying customers (~16 weeks)

| Weeks | Actions | Output |
|---|---|---|
| **0–1: Set up** | Intake form (photos, model/serial tag, symptom). Stripe payment link at $19. Recruit 2–3 contract technicians at $45–60/hr, from local independents and pros active on r/appliancerepair **[availability unverified]**. Apply to affiliate programs: [RepairClinic 6%](https://getlasso.co/affiliate/repairclinic/), [PartSelect 7%](https://linkclicky.com/affiliate-program/partselect/), AppliancePartsPros, eBay Partner Network. 2–3 hours with counsel; insurance quotes. Hard-code the safety exclusions. Start the evidence file | Ready to take cases. Cost ~$3–4k |
| **1–2: Free cases** | 20 free cases from friends, local groups and Reddit. Afterwards ask "would you have paid $19?" and collect the outcome at day 7–14 | Testimonials (with consent); a first accuracy read |
| **3–6: Charge up front** | Charge $19 before verification. Run the $1–2k smoke test with three price arms ($14.99 / $19 / $29) plus a $49 video arm. Do 20 customer interviews and the blind 30-case benchmark against FixBot Free, ChatGPT and homemd. Email Marcone, Reliable Parts and Encompass for drop-ship terms | **Gate 1:** ≥70% first-part-right; ≥5% of starts pay; ≥15-point lead over the best free tool |
| **6–10: Content and creators** | Publish 50 outcome pages. Pitch 30 creators and aim to sign 3–5. Hold 10 landlord calls, closing on a $29/mo pilot | **Gate 2:** ≥3 landlord pilots; first creator sales |
| **10–16: Reach 100** | Add fridge faults that don't touch the refrigerant system. Reduce technician review to low-confidence cases only. Publish the first dated accuracy figure with its sample size | 100 paying customers |

**Where the 100 come from (estimate):**

| Source | Volume | Conversion | Paying customers |
|---|---|---|---|
| Community threads engaged | ~160 | 25% hand-held | 40 |
| Friends and local network cases | ~30 | 50% | 15 |
| Smoke-test ads ($1.5k ÷ $2 CPC ≈ 750 clicks × 35% start) | ~260 starts | 6% | 15 |
| 3–5 creators | n/a | n/a | 20 |
| Landlord pilots | n/a | n/a | 10 |
| **Total** | | | **100** |

If community conversion comes in below 10%, the hand-held demand isn't there. Treat that as the same signal as failing the smoke test.

---

### 5. Partnerships, distribution and community

| Partner | Offer to them | What Fixsmith gets | Sequence |
|---|---|---|---|
| **Parts retailers** (PartSelect, RepairClinic, AppliancePartsPros, Sears PartsDirect) | Fewer wrong-part returns. Fixsmith sends pre-verified orders; later, license the verification engine | Affiliate income now; drop-ship, data feeds or a license deal later; a likely acquirer | Affiliate in month 0. Pitch "return reduction" with data at month 6–9, *before* they license FixBot Enterprise |
| **Distributors** (Marcone, Reliable Parts, Encompass) | A new e-commerce channel with low return rates | Drop-ship at ≥18% net margin. **This is the profit engine** | Ask in weeks 3–6; written terms by month 3 or stay affiliate-only (kill criterion) |
| **Independent technicians** | Paid review work ($6–8 per case); pre-diagnosed "call a pro" jobs where the part is already known | Verification capacity; local coverage for cases that shouldn't be DIY; a later pro-tool segment | Month 0 as reviewers; referrals from month 6. Get counsel on California BHGS rules and lead-fee wording ([HomeAdvisor lesson](https://www.ftc.gov/)) **[FTC HomeAdvisor details unverified]** |
| **Landlord software** (e.g. TurboTenant, RentRedi, Avail, Baselane **[integration programs unverified]**) | An appliance triage feature their maintenance-request flow lacks | Distribution to small landlords at partner CAC | Month 6+, after 3 paid pilots |
| **Repair creators** | Revenue share + outcome dashboard | Channel 2 | Month 2+ |
| **Right-to-repair advocates** (e.g. PIRG), repair cafés **[US programs unverified]** | Data for their campaigns | PR and credibility | Month 6+: publish a quarterly **"Wrong Part Report"** (wrong-part rates by brand and fault). It works as PR, an SEO magnet and a B2B sales document |
| **3D-print services** (e.g. Craftcloud) | Referrals of discontinued plastic parts | Demand data at no operating risk | Waitlist only. Revisit if >5% of cases ask |

**Community:** be useful in public, not promotional. Every free answer on Reddit or Facebook should contain the actual diagnosis. The ask comes only when the user needs the part verified. With consent, each solved case becomes an outcome page. Over time this creates a "Fixed it" gallery of confirmed repairs, which is better proof than star ratings.

---

### 6. Building a moat over time

Be honest about this: the **AI is not a moat**, consumers have **no switching costs**, and there is **no direct network effect**. The defensible position comes from four things stacked together:

| Layer | How it builds | Milestone (estimate) |
|---|---|---|
| **1. Outcome data (main moat)** | Every Verified Fix records photo + model/serial + symptom + part shipped + **confirmed result at day 14**. Get explicit training consent when photos are uploaded. Retailers see sales and returns; Fixsmith sees *what fixed it*. Base case: ~43k passes over 3 years × 50% outcome confirmation ≈ **~20k confirmed outcomes**, plus landlord cases | Month 6: ~1k. Month 18: ~7k. Month 36: ~20–25k |
| **2. Data network effect (indirect)** | More confirmed cases per model sharpen the probabilities. Higher confidence means fewer technician reviews, which raises margin (27% → 67%, §3), so prices can drop or the guarantee can widen. Competitors without outcomes can't match the guarantee profitably | First-part-right ≥85% on top-50 model families by month 12 |
| **3. Two-sided technician network** | Technicians supply verification; Fixsmith supplies pre-diagnosed jobs. Local coverage becomes harder to copy as it densifies | 10 technicians by month 3; 50 across 10 metros by month 18 |
| **4. Landlord and B2B switching costs** | The appliance register (unit, model, serial, age, repair log) and tenant-intake link become the landlord's maintenance record. B2B API integrations add more lock-in | 400–700 landlords by year 3 (economics stage) |
| **5. Brand: "the one that guarantees the part"** | Published, dated accuracy figures with sample sizes; the Wrong Part Report; creator endorsements | Third-party-audited benchmark (200 cases) by month 12 |
| **6. Scale in parts** | Drop-ship volume earns better distributor terms | 75k orders/yr in base year 3 (economics stage) |

---

### 7. Competitive response plan

| Threat | Early warning | Pre-emptive move | Response if it happens |
|---|---|---|---|
| **PartSelect or RepairClinic adds photo diagnosis**, possibly via [FixBot Enterprise white-label](https://fixbot.pro) (most dangerous) | AI features on retailer sites; ML or computer-vision job posts | Become their supplier first: pitch return reduction with data at month 6–9. Cross-retailer search is the one thing they won't build | Move to selling to them: license the verification engine and outcome data. If refused, lean on cross-retailer price and stock plus the guarantee. Accept that they are the likely exit route |
| **iFixit deepens appliances**, adds appliance-parts partners or a guarantee | Appliance guide count; retailer partnerships; accuracy claims | Publish appliance accuracy first and invite a head-to-head benchmark | Don't compete on price with its $0–8.99 tiers. Compete on the technician check plus the guarantee, which is costly for iFixit across 72k+ products |
| **ChatGPT / Gemini add shopping and better vision** | Part numbers appear in AI answers with buy links | Make outcome pages the source those answers cite | Offer the "verify this AI answer" use case: a $19 check on a free guess |
| **Frontdoor / Asurion build in-house triage** | Product announcements; [Asurion–D&G](https://www.prnewswire.com/news-releases/asurion-completes-acquisition-of-domestic--general-to-expand-technology-care-across-the-connected-home-302902478.html) integration | Target regional warranty firms and property managers instead | Don't chase them. Offer a data license only if the accuracy lead is clear |
| **Copycat AI apps** (homemd, EzFix, [Appliance Repair AI](https://apps.apple.com/us/app/appliance-repair-ai/id6780178224)) | New apps launching with similar claims | Their lack of distribution is the gap. Win on creators and outcome pages | Ignore their price moves. Their guarantees can't be funded without outcome data |
| **Distributors cut terms or refuse drop-ship** | Rejected applications; commission cuts | Diversify across ≥3 retailers and ≥1 distributor | Fall back to affiliate links and raise the fee or the bundle price. If no ≥18% deal by month 3, stay lean or stop (kill criterion) |

**Rules that don't change under pressure:**
- No free technician verification.
- No consumer subscription.
- No refunding parts.
- No accuracy claims without a dated sample.
- No expansion into gas, sealed refrigerant systems, electronics or soft goods to chase volume.

---

### 8. Scorecard for running the strategy

| Metric | Target | Kill / pivot line |
|---|---|---|
| First-part-right (confirmed by user) | ≥75% at launch, ≥85% by month 12 | <70% in the concierge test |
| Starts → Verified Fix | ≥6% | <5% after the smoke test |
| Parts bought through Fixsmith | ≥15% of starts, ≥60% of payers | <10% / <60% |
| Organic + creator starts | 2k/mo by day 90, 10k/mo by month 9 | <10k/mo at month 9 |
| Cost per start | ≤$0.50 | >$0.50 at month 9 |
| Guarantee payouts | ≤12% of fee revenue | >20% for 2 consecutive months |
| Landlord pilots | 3 of 10 paid | <3 of 10, so drop the segment |

**What would most change this plan:**
1. Keyword Planner CPC and volume on 20 brand × symptom queries, which tests whether channel 1 is big enough.
2. Written distributor terms.
3. Whether PartSelect or RepairClinic already offers photo diagnosis. If they do, go straight to the licensing pitch in §7.

## Implementation Plan

*Basis: US, USD, as of December 2026. I assume you can either code yourself or hire a contract developer, and I give a budget for each case. Tool prices and legal fees marked **[unverified]** are list prices I know of but did not check in a source for this plan. Check each vendor's pricing page before you buy. **(estimate)** means my own arithmetic, with the inputs shown. If you are in the UK, the sequence stays the same, but the entity, insurance, parts partners and affiliate programs all change. Tell me and I'll redo §3 and §5.*

**What you are building:** the pivoted business from the Strategy section. It is a **$19 "Verified Fix" for out-of-warranty washers, dishwashers and electric dryers**: an AI drafts the diagnosis, a technician checks the part, and the fee is refunded if the part is wrong. Fridge faults that don't touch the sealed refrigerant system come later, along with a small-landlord plan. Everything else in the original pitch is out of scope for 12 months.

**Four corrections to earlier sections:**

1. **The month-9 traffic gate was set too high.** The earlier gate of 10k starts a month at month 9 matches the *base* scenario. The *lean* plan that the verdict recommends assumes only ~30k starts in all of year 1. I have changed the gates below to match the lean plan (§7, §8).
2. **"50 outcome pages from concierge cases" doesn't work.** Fifty cases spread across many models can't give each page at least 5 confirmed outcomes. Instead, pages launch with a fault-code explainer written by a technician. The outcome block ("X owners fixed it with Y") appears only once a model family reaches 5 or more confirmed outcomes. For the same reason, the 12-month page target falls from 1,000+ to ~300.
3. **The 3-week smoke test can't pick a price.** About $1.5k of ads at ~$2 per click buys ~750 clicks and ~260 starts. Split three ways, that is ~4 paying customers per price arm. Run only two arms ($19 and $29), treat the result as directional, and use interview pricing questions to back it up.
4. **Insurance must be in place before you give step-by-step instructions.** If the policy isn't bound by the first case, limit weeks 1–2 to diagnosis plus links to the manufacturer's or retailer's own guides.

---

### 1. Validation sprint (weeks 1–3)

The sprint tests the six riskiest assumptions with about $4.5k in cash. The full concierge test and the benchmark finish in weeks 4–6, which is Gate 1.

| # | Experiment | Assumption tested | Method | Cost | Done by | Success threshold | Kill or pivot signal |
|---|---|---|---|---|---|---|---|
| E1 | **Search demand and cost-per-click pull** | People search at the moment of breakage, at a CPC you can afford | Google Ads Keyword Planner on 20 seed queries: {Whirlpool, GE, Samsung, LG, Bosch, Frigidaire, Maytag, Kenmore} × {not draining, won't start, error code, not spinning, not heating}. Export volume and the top-of-page bid range | $0 (needs a Google Ads account) | Wk 1 | >500k searches a month across the set; median CPC <$2 | Median CPC >$3 or volume <500k |
| E2 | **Competitor reality check** | Nobody already sells a verified right part for appliances | Run 10 real cases through [FixBot Free](https://www.ifixit.com/Info/FixBot_Pro), ChatGPT, Gemini and homemd, and screenshot each answer. Check PartSelect, RepairClinic and AppliancePartsPros for photo diagnosis or a part guarantee. Search their job boards for ML and computer-vision roles | $0–20 | Wk 1 | No retailer offers photo-verified part matching | A big retailer already does it: go to the licensing pitch (Strategy §7) and stop consumer work |
| E3 | **Problem interviews** (20 people) | Wrong part is a real, costly pain | Recruit owners whose washer, dishwasher or dryer failed in the last 12 months (Facebook groups, Nextdoor, friends of friends). Pay a $25 gift card. Ask what broke, what they did, what they paid, and whether they bought a wrong or unneeded part. Close with four price questions (too cheap / cheap / expensive / too expensive) | $500 | Wk 3 | ≥40% bought a wrong or unneeded part or paid for a pro visit they think they didn't need; median "expensive" price ≥$19 | <40% hit the wrong-part pain: re-position around the "worth fixing?" decision or stop |
| E4 | **Landing page and paid smoke test** | People will pay instead of using free tools | One page per appliance type, plus a free "Worth fixing?" form and a real Stripe checkout. **Two arms: $19 and $29**, with $49 video offered as an upsell. Run $1.5k of Google search ads on E1's queries. Deliver every paid order for real through the concierge workflow | $1,500 ads + ~$60 tools | Starts wk 2; read wk 5 | ≥5% of starts pay; cost per paying customer <$40 | <3% of starts pay: consumer becomes lead-gen only; test the landlord segment or stop |
| E5 | **Concierge MVP** (part 1 of 50 cases) | Photos + model number + description give a correct part | Weeks 1–2: 20 free cases. From week 3: paid cases. The founder drafts each answer with a fixed LLM prompt, a contract technician approves or corrects it, and a follow-up at day 7 and 14 records the outcome | ~$8–15 of technician time per case (~$1.3k for 50 cases plus the benchmark) | 20 cases by wk 3; 50 by wk 6 | Wk 3 early read: ≥80% of model tags readable, technician time ≤15 min per case. Wk 6: ≥70% first-part-right, confirmed by the user | Wk 6: <70% first-part-right: stop the guarantee and the consumer product |
| E6 | **Supply-side outreach** | Parts margin can become the profit engine | Apply to the [RepairClinic (6%)](https://getlasso.co/affiliate/repairclinic/) and [PartSelect (7%)](https://linkclicky.com/affiliate-program/partselect/) affiliate programs, AppliancePartsPros, eBay Partner Network and Amazon Associates. Email and call partnership teams at Marcone, Reliable Parts and Encompass to ask for drop-ship terms and a data feed | $0 | Applications wk 1; ≥1 distributor call by wk 3 | ≥2 affiliate approvals by wk 4; written drop-ship offer at ≥18% net by month 3 | No ≥18% offer by month 3: cap the plan at affiliate-only scale (verdict kill criterion) |

**Why these and not others:** E1, E2 and E6 cost almost nothing, and each could end the project on its own, so they run in week 1. E4 and E5 run together because every paid smoke-test order has to be fulfilled through the concierge workflow anyway. Landlord discovery and creator outreach begin in weeks 4–8, after the core consumer signal is in.

**Week 1, day by day (starting Monday):**

| Day | Do |
|---|---|
| Mon | Run a trademark knockout search on "Fixsmith" (USPTO search, state registries, domains, App Store). **If there is a conflict in classes 9, 35, 37 or 42, rename now while it costs nothing.** Buy the domain, set up Google Workspace, open a Google Ads account and run E1 |
| Tue | E2 competitor run. Apply to affiliate programs (E6). Email 3 distributors. Request insurance quotes from 2 brokers (§3) |
| Wed | Form the LLC and get an EIN (§3). Build the intake form and case database (§2, phase 0). Write the fixed LLM prompt and the hard-coded exclusions list |
| Thu | Recruit 2–3 contract technicians at $45–60/hr from local independents and active pros on r/appliancerepair (check subreddit rules on outreach). Sign contractor agreements. Post the free-case offer in 3–5 local groups and Reddit threads where the rules allow |
| Fri | Book a 2–3 hour session with counsel for week 2. Take the first 3–5 free cases. Set up the KPI sheet (§7) |

**Record schema for each concierge case.** This becomes the evidence file, the frozen regression set and the seed of the moat, so every field matters from case 1:

- case ID, date, source channel
- appliance type, brand, model, serial, revision
- symptom, error code, photo IDs (EXIF stripped), training consent (Y/N)
- AI draft: ranked faults and part numbers, with confidence
- technician decision (approve / correct / "call a pro") and minutes spent
- part sent and retailer, price, bought via Fixsmith link (Y/N)
- outcome at day 7 and day 14 (fixed / not fixed / wrong part / called a pro / replaced)
- guarantee claimed (Y/N)
- safety flags or near-misses

---

### 2. MVP scope and tech stack

#### Must-have (MVP live by about week 12)

| # | Feature | Why it's essential |
|---|---|---|
| 1 | **Intake:** appliance-type gate (washer / dishwasher / electric dryer; non-sealed fridge in month 4), model and serial tag photo with read-back for the user to confirm, up to 5 symptom photos, symptom and error-code picker | First-part-right depends on reading the model and revision correctly |
| 2 | **Hard-coded safety layer:** refuses gas, sealed refrigerant, microwave internals, appliances still under warranty (sent to the manufacturer) and appliances a renter doesn't own (sent to the landlord). Requires confirmation that the breaker is off, a non-contact voltage test, water shut-off, and a leak test with a towel down and the first cycle watched | Liability control. The [EPA restricts refrigerant sales](https://www.epa.gov/section608/refrigerant-sales-restriction) to certified technicians |
| 3 | **AI triage:** ranked faults with confidence; asks for another photo angle when confidence is low; "call a pro" flag. **A part number is only shown if it matches a retailer's catalog lookup for that model**, so the model cannot output an invented one | Guards against made-up part numbers, the main technical risk |
| 4 | **Free result page:** worth-fixing verdict in dollars, candidate parts labelled "unverified", affiliate links with a disclosure next to each | Free tier, parts revenue, and the SEO and data top of the funnel |
| 5 | **$19 Verified Fix checkout** (Stripe, on the web) → technician review queue with a **4-business-hour target** → verified part plus a cross-retailer price and stock list (assembled by hand at first) | The core paid product |
| 6 | **Guided repair:** Fixsmith's own safety checklist plus links to the manufacturer's or retailer's guide and video. Never copied or embedded iFixit or retailer content | Stays clear of the IP problems flagged in Risks §1.1 |
| 7 | **Outcome loop:** email (and SMS if the user opts in) at day 7 and 14; a one-click guarantee claim (refunds the fee plus up to $10 return shipping, never the part) | Produces the north-star metric and the evidence file |
| 8 | **Privacy:** EXIF stripped when photos are uploaded, a separate training-consent checkbox, deletion on request, a 13+ age gate, a 24-month retention limit | Your dataset is the moat, so it has to be collected cleanly |
| 9 | **Admin:** case database, technician queue, KPI dashboard, evidence export | Runs the business and supports every public accuracy claim |
| 10 | **Landlord pilot mode:** an intake link tagged to the landlord, a simple per-unit appliance list, monthly Stripe billing at $29 | The cheapest way to test the segment without building SaaS |

#### Out of scope for 12 months (explicitly)

- Native iOS and Android apps (use a responsive web app and avoid the 15–30% store commission)
- Consumer subscriptions
- Drop-ship fulfilment, until a distributor signs written terms
- Automated scraping of retailer prices (use manual lookups or licensed feeds only)
- Real-time technician chat (use email or async messaging; video only as the $49 test, booked through a calendar link)
- 3D printing (a waitlist field only)
- Electronics, soft goods, gas appliances, sealed refrigerant systems, microwave internals
- Enterprise API and white-label
- A full landlord SaaS (tenant portal, work orders)
- Employing technicians
- A UK or EU version
- Outcome pages generated by AI without a technician editing them

#### Tech stack

| Layer | Phase 0: concierge (wks 1–6), no-code | Phase 1: MVP (months 2–4) | Monthly cost **[unverified list prices]** |
|---|---|---|---|
| Website | Framer or Carrd | Next.js on Vercel (keep Framer for marketing pages) | $0–20 + Vercel Pro ~$20 |
| Intake | Tally form with file upload | Custom intake in the app | Tally Pro ~$29 → $0 |
| Database and storage | Airtable (one base, the schema above) | Supabase (Postgres, auth, storage) | Airtable ~$20–24/user; Supabase Pro ~$25 |
| EXIF stripping | Small script run on downloaded photos before storing (Tally may keep metadata) | `sharp` re-encode when photos are uploaded | $0 |
| AI | Founder uses a fixed prompt in the API playground | LiteLLM or OpenRouter layer across several models; default [Gemini Flash-class](https://ai.google.dev/gemini-api/docs/pricing), with a frontier model for low-confidence cases | ~$0.30 per free session, ~$0.80 per paid session (economics stage) |
| Evals | Spreadsheet of graded cases | Frozen regression set (100+ graded cases) run on every prompt or model change (promptfoo or a custom script) | $0 + inference |
| Technician queue | Airtable Interface | Retool or a simple admin page in the app | $0–50 |
| Payments | Stripe Payment Links | Stripe Checkout + Billing (landlords) | 2.9% + $0.30 per charge **[unverified]** |
| Email and SMS | Gmail templates | Resend (email); Twilio (SMS, which needs 10DLC registration) | $0–20; ~$20–40 |
| Support | Shared inbox | Help Scout or Crisp | $0–25 |
| Analytics | GA4 + Google Ads conversion tracking | PostHog (funnel) + Search Console | Free tiers |
| Video tier | Cal.com + Google Meet | Same | $0 |
| Monitoring | n/a | Sentry | Free tier |
| **Total tools** | **~$100–150/mo** | **~$300–500/mo** | |

**Build or buy:** use off-the-shelf tools for everything except features 2, 3 and 9. The safety layer, the catalog check on part numbers and the outcome data are what make you different, so own that code.

---

### 3. Legal and business setup checklist

*This is not legal advice. Items marked **counsel** go into the 2–3 hour session in week 2.*

| # | Item | When | Est. cost | Notes |
|---|---|---|---|---|
| 1 | **Entity:** single-member LLC in your home state | Wk 1 | $50–500 filing + $0–150 registered agent **[unverified, varies by state]** | Convert to a Delaware C-corp only if you raise a priced round. In California, budget the $800/yr minimum franchise tax **[unverified]** |
| 2 | EIN (IRS, free); confirm current federal beneficial-ownership reporting rules (**counsel**) | Wk 1 | $0 | |
| 3 | Business bank account + Stripe account in the LLC's name | Wk 1 | $0 | Keep personal and business funds separate, which protects the LLC's liability shield |
| 4 | Trademark knockout search (wk 1); USPTO filing for classes 42 and/or 35 once validated | Wk 1 / month 3 | $0 / ~$350 per class + attorney time **[unverified]** | Rename before spending on brand if there is a conflict |
| 5 | **Insurance:** general liability + tech E&O/professional liability (including third-party property damage); cyber cover as an add-on | Quotes wk 1; bound before step-by-step instructions are given | ~$3–10k/yr **[unverified; get 2 quotes]** | Ask the broker directly about water-damage subrogation. **Product liability before any drop-ship sale** |
| 6 | **Terms of service:** safety acknowledgments, limitation of liability, arbitration, excluded categories, "not a licensed contractor" | Wk 2 | In the $2.5k counsel budget | **Counsel:** whether disclaimers are enforceable in your state; whether Section 230 or First Amendment defences apply to generated advice |
| 7 | Privacy policy + separate training-consent wording + deletion process | Wk 2 | Same | Strip EXIF; no face templates (Illinois BIPA) |
| 8 | **Right-Part Guarantee terms** (fee plus up to $10 shipping, never the part, claim within 30 days) | Wk 2 | Same | **Counsel:** make sure it isn't a regulated service contract or insurance product; follow FTC guarantee disclosure rules |
| 9 | **Technician contractor agreement:** independent-contractor terms, confidentiality, IP assignment of reviews, quality standard, no on-site work through Fixsmith | Wk 1 (template), counsel review wk 2 | Same | **Counsel:** California AB5 if you use technicians there; whether paid video help needs California BHGS registration |
| 10 | Developer and freelancer agreements with IP assignment | Before any contract work | Template | |
| 11 | **Affiliate disclosure** next to each link + a written ranking policy (rank by fit, price, stock, never commission) | Before the first link goes live | $0 | FTC Endorsement Guides |
| 12 | **Creator agreement:** revenue share, required #ad and affiliate disclosure, no accuracy claims beyond the published figures | Month 2 | ~$500 counsel | |
| 13 | Landlord pilot agreement (short form): data handling, tenants never repair, landlord owns repair decisions | Month 2 | ~$300 | |
| 14 | **Evidence file:** each marketing claim → dated test, sample size, method | Starts wk 1 | $0 | FTC substantiation ([DoNotPay order](https://www.ftc.gov/legal-library/browse/cases-proceedings/donotpay-timeline-item-2025-02-11)) |
| 15 | Local business licence; sales-tax review of the digital service fee and of parts sales (seller's permit before drop-ship) | Month 1 / before drop-ship | $50–300 + accountant | Tax on digital services varies by state **[unverified]** |
| 16 | Bookkeeping (QuickBooks or Xero + freelance bookkeeper) | Month 1 | ~$150–300/mo | |
| 17 | Accounts: Google Ads, Search Console, Workspace, affiliate networks, eBay Partner Network, Amazon Associates, YouTube, Reddit (personal, disclosed) | Wk 1 | $0 | |
| 18 | Distributor drop-ship agreement: authorized OEM sources only, indemnity, returns terms | Month 3+ | ~$1–2k counsel | Brings seller product liability; have insurance in place first |

---

### 4. Team and roles

| Role | Who | When | Time | Cost (estimate) | Outsource? |
|---|---|---|---|---|---|
| **Founder:** product, concierge ops, community, sales, partnerships | You | Wk 1 → | Full-time | $0 cash in the lean plan (add your living costs if you need pay) | No |
| **Technician reviewers** | 2–3 independents at first, 10 by month 3 | Wk 1 → | ~10 min per case at launch → ~6 min on 40% of cases by month 6 | $45–60/hr; ~$8 → ~$2 per Verified Fix | Contractors; never employees at this stage |
| **Lead technician / QA** (one of the reviewers) | Best reviewer, paid a small retainer | Month 2 → | ~5 hr/wk | ~$1–1.2k/mo | Contractor |
| **Full-stack developer** (only if you don't code) | Contract or agency | Months 2–4 | ~400–800 hr | $60–120k | Yes. If you code, hire only a contract designer plus ~100 hr of help ($15–30k) |
| **Content editor / SEO** | Freelancer, with technicians writing the fault explainers | Month 2 → | ~10–15 hr/wk | ~$1.5–2.5k/mo | Yes |
| **Counsel** | Startup or consumer-products lawyer | Wk 2, then as needed | 2–3 hr, then ad hoc | ~$4–6k in year 1 | Yes |
| **Insurance broker** | Broker who handles tech E&O | Wk 1 | n/a | Commission | Yes |
| **Bookkeeper / accountant** | Freelancer | Month 1 | ~2 hr/mo | $150–300/mo | Yes |
| **First hire:** operations and technician-network lead, *or* growth/content lead, whichever gate is tighter | Part-time → full-time | Month 6–9, **only after Gate 3** | n/a | $60–90k/yr **[unverified market rate]** | No |

**Rule:** no full-time hire before Gate 3 (month 6). Until then, every cost should be either per case or easy to cancel.

---

### 5. 30/60/90-day plan

Owners: **F** founder, **T** technicians, **D** developer, **C** content freelancer, **L** counsel, **I** broker.

| Week | Milestone | Owner | Deliverable |
|---|---|---|---|
| 1 | Setup done; desk experiments done | F | LLC + EIN + bank; trademark knockout; E1 keyword sheet; E2 competitor screenshots; affiliate applications; 3 distributor emails; insurance quotes requested; 2–3 technicians signed |
| 2 | Legal basics; first cases | F, L, T | ToS, privacy policy, guarantee wording, contractor agreement; 10 free cases answered within 24h; landing page live with Stripe in 2 arms |
| 3 | Smoke test running; **Gate 0** | F, T | $1.5k ads live; 20 cases done; interviews 1–20 complete; distributor call held; Gate 0 memo (§8) |
| 4 | Paid concierge cases | F, T | ≥15 paid cases; outcome follow-ups running; insurance bound |
| 5 | Blind benchmark | T, F | 30 cases scored for Fixsmith vs FixBot Free vs ChatGPT vs homemd (correct fault + exact part number) |
| 6 | **Gate 1** decision | F | 50 cases, first-part-right with sample size, conversion by price arm, parts attach; continue/pivot/stop memo; price locked |
| 7 | MVP build starts; landlord discovery | F/D | Spec for features 1–10; first 5 landlord calls (r/Landlord, BiggerPockets) |
| 8 | Creators and content | F, C, T | 30 creator pitches sent; first 20 technician-written fault-code pages live; 10 landlord calls done |
| 9 | Distributor terms pushed | F | Term sheet requested from ≥2 distributors; ≥3 landlord pilots asked to sign |
| 10 | MVP alpha | D, T | Intake + safety layer + catalog part check + review queue working on the 50-case regression set |
| 11 | MVP beta to concierge users | D, F | Stripe Checkout, outcome loop, consent flow; first creator links live |
| 12 | MVP public; first accuracy figure | F | Public launch; first published accuracy number "n=…, dated…" in the evidence file; 50 pages live |
| 13 | **Gate 2** (day 90) | F | ≥60 paying customers to date (100 by week 16); ≥3 landlord pilots; distributor status; Gate 2 memo |

### 12-month roadmap

| Month | Focus | Key outputs | Gate |
|---|---|---|---|
| 1 | Validate | Sprint E1–E6; 20+ cases | Gate 0 (wk 3) |
| 2 | Prove accuracy and willingness to pay | 50 cases, benchmark, price lock | Gate 1 (wk 6) |
| 3 | Build MVP, start channels | MVP live; 50 pages; 3+ creators; 3+ landlord pilots | Gate 2 (day 90) |
| 4 | Expand scope | Non-sealed fridge faults (ice maker, defrost, fans); 100 paying customers cumulative | n/a |
| 5 | Cut cost per case | Technician review only on low-confidence cases; 150 pages | n/a |
| 6 | Unit economics check | 200 pages; 10 paying landlords; drop-ship live if terms signed | **Gate 3** |
| 7 | Retailer pitch | Pitch return reduction with data to PartSelect / RepairClinic; first "Wrong Part Report" | n/a |
| 8 | Landlord integrations | Approach 2 landlord-software partners | n/a |
| 9 | Organic traction check | 220 pages; 10 creators | **Gate 4** |
| 10 | B2B groundwork | Third-party-audited 200-case benchmark started; 2 regional warranty or property-manager conversations | n/a |
| 11 | Raise or not | Data room: accuracy, cohorts, unit economics | n/a |
| 12 | Strategic decision | ~300 pages; 30 landlords; audited benchmark | **Gate 5** |

---

### 6. Budget

#### Launch: weeks 1–6 (concierge and validation)

| Line item | Cost (estimate) |
|---|---|
| LLC filing + registered agent | $500 |
| Counsel (launch session: ToS, privacy, guarantee, contractor template) | $2,500 |
| Insurance: first payment or deposit on GL + tech E&O | $800 |
| Technician review (50 cases + 30-case benchmark scoring) | $1,300 |
| Smoke-test ads | $1,500 |
| Interview incentives (20 × $25) | $500 |
| Tools (domain, Workspace, Tally, Airtable, Framer) | $300 |
| AI inference (manual concierge) | $100 |
| Guarantee and refund reserve | $300 |
| **Total** | **~$7,800** |

#### First 6 months, including the launch phase (estimate)

| Line item | Founder codes | Development outsourced | Assumption |
|---|---|---|---|
| Entity, licences, trademark filing | $1,200 | $1,200 | 1-class USPTO filing |
| Counsel | $4,000 | $4,000 | Launch + creator, landlord and pilot contracts |
| Insurance (6 months) | $2,500 | $2,500 | $5k/yr midpoint |
| Technician review and QA | $4,000 | $4,000 | Concierge $1.3k + ~450 paid fixes × ~$6 |
| MVP development and design | $20,000 | $90,000 | Ranges $15–30k / $60–120k |
| Content and SEO freelancer (~200 pages) | $12,000 | $12,000 | ~$60/page incl. technician explainer + editing |
| AI inference (dev, evals, ~7k starts) | $4,000 | $4,000 | $0.30 free / $0.80 paid + eval runs |
| Tools and infrastructure | $2,400 | $2,400 | ~$400/mo |
| Smoke-test ads | $1,500 | $1,500 | One-off; paid search off afterwards |
| Interview incentives | $500 | $500 | |
| Bookkeeping | $1,200 | $1,200 | |
| Creator tests (one-off fees beyond revenue share) | $1,000 | $1,000 | Optional |
| Guarantee reserve | $1,000 | $1,000 | 25% wrong × 50% claim × $29 × ~450 |
| Landlord outreach | $300 | $300 | |
| Contingency (15%) | $8,300 | $18,800 | |
| **Total spend** | **~$64k** | **~$144k** | Range ~$110–180k if outsourced |
| Less revenue, months 1–6 (estimate) | −$12k | −$12k | ~410 Verified Fixes × $19 ≈ $7.8k + affiliate ~7.3k starts × 12% × $3.90 ≈ $3.4k + landlords ~$0.9k |
| **Net cash need, 6 months** | **~$52k** | **~$132k** | Founder salary not included |

This matches the lean plan (~$120k operating costs in year 1, ~$300k total to break even). If you can't code, the lean path costs about $80k more. Before committing it, you should pass Gate 1 and Gate 2.

---

### 7. KPI dashboard

**North-star metric: confirmed right-part fixes per month.** These are Verified Fixes where the user confirms at day 7 or 14 that the appliance works with the part Fixsmith matched. The one number captures demand, accuracy, follow-through and the outcome data that B2B buyers will pay for.

Monthly targets follow the lean scenario's ramp of ~30k starts in year 1 (estimate): month 3 ≈ 1k/mo, month 6 ≈ 2.5k/mo, month 12 ≈ 6k/mo.

| Metric | Type | Month 3 | Month 6 | Month 12 |
|---|---|---|---|---|
| **Confirmed right-part fixes / month** | North star | 25 | 80 | 220 |
| Diagnosis starts / month | Leading | 1,000 | 2,500 | 6,000 |
| Starts → Verified Fix | Leading | ≥5% | ≥5.5% | ≥6% |
| Verified Fixes / month | Output | 50 | 140 | 360 |
| First-part-right (user-confirmed, with n) | Quality | ≥70% (n≥50) | ≥78% | ≥85% |
| Outcome confirmation rate | Data | ≥50% | ≥55% | ≥60% |
| Parts bought via Fixsmith links: share of starts / share of payers | Revenue | ≥10% / ≥60% | ≥15% / ≥60% | ≥15% / ≥65% |
| Time to verified answer (median) | Experience | <24h | <8h | <4 business hours |
| Technician minutes per Verified Fix | Cost | ≤10 | ≤6 | ≤4 |
| Gross profit per Verified Fix | Economics | ≥$5 | ≥$9 | ≥$12.75 |
| Gross profit per start | Economics | ≥$0.60 | ≥$0.77 | ≥$1.00 (needs drop-ship) |
| Blended cost per start (all channels) | Acquisition | n/a (test spend) | ≤$0.50 | ≤$0.40 |
| Guarantee payouts as % of fee revenue | Risk | ≤20% | ≤15% | ≤12% |
| Safety incidents / near-misses | Risk | 0 / logged | 0 | 0 |
| Fault-code pages live (outcome block where n≥5) | Channel | 50 | 200 | ~300 |
| Organic + creator share of starts | Channel | ≥50% | ≥80% | ≥85% |
| Creators signed and live | Channel | 3 | 6 | 10 |
| Paying landlords | Segment | 3 pilots | 10 | 30 |
| Distributor drop-ship | Supply | Terms requested | Signed at ≥18% or affiliate-only decision | Live, ≥50% of parts orders |

Review weekly from one sheet or a PostHog board. Every figure used in marketing needs its sample size and date logged in the evidence file.

---

### 8. Decision gates

| Gate | When | Continue if | Pivot if | Stop if |
|---|---|---|---|---|
| **0: Desk and early signal** | End of week 3 | E1: >500k searches a month, median CPC <$2. E2: no retailer offers verified matching. E5: ≥80% of model tags readable, ≤15 technician minutes per case. ≥1 distributor conversation | CPC $2–3 or volume 250–500k: skip any paid scaling and go organic and landlord-first. A retailer has photo diagnosis but no guarantee: lead with the guarantee and cross-retailer search, and open a licensing conversation | CPC >$3 **and** volume <250k; or a major retailer already sells a verified right part with a guarantee |
| **1: Concierge + benchmark + smoke test** | Week 6 | ≥70% first-part-right (n=50); ≥5% of starts pay; ≥15 points ahead of the best free tool on fault + exact part; ≥40% of interviewees had the wrong-part pain | Accuracy ≥70% but pay rate 3–5%: move to landlords and a "verify this AI answer" offer. Pay rate ≥5% but accuracy 60–70%: drop the guarantee, keep technician review, and re-test in 4 weeks | First-part-right <60%; or pay rate <3%; or no lead over free tools |
| **2: Day 90** | Week 13 | ≥60 paying customers to date (on track for 100 by wk 16); ≥3 paid landlord pilots; ≥2 affiliate approvals; distributor talks active | <3 landlord pilots: drop landlords, stay consumer-only. Community conversion <10%: rely on creators and SEO only | <30 paying customers and no landlord pilots |
| **3: Unit economics** | Month 6 | Gross profit per Verified Fix ≥$9; guarantee payouts ≤15%; cost per start ≤$0.50; drop-ship signed at ≥18% → make the first hire | No distributor deal: stay at affiliate-only scale (founder + contractors), raise the fee or bundle, and don't hire | Guarantee payouts >20% for 2 consecutive months **and** first-part-right <75% |
| **4: Organic traction** (re-set to the lean plan) | Month 9 | ≥4k starts/mo from organic and creators at ≤$0.50 per start | 2–4k/mo: shift effort to landlord-software partners and retailer licensing | <2k/mo: stop spending on consumer acquisition |
| **5: Strategic** | Month 12 | Lean track: ~6k starts/mo, ≥85% first-part-right, 30 landlords, gross profit per start ≥$1 → keep bootstrapping toward break-even at months 34–36 | ≥85% audited accuracy **and** 1 paid B2B pilot (warranty firm, property manager or parts retailer): raise ~$1.3–1.5M for the B2B path. A retailer offers a license or acquisition: negotiate | Below lean-track volume and no B2B interest: wind down or sell the outcome dataset and the pages |
| **Standing trigger** | Any time | n/a | First safety incident linked to Fixsmith instructions: halt that repair category pending counsel and insurer review | Two incidents within 12 months: stop guided repairs altogether |

**What would change this plan most:**
1. The week-1 keyword pull (E1).
2. Whether PartSelect or RepairClinic already does photo diagnosis (E2).
3. Whether you can code. That single fact moves 6-month cash needs from ~$52k to ~$132k.

## Sources consulted

1. [built on iFixit's 125k repair manuals](https://www.ifixit.com/News/114700/introducing-fixbot)
2. [supports more than 72,000 products](https://9to5mac.com/2025/12/09/ifixit-launches-fixbot-ai-repair-helper-with-free-and-paid-versions/)
3. [everything from appliances to vehicles](https://www.trendwatching.com/innovations/with-its-new-fixbot-ifixit-turns-to-ai-to-scale-community-expertise)
4. [$4.99/month](https://www.macrumors.com/2025/12/09/ifixit-ios-app/)
5. [$8.99/month or $79.99/year](https://www.stork.ai/alternatives/ifixit)
6. [25.75% of Americans were covered by Jan 2026](https://pirg.org/articles/more-than-one-quarter-of-americans-covered-by-right-to-repair-come-jan-1/)
7. [Texas's law took effect in September 2026](https://www.wastedive.com/news/right-to-repair-bills-2026-electronics-automotbiles-wheelchairs/809993/)
8. [covers electronics *and appliances*](https://plainregwatch.com/guides/right-to-repair/)
9. [exclude refrigerators, ovens, AC units and similar](https://appliancenews.org/right-to-repair-state-update-appliances/)
10. [transposed into national law by 31 July 2026](https://repair.eu/news/the-right-to-repair-directive/)
11. [EU online repair platform is expected in 2027](https://fixfirst.io/blog/eu-right-to-repair-directive-explained)
12. [IBISWorld, 2026 edition](https://www.ibisworld.com/united-states/industry/appliance-repair/1710/)
13. [IBISWorld, earlier edition](https://www.ibisworld.com/industry-trends/market-research-reports/other-services-except-public-administration/repair-maintenance/appliance-repair.html)
14. [Metastat via openPR](https://www.openpr.com/news/3698635/us-home-appliance-repair-and-parts-market-size-to-rake-usd-5-623-3)
15. [IBISWorld](https://www.ibisworld.com/united-states/industry/home-warranty-providers/4785/)
16. [Bozmanfix](https://bozmanfix.com/appliance-repair-statistics/)
17. [TWICE survey, ~late 2024](https://www.twice.com/product/appliances/survey-americans-appliance-preventative-maintenance)
18. [Équiterre, cited in an FTC filing](https://downloads.regulations.gov/FTC-2022-0061-0033/attachment_2.pdf)
19. [Liberty Home Guard, 2026](https://www.libertyhomeguard.com/blog/home-maintenance/top-websites-for-buying-appliance-replacement-parts/)
20. [NIM, 7-country survey, Feb–Mar 2025](https://www.nim.org/en/studies/detail/repair-or-buy-new)
21. [$180 nationally, with ~$100 minimum fees](https://www.angi.com/articles/should-i-repair-or-replace-my-broken-appliance.htm)
22. [$180–250](https://www.angi.com/articles/how-much-washing-machine-repair-costs.htm)
23. [Yale Appliance](https://blog.yaleappliance.com/appliance-prices-2026)
24. [Appliance News, Aug 2026](https://appliancenews.org/major-appliance-prices-july-2026-cpi-tariffs/)
25. [0.3%](https://appliancenews.org/appliance-prices-tariffs-ai-chip-demand/)
26. [$4.99/month or $50/year](https://www.pcworld.com/article/3002716/dropped-it-smashed-it-ifixits-new-ai-powered-app-can-help-you-repair-it.html)
27. [$150–$300 before parts or labour](https://homemd.ai/guides/best-ai-home-repair-tools)
28. [$8.99/mo or $79.99/yr](https://www.ifixit.com/go/fixbot)
29. [$30/user/mo; Enterprise custom with white-label and API](https://fixbot.pro)
30. [14 messages and 10 photos a day](https://www.ifixit.com/Info/FixBot_Pro)
31. [$49.99/mo, $299.99/yr, or $9.99 for a 24-hour pass](https://apps.apple.com/us/app/appliance-repair-ai/id6780178224)
32. [$949 technician course](https://www.appliancerepairacademy.org/blog/ai-diagnostic-adoption-is-changing-appliance-repair)
33. [100+ Android downloads since July 2026](https://www.appbrain.com/app/appliance-repair-ai/org.appliancerepairai.app)
34. [iOS app](https://apps.apple.com/us/app/fix-it-repair-anything-w-ai/id6745745255)
35. [thousands of Trustpilot reviews](https://www.trustpilot.com/review/www.partselect.com)
36. [Unlimited $149/yr](https://www.frontdoor.com/membership/frontdoor-unlimited)
37. [$99/yr Prime in 2022](https://blog.streem.com/frontdoor-new-app-that-makes-homeowners-lives-easier)
38. [$37–$89/mo](https://www.consumeraffairs.com/online/justanswer_com.html?page=35)
39. [completed the D&G acquisition on Oct 8, 2026](https://www.prnewswire.com/news-releases/asurion-completes-acquisition-of-domestic--general-to-expand-technology-care-across-the-connected-home-302902478.html)
40. [$10M seed led by Slow Ventures, May 2026](https://fortune.com/2026/05/13/exclusive-martha-stewart-ai-startup-hint-seed-funding-slow-ventures/)
41. [Yahoo/ZDNet](https://currently.att.yahoo.com/att/repaired-car-home-appliance-ifixits-174650665.html)
42. [Android Authority](https://www.androidauthority.com/ifixit-fixbot-3623365/)
43. [Gizmodo](https://gizmodo.com/ifixit-made-an-ai-assistant-to-help-you-fix-your-gadgets-and-its-free-for-now-2000697275)
44. [Hackster](https://www.hackster.io/news/ifixit-launches-a-mobile-app-for-on-the-go-repair-work-37b15144a9f3)
45. [1.6 stars from 845 reviews, with 13% saying they would recommend it](https://justanswer.pissedconsumer.com/review.html)
46. ["Top 6 AI tools for appliance repair businesses"](https://servicebusinessacademy.org/top-6-ai-tools-for-appliance-repair-businesses-in-2026/)
47. [AI employees for appliance servicers that work across warranty feeds](https://www.ycombinator.com/companies/industry/Home%20Services)
48. [$150k seed for AI home repair](https://app.dealroom.co/news/note/clickie-raises-150k-seed-to-scale-ai-home-repair-platform-across-latin-america)
49. ["CTO of the home"](https://www.domesticandgeneral.com/corporate/news/news-update)
50. [Genstar/Harvest (2021)](https://mergr.com/transaction/genstar-capital-acquires-marcone-appliance-parts)
51. [plumbing](https://www.plumbingwebconnection.com/news21/professional_plumbing_group.html)
52. [AMRE Supply Canada (Sept 2025)](https://www.1888pressrelease.com/reliable-parts-and-amre-supply-join-forces-as-reliable-parts-pr-757237.html)
53. [App Store](https://apps.apple.com/us/app/ifixit/id6755199743?see-all=reviews&platform=iphone)
54. [mirror, ~6 yrs old](https://libredd.it/r/appliancerepair)
55. [PartSelect survey, n>1,000, Nov 2024](https://www.businesswire.com/news/home/20241118126035/en/New-Survey-Finds-67-of-Americans-Have-Had-a-Kitchen-Appliance-Break-Down-While-Preparing-a-Holiday-Meal)
56. [Consumer Reports, ~Nov 2024](https://innovation.consumerreports.org/cost-considerations-drive-consumer-repair-decisions/)
57. [PA Realtors, ~mid-2025](https://www.parealtors.org/blog/how-confident-are-americans-about-diy-home-repairs/)
58. [$8.99/mo](https://www.eesel.ai/blog/ai-for-it-troubleshooting)
59. [JustAnswer](https://www.justanswer.com/appliance/eime8-does-cost-technician-answer.html)
60. [TruePro](https://trueprohome.com/consult/vs-justanswer/)
61. [Frontdoor](https://www.frontdoor.com/expert-solutions/appliance-repair)
62. [Angi fridge](https://www.angi.com/articles/how-much-does-refrigerator-repair-cost.htm)
63. [27–28% of annual subscribers are retained after one year](https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026)
64. [Gemini 3.8 Flash at $1.50/$7.50 per 1M tokens from 1 Jan 2027](https://ai.google.dev/gemini-api/docs/pricing)
65. [6%](https://getlasso.co/affiliate/repairclinic/)
66. [7%](https://linkclicky.com/affiliate-program/partselect/)
67. [$7.85](https://localiq.com/blog/home-services-search-advertising-benchmarks/)
68. [$4.06](https://www.apptweak.com/en/aso-blog/apple-ads-benchmarks)
69. [held Air Canada liable for negligent misrepresentation](https://en.wikipedia.org/wiki/Moffatt_v._Air_Canada)
70. [rejected the argument that the First Amendment protects chatbot output as a threshold matter](https://techjusticelaw.org/cases/garcia-v-character-technologies-google-and-character-ai-co-founders-daniel-de-frietas-and-noam-shazeer/)
71. [still being fought](https://disputeindex.com/cases/character-ai-first-amendment-chatbot-lawsuit-garcia)
72. [finalized an order against DoNotPay](https://www.ftc.gov/legal-library/browse/cases-proceedings/donotpay-timeline-item-2025-02-11)
73. [alleging it never tested them](https://www.ciopages.com/ai-casebook/donotpay-ftc-robot-lawyer)
74. [Only EPA-certified technicians may buy refrigerants](https://www.epa.gov/section608/refrigerant-sales-restriction)
75. [Electronic and Appliance Repair Dealer Registration Law](https://bhgs.dca.ca.gov/laws/ear_regs2023.pdf)
76. [service dealer performing appliance repairs](https://blog.service.works/service-business/appliance-repair/appliance-repair-license-california/)
77. [HomeAdvisor lesson](https://www.ftc.gov/)
