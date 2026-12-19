# AI Provider Comparison: OpenAI, Claude, Gemini and Groq

*Research date: 19 December 2026 · Day 25 · Status: version 4 (final wording; evidence references made self-contained)*
*No API tests were run. Everything below comes from documentation, pricing pages and published benchmarks.*

## 1. Ground rules for this comparison
1. **Provider is not the same as model.** OpenAI, Anthropic and Google build their own models. **Groq builds inference hardware and serves open-weight models made by others** (here OpenAI's gpt-oss and Alibaba's Qwen). Groq's accuracy is therefore the accuracy of the model it hosts, and its selling point is speed and price.
2. **Prices are list prices per 1 million tokens (USD), Standard tier, as of 19 Dec 2026.** They change often.
3. **Evidence is labelled:** *Official* (provider's own page), *Third-party* (independent benchmark).
4. **No overall winner.** Models, reasoning effort levels and benchmark versions differ, so scores are compared only when they come from the same benchmark, version and effort level.

## 2. Cost
### 2.1 List prices (per 1M tokens)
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
| Google | Gemini 4 Carbon | $4.00 | $0.20 | $20.00 | Introductory $2 / $10 ended 30 Nov 2026 | Official (Google Gemini API pricing page, checked 19 Dec 2026) |
| Google | Gemini 4 Neon | $3.00 | $0.15 | $15.00 | — | Official (Google pricing page, checked 19 Dec 2026) |
| Google | Gemini 4 Hydrogen | $1.50 | $0.075 | $7.50 | Only Gemini 4 model with a free API tier | Official (Google pricing page, checked 19 Dec 2026) |
| Groq | gpt-oss-120b (OpenAI model) | $0.33 | $0.165 | $0.71 | Listed ~500 tokens/s | Official (Groq docs) |
| Groq | gpt-oss-20b (OpenAI model) | $0.17 | $0.085 | $0.36 | Listed ~1,000 tokens/s | Official (Groq docs) |
| Groq | qwen3.8-27b (Alibaba model, **preview**) | $0.80 | n/a | $4.00 | Listed ~450 tokens/s; preview models can be withdrawn at short notice | Official (Groq docs) |

**Notes on evidence:**
- Gemini 4 prices come from Google's official Gemini API pricing page (https://ai.google.dev/gemini-api/docs/pricing), checked on 19 December 2026.
- Groq's current model docs (https://console.groq.com/docs/models) list the input and output prices above. Earlier snapshots showed $0.15 / $0.60 and $0.075 / $0.30, so Groq's prices have risen. Groq's prompt-caching documentation (https://console.groq.com/docs/prompt-caching) gives a 50% discount on cached input tokens at no extra fee, which is half the input price ($0.165 and $0.085 per 1M tokens).
- **Discounts:** OpenAI's and Anthropic's Batch APIs cost 50% less. For Google, Batch and Flex are 50% below Standard where the official model pricing table confirms this; conditions are not identical for every model and service tier.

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
| Groq gpt-oss-120b | 10 x $0.33 + 1 x $0.71 | $4.01 |
| Groq gpt-oss-20b | 10 x $0.17 + 1 x $0.36 | $2.06 |
| Claude Haiku 5.5 / GPT-6 Luna | 10 x $0.10 + 1 x $0.50 | $1.50 |

**This calculation assumes exactly 1,000 output tokens per request.** Reasoning-heavy requests can cost more, because some providers bill thinking tokens as output. Anthropic's documentation states this for Claude, and Google's pricing page says its output price includes thinking tokens. I did not verify the equivalent billing statement for OpenAI or Groq here.

**Rate limits matter for this example.** Groq's Supported Models page lists Developer-plan limits of 250,000 tokens per minute and 1,000 requests per minute for GPT-OSS 120B and 20B. However, Groq's separate Rate Limits documentation currently displays lower limits for these model IDs (10 requests per minute, 100 requests per day and 8,000 tokens per minute, described as base Developer-plan limits). Since the documentation is inconsistent, actual limits should be confirmed in the organisation's Groq Console. The 1,000-request example above is a pricing illustration, not a guarantee that the requests can all be processed within a particular account's limits.

### 2.3 Why list price alone is misleading
Artificial Analysis (third-party) reports a **cost per Intelligence Index task** on index v5.1, which includes input, cached, reasoning and answer tokens:

| Model (effort) | Cost per Intelligence Index task |
|---|---|
| GPT-6.3 Astra (max) | $8.06 |
| Claude Fable 5.2 (max) | $32.63 |
| Gemini 4 Neon (xhigh) | $7.52 |
| GPT-6.2 Sol (max), score 54 | $1.14 |
| Claude Fable 5.2 (medium), score 54 | $4.61 |

Astra and Fable have the same list price, but the cost per task differs by about four times (Artificial Analysis describes Astra as 75% lower). At the same score of 54, GPT-6.2 Sol (max) costs $1.14 per task against $4.61 for Claude Fable 5.2 (medium), so both model choice and effort level change the cost. The announcement does not explain the gap in tokens used, so this note does not claim a specific token ratio. (I did not find a v5.1 cost per task for Gemini 4 Carbon, so it is left out.)

Other reasons price per token misleads:
- **Tokenizers differ.** Anthropic's pricing page says Claude 4.7 and later models (and Claude Mythos Preview) produce about 30% more tokens for the same text than Claude Sonnet 4.6 and earlier models. This applies to the newer models Anthropic's page lists, not to every Claude generation.
- **Hosting is not the whole bill for open models.** Groq charges per token; self-hosting the same open model would instead cost GPUs and engineering time (see the open-source note).

## 3. Speed
### 3.1 What is stated or measured
| Source | Finding | Evidence |
|---|---|---|
| Groq docs | gpt-oss-120b listed at approximately 500 tokens/s; gpt-oss-20b approximately 1,000; Qwen3.8-27B approximately 450 | Vendor-stated |
| Anthropic pricing docs | Fast mode gives up to 2.5x higher output tokens per second at premium pricing (2x standard price for Fable 5.2 and Opus 5.5) | Vendor-stated |
| OpenAI pricing docs | Fast mode costs 2x Standard for the same context; the speed gain is not quantified on the pages read | Vendor-stated |
| Artificial Analysis (AA) models page | Lowest time per Intelligence Index task: GPT-6 Luna (low) 0.5 min, GPT-6.3 Astra (low) 1.2 min, Gemini 4 Hydrogen (low) 1.5 min | Third-party (page read 18 Dec 2026) |
| AA, gpt-oss-120b (high) provider page (two separate metrics, not task times) | Time to first answer token (5-day average, copy read 18 Dec 2026): **Cerebras 1.27 s, Groq 4.49 s**, Azure 6.15 s. An earlier snapshot showed 1.24 s and 4.25 s, with output speeds of 1,547 tokens/s for Cerebras and 374 tokens/s for Groq (the output-speed chart values were not readable in the copy I saw) | Third-party (https://artificialanalysis.ai/models/gpt-oss-120b/providers) |

### 3.2 How to read this
- **Two different metrics.** Time to first answer token measures latency (how long you wait before text starts). Output speed measures throughput (tokens per second once it starts). Neither is the time to finish a task.
- **Per-token speed is not per-job speed.** A model that streams slowly can still finish a task sooner if it uses fewer tokens, which is why AA also reports time per task.
- **On the same open model (gpt-oss-120b), Groq is not the fastest.** AA's page puts Cerebras well ahead on latency, and in the earlier snapshot on output speed too. In the earlier snapshot Groq's measured 374 tokens/s was also below its own approximately 500 tokens/s listing, so the vendor figure is an advertised upper-range number, not an independent result.
- Groq does not host the frontier models it is often compared to, so "Groq is faster than OpenAI or Claude" would compare different models.

## 4. Accuracy
### 4.1 Independent benchmark: Artificial Analysis Intelligence Index v5.1
| Model | Effort setting | Score |
|---|---|---|
| Claude Fable 5.2 | Max | 62 |
| GPT-6.3 Astra | Max | 61 |
| Gemini 4 Neon | Xhigh | 59 |
| Claude Opus 5.5 | Max | 55 |
| Gemini 4 Carbon | High | 55 |
| GPT-6.2 Sol | Max | 54 |

**How to read this:**
- Scores are comparable only within the same Index version (v5.1) and effort level. Older reports used v5.0.2, which gave different numbers, so scores from different versions must not be mixed.
- The top three are within three points of each other, which is a small gap.
- Sonnet 5.5, Haiku 5.5, Terra, Luna and Hydrogen are not in this table, so no accuracy comparison is made for them.

### 4.2 Groq's models
Groq's gpt-oss-120b is **not included in the v5.1 score table above**, so no v5.1 score is quoted for it. For context, AA's v5.1 announcement lists its highest-ranked open-weights model, Kimi K3.1 Pro, at 43 (Kimi K3.1 Pro is classified as open weights with commercial-use restrictions), with DeepSeek V4.1 Flash 1214 (the top permissively licensed open-weights model) at 38 and Mistral 5 Flash at 37, all well below the 62 of the top proprietary model. Open-weights models in general were below the frontier proprietary models in that release.

### 4.3 Vendor-reported results (not independent)
- OpenAI's launch comparison says GPT-6.3 Astra leads 7 of 9 listed benchmarks. Treat this as OpenAI's own claim.
- Groq's model page cites results for gpt-oss-120b (e.g. MMLU 90.0%) from the model's own reporting.

### 4.4 Limits of benchmark evidence
A general Intelligence Index does not tell you how a model performs on your own task. AA also measures provider endpoints, which can differ from a model's reference quality. Its Endpoint Accuracy Index for gpt-oss-120b (high) put Groq at 90% of the reference endpoint, Cerebras at 92% and Google Vertex at 78% (copy read 18 Dec 2026), so the same model can lose some accuracy depending on who serves it.

## 5. Which provider may suit which workload (not a ranking)
| Workload | Options that fit, and the evidence |
|---|---|
| Hardest reasoning or long agentic tasks | Claude Fable 5.2 (62) or GPT-6.3 Astra (61) lead AA's v5.1 index. Astra's cost per task was $8.06 against $32.63 for Fable, so the one-point gap costs about four times as much per task in AA's runs; test on your own task |
| Balanced quality and cost | Gemini 4 Neon scored 59 at $7.52 per task. Claude Sonnet 5.5 and GPT-6.2 Sol sit at $2 input list price (Sol scored 54; Sonnet has no v5.1 score here) |
| High-volume, simple tasks (classification, extraction, routing) | Claude Haiku 5.5, GPT-6 Luna, Gemini 4 Hydrogen have the lowest list prices among the proprietary models ($0.10 to $1.50 input). Anthropic markets Haiku 5.5 for exactly this kind of work |
| Low hosted price and quick responses on an open model | Groq's gpt-oss-20b ($0.17 / $0.36) and gpt-oss-120b ($0.33 / $0.71). These are low prices per token and the model is fast, but its measured speed trails Cerebras and it should not be read as matching frontier intelligence |
| Data control, portability, avoiding lock-in | An open model such as gpt-oss. **Hosting it through Groq** gives per-token pricing and no servers to run; **self-hosting** gives full control of data but you pay for GPUs and operations |

**A realistic design** (links to `cost-optimization.md`): route simple requests to a small, cheap model and escalate hard ones to a frontier model.

## 6. Limitations
- **No hands-on testing.** All results come from documentation and published benchmarks; none reflect my own prompts or data.
- **Benchmark scope.** The Intelligence Index covers general tasks, effort levels differ between models, and scores are only comparable within one index version.
- **Missing scores.** No v5.1 scores for Sonnet 5.5, Haiku 5.5, Terra, Luna, Hydrogen or Groq's gpt-oss models are included here, so those models have price and speed evidence but no accuracy comparison.
- **Carbon cost per task** is not quoted because I did not find a v5.1 figure for it.
- **Reasoning-token billing** is stated here only for the providers whose documentation I read (Anthropic, Google).
- **Groq rate limits:** Groq's own Supported Models page and Rate Limits page disagree for these models; confirm actual limits in the Groq Console.
- **Preview models** (Qwen3.8-27B on Groq) can change or disappear.
- **Announced Gemini change.** Google's pricing page announces a pricing change from 12 January 2027, including a 1.25x cache-write charge and a revised cache-read discount. The Gemini figures here are the Standard-tier prices as of 19 December 2026 and do not include it.
- Prices and benchmark numbers change frequently; everything here is as of 19 December 2026.

## 7. Sources (accessed 19 Dec 2026)
| Source | Type |
|---|---|
| OpenAI API pricing, https://developers.openai.com/api/docs/pricing ; model page https://developers.openai.com/api/docs/models/gpt-6.3-astra | Official |
| Anthropic, Claude pricing, https://platform.claude.com/docs/en/about-claude/pricing | Official |
| Google, Gemini API pricing, https://ai.google.dev/gemini-api/docs/pricing (Gemini 4 figures checked 19 Dec 2026) | Official |
| Groq, supported models and prices, https://console.groq.com/docs/models ; gpt-oss-120b https://console.groq.com/docs/model/openai/gpt-oss-120b ; Groq rate-limits documentation https://console.groq.com/docs/rate-limits ; prompt caching https://console.groq.com/docs/prompt-caching | Official |
| Artificial Analysis, models page https://artificialanalysis.ai/models ; gpt-oss-120b provider page https://artificialanalysis.ai/models/gpt-oss-120b/providers | Third-party benchmark |
| Artificial Analysis, Intelligence Index v5.1 announcement (launch snapshot, 19 Dec 2026), https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1 (confirms the six scores and the task costs $8.06, $32.63, $7.52) | Third-party benchmark (primary reference for v5.1) |
| Artificial Analysis model pages (live pages; scores may be refreshed, so use the announcement for the v5.1 snapshot): https://artificialanalysis.ai/models/gpt-6-3-astra ; https://artificialanalysis.ai/models/claude-fable-5-2 ; https://artificialanalysis.ai/models/gemini-4-neon ; https://artificialanalysis.ai/models/claude-opus-5-5 ; https://artificialanalysis.ai/models/gemini-4-carbon ; https://artificialanalysis.ai/models/gpt-6-2-sol | Third-party benchmark (live) |
