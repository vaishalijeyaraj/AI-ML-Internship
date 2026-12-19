# Research Notes and Audit Trail

**How to read this file:** This is a chronological working log, so earlier entries record what was known at that stage and may be superseded by later entries. For final claims, use the current files in `research/`, `report/`, `provider-comparison/` and `cost-optimization.md`, plus the consolidated `source-links.md`. The final status is recorded at the end.

## Step 1 - Article verification (19 Dec 2026)

**Article:** "AI use is accelerating. So is the gap between companies." - OpenAI, 15 Dec 2026.
**Source type:** Official OpenAI company post. The data is OpenAI's own, from ChatGPT Enterprise customers.

### What the article says (my paraphrase)
- Typical firms (around the median) more than doubled AI usage during 2026, but the gap between typical and frontier firms (top 10%) still widened from 4.9x in May to 8.1x in November 2026.
- The measure used is output tokens per active user. By Nov 2026 frontier firms were at about 19.9x the September 2025 typical-firm level; typical firms at about 2.5x.
- Agentic products (ChatGPT Work, Codex, Dots) made up 76% of enterprise output tokens by end of Nov 2026, up from 38% six months earlier and 3% a year earlier (Codex only).
- Agent share of tokens was above half in every industry studied: 62% in finance and insurance up to 82% in manufacturing.
- Frontier firms use agents differently: agents that operate websites/software were 7x as common as at typical firms; coordinating several agents instead of asking for a single fix.
- Examples: Asana (migration expected to take about 5 years done in about 2 weeks with up to 4 parallel Codex agents); BNY (contract checking agent, legal review time down 75% across 3,000+ vendor agreements/year); Amplitude (improvements that took a month now take 1-2 days).
- Capability use gaps: computer/browser tools (OpenAI staff 75%+, frontier firms 15%, typical firms 2%); plugins (about 90% / 23% / about 6% implied by "4x"); skills (almost all / 42% / about 14% implied by "3x").
- Prediction: 2027 as "the year of agentic enterprises". Five steps for leaders: redesign work around agents, deploy persistent agents, equip agents with tools/context, help employees collaborate with agents, build governance and security in from the start.

### Business impact (from article)
Faster delivery on large engineering and legal/ops tasks; work that was too costly to attempt becomes feasible; widening gap means late adopters fall further behind.

### Skills implied for developers (to develop in the summary)
Agent design and orchestration, tool/plugin integration, writing reusable "skills"/instructions, governance and access control, monitoring and evaluating agent output, cost awareness (tokens).

### Caveats to mention in the report
- Token volume measures activity, not business results (point made by third-party coverage; the article itself does not show productivity/profit data).
- Data comes from OpenAI customers only, so it is not a view of the whole market, and OpenAI has a commercial interest in showing growth.
- The article notes a methodology update to how the frontier gap is calculated.
- Minor inconsistency to be aware of: the live Enterprise Signals page snippet showed plugin use of 21% (frontier) vs 9% (typical), while the article text says 23% and 4x. Different page/version; I will quote only the article's figures.
- Definition detail: footnote says typical firms = 45th-55th percentile; the chart note says "middle 10%". Same idea.

---
## Step 2 - Topic research log (19 Dec 2026)

Searches done: Microsoft Phi; Google Gemma 4; NVIDIA SLM agentic paper; OSI Open Source AI Definition; OpenAI gpt-oss; Meta Llama licence; OpenAI o1 reasoning post; Anthropic extended/adaptive thinking docs; DeepSeek-R1 Nature paper.
Output: research/small-language-models.md, research/open-source-llms.md, research/ai-reasoning-models.md.

### Things I deliberately did NOT use
- A "10-30x cheaper" SLM figure seen only in LinkedIn posts about the NVIDIA paper. Not verified in the paper text I saw, so left out.
- Social-media commentary and aggregator summaries as evidence.

