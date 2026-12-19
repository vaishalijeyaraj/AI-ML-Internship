# Small Language Models (SLMs)

*Research date: 19 December 2026 · Day 25 · Status: version 2 (Phi licence wording narrowed)*

## 1. What it is
A small language model (SLM) is a language model with far fewer parameters than a frontier large language model (LLM). It is built to run cheaply and quickly, for example on a laptop, a phone or one GPU, instead of in a large data centre.

There is no official size cut-off. In the sources used here, "small" runs from roughly 2-4 billion parameters (Microsoft Phi-3-mini at 3.8B; Google Gemma 4 edge models named E2B and E4B) up to about 9-15 billion (NVIDIA Nemotron Nano 2 at 9B; Phi-4-reasoning-vision at 15B). *Working definition for this report (my own): a model small enough to run on a single GPU or device and be fine-tuned without a large cluster.*

## 2. How it differs from a large model
| Aspect | SLM (typical) | Large model (typical) |
|---|---|---|
| Parameters | A few billion up to roughly 15B | Tens to hundreds of billions |
| Hardware | Phone, laptop, single GPU | Multi-GPU servers or a provider's cloud |
| Latency | Low; suits real-time use | Higher |
| Cost to run | Lower per request | Higher per request |
| Breadth | Narrower; strongest when focused on a task | Broad general knowledge and conversation |
| Customisation | Easier and cheaper to fine-tune | Costly; often used as-is via API |

These are general tendencies, not guarantees. A well-trained small model can beat an older, larger one.

## 3. How small models get good (what is actually happening)
- **Better data:** Microsoft says Phi models are trained on high-quality data, which lets a small model punch above its size.
- **Distillation:** a big model's outputs are used to teach a smaller one. DeepSeek's paper found that distilling from a large reasoning model beat running reinforcement learning directly on a smaller base model (see the reasoning-models note).
- **Quantization:** weights are stored in fewer bits (e.g. int4) so the model needs less memory. Google AI Edge describes improved int4 quantization for on-device models.
- **Efficient design:** Gemma's edge models are designed for low-latency, multimodal use on devices.

## 4. Advantages
- Lower cost and energy per request; lower latency.
- Can run **on-device or offline**, which keeps data local (privacy) and works without a connection.
- Easy to **fine-tune** for one domain (Microsoft explicitly offers fine-tuning guidance for Phi).
- NVIDIA's research paper argues most agent steps are narrow and repetitive (parsing a command, producing structured output, summarising), so a specialised SLM is often enough for them.

## 5. Limitations
- Do not beat large models on every benchmark (NVIDIA says this itself); weaker on broad, open-ended conversation.
- Language and knowledge coverage can be narrower. Microsoft notes Phi was first trained for English, newer ones cover 20+ languages, and the newest Phi data stops at June 2024.
- NVIDIA notes SLM strengths are often hidden because SLMs are tested on general benchmarks, not agent-style tasks.
- *My analysis:* running many specialised models adds operational work (versioning, monitoring, updates) compared with calling one API.

## 6. Where it is used
- On-device assistants, offline apps and field work (Google describes a technician photographing a part and asking a question with no signal).
- Real-time or low-latency apps (Microsoft's Phi page).
- Routine sub-tasks inside AI agents, with a large model called only for hard steps. NVIDIA calls this a "heterogeneous" system.
- On-device RAG and function calling (Google AI Edge).

## 7. Cost and production relevance
- **Availability:** Microsoft lists Phi as available through Azure AI Foundry, Hugging Face and Ollama, with pay-as-you-go access on Azure. Phi-4 is confirmed MIT-licensed; check each Phi version's model card for its own licence. Gemma 4 (April 2026) offers E2B, E4B, 26B and 31B variants.
- **Hybrid routing** is the main cost idea: send simple, high-volume requests to a small model and escalate only hard ones to a large model. This links to Part 4 (cost optimization).
- If self-hosting, the savings come from smaller hardware, but you pay for compute and operations yourself.

## 8. Key takeaways
1. "Small" is relative; the practical test is whether it fits your device or budget.
2. SLMs win on cost, speed and privacy for narrow tasks; large models win on breadth.
3. The sensible production pattern is a mix, not a replacement.

## Sources (accessed 19 Dec 2026)
| Source | Type |
|---|---|
| Microsoft Azure, Phi open model family, https://azure.microsoft.com/products/phi | Official vendor |
| Microsoft, Phi-4-reasoning-vision-15B model licence (MIT), https://github.com/microsoft/Phi-4-reasoning-vision-15B/blob/main/LICENSE | Official repository licence |
| Google, "Gemma 4: Byte for byte, the most capable open models" (2 Apr 2026), https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/ | Official vendor |
| Google Developers Blog, on-device SLMs with RAG and function calling (20 May 2025), https://developers.googleblog.com/google-ai-edge-small-language-models-multimodality-rag-function-calling | Official vendor |
| NVIDIA Research, "Small Language Models are the Future of Agentic AI", https://arxiv.org/html/2506.02153v1 and NVIDIA blog https://developer.nvidia.com/blog/how-small-language-models-are-key-to-scalable-agentic-ai | Vendor research (position paper) |
| Wikipedia, Phi (language model) (for Phi-3-mini size and Phi-4-reasoning-vision), https://en.wikipedia.org/wiki/Phi_(language_model) | Secondary, background only |
