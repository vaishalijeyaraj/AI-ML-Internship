# Open-Source LLMs

*Research date: 19 December 2026 · Day 25 · Status: version 2 (licence details verified and tightened)*

## 1. What it is: open-source vs open-weight
These two terms are often mixed up.

| Term | Meaning | Example |
|---|---|---|
| **Open-weight** | The trained weights (the learned numbers) can be downloaded and run on your own hardware, under some licence. Training data and training code may not be shared. | OpenAI calls gpt-oss "open-weight" |
| **Open-source AI** | The Open Source Initiative (OSI) Open Source AI Definition 1.0: a system released under terms that let you use, study, modify and share it, with access to the preferred form for making changes. This covers model architecture, parameters (weights) and inference code, plus information about the training data. | OSI says open weights give some of these freedoms but not all |

**Important clarification:** Open-weight availability, or a permissive licence on the model weights, does not automatically make a model Open Source AI under the OSI Definition 1.0. The definition also requires appropriate data information and complete training and inference code under OSI-approved terms.

Example: Google calls the Apache 2.0 licence used for Gemma 4 "OSI-approved". That describes the licence. It does not by itself show that the whole Gemma 4 release meets the OSI AI definition.

**Status of the models in this note:** From the sources checked here, there is insufficient evidence to establish OSI Open Source AI compliance for the five model families covered (gpt-oss, Gemma 4, Phi, Llama and DeepSeek-R1). This is not a finding that OSI has rejected or certified any of them; I did not look for an OSI assessment of these models.

Licences also differ: some are permissive (Apache 2.0, MIT) and some are custom with conditions. OSI notes that some companies call systems "open source" even though their licences restrict use.

## 2. Model availability and licences
| Model | Licence (as stated by the vendor) | Notes |
|---|---|---|
| **OpenAI gpt-oss-120b / 20b** (Aug 2025) | Apache 2.0 plus OpenAI's gpt-oss usage policy | Weights on Hugging Face; OpenAI calls them open-weight |
| **Google Gemma 4** (Apr 2026) | **Apache License 2.0**, which permits commercial use, modification and redistribution subject to its licence conditions | This applies to Gemma 4 and should not be assumed to apply to earlier Gemma generations, which used Google's custom Gemma terms |
| **Microsoft Phi-4** | MIT licence (confirmed for Phi-4) | Microsoft's Phi product page makes a family-wide MIT statement, but the licence of each Phi version should be checked on its own model card |
| **Meta Llama 3.1** | Llama 3.1 Community License (custom, not a standard open-source licence): incorporates Meta's acceptable-use policy; a licensee whose products had more than 700 million monthly active users in the month before the Llama 3.1 release date must request a licence from Meta | Other generations (3.2, 3.3, 4) have their own licence texts; their terms are not assumed to be identical and were not compared here |
| **DeepSeek-R1** | The original DeepSeek-R1 repository and model weights are licensed under **MIT**, which permits commercial use, modification and redistribution, subject to retaining the copyright and permission notice | Individual distilled models may have different licensing conditions and should be checked separately. DeepSeek's model card says the Qwen-based distilled models derive from Qwen 2.5 (originally Apache 2.0) and the Llama-based ones from Llama 3.1 and Llama 3.3, under those Llama licences |

### gpt-oss: total vs active parameters
gpt-oss uses a **mixture-of-experts (MoE)** design. The model contains many small "expert" sub-networks, and for each token a router sends the work to only a few of them.

| Model | Total parameters | Active per token | Experts (total / active per token) |
|---|---|---|---|
| gpt-oss-120b | 117B | 5.1B | 128 / 4 |
| gpt-oss-20b | 21B | 3.6B | 32 / 4 |

What this means in practice:
- **Total parameters** decide how much memory you need, because all the weights must be loaded. OpenAI ships the weights quantized (MXFP4) so the 120b fits in 80 GB and the 20b in 16 GB.
- **Active parameters** decide how much computation each token needs, so speed and cost per token behave more like a much smaller model.

