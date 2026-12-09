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