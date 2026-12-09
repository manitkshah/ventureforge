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