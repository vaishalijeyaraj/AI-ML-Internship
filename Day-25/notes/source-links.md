# Source Links (Day 25)

**Research date:** 19 December 2026  
**Purpose:** Central source register for the three topic notes, industry article, provider comparison and cost-optimization report. The detailed files retain their own source tables; this page makes the primary references easy to find in one place.

## 1. Selected AI industry article

- **Title:** AI use is accelerating. So is the gap between companies.
- **Publisher:** OpenAI (company announcement; tagged Economic Research)
- **Published:** 15 December 2026
- **Official article:** https://openai.com/index/enterprise-ai-in-2027/
- **Related OpenAI pages:** Enterprise Signals, https://openai.com/signals/enterprise-data/ ; B2B Signals introduction, https://openai.com/index/introducing-b2b-signals/ ; State of Enterprise AI 2025 (background), https://openai.com/index/the-state-of-enterprise-ai-2025-report/
- **Status:** Opened and read for the 1–2 page report on 19 December 2026. The report distinguishes OpenAI's claims from interpretation and notes the customer-sample and methodology limitations.

## 2. Topic research: official and primary sources

### Small Language Models (SLMs)
- Microsoft Azure, Phi model family: https://azure.microsoft.com/products/phi (official vendor overview; check individual model cards for version-specific terms).
- Google, Gemma 4 announcement (2 April 2026): https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/ (official vendor announcement).
- Google Open Source Blog, Gemma 4 and Apache 2.0 (2 April 2026): https://opensource.googleblog.com/2026/03/gemma-4-expanding-the-gemmaverse-with-apache-20.html (official licence announcement).
- Google Developers Blog, on-device SLMs with RAG and function calling (20 May 2025): https://developers.googleblog.com/google-ai-edge-small-language-models-multimodality-rag-function-calling (official technical overview).
- NVIDIA Research, “Small Language Models are the Future of Agentic AI”: https://arxiv.org/html/2506.02153v1 ; accompanying NVIDIA blog: https://developer.nvidia.com/blog/how-small-language-models-are-key-to-scalable-agentic-ai (research paper and vendor research commentary).
- **Secondary/background only:** Wikipedia, Phi (language model): https://en.wikipedia.org/wiki/Phi_(language_model). It is not the sole basis for the central conclusions.

### Open-Source and Open-Weight LLMs
- Open Source Initiative (OSI), Open Source AI Definition 1.0: https://opensource.org/ai/open-source-ai-definition ; FAQ: https://opensource.org/ai/faq ; “Open Weights Are Good. Open Source Is Better.”: https://opensource.org/blog/open-weights-are-good-open-source-is-better (standards-body sources).
- OpenAI, “Introducing gpt-oss” (5 August 2025): https://openai.com/index/introducing-gpt-oss/ ; OpenAI Help Center, gpt-oss: https://help.openai.com/en/articles/11870455-openai-open-weight-models-gpt-oss (official model, licence and deployment information).
- Google, Gemma 4 announcement: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/ ; Google Open Source Blog licence announcement: https://opensource.googleblog.com/2026/03/gemma-4-expanding-the-gemmaverse-with-apache-20.html (official).
- Microsoft Azure, Phi family: https://azure.microsoft.com/products/phi ; Phi-4 model card and MIT licence: https://huggingface.co/microsoft/phi-4 (official Microsoft model repository) ; Phi-4-reasoning-vision-15B licence file: https://github.com/microsoft/Phi-4-reasoning-vision-15B/blob/main/LICENSE (official vendor/repository sources; licence terms should be checked per model version).
- Meta, Llama 3.1 Community License: https://developer.meta.com/ai/llama3_1/license/ (official licence text; this note does not generalise it to other Llama generations).
- DeepSeek-R1 repository and model card: https://github.com/deepseek-ai/DeepSeek-R1 ; licence file: https://github.com/deepseek-ai/DeepSeek-R1/blob/main/LICENSE (official developer sources).
- DeepSeek-AI, “DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning,” Nature 645, 633–638 (2025): https://doi.org/10.1038/s41586-025-09422-z ; arXiv version: https://arxiv.org/abs/2501.12948 (peer-reviewed paper and preprint).

