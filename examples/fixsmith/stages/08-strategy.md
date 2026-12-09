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