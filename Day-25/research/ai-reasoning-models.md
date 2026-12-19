# AI Reasoning Models

*Research date: 19 December 2026 · Day 25 · Status: version 2 (key-takeaway wording narrowed)*

## 1. What it is and what makes it different
A reasoning model is a language model trained to **think before it answers**. Instead of replying straight away, it produces a long internal "chain of thought" (step-by-step working) and only then gives the final answer. OpenAI introduced this approach with o1 in September 2024.

What is different from a standard LLM:
- It spends **extra computation at answer time** (more tokens of thinking) to solve harder problems.
- It learns to break a problem into steps, try another approach when one fails, and notice its own mistakes (OpenAI's description of o1).
- OpenAI reports that performance improves both with more training compute and with more thinking time.

## 2. How the reasoning ability is developed
1. **Start with a pre-trained language model.**
2. **Reinforcement learning (RL):** the model practises on problems with checkable answers (maths, coding, science). It is rewarded when its answer is right, so the habits that lead to correct answers get stronger. OpenAI says o1 was trained this way.
3. **DeepSeek-R1 (public paper, Nature, Sept 2025):** R1-Zero used RL directly on a base model with no human-written reasoning examples, using a simple template of "reason first, then answer". It developed reasoning behaviours on its own but had poor readability and mixed languages. The final R1 added a small "cold-start" data set, rejection sampling and supervised fine-tuning to fix this.
4. **Distillation:** reasoning from a large model is used to train smaller models. DeepSeek found distilling from R1 into Qwen2.5-32B worked better than applying RL to that smaller model directly.

*Reported results are from the developers themselves*, e.g. R1 scored 79.8% Pass@1 on AIME 2024, slightly above OpenAI-o1-1217 in DeepSeek's own table.

## 3. Current developments
- OpenAI's own timeline (in the Step 1 article): chatbots in 2022, reasoning models in 2024, agents in software engineering in 2025, agents mainstream in 2026.
- Reasoning is now **adjustable**: gpt-oss offers low, medium and high effort; Anthropic moved from a fixed thinking budget (`budget_tokens`) to **adaptive thinking** with an effort setting, where the model decides whether and how much to think and may skip thinking on easy inputs.
- Some models decide for themselves when to reason (Phi-4-reasoning-vision, per Wikipedia, secondary source).
- Open reasoning models exist (gpt-oss, DeepSeek-R1), linking to the open-source note.

## 4. Where it is used
- Maths, competitive programming and science questions (the benchmarks reasoning models were built for).
- Multi-step planning and **agents** that choose tools and check results.
- Safety classification: OpenAI's gpt-oss-safeguard uses reasoning to apply a written policy.
- Finance-style analysis tasks that need several dependent steps (*my example, not from a source*).

## 5. Advantages and limitations
**Advantages:** stronger results on hard, multi-step problems; can self-correct; adjustable depth.

**Limitations:**
- **Cost:** thinking tokens are billed as output tokens, and Anthropic's docs say you pay for the full thinking, not just the summary you see. A complex request's thinking can outweigh the answer.
- **Latency:** more tokens before the answer appears.
- **Limited visibility:** OpenAI hides raw chains of thought; Anthropic returns a summary. You cannot fully inspect the reasoning.
- **Not always better:** the Nature summary of R1 notes language mixing, sensitivity to prompt wording, and no major gain yet on some software-engineering tasks. OpenAI also reported cases of "reward hacking" in o1 training.
- Benchmark scores are mostly vendor-reported.

## 6. Cost and production relevance
- **Use reasoning only when needed.** Send simple tasks (classification, extraction, short answers) to a cheaper standard or small model; send hard ones to a reasoning model.
- **Control the depth:** set a lower effort level, a thinking budget or a `max_tokens` cap.
- **Monitor it:** Anthropic's API reports thinking tokens in `usage.output_tokens_details.thinking_tokens`, so you can see what thinking costs.
- Ties to the OpenAI Step 1 article, which uses output tokens as its measure of AI use: reasoning and agents raise token consumption.

## 7. Key takeaways
1. A reasoning model trades time and tokens for accuracy on hard problems.
2. Some reasoning models are trained with reinforcement learning on problems with verifiable answers, alongside other techniques such as supervised fine-tuning and distillation.
3. In production, route by difficulty and cap thinking to control cost.

## Sources (accessed 19 Dec 2026)
| Source | Type |
|---|---|
| OpenAI, "Learning to reason with LLMs" (12 Sep 2024), https://openai.com/index/learning-to-reason-with-llms | Official vendor |
| OpenAI, "Introducing gpt-oss" (5 Aug 2025), https://openai.com/index/introducing-gpt-oss/ | Official vendor |
| OpenAI, "AI use is accelerating. So is the gap between companies." (15 Dec 2026), https://openai.com/index/enterprise-ai-in-2027/ | Official vendor |
| Anthropic, Claude docs: Extended thinking, https://platform.claude.com/docs/en/build-with-claude/extended-thinking ; Thinking, https://platform.claude.com/docs/build-with-claude/thinking ; Adaptive thinking, https://platform.claude.com/docs/en/build-with-claude/adaptive-thinking | Official vendor docs |
| DeepSeek-AI, Nature 645, 633-638 (2025), https://doi.org/10.1038/s41586-025-09422-z ; arXiv 2501.12948, https://arxiv.org/abs/2501.12948 ; Nature press summary, https://www.natureasia.com/ja-jp/research/highlight/15345 | Peer-reviewed + press release |
| Wikipedia, Phi (language model), https://en.wikipedia.org/wiki/Phi_(language_model) | Secondary, background only |