### Initial verification queue (later resolved or explicitly retained)
- **Resolved:** Gemma 4 Apache 2.0 was checked against Google's own Gemma/Open Source Blog announcements (see `research/open-source-llms.md`).
- **Resolved:** the original DeepSeek-R1 repository and weights are MIT-licensed; distilled variants retain their upstream Qwen/Llama licence conditions (see the model card and licence links in `source-links.md`).
- **Deliberately qualified, not a missing check:** the note does not claim that any of the five named model families has been certified as OSI Open Source AI. The available release materials were insufficient to establish compliance with the full OSI definition.
- **Retained limitation:** the Phi-4-reasoning-vision example in the SLM/reasoning notes relies on Wikipedia as a secondary source; it is labelled accordingly and is not a central conclusion.
- **Scope decision:** only the Llama 3.1 Community License is analysed. Llama 4 and other generations are not compared, so no Llama 4 licence claim is made.
- **Evidence label:** AIME and other model benchmark figures in the topic notes are developer/vendor-reported unless explicitly labelled as an independent benchmark.
- **Current docs caveat:** Anthropic thinking documentation evolves; the final notes describe the documentation consulted on 19 December 2026 and should be rechecked before implementation.

### Cross-links incorporated into the completed reports
- Reasoning tokens and agents raise token usage -> reflected in the industry summary, reasoning-model note and cost-optimization report.
- SLM routing + reasoning-effort control + open-model hosting (e.g. Groq) -> reflected in the provider comparison and cost-optimization report.

