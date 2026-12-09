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