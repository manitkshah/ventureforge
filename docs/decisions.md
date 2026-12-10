# Product and technical decisions

A running log of significant decisions, the alternatives considered, and why. Newest last.

---

### D1. A fixed, staged pipeline instead of a free-roaming autonomous agent

**Context.** "Research this business idea" could be handed to a single autonomous agent with tools
and left to decide what to do.

**Decision.** Nine explicit stages, each with its own instructions, search budget and
dependencies, orchestrated in code.

**Why.**
- *Coverage is guaranteed.* Every report has market sizing, a competitor teardown, unit economics
  and risks. An autonomous agent tends to go deep on whatever it finds first and skip the rest.
- *Cost and time are predictable*, which matters for a tool people run on every idea.
- *Each stage is inspectable and editable* (`stages.py`), so users can adapt the methodology
  without understanding agent internals.
- *Independent stages run in parallel* (six sequential steps instead of nine), cutting wall-clock time.

**Trade-off.** Less flexibility for unusual ideas. Mitigated by putting judgment inside each stage
(the model chooses what to search) and by making stages easy to add.

---

### D2. Anthropic-hosted web search and fetch, not a self-hosted scraping stack

**Decision.** Use Claude's server-side `web_search` and `web_fetch` tools.

**Why.** No search API keys, scrapers or tool loop to host; results come with citations; dynamic
filtering keeps irrelevant page content out of context. One dependency, one bill.

**Trade-off.** Less control over sources and ranking, and search cost is bundled into API usage.

---

### D3. The verdict is structured JSON; the score is computed in code

**Decision.** The verdict stage returns schema-validated JSON (10 dimension scores, kill criteria,
assumptions, profitability snapshot). The 0-100 score is a weighted average computed by
VentureForge, not written by the model.

**Why.** Structured output makes verdicts comparable across ideas and machine-readable
(`scorecard.json`). Computing the score in code keeps it consistent and lets users change the
weights (`SCORE_WEIGHTS`) to match what they care about.

---

### D4. The verdict comes after the evidence, and it has no web access

**Decision.** The verdict stage sees all prior research but cannot search.

**Why.** It forces the judgment to rest on the evidence the report shows the reader, rather than
on new, unshown findings. The verdict is placed first in the report because it's what the reader
wants, but it's produced last.

---

### D5. Strategy and plan are conditioned on the verdict

**Decision.** If the verdict is PIVOT or NO-GO, the strategy and plan stages build around the
strongest pivot instead of the original idea.

**Why.** A detailed launch plan for a NO-GO idea is wasted effort and quietly undermines the
verdict. The user still gets an actionable output.

---

### D6. Founder context is a first-class input

**Decision.** `--context` (budget, skills, location, goals) flows into every stage and a
`founder_fit` dimension.

**Why.** Viability depends on who's building it. The same idea is a GO for a funded team with
distribution and a NO-GO for a solo founder with $5k.

---

### D7. A local CLI first, not a web app

**Decision.** Ship as an open-source Python CLI that writes Markdown reports.

**Why.** Fastest path to real usage and feedback; no accounts, hosting or payments; ideas stay on
the user's machine; Markdown renders on GitHub and pastes into any doc tool. A hosted version is
on the [roadmap](roadmap.md) once the core research quality is proven.

---

### D8. Fail fast and resume (v0.2)

**Context.** In the first live run the account ran out of credit mid-run. The pipeline kept
starting new stages that failed the same way, and a re-run would have paid again for finished work.

**Decision.** Classify auth and billing errors as fatal and stop starting new stages; save every
finished stage with its sources; add `--resume` to finish a run, and `--max-cost` as a budget cap
that stops cleanly in the same resumable way. Ctrl-C saves partial work too.

**Why.** Trust in a paid tool depends on never wasting the user's money.

---

### D9. Default to the most capable model, let users trade down

**Decision.** Default to Claude Opus 5.5 with effort tied to depth; allow `--model` and `--effort`.

**Why.** Research quality is the product. Users who want cheaper runs can choose a smaller model
knowingly, and the [evaluation plan](evaluation.md) is how we'd justify changing the default.

---

### D10. Condensed hand-offs between web-searching stages (v0.3)

**Context.** Every server-side search iteration re-reads the whole prompt, including the full text
of earlier stages. In the Fixsmith run, Strategy carried ~30k tokens of earlier research through
each of its iterations.

**Decision.** After each stage that a later web-searching stage depends on, a small model (Claude
Sonnet 5.5, no web) writes a brief of at most 350 words: conclusions, every key figure with its unit
and source status, named companies and prices, open questions. Web-searching stages get the briefs.
The verdict stage, which has no web access and is the judgment, still gets every stage in full, and
the structured verdict JSON is always passed in full. `--handoff full` restores the v0.2 behavior.

**Why.** It cuts the re-read prefix by roughly three quarters (about 370k input tokens, or 11%, on
Fixsmith's numbers) for about $0.10 of brief-writing, without touching the evidence the verdict
rests on (D4).

**Trade-off.** Later stages see less detail from earlier ones and could repeat searches or miss a
nuance. That is a quality risk the benchmark has to clear before the default is trusted; if it
doesn't, the fix is a longer brief, not reverting the idea.

---

### D11. Evaluation: deterministic checks first, a model grader second (v0.3)

**Decision.** The harness has three layers: free, offline checks on any saved report (coverage,
arithmetic, citation density, specificity, actionability, score integrity); a model grader
(rubric and a citation audit that fetches the sources); and a 12-case benchmark with labeled
verdicts and context pairs, plus a regression gate (`vforge eval compare`).

**Why.** Deterministic checks are cheap enough to run on every report and can't drift. Judgment
calls (does the source say this?) need a model, so the grader defaults to a different model from
the writer to reduce self-preference. Labels on known-bad ideas and context pairs test the two
product promises that matter most: it says no, and the founder changes the answer.

**Trade-off.** The labels are one person's judgment, and the arithmetic checker is heuristic. Both
are documented in [evaluation.md](evaluation.md), and both are erring toward under-reporting.

