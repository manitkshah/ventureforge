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