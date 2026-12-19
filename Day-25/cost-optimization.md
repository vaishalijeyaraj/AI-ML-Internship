# Cost Optimization and Token Usage

*Research date: 19 December 2026 · Day 25 · Status: version 3 (Groq caching added)*
*This note builds on `provider-comparison/provider-comparison.md` (prices and benchmark figures are taken from there). No code or API tests were run; worked examples are my own calculations.*

## 1. What drives the bill
Most LLM API usage is billed based on **tokens**, which are small units of text. Depending on the provider and features used, additional charges may apply for tools, web searches, or other services. Anthropic's own examples: an average web page of about 10 kB is roughly 2,500 tokens, and a 500 kB research-paper PDF roughly 125,000.

- **Input tokens** are everything you send: the system prompt, the conversation so far, retrieved documents, tool definitions and tool results.
- **Output tokens** are what the model generates. They cost several times more per token than input (for example, $8 input vs $40 output per 1M on GPT-6.3 Astra).
- **Reasoning ("thinking") tokens** are extra output tokens a reasoning model produces before answering. Anthropic's documentation states they are billed as output tokens, even if you only see a summary, and Google's pricing lists output "including thinking tokens". (I did not verify the same statement for OpenAI or Groq here.)

**Cost of one request** = (uncached input tokens × input price) + (cached input tokens × cached price) + (output tokens × output price), including reasoning tokens where the provider bills them as output. Each price is per 1M tokens.

**Cost of one task** = the sum over every call the task makes. This matters for agents, which loop through many calls, resend a growing context each time, and add tool overhead. Examples from Anthropic's pricing page: the tool-use system prompt adds about 286 tokens per request, and the computer-use toolset about 4,500 input tokens, before any real work. Server-side tools are billed too; web search is $10 per 1,000 searches on both OpenAI's and Anthropic's pricing pages. The OpenAI article from Step 1 measures AI use in output tokens, and says agentic products produced 76% of enterprise output tokens, so agent token volume is where cost control matters most (*my interpretation*).

## 2. The levers, in the order I would apply them
### Lever 1: Send and generate fewer tokens
OpenAI's cost guide lists three basic strategies: reduce the number of requests, minimize tokens (fewer input tokens and shorter outputs), and select a smaller model.
- **Trim the prompt.** Remove duplicated or outdated instructions. Anthropic reports that rituals such as "verify twice" or fixed scratchpad templates can make newer models spend extra tokens, and that auditing six test prompts cut cost by 14.6% on average while accuracy rose 5.3% (vendor-reported on its own benchmark).
- **Cap the output.** Ask for concise or structured answers and set a maximum output length.
- **Retrieve, don't paste.** Send only the relevant chunks (RAG, from the Day 16 work) instead of whole documents. (*my analysis*)
- **Defer rarely used tools.** Tool definitions count as input tokens on every call. Anthropic suggests declaring tools but deferring loading of the rarely used ones.

### Lever 2: Choose the smallest model that does the job
A cheaper tier costs far less per request (see the worked example, section 3). OpenAI advises a smaller model that keeps accuracy acceptable, and Anthropic positions Haiku 5.5 for high-volume work such as classification, extraction and routing. The Step 2 note on small language models gives the same argument for agents: most sub-steps are narrow.

**Check cost per task, not just price per token.** In Artificial Analysis's v5.1 results, GPT-6.2 Sol (max) and Claude Fable 5.2 (medium) both score 54, at $1.14 and $4.61 per task. Fable 5.2 (max) scores 62 at $32.63 per task, while GPT-6.3 Astra (max) scores 61 at $8.06.

### Lever 3: Route by difficulty
Send easy requests to a cheap model and escalate only hard ones to a frontier model. This is the "mix of models" pattern from the provider comparison. A router can be a simple rule (request type, length) or a small classifier call. It needs testing so the cheap model is genuinely good enough, and the router itself adds a little cost.

