# AI Provider Comparison: OpenAI, Claude, Gemini and Groq

*Research date: 19 December 2026 · Day 25 · Status: first version (for review)*
*No API tests were run. Everything below comes from documentation, pricing pages and published benchmarks.*

## 1. Ground rules for this comparison
1. **Provider is not the same as model.** OpenAI, Anthropic and Google build their own models. **Groq builds inference hardware and serves open-weight models made by others** (here OpenAI's gpt-oss and Alibaba's Qwen). So Groq's accuracy is the accuracy of the model it hosts, and its selling point is speed and price.
2. **Prices are list prices per 1 million tokens (USD), Standard tier, as of 19 Dec 2026.** They change often.
3. **Evidence is labelled:** *Official* (provider's own page), *Third-party* (independent benchmark), *Secondary* (a website reporting someone else's numbers).
4. **No overall winner.** Models, reasoning effort levels and benchmark versions differ, so scores are only compared when they come from the same benchmark, version and effort level.

## 2. Cost
### 2.1 Official list prices (per 1M tokens)
| Provider | Model | Input | Cached input | Output | Notes | Evidence |
|---|---|---|---|---|---|---|
| OpenAI | gpt-6.3-astra (flagship) | $8.00 | $0.40 | $40.00 | Above 272K input tokens the whole request costs $16 / $0.80 / $60 | Official |
| OpenAI | gpt-6.2-sol | $2.00 | $0.10 | $10.00 | — | Official |
| OpenAI | gpt-6.1-terra | $1.00 | $0.05 | $5.00 | — | Official |
| OpenAI | gpt-6-luna | $0.10 | $0.01 | $0.50 | — | Official |
| Anthropic | Claude Fable 5.2 | $8.00 | $0.20 | $40.00 | — | Official |
| Anthropic | Claude Opus 5.5 | $4.00 | $0.20 | $20.00 | — | Official |
| Anthropic | Claude Sonnet 5.5 | $2.00 | $0.10 | $10.00 | — | Official |
| Anthropic | Claude Haiku 5.5 | $0.10 | $0.01 | $0.50 | Prompts over 100K tokens: $0.50 / $0.05 / $2.50 | Official |
| Google | Gemini 4 Carbon | $4.00 | $0.20 | $20.00 | Was an introductory $2 / $10 until 30 Nov 2026 | **Secondary** |
| Google | Gemini 4 Neon | $3.00 | $0.15 | $15.00 | — | **Secondary** |
| Google | Gemini 4 Hydrogen | $1.50 | $0.075 | $7.50 | Only Gemini 4 model with a free API tier | **Secondary** |
| Groq | gpt-oss-120b (OpenAI model) | $0.15 | $0.075 | $0.60 | Listed ~500 tokens/s | Official (Groq docs) |
| Groq | gpt-oss-20b (OpenAI model) | $0.075 | n/a | $0.30 | Listed ~1,000 tokens/s | Official (Groq docs) |
| Groq | qwen3.8-27b (Alibaba model, preview) | $0.80 | n/a | $4.00 | Preview models can be withdrawn at short notice | Official (Groq docs) |

**Discounts (official):** OpenAI and Anthropic's Batch APIs cost 50% less. Google lists a Batch tier at 50% for its models (the Neon batch price of $1.50 / $7.50 is from a secondary source).

### 2.2 Worked example (my calculation)
Cost of **1,000 requests**, each with **10,000 input tokens and 1,000 output tokens** (10M input and 1M output tokens in total), at list price with no caching:

| Model | Calculation | Cost |
|---|---|---|
| GPT-6.3 Astra / Claude Fable 5.2 | 10 x $8 + 1 x $40 | $120.00 |
| Claude Opus 5.5 / Gemini 4 Carbon | 10 x $4 + 1 x $20 | $60.00 |
| Gemini 4 Neon | 10 x $3 + 1 x $15 | $45.00 |
| Claude Sonnet 5.5 / GPT-6.2 Sol | 10 x $2 + 1 x $10 | $30.00 |
| Gemini 4 Hydrogen | 10 x $1.50 + 1 x $7.50 | $22.50 |
| GPT-6.1 Terra | 10 x $1 + 1 x $5 | $15.00 |
| Groq gpt-oss-120b | 10 x $0.15 + 1 x $0.60 | $2.10 |
| Groq gpt-oss-20b | 10 x $0.075 + 1 x $0.30 | $1.05 |
| Claude Haiku 5.5 / GPT-6 Luna | 10 x $0.10 + 1 x $0.50 | $1.50 |

