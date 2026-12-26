# Day 29 changes

Day-17, Day-23 and Day-24 originals are unchanged. This folder holds copies.

## Problem found in live testing
A run ended `approved`, but it presented one university's vacation table for certain staff
as a figure for US private industry workers.

## Changes (research/Day-23)
1. Source titles are saved with each finding (research_agent.py, research_graph.py).
2. The Analyzer and Critic see source type, title and reference (analyzer_agent.py, critic_agent.py).
3. The Analyzer must name the organisation and employee group, and may return no claim.
4. A plain-Python check rejects "industry", "private sector", "nationwide" and similar
   wording when the cited text and title do not contain it (critic_agent.py).
5. Revisions stop when the same rejected claims and unanswered questions repeat.
   The status stays `needs_manual_review` (research_graph.py).

## RAG API (Day-17)
The copy with `retrieve_only` and `include_continuation`.

## Offline test results (not run on the project laptop)
- tests/test_improvements.py: 7 passed
- research/Day-24: 155 passed
- Day-23 built-in checks: passed
- Day-17: 24 passed, 5 live tests skipped, stand-in embedding model

## Limitations
- Not yet verified with a live run.
- The wording check covers only a few terms; other overgeneralisations depend on the model.
- It may reject a correct claim if the source uses different wording.
- Sources still need checking by a person.