## 3. Customisation
- **Fine-tuning** on your own data with open tooling (OpenAI's FAQ confirms this, but offers no fine-tuning through its API for these models).
- **Quantization** to shrink memory use, and **RAG** to add your documents without retraining.
- Greater control over prompts, deployment and safety configuration because you hold the weights, subject to the model licence, architecture and technical limits.

## 4. Deployment
- Run **on-premises, in your private cloud, or via a hosting provider**. OpenAI lists vLLM, Ollama and llama.cpp among common runtimes.
- Data stays on your infrastructure; OpenAI says it does not receive data sent to self-hosted gpt-oss models.
- Hugging Face, Kaggle and Ollama are the usual download hubs.

## 5. Benefits
- **Control and data residency**, useful in regulated sectors.
- **Customisation** to a domain.
- **No third-party per-token API fee when self-hosting**; you pay for compute, storage and operations instead. Hosted open-model APIs (such as Groq) still charge per token.
- Less vendor lock-in; weights can be inspected more than a closed model's.

## 6. Trade-offs
- **You run it:** hardware, scaling, security, updates and monitoring are your job. OpenAI states it gives no support for self-hosted setups.
- **"Free" is not zero cost:** OpenAI's own FAQ says self-hosting may be cheaper in some cases, while a managed API may be more efficient once hosting, maintenance and upgrades are counted.
- **Licence conditions** vary by model and by version; read the exact licence before commercial use.
- **Safety responsibility shifts to you.** Open weights can be modified; OpenAI tested an adversarially fine-tuned gpt-oss-120b before release for this reason.
- Top proprietary models can still lead on some tasks (*check per benchmark; vendor claims differ*).

## 7. Cost and production relevance
- Compare **API price per million tokens** against **GPU or hosting cost per month plus engineering time**. *My analysis:* self-hosting tends to suit steady high volume, strict privacy needs, or a team able to operate it.
- Hosting providers serve open models through an API (OpenAI's launch post lists Groq among its hardware and deployment partners), which gives open-model pricing without running servers yourself.

## 8. Key takeaways
1. "Open-weight" is not the same as "open-source"; check the licence, the version, and what is actually released.
2. Open models trade API fees for operational responsibility.
3. In an MoE model, total parameters set memory needs and active parameters set per-token compute.

## Sources (accessed 19 Dec 2026)
| Source | Type |
|---|---|
| Open Source Initiative, Open Source AI Definition 1.0, https://opensource.org/ai/open-source-ai-definition ; FAQ https://opensource.org/ai/faq | Standards body |
| OSI, "Open Weights Are Good. Open Source Is Better.", https://opensource.org/blog/open-weights-are-good-open-source-is-better | Standards body |
| OpenAI, "Introducing gpt-oss" (5 Aug 2025), https://openai.com/index/introducing-gpt-oss/ (licence, parameter table, MXFP4 memory) | Official vendor |
| OpenAI Help Center, gpt-oss, https://help.openai.com/en/articles/11870455-openai-open-weight-models-gpt-oss | Official vendor |
| Google, "Gemma 4: Byte for byte, the most capable open models" (2 Apr 2026), https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/ | Official vendor |
| Google Open Source Blog, "Gemma 4: Expanding the Gemmaverse with Apache 2.0" (2 Apr 2026), https://opensource.googleblog.com/2026/03/gemma-4-expanding-the-gemmaverse-with-apache-20.html | Official vendor |
| Microsoft Azure, Phi page, https://azure.microsoft.com/en-gb/products/phi/ (family overview) ; Microsoft Phi-4 model card and MIT licence, https://huggingface.co/microsoft/phi-4 | Official vendor/model repository |
| Meta, Llama 3.1 Community License, https://developer.meta.com/ai/llama3_1/license/ | Official licence text |
| DeepSeek-R1 model card and licence section, https://huggingface.co/deepseek-ai/DeepSeek-R1/blob/3186eda3e40fb9dbe84f8b364ad4ff3ca44bde9c/README.md ; licence file https://github.com/deepseek-ai/DeepSeek-R1/blob/main/LICENSE | Official developer |
| DeepSeek-AI, Nature 645, 633-638 (2025), https://doi.org/10.1038/s41586-025-09422-z | Peer-reviewed |