### AI Reasoning Models
- OpenAI, “Learning to reason with LLMs” (12 September 2024): https://openai.com/index/learning-to-reason-with-llms/ (official explanation of o1 and reinforcement learning).
- OpenAI, “Introducing gpt-oss” (5 August 2025): https://openai.com/index/introducing-gpt-oss/ (official model and reasoning-effort information).
- Anthropic, Extended thinking: https://platform.claude.com/docs/en/build-with-claude/extended-thinking ; Thinking: https://platform.claude.com/docs/en/build-with-claude/thinking ; Adaptive thinking: https://platform.claude.com/docs/en/build-with-claude/adaptive-thinking (official, changeable product documentation).
- DeepSeek-R1 paper and repository: https://arxiv.org/abs/2501.12948 ; https://github.com/deepseek-ai/DeepSeek-R1 (official research preprint and developer materials); peer-reviewed version: https://doi.org/10.1038/s41586-025-09422-z.
- **Secondary/background only:** Wikipedia, Phi (language model): https://en.wikipedia.org/wiki/Phi_(language_model), for the Phi-4-reasoning-vision example. Treat this detail as secondary rather than a primary-source finding.

## 3. Provider pricing and technical documentation

All prices in the comparison are USD per 1 million tokens and are dated **19 December 2026**. Use the provider's live page to refresh prices before making a purchasing decision.

### OpenAI
- API pricing (Standard, Fast, Batch and caching rates): https://developers.openai.com/api/docs/pricing (official).
- GPT-6.3 Astra model page: https://developers.openai.com/api/docs/models/gpt-6.3-astra (official model details and price).
- Cost optimization guide: https://developers.openai.com/api/docs/guides/cost-optimization (official).
- Prompt caching guide: https://developers.openai.com/api/docs/guides/prompt-caching (official).

### Anthropic / Claude
- Claude API pricing: https://platform.claude.com/docs/en/about-claude/pricing (official pricing, caching and Batch information).
- Models overview: https://platform.claude.com/docs/en/models/overview (official model catalogue).
- Claude Haiku 5.5 model page: https://platform.claude.com/docs/en/models/haiku-5-5/overview (official model-specific pricing and capabilities).
- Thinking documentation: https://platform.claude.com/docs/en/build-with-claude/thinking (official).
- Cost and performance article: https://claude.com/blog/reducing-cost-and-improving-performance-with-claude-platform (vendor-reported benchmarks; not independent testing).

### Google / Gemini
- Gemini API pricing: https://ai.google.dev/gemini-api/docs/pricing (official Google pricing page; Gemini 4 Standard-tier figures cross-checked by the project reviewer on 19 December 2026).
- The pricing page at that review date described Gemini 4 context caching as implicit-only and announced a pricing change from 12 January 2027. The project records the announcement but does not claim to have reviewed Google's separate caching guide.
- Google Cloud Model Garden pricing: https://cloud.google.com/model-garden/pricing (official Google Cloud pricing; a separate service surface, so do not silently substitute its terms for Gemini Developer API prices).

### Groq
- Supported models and model pricing: https://console.groq.com/docs/models (official).
- OpenAI gpt-oss-120b on Groq: https://console.groq.com/docs/model/openai/gpt-oss-120b (official model-specific price and vendor-listed speed).
- Rate limits: https://console.groq.com/docs/rate-limits (official; the project notes a discrepancy with the Supported Models page).
- Prompt caching: https://console.groq.com/docs/prompt-caching (official; automatic caching on supported models, with conditions and a 50% cached-input discount described there).

## 4. Third-party benchmark sources

- Artificial Analysis models: https://artificialanalysis.ai/models (live model pages; may change after the research date).
- Artificial Analysis Intelligence Index v5.1 announcement: https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1 (the dated v5.1 snapshot used for scores and cost-per-task figures).
- GPT-6.3 Astra: https://artificialanalysis.ai/models/gpt-6-3-astra ; Claude Fable 5.2: https://artificialanalysis.ai/models/claude-fable-5-2 ; Gemini 4 Neon: https://artificialanalysis.ai/models/gemini-4-neon ; Claude Opus 5.5: https://artificialanalysis.ai/models/claude-opus-5-5 ; Gemini 4 Carbon: https://artificialanalysis.ai/models/gemini-4-carbon ; GPT-6.2 Sol: https://artificialanalysis.ai/models/gpt-6-2-sol.
- gpt-oss-120b provider comparison: https://artificialanalysis.ai/models/gpt-oss-120b/providers (provider endpoint latency/accuracy comparisons; live page).

## 5. Source-use notes and limitations

- Official provider documentation is used for list prices, model details and vendor-described capabilities. Artificial Analysis is used as a third-party benchmark source. Vendor benchmark claims are labelled as vendor claims in the relevant files.
- Initial secondary price trackers and a Groq price-change article were used only as discovery leads; they are not treated as authoritative pricing evidence in the final comparison.
- The Gemini figures in the project are a dated snapshot from 19 December 2026. The announced 12 January 2027 change is not included in those figures.
- The separate Gemini caching guide was not reviewed. The project states only what the pricing page itself indicated at the review date.
- No hands-on API tests, timing runs or accuracy experiments were conducted.
