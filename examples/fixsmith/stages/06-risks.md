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