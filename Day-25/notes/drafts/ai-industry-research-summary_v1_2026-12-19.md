# AI Industry Research Summary

**Article:** "AI use is accelerating. So is the gap between companies." (OpenAI, 15 December 2026)
**Prepared:** 19 December 2026 · Day 25 · Status: first version

*Convention used below: statements about the article come from the article itself. Anything marked **(Interpretation)** is my own analysis, not OpenAI's claim.*

---

## 1. Technology discussed
The article is about **AI agents** in enterprises, meaning AI systems that carry out multi-step work with tools, not only answer questions. OpenAI's examples are its own agentic products: Codex (coding agents), ChatGPT Work and Dots (persistent agents that take on ongoing responsibilities).

OpenAI measures AI use in **output tokens per active user** (tokens are the units of text a model produces) and compares two groups of ChatGPT Enterprise organisations:
- **Frontier firms:** the top 10% by tokens per active user.
- **Typical firms:** those near the median (45th to 55th percentile).

Key findings from the article:

| Finding | Figure |
|---|---|
| Typical-firm usage over the past year | More than doubled |
| Gap between frontier and typical firms | 4.9x in May 2026, widened to 8.1x in November 2026 |
| Share of enterprise output tokens from agentic products | 76% in November 2026, up from 38% six months earlier (and 3% a year earlier, all Codex) |
| Agent share by industry (November 2026) | Above 50% in every industry studied, from 62% in finance and insurance to 82% in manufacturing |
| Frontier firms vs September 2025 typical-firm baseline | About 20x output tokens per person (19.9x); typical firms about 2.5x |

The 19.9x and 2.5x figures are measured against a single baseline: the typical firm in September 2025 (= 1x). The article also says it revised how the frontier gap is calculated, using more reliable data. It does not detail the change, so I only note that the method was updated.

Frontier firms also use agents differently. Agents that operate websites and software are 7x as common at frontier firms as at typical firms, and engineers there coordinate several agents at once.

## 2. Business impact
OpenAI's examples of what agent adoption changes:
- **Asana:** engineers used up to four Codex agents in parallel; a testing-system migration expected to take about five years at the old pace finished in about two weeks.
- **BNY:** a legal-team agent checks contract terms against bank policy and regulatory requirements; legal review time fell 75% across more than 3,000 vendor agreements a year.
- **Amplitude:** an agent analyses product usage and proposes fixes; the company estimates work that took a month now takes one or two days.

The article's wider message is that the advantage compounds: firms that delegate more and richer work to agents pull further ahead, and even frontier firms are not using all available capabilities. For example, computer and browser tools are used regularly by over 75% of OpenAI staff, 15% at frontier firms and 2% at typical firms.

OpenAI predicts 2027 will be the "year of agentic enterprises", and gives five steps for leaders: redesign work around agents, deploy persistent agents, equip agents with context and tools, help employees collaborate with agents, and build governance and security in from the start.

**Cautions (Interpretation):**
- Token volume measures **activity, not results**. The article shows case studies but no company-wide productivity or profit data.
- The data covers **ChatGPT Enterprise customers only**, and "typical" means typical among them, not across all businesses. OpenAI also has a commercial interest in showing growth.
- The case studies were chosen by OpenAI to illustrate its point.

## 3. Skills developers should learn
The article does not give a developer skills list. These skills follow from the steps it recommends (labelled), plus two additions of mine.

**Directly implied by the article:**
- **Designing and orchestrating agents**, including running several in parallel and deciding where human judgement stays.
- **Giving agents context and tools:** documenting processes, organising information, connecting plugins and company systems.
- **Writing reusable instructions** ("skills") that agents can follow, since the article reports skills use is much higher at frontier firms.
- **Governance and security for agents:** distinct identities, least-privilege access, approval rules for risky actions, and activity monitoring.
- **Delegating and checking agent work**, because the article stresses employees need guidance on delegating and evaluating results.

**My additions (Interpretation):**
- **Evaluation and testing of agent output** (agent work needs automated checks, not only review by eye).
- **Token and cost awareness.** Since the article's own measure of usage is output tokens, heavier agent use means higher token consumption, so model choice, caching and prompt design matter (see `cost-optimization.md`).

## 4. Article reference
OpenAI. (2026, December 15). *AI use is accelerating. So is the gap between companies.* OpenAI. https://openai.com/index/enterprise-ai-in-2027/ (accessed 19 December 2026; source type: official company announcement).

Related OpenAI data page: Enterprise Signals, https://openai.com/signals/enterprise-data/ (not used for figures, because a snippet of its plugin figures differed from the article's text).
