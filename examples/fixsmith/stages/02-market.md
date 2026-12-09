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