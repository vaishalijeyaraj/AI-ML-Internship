# Day 25: AI Trends and Cost Optimization

**Author:** Vaishali J · **Date:** 19 December 2026 · **Task:** Day 25 internship assignment

This folder holds a research-based submission on AI trends, token usage, cost optimization and AI provider comparison. It is a research and documentation task. **No application was built and no hands-on API benchmarking or experiments were run.** Every figure comes from documentation, pricing pages and published benchmarks, and each file labels the evidence type (official, third-party benchmark, or vendor claim).

## Learning objectives
AI trends · Cost optimization · Production AI · Token usage · Provider comparison

## Deliverables
| Assignment requirement | File |
|---|---|
| Choose 3 AI trend topics | [Small language models](research/small-language-models.md) · [Open-source LLMs](research/open-source-llms.md) · [AI reasoning models](research/ai-reasoning-models.md) |
| Research summary (1-2 pages) of one recent AI article, including technology, business impact and developer skills | [report/ai-industry-research-summary.md](report/ai-industry-research-summary.md) |
| Article reference | Section 4 of the summary; also [notes/source-links.md](notes/source-links.md) |
| Mini practical: compare OpenAI, Claude, Gemini and Groq on cost, speed and accuracy | [provider-comparison/provider-comparison.md](provider-comparison/provider-comparison.md) |
| Token usage and cost optimization | [cost-optimization.md](cost-optimization.md) |
| Key learning points | [report/key-learning-points.md](report/key-learning-points.md) |
| Original research and working material preserved | [notes/](notes/) including [drafts/](notes/drafts/) |

## Folder structure
```
Day-25/
├── README.md
├── .gitignore
├── cost-optimization.md
├── notes/
│   ├── research-notes.md      chronological audit trail and final status
│   ├── source-links.md        all sources by step
│   └── drafts/                earlier versions of files (kept on purpose)
├── research/
│   ├── small-language-models.md
│   ├── open-source-llms.md
│   └── ai-reasoning-models.md
├── report/
│   ├── ai-industry-research-summary.md
│   └── key-learning-points.md
└── provider-comparison/
    └── provider-comparison.md
```

## Summary of the work
- **Article studied:** OpenAI, *AI use is accelerating. So is the gap between companies.* (15 December 2026). It reports that frontier firms generate 8.1 times the output tokens per active user of typical firms, up from 4.9 times in May, with agentic products producing 76% of enterprise output tokens. The summary separates OpenAI's findings from my interpretation.
- **Research topics:** small language models, open-source versus open-weight LLMs (including licences and mixture-of-experts parameters), and reasoning models.
- **Provider comparison:** list prices, speed and accuracy for OpenAI, Claude, Gemini and Groq, as of 19 December 2026. It separates provider from model (Groq serves other labs' open models), uses Artificial Analysis Intelligence Index v5.1 for accuracy and cost per task, and does not name an overall winner.
- **Cost optimization:** token types, seven cost levers (fewer tokens, smaller models, routing, caching, reasoning-effort control, batching, monitoring) and worked calculations.

## Limitations
- No hands-on testing; results depend on published documentation and benchmarks.
- Prices and benchmark scores change often. Figures are as of 19 December 2026, and benchmark scores are only comparable within one index version and effort level.
- Groq's own documentation pages disagree on rate limits for its gpt-oss models; actual limits should be confirmed in the Groq Console.
- Google's separate Gemini caching guide was not reviewed. The pricing page checked on 19 December 2026 described Gemini 4 caching as implicit-only and announced a pricing change from 12 January 2027; the dated comparison does not include that future change.
- Worked cost examples are illustrations that assume list prices and ideal conditions.

## About `notes/drafts/`
These are earlier versions of files, kept to show how the research developed. **They contain superseded figures** (for example, older Groq prices and older benchmark scores), so use the main files, not the drafts, for final results.

## Not committed
Python caches, virtual environments, `.env` files and API keys, and temporary files are excluded by `.gitignore`.