### Lever 4: Use prompt caching
Caching lets the provider reuse work for a repeated prompt **prefix**, billing those tokens at a much lower cached rate.
- **Layout rule (OpenAI and Anthropic):** put static content (instructions, examples and tool definitions) first and variable content last, because a cache hit requires an exact prefix match. One changed early token causes a miss.
- **OpenAI:** caching is on by default for supported models, discounted by up to 95%, with a minimum of 1,024 tokens. You monitor it with the `cached_tokens` usage field and a dashboard. Current models also have a separate cache-write price (GPT-6.3 Astra: $10 per 1M for 30-minute retention, against $8 normal input and $0.40 for a cached read).
- **Anthropic:** cache reads cost 0.1x the input price by default (0.05x on Opus 5.5 and Sonnet 5.5, 0.025x on Fable 5.2); writes cost 1.25x (5-minute) or 2x (1-hour). Anthropic notes the cache is tied to the model, needs a byte-identical prefix, expires after its time-to-live, and that putting a changing timestamp early in the prompt breaks it. It advises watching your cache hit rate.
- **Groq:** caching is automatic on the gpt-oss models, gives a 50% discount on cached input tokens at no extra fee, and expires after 2 hours without use. Groq states that this discount does not stack with its Batch discount.
- **Google:** the provider comparison lists cached-input prices for Gemini 4, but I did not review Google's caching guide for these models, so no rules are stated here.

### Lever 5: Control reasoning effort
More thinking costs more, with diminishing returns. OpenAI's model page offers fixed effort levels (low, medium, high, xhigh, max) for GPT-6.3 Astra, and Anthropic's newer models use an effort setting with adaptive thinking that can skip thinking on easy inputs.
- Artificial Analysis v5.1: Claude Fable 5.2 scores 54 at medium effort ($4.61 per task) and 62 at max ($32.63), so about 7 times the cost for 8 more points.
- Anthropic's own data (vendor-reported) for one hard coding benchmark: low effort scored 11.5% at $5.35 per task and max scored 30.9% at $19.00 (about 3.5x the cost for 2.7x the score), and on another test the last step up to max added about half a point for 46% more cost. Anthropic warns that "higher is always better" is a mistake and that high effort can cause over-thinking.
- **Practical rule:** start at a lower effort, measure on your own task, and raise it only if quality demands it.

### Lever 6: Batch work that can wait
OpenAI's and Anthropic's Batch APIs cost 50% less than Standard; Google lists 50% for Batch and Flex where its pricing table confirms it. The trade-off is slower, asynchronous results, so it suits evaluations, data enrichment and overnight jobs, not live chat. Discounts can stack with caching on Anthropic (its multipliers stack), but on Groq the caching discount does not stack with the Batch discount. The opposite direction exists too: "Fast mode" on OpenAI and Anthropic costs 2x for quicker output, so pay for speed only where users wait.

