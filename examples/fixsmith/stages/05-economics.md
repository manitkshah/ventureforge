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