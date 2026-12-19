# Open-Source LLMs

*Research date: 19 December 2026 · Day 25 · Status: first version*

## 1. What it is: open-source vs open-weight
These two terms are often mixed up.

| Term | Meaning | Example |
|---|---|---|
| **Open-weight** | The trained weights (the learned numbers) can be downloaded and run on your own hardware, under some licence. Training data and training code may not be shared. | OpenAI's gpt-oss uses this term itself |
| **Open-source AI** | The Open Source Initiative (OSI) definition 1.0: a system released under terms that let you use, study, modify and share it, with access to the preferred form for making changes. This covers model architecture, parameters (weights) and inference code, plus information about the training data. | OSI says open weights give some of these freedoms but not all |

Licences also differ: some are permissive (e.g. Apache 2.0, MIT) and some are custom with conditions. OSI notes that some companies call systems "open source" even though their licences restrict use. *I did not check which models meet the OSI definition; this note only uses vendors' own licence statements.*

## 2. Model availability (examples)
| Model family | Licence (as stated) | Source type |
|---|---|---|
| OpenAI gpt-oss-120b / 20b (Aug 2025) | Apache 2.0 plus OpenAI's usage policy; called "open-weight" by OpenAI | Official |
| Google Gemma 4 (Apr 2026) | Google describes an open-source licence; a Business Standard report says Apache 2.0 | Official + press (check Google's licence page before final report) |
| Microsoft Phi | MIT licence | Official |
| Meta Llama | Custom "Community License": acceptable-use policy, and companies above 700 million monthly users must request a separate licence | Official licence text |
| DeepSeek-R1 | Weights, data samples and distilled models released (per its Nature paper); licence not checked | Paper |

Details for gpt-oss: 117B and 21B total parameters; the 120b model runs on a single 80 GB GPU and the 20b on 16 GB memory; text-only; three reasoning-effort levels.

## 3. Customisation
- **Fine-tuning** on your own data with open tooling (OpenAI's FAQ confirms this, but offers no fine-tuning through its API for these models).
- **Quantization** to shrink memory use, and **RAG** to add your documents without retraining.
- Full control of behaviour, prompts and safety rules, since you hold the weights.

## 4. Deployment
- Run **on-premises, in your private cloud, or via a hosting provider** (OpenAI lists vLLM, Ollama and llama.cpp as common runtimes).
- Data stays on your infrastructure; OpenAI says it does not receive data sent to self-hosted gpt-oss models.
- Hugging Face, Kaggle and Ollama are the usual download hubs.

## 5. Benefits
- **Control and data residency**, which suits regulated sectors such as finance.
- **Customisation** to a domain.
- **No per-token API fee**; you pay for compute instead.
- Less vendor lock-in; can inspect and audit more than a closed model.

## 6. Trade-offs
- **You run it:** hardware, scaling, security, updates and monitoring are your job. OpenAI states it gives no support for self-hosted setups.
- **"Free" is not zero cost:** OpenAI's own FAQ says self-hosting may be cheaper in some cases while a managed API may be more efficient once hosting, maintenance and upgrades are counted.
- **Licence conditions** vary; read them before commercial use.
- **Safety responsibility shifts to you.** Open weights can be modified, which is why OpenAI tested an adversarially fine-tuned version of gpt-oss-120b before release.
- Top proprietary models can still lead on some tasks (*check per benchmark; vendor claims differ*).

## 7. Cost and production relevance
- Compare **API price per million tokens** against **GPU or hosting cost per month plus engineering time**. Self-hosting tends to make sense at steady, high volume, with privacy needs, or with a team able to operate it (*my analysis*).
- Many hosting providers (including Groq, which this project compares later) serve open models by API, which gives open-model pricing without running servers yourself.

## 8. Key takeaways
1. "Open-weight" is not the same as "open-source"; check the licence and what is actually released.
2. Open models trade API fees for operational responsibility.
3. They are strong choices for privacy, customisation and cost control at scale.

## Sources (accessed 19 Dec 2026)
| Source | Type |
|---|---|
| Open Source Initiative, Open Source AI Definition 1.0, https://opensource.org/ai/open-source-ai-definition and FAQ https://opensource.org/ai/faq | Standards body |
| OSI, "Open Weights Are Good. Open Source Is Better.", https://opensource.org/blog/open-weights-are-good-open-source-is-better | Standards body |
| OpenAI, "Introducing gpt-oss" (5 Aug 2025), https://openai.com/index/introducing-gpt-oss/ | Official vendor |
| OpenAI Help Center, open-weight models (gpt-oss), https://help.openai.com/en/articles/11870455-openai-open-weight-models-gpt-oss | Official vendor |
| Meta, Llama 3.1 Community License, https://developer.meta.com/ai/llama3_1/license/ | Official licence |
| Google, Gemma 4 announcement, https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/ ; Business Standard report (Apache 2.0 claim), https://www.business-standard.com/technology/tech-news/google-gemma-4-open-models-run-smartphones-pc-features-gemini-4-nano-126040300228_1.html | Official + press |
| Microsoft Azure, Phi page (MIT licence), https://azure.microsoft.com/en-gb/products/phi/ | Official vendor |
| DeepSeek-AI, Nature 645, 633-638 (2025), https://doi.org/10.1038/s41586-025-09422-z | Peer-reviewed |