### Lever 7: Measure cost per task and set limits
You cannot control what you do not measure. Log input, cached, output and thinking tokens per request (for example `cached_tokens` on OpenAI, `thinking_tokens` in Anthropic's usage details), add them up per task, and track cost per **successful** task. Use the providers' dashboards and spend limits, and re-check after any model migration, because Anthropic's newer tokenizer produces about 30% more tokens for the same text than Claude Sonnet 4.6 and earlier.

## 3. Worked examples (my calculations)
All use list prices from the provider comparison, Standard tier, and assume a request of **10,000 input tokens and 1,000 output tokens**, repeated **1,000 times**. They are illustrations, not measurements.

**A. Caching (GPT-6.3 Astra, $8 input / $0.40 cached / $10 write / $40 output).** Assume 9,000 of the 10,000 input tokens are an identical prefix and every request lands within the cache lifetime.

| Case | Calculation | Total |
|---|---|---|
| No caching | 1,000 x (10,000 x $8 + 1,000 x $40) / 1M = 1,000 x $0.12 | **$120.00** |
| With caching | Request 1: 9,000 x $10 + 1,000 x $8 + 1,000 x $40 = $0.138. Requests 2-1,000: 9,000 x $0.40 + 1,000 x $8 + 1,000 x $40 = $0.0516 each, x 999 = $51.55 | **about $51.69** (about 57% lower) |

**B. Routing.** Assume 80% of requests are simple enough for Claude Haiku 5.5 ($0.10 / $0.50, which is $0.0015 per request) and 20% need GPT-6.3 Astra ($0.12 per request).

| Case | Calculation | Total |
|---|---|---|
| All on Astra | 1,000 x $0.12 | $120.00 |
| Routed | 800 x $0.0015 + 200 x $0.12 = $1.20 + $24.00 | **$25.20** (about 79% lower) |

This ignores the router's own cost and assumes Haiku 5.5 handles the simple 80% well; that assumption must be tested.

**C. Batching.** Running the same 1,000 requests through a Batch API at 50% off: Claude Sonnet 5.5 $30.00 becomes $15.00, and GPT-6.3 Astra $120.00 becomes $60.00.

**What the examples show:** the biggest wins here come from sending less work to expensive models (routing) and from reusing repeated prefixes (caching). Effort control can matter as much, but I only have measured effects from vendor and benchmark sources, not my own test.

## 4. A simple order of operations
1. Measure current cost per task and where the tokens go (input, output, thinking).
2. Cut waste: trim prompts, cap outputs, retrieve instead of pasting.
3. Pick the cheapest model that passes your own quality check, and route hard cases up.
4. Restructure prompts for caching and watch the hit rate.
5. Lower reasoning effort until quality starts to drop.
6. Move non-urgent work to batch.
7. Keep monitoring; re-test after every model or prompt change.

## 5. Limits of this note
- **Examples are illustrations.** They assume list prices, uniform requests and perfect cache hits; real savings depend on hit rates, request spacing and traffic.
- **Vendor-reported results.** Anthropic's effort and prompt-audit numbers come from its own benchmarks. Artificial Analysis figures are third-party but cover one benchmark version (v5.1).
- **Caching rules are model-specific** and change often. I read OpenAI's and Anthropic's pages; Google's pricing page reports that Gemini 4 caching is currently implicit-only, with a pricing change announced from 12 January 2027 (including a 1.25x cache-write charge); I did not review Google's caching guide itself, so no Gemini caching rules are stated here.
- **Reasoning-token billing** is confirmed here only for Anthropic and Google (see section 1).
- No hands-on measurement was done.

## 6. Sources (accessed 19 Dec 2026)
| Source | Type |
|---|---|
| OpenAI, Cost optimization guide, https://developers.openai.com/api/docs/guides/cost-optimization | Official |
| OpenAI, Prompt caching guide, https://developers.openai.com/api/docs/guides/prompt-caching | Official |
| OpenAI API pricing and model page, https://developers.openai.com/api/docs/pricing ; https://developers.openai.com/api/docs/models/gpt-6.3-astra | Official |
| Groq, Prompt caching documentation, https://console.groq.com/docs/prompt-caching | Official |
| Anthropic, Pricing (caching multipliers, batch, tool-use tokens, tokenizer note), https://platform.claude.com/docs/en/about-claude/pricing | Official |
| Anthropic, "Reducing cost and improving performance with Claude Platform" (8 Sep 2026, updated), https://claude.com/blog/reducing-cost-and-improving-performance-with-claude-platform | Official (vendor-reported benchmarks) |
| Anthropic, Extended thinking and Thinking documentation (thinking tokens billed as output), https://platform.claude.com/docs/build-with-claude/thinking | Official |
| Artificial Analysis, Intelligence Index v5.1 announcement (cost per task, effort comparisons), https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1 | Third-party benchmark |
| OpenAI, "AI use is accelerating. So is the gap between companies." (15 Dec 2026), https://openai.com/index/enterprise-ai-in-2027/ | Official |
| Prices and figures from `provider-comparison/provider-comparison.md` | This project |