---
## Step 2 follow-up edits (19 Dec 2026)
Previous versions kept in notes/drafts/ (open-source-llms_v1_2026-12-19.md, small-language-models_v1_2026-12-19.md).
- A. Gemma 4 licence: now Apache 2.0 (verified against Google's Gemma 4 blog and Google Open Source Blog); earlier Gemma generations used custom terms.
- B. DeepSeek-R1: MIT for the original repo and weights (verified against the model card); distilled models checked separately (Qwen-based from Apache 2.0 Qwen 2.5; Llama-based under Llama 3.1/3.3 licences).
- C. OSI: added the clarification that open weights or a permissive weight licence is not enough for OSAID; "insufficient evidence" wording, no claim of OSI approval or rejection.
- D. gpt-oss active parameters added (5.1B of 117B; 3.6B of 21B; 4 active experts of 128 / 32) with MoE explanation. Verified in OpenAI's launch post.
- E. Phi licence narrowed to Phi-4; Llama licence tied to Llama 3.1 specifically.
- Note: I could not open the pasted verification report (not in the uploads folder), so A, B and D were re-verified against primary sources, and C and E were applied from the instructions given.
- Resolved open items: Gemma 4 licence, DeepSeek-R1 licence. Phi-4 MIT was subsequently checked against Microsoft’s official Phi-4 model card and licence on Hugging Face (added to `source-links.md`); Llama 4 licence remains outside this report’s scope.

---
## Step 3 wording edits (19 Dec 2026)
Previous version kept: notes/drafts/ai-industry-research-summary_v1_2026-12-19.md
- 76% now phrased as "agentic products accounted for 76% of enterprise output tokens" (not "agents").
- 19.9x / 2.5x now stated per active user against the September 2025 typical-firm baseline.
- Token and output-token definition made more precise.
- Case-study limitation made explicit (reported workflow improvements, not independent evidence of company-wide gains).

---
## Step 4 - Provider comparison log (19 Dec 2026)
Output: provider-comparison/provider-comparison.md
- openai.com/api/pricing returned ChatGPT seat pricing; API rates taken from developers.openai.com pricing page (official).
- Anthropic: official docs page read in full. Note: Claude 4.7+ tokenizer ~30% more tokens for the same text.
- **Initial snapshot, superseded by the final review:** my first Google page fetch returned a 2 June 2026 copy without Gemini 4, so the first draft relied on secondary price trackers. The project reviewer later cross-checked Gemini 4 Standard-tier prices against Google's live official pricing page on 19 December 2026; see the final wording pass and the current provider-comparison file.
- **Initial Groq check, superseded by later checks:** Groq's own model documentation was subsequently re-read for current prices and vendor-listed speeds. The final comparison uses the official docs and records the separate rate-limit documentation discrepancy.
- AA numbers: index version and effort level change the scores (v5.0.2 vs v5.1; gpt-oss-120b appeared as 4, 12 and 24 in different snapshots). Only compare within one version/effort.
- Conflicting speed numbers for GPT-6.3 Astra (56.6-61.1 vs 72 tokens/s) from different measurement windows; reported as a range/snapshot.
- Not used: any ranking of Groq vs proprietary labs as if same model.
- Worked example (1,000 requests of 10K input + 1K output) kept in the provider-comparison file.

---
## Step 4 revision (19 Dec 2026)
Previous version kept: notes/drafts/provider-comparison_v1_2026-12-19.md
Changes applied during the review pass (this entry records the intermediate state; later entries below contain subsequent corrections):
- Intermediate Groq price update: gpt-oss-120b $0.33/$0.71 and 20b $0.17/$0.36. The cached prices in this intermediate entry ($0.17/$0.09) were rounded; the final wording pass below corrects them to $0.165/$0.085 based on Groq's 50% cached-input discount.
- Worked example Groq totals corrected to $4.01 and $2.06 (10 x 0.33 + 0.71; 10 x 0.17 + 0.36).
- Gemini 4 evidence was initially relabelled Official based on reviewer verification; the final wording pass below records the reviewer attribution explicitly because my earlier fetch was a June 2026 copy.
- Cost per task replaced with v5.1: Astra $8.06, Fable $32.63, Neon $7.52. Carbon cost and the "six times as many tokens" claim removed.
- Speed: removed Cerebras/Groq/SambaNova task times and secondary speed figures; added TTFT/output speed (Cerebras 1.24 s, 1,547 tok/s; Groq 4.25 s, 374 tok/s) as two separate metrics.
- Accuracy: v5.1 table (62/61/59/55/55/54); removed the 4/12/24 gpt-oss snapshots.
- Small fixes: reasoning-token billing qualified by provider; Anthropic tokenizer statement narrowed; Gemini batch wording qualified; Qwen row kept (re-verified on Groq docs).
At this intermediate stage, the Groq rate-limit discrepancy and the complete AA source list were still open. The rate-limit paragraph and AA links were added in the close-out edits below.

---
## Step 4 close-out edits (19 Dec 2026)
Previous version kept: notes/drafts/provider-comparison_v2_2026-12-19.md
- Rate-limit paragraph replaced with the neutral wording (Models page: 250K TPM / 1K RPM; Rate Limits page: 10 RPM, 100 RPD, 8K TPM; confirm in Groq Console).
- I opened the AA v5.1 announcement (stored copy): it confirms the six scores and costs $8.06 / $32.63 / $7.52. It also gives GPT-6.2 Sol (max) 54 at $1.14 and Claude Fable 5.2 (medium) 54 at $4.61 (added to the cost table). Kimi K3.1 Pro = open weights, commercial use restricted; DeepSeek V4.1 Flash 1214 = top permissively licensed open-weights model at 38.
- Seven AA links added (announcement = primary for v5.1; model pages are live and can change). I did not open the six model pages myself.
- Step 4 closed.

---
## Step 5 - Cost optimization log (19 Dec 2026)
Output: cost-optimization.md
- Sources read: OpenAI cost-optimization and prompt-caching guides (search results, not full pages), Anthropic pricing page (full), Anthropic Claude Platform cost blog (search snippets), AA v5.1 announcement (full).
- Worked examples: caching $120 -> about $51.69 (first request pays a write: 9,000 x $10/1M = $0.09); routing $120 -> $25.20; batching halves cost. Numbers use list prices from the provider comparison.
- At this stage, Google Gemini 4 caching rules and Groq caching had not yet been reviewed. Groq caching was added in the final wording pass below. Google's separate caching guide remains unreviewed; the final note states only what Google's pricing page says about implicit caching and the announced January change. OpenAI reasoning-token billing was not asserted.
- Anthropic effort/prompt-audit numbers are vendor-reported; kept labelled as such.
- Reminder: the OpenAI caching page notes some behaviour differs by model family (e.g. prompt_cache_key, retention options); rules stated in the note are kept general.

---
## Step 5 edits and Step 6 (19 Dec 2026)
Previous version kept: notes/drafts/cost-optimization_v1_2026-12-19.md
- Applied three wording fixes to cost-optimization.md (token billing definition, reasoning-token formula qualifier, caching layout rule scoped to OpenAI and Anthropic).
- Wrote report/key-learning-points.md (18 points in five groups) from the existing files; no new research. Figures all taken from the research notes, summary, provider comparison and cost-optimization note.

---
## Step 7 - Final checks (19 Dec 2026)
- Point 4 of key-learning-points.md corrected; same overgeneralisation fixed in research/ai-reasoning-models.md key takeaway 2 (previous version in notes/drafts/).
- README.md and .gitignore created. README links all resolve; no placeholders, no secret patterns; .gitignore tested in a temporary git repo (.env, venv/, __pycache__/ and *.log ignored; all 21 project files including notes/drafts/ tracked).
- Not done by me: push to GitHub (no access to the repository or credentials).

---
## Final wording pass (19 Dec 2026)
Previous versions kept: provider-comparison_v3 and cost-optimization_v2 in notes/drafts/.
- Replaced references to an unsubmitted "verification report" with named sources and dates.
- Re-read Groq's models page (prices, ~500/~1000 tok/s, Qwen preview) and Groq's prompt-caching docs: cached input = 50% discount, so cached prices are $0.165 (120b) and $0.085 (20b); the earlier $0.17/$0.09 were rounded. Caching lasts 2 hours without use; no stacking with Groq Batch.
- Re-read AA's gpt-oss-120b (high) provider page (copy of 18 Dec 2026 17:11 UTC): time to first answer token Cerebras 1.27 s, Groq 4.49 s, Azure 6.15 s. The reviewer's 1.24 s / 4.25 s and 1,547 / 374 tok/s come from a different snapshot; output-speed values were not readable on my copy. Endpoint Accuracy Index: Groq 90%, Cerebras 92%, Vertex 78%.
- Gemini 4 Standard-tier prices were cross-checked against Google's live official pricing page during final review on 19 December 2026 (Carbon $4/$20, Neon $3/$15, Hydrogen $1.50/$7.50; cached $0.20, $0.15, $0.075). That check was made by the project reviewer; my own earlier fetch of the page returned a June 2026 copy without Gemini 4.
- Google's pricing page also states that Gemini 4 context caching is currently implicit-only, and announces a pricing change from 12 January 2027 (including a 1.25x cache-write charge and a revised cache-read discount). Figures in this project are as of 19 December 2026 and do not include that change.
- File count is now 21 (3 root + 2 notes + 10 drafts + 3 research + 2 report + 1 provider comparison), after the two new backups made in this pass. Before this pass it was 19.


---
## Final audit status (19 Dec 2026)

- **Source register completed:** `notes/source-links.md` now contains the selected article, primary/official sources for all three topic notes, official pricing/model/documentation links for OpenAI, Anthropic/Claude, Google/Gemini and Groq, and the Artificial Analysis benchmark references. The unfinished source-list section has been completed.
- **Provider pricing provenance:** OpenAI, Anthropic and Groq references are linked to their official pricing/model documentation. Gemini 4 Standard-tier prices were cross-checked by the project reviewer against Google's live official pricing page on 19 December 2026; my earlier page fetch returned a June 2026 copy without Gemini 4.
- **Gemini caching scope:** the pricing page indicated implicit-only caching for Gemini 4 at the review date and announced a pricing change from 12 January 2027, including a 1.25x cache-write charge and a revised cache-read discount. The separate Gemini caching guide was not reviewed, so no further caching rules are claimed.
- **Groq caching:** the final note uses the official Groq prompt-caching documentation: 50% cached-input discount on supported models, automatic caching, two-hour expiry after inactivity, and no stacking with the Groq Batch discount. Cached prices are $0.165 and $0.085 per million input tokens for gpt-oss-120b and gpt-oss-20b respectively.
- **Remaining limitations (not blockers):** Groq's model and rate-limit pages display inconsistent limits; Phi-4-reasoning-vision details are supported by a secondary source; the separate Gemini caching guide was not reviewed; no hands-on provider tests were run; model prices and benchmark snapshots can change.
- **Archive inventory:** 21 files (3 root files, 2 notes files, 10 draft backups, 3 topic research notes, 2 reports and 1 provider comparison). The earlier “18 files” entry above was a stale intermediate count and is corrected.
- **Submission status:** all Day 25 research and documentation deliverables are present. The GitHub push is a separate manual action and is not recorded as completed here.
