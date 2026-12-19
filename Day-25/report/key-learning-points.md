# Key Learning Points

*Day 25 · AI Trends and Cost Optimization · 19 December 2026*
*Each point notes where it comes from. "(Interpretation)" marks my own analysis rather than a source's claim.*

## A. The three modern model topics
1. **"Small" has no fixed size.** In the sources used, small language models range from about 2 to 15 billion parameters. They win on cost, latency, privacy and easy fine-tuning for narrow tasks; large models win on breadth. The practical pattern is a mix of both. (`research/small-language-models.md`)
2. **Open-weight is not the same as open-source.** Open weights mean the trained parameters can be downloaded. The Open Source Initiative's definition also requires data information and complete code. Licences differ by model and by version: Gemma 4 is Apache 2.0, DeepSeek-R1 is MIT (its distilled models carry other licences), Llama 3.1 uses a custom licence with a 700-million-user clause, and Phi-4 is MIT. (`research/open-source-llms.md`)
3. **Total parameters and active parameters mean different things.** gpt-oss-120b has 117B parameters in total but only 5.1B active per token. Total size sets the memory you need; active size sets the compute per token. (`research/open-source-llms.md`)
4. **Reasoning models trade tokens and time for accuracy.** Some reasoning models use reinforcement learning on problems with verifiable answers, alongside other training techniques. They can spend additional tokens reasoning before answering, and effort settings may help control that process. Thinking tokens add to the cost where the provider bills them as output. (`research/ai-reasoning-models.md`)

## B. The OpenAI industry article
5. **The gap between companies is widening.** OpenAI reports that frontier firms (top 10%) generated 8.1 times the output tokens per active user of typical firms in November 2026, up from 4.9 times in May. Agentic products accounted for 76% of enterprise output tokens. (`report/ai-industry-research-summary.md`)
6. **Token volume measures activity, not results.** The data covers ChatGPT Enterprise customers only, and the Asana, BNY and Amplitude examples are company-reported cases chosen by OpenAI. They show improvements in specific workflows, not company-wide productivity or profit. (Interpretation, supported by the article's own scope)
7. **Skills to build for an agent-heavy future.** The article's recommendations imply: designing and orchestrating agents, giving agents tools and context, writing reusable instructions, governing agent access and approvals, and checking agent work. I add evaluation and token-cost awareness. (Interpretation)

## C. Comparing providers
8. **A provider is not a model.** OpenAI, Anthropic and Google build their own models; Groq serves other labs' open models (here gpt-oss and Qwen). Groq's accuracy is the hosted model's accuracy. (`provider-comparison/provider-comparison.md`)
9. **Compare like with like.** Benchmark scores are only comparable within the same index version and effort level. Artificial Analysis v5.1 scores run about 3 points lower on average than v5.0.2, and the top three models (62, 61, 59) sit within three points of each other.
10. **List price is not cost per task.** GPT-6.3 Astra and Claude Fable 5.2 share an $8 / $40 list price, yet cost $8.06 and $32.63 per Intelligence Index task. At the same score of 54, GPT-6.2 Sol (max) costs $1.14 per task and Claude Fable 5.2 (medium) $4.61.
11. **Speed has two parts.** Time to first token (latency) and tokens per second (throughput) are different measures. In the 18 December snapshot used in the final comparison, Artificial Analysis measured time to first answer token at 1.27 s for Cerebras and 4.49 s for Groq on gpt-oss-120b. An earlier snapshot had different figures; the final comparison does not claim a verified output-speed figure from the later snapshot. Vendor-stated speed is not independent measurement.
12. **There is no single best provider.** The best choice depends on the workload, the budget, the latency needed and the capability required.

## D. Cost optimization
13. **Know what you are billed for.** Input, output and reasoning tokens are priced differently, and output costs several times more. Agents multiply cost through repeated calls and tool overhead. (`cost-optimization.md`)
14. **Seven levers, in order:** send fewer tokens; use the smallest adequate model; route by difficulty; structure prompts for caching (static first); control reasoning effort; batch what can wait (50% cheaper on OpenAI and Anthropic); and measure cost per task.
15. **The scale of savings (my illustrative calculations):** for 1,000 requests of 10K input and 1K output tokens, caching on GPT-6.3 Astra cuts $120 to about $51.69, and routing 80% of requests to Haiku 5.5 cuts it to $25.20. Both assume ideal conditions and a cheap model that is good enough.

## E. Research practice
16. **Date every price and benchmark.** Groq's price for gpt-oss-120b appeared as $0.15 / $0.60 in an older snapshot and $0.33 / $0.71 in the current docs. One Google pricing page copy I read predated Gemini 4. Stale pages produce wrong numbers.
17. **Label the evidence.** Separate official pages, independent benchmarks and vendor claims, and verify figures before relying on them. Several figures in the first drafts changed after verification.
18. **Keep the working files.** Drafts, source logs and calculations show how conclusions were reached and make corrections traceable (`notes/`).

## Remaining uncertainties
- Groq's own documentation pages disagree on rate limits for gpt-oss models.
- Google's separate Gemini caching guide was not reviewed. The pricing page checked on 19 December 2026 indicated implicit-only Gemini 4 caching and announced a pricing change from 12 January 2027; the project records the notice but does not apply future prices to its dated comparison.
- No hands-on API tests were run; all results come from documentation and published benchmarks.