**This table understates real costs for reasoning models.** Thinking tokens are billed as output tokens, so a request that thinks for 20,000 tokens costs far more than the 1,000-token output assumed above.

### 2.3 Why list price alone is misleading
- **Cost per task differs from cost per token.** Artificial Analysis (third-party, reported by secondary sites) measured **$6.13 per Intelligence Index task for GPT-6.3 Astra (max effort) versus $26.54 for Claude Fable 5.2 (max)** even though both have the same $8 / $40 list price, because Fable used roughly six times as many output tokens. Gemini 4 Neon (xhigh) was reported at $6.44 and Carbon (high) at $7.76.
- **Tokenizers differ.** Anthropic states that Claude 4.7 and later models produce about 30% more tokens for the same text than earlier models, so a price per token is not a price per word across providers.
- **Hosting is not the whole bill for open models.** Groq's price is per token; self-hosting the same open model would instead cost GPUs and engineering time (see the open-source note).

## 3. Speed
### 3.1 What is stated or measured
| Source | Finding | Evidence |
|---|---|---|
| Groq docs | gpt-oss-120b listed at ~500 tokens/s; gpt-oss-20b ~1,000; Qwen3.8-27B ~450 | **Vendor-stated** |
| Anthropic pricing/docs | "Fast mode" gives up to 2.5x higher output tokens per second at premium price (Fable 5.2 and Opus 5.5 at 2x standard price) | **Vendor-stated** |
| OpenAI pricing docs | Fast mode costs 2x Standard for the same context; Ultrafast tier also exists (speed gain not quantified on the pages read) | **Vendor-stated** |
| Artificial Analysis (AA) models page | Lowest time per Intelligence Index task: GPT-6 Luna (low) 0.5 min, GPT-6.3 Astra (low) 1.2 min, Gemini 4 Hydrogen (low) 1.5 min | **Third-party** (page read directly) |
| AA, as of 14 Dec 2026, via a secondary report | Output speed: GPT-6.3 Astra 56.6-61.1 tokens/s; Gemini 4 Carbon 79.7; Gemini 4 Neon 113.3 | **Secondary** |
| AA provider page for gpt-oss-120b (high) | Time per Intelligence Index task: Cerebras 1.0 min, **Groq 3.3 min**, SambaNova 3.3 min | **Third-party** |

### 3.2 How to read this
- **Per-token speed is not per-job speed.** GPT-6.3 Astra streams more slowly than Gemini 4 Neon, but uses far fewer tokens per task, so total task time can still be competitive. AA measures time per task for this reason.
- **Speed figures move.** Another tracker listed Astra at 72 tokens/s, probably from a different measurement window. Treat any single number as a snapshot.
- **Groq's speed claim is real but needs context.** On the same open model (gpt-oss-120b), independent AA measurements put Groq among the faster providers but **not the fastest** (Cerebras is faster). Groq is not hosting the frontier models it is often compared to, so "Groq is faster than OpenAI or Claude" would compare different models.
- Vendor-stated figures (Groq's 500 and 1,000 tokens/s) are advertised performance, not independent measurements.

## 4. Accuracy
### 4.1 Independent benchmark: Artificial Analysis Intelligence Index
Directly confirmed on the AA page (18 Dec 2026 copy): the highest-intelligence models are **Claude Fable 5.2 (max) and GPT-6.3 Astra (max)**, followed by **Gemini 4 Neon (xhigh)**.

Scores reported by secondary sites quoting AA Index v5.0.2 (11-15 Dec 2026):

| Model (effort) | Intelligence Index |
|---|---|
| Claude Fable 5.2 (max) | 64.8 |
| GPT-6.3 Astra (max) | 64.0 (57 at medium effort) |
| Gemini 4 Neon (xhigh) | 61.5 |
| Gemini 4 Carbon (high) | 60.1 |
| Claude Opus 5.5 (max) | 59.1 |

**Caveats on these numbers:**
- They are only comparable within the same Index version and the same effort level. AA's page now describes Index **v5.1**, and a different page snapshot I read showed lower scores for the same models (62 / 61 / 59), so the scale changes between versions.
- The gaps between the top three are about one to three points, which is small.
- Sonnet 5.5, Haiku 5.5, Sol, Terra, Luna and Hydrogen were not compared here because I did not find clean, same-version scores for them.

### 4.2 What Groq's models score
Groq's best model by AA's measure is **gpt-oss-120b (high)**. My snapshots of AA pages showed it at 4, 12 and 24 depending on the Index version, so I do not quote one number, but at every version it sits **far below the frontier models above**. That is the trade-off: an open model on very fast, cheap hardware versus a top proprietary model.

### 4.3 Vendor-reported results (not independent)
- OpenAI's launch comparison (11 Dec 2026) says GPT-6.3 Astra leads 7 of 9 listed benchmarks, while Claude Fable 5.2 leads the AA Index and FrontierCode-AA 2.0 by under one point (reported by a secondary site).
- Groq's page for gpt-oss-120b lists MMLU 90.0% and SWE-Bench Verified 62.4% (citing the model's own results).
- Google's claims about Gemini 4 were not checked against Google's own pages.

### 4.4 Limits of benchmark evidence
A general Intelligence Index does not tell you how a model performs on your own task, and AA measures provider endpoints, which can differ from a model's reference quality (AA publishes a separate Endpoint Accuracy Index for this).

## 5. Which provider may suit which workload (not a ranking)
| Workload | Options that fit, and why |
|---|---|
| Hardest reasoning or long agentic tasks | Claude Fable 5.2 or GPT-6.3 Astra: top two on AA's index. Astra had much lower cost per task in AA's runs; compare on your own task |
| Balanced everyday quality | Claude Sonnet 5.5, GPT-6.2 Sol, Gemini 4 Neon: mid-range prices ($2-3 input) |
| High-volume, simple tasks (classification, extraction, routing) | Claude Haiku 5.5, GPT-6 Luna, Gemini 4 Hydrogen: lowest list prices among the proprietary models. Anthropic markets Haiku 5.5 for exactly this |
| Lowest latency or lowest price per token | Groq (gpt-oss-20b or 120b): fast and cheap, but with lower accuracy than the frontier models |
| Data control, portability, avoiding lock-in | An open model such as gpt-oss, served by Groq or self-hosted |

**A realistic design** (links to `cost-optimization.md`): route simple requests to a small, cheap model and escalate hard ones to a frontier model.

## 6. Limits of this comparison and open items
- **Gemini prices were not confirmed from Google's own page.** The Gemini pricing page copy I could read was dated 2 June 2026 and did not list Gemini 4. The Gemini 4 prices above come from several secondary price trackers that agree with each other. Check ai.google.dev before the final submission.
- **Groq price discrepancy.** Groq's docs list gpt-oss-120b at $0.15 / $0.60 and gpt-oss-20b at $0.075 / $0.30. One tracker reported a price rise on 4 Dec 2026 to $0.33 / $0.71 and $0.17 / $0.36. I could not confirm that on Groq's docs, so the official figures are used. Also, groq.com/pricing now redirects to the homepage; prices live in Groq's console docs.
- **OpenAI's pricing page:** openai.com/api/pricing showed ChatGPT seat prices, not API rates, so API prices come from OpenAI's developer docs.
- **Accuracy and speed scores come largely through secondary reports of AA data** and vary by date and index version.
- Reported upcoming changes (secondary, not verified): Gemini cache-write charges from 12 Jan 2027.
- No hands-on test was done.

## 7. Sources (accessed 19 Dec 2026)
| Source | Type |
|---|---|
| OpenAI API pricing, https://developers.openai.com/api/docs/pricing ; model page https://developers.openai.com/api/docs/models/gpt-6.3-astra | Official |
| Anthropic, Claude pricing, https://platform.claude.com/docs/en/about-claude/pricing | Official |
| Google, Gemini API pricing (June 2026 copy), https://ai.google.dev/gemini-api/docs/pricing | Official but outdated for Gemini 4 |
| Gemini 4 prices: https://dev.to/hopbase/gemini-4-series-api-pricing-and-integration-guide-neon-carbon-hydrogen-and-argon-december-2026-1n24 ; https://www.maximem.ai/blog/gemini-api-pricing-2026 ; https://bearly.ai/guides/gemini-api-pricing | Secondary |
| Groq model docs, https://console.groq.com/docs/models ; https://console.groq.com/docs/model/openai/gpt-oss-120b | Official |
| Groq price-change claim, https://aistrikeforce.com/groq-api-pricing | Secondary (unconfirmed) |
| Artificial Analysis, models page https://artificialanalysis.ai/models ; Groq provider page https://artificialanalysis.ai/providers/groq ; gpt-oss-120b providers https://artificialanalysis.ai/ko/models/gpt-oss-120b/providers | Third-party benchmark |
| AA results as reported by: https://journal.qualiteg.com/gpt-6-3-astra-guide/ ; https://www.tamkoz.com/blog/gpt-6-3-astra-vs-claude-fable-vs-gemini ; https://ai-tldr.dev/releases/artificial-analysis-gpt-6-3-astra-number-two/ ; https://cellcog.ai/blog/gpt-6-3-astra/ | Secondary |
