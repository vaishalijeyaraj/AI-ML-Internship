# Prevention Recommendations

These address the risk shown in *Moffatt v. Air Canada*: a chatbot giving customers policy information that was wrong. The decision does not establish the technical cause, so these are general safeguards, not a diagnosis of that system.

| # | Risk | Recommendation | How to check it | Status in our PoC |
|---|---|---|---|---|
| 1 | Outdated or conflicting content | Keep one approved, versioned policy source with a named owner, and re-index when it changes | Index version matches the latest approved policy | Proposed |
| 2 | Unsupported answers | Answer only from retrieved policy text, and refuse when it is missing | Run unanswerable questions; review every non-refusal | Partly tested: a context-only prompt alone failed on U5 |
| 3 | Wrong passage retrieved | Improve retrieval (hybrid search, reranking) and measure it | Top-3 hit and MRR on a fixed question set | Tested: first-ranked 8/10 to 9/10 |
| 4 | Customer cannot verify | Show the source passage and a link next to the answer | Spot-check that the source supports the answer | Proposed (the Day-17 API returns sources) |
| 5 | High-stakes questions (refunds, deadlines, eligibility) | Hand over to a human, or require confirmation from the official policy | Test that these questions trigger the handover | Proposed |
| 6 | Changes break answers | Re-run the tests after every policy, model or retrieval change, and block release on failures | Test report attached to each release | Evaluation script exists; no release gate |
| 7 | Errors go unnoticed | Log questions, retrieved text and answers with personal data removed; review complaints and samples | Regular review with recorded fixes | Proposed |
| 8 | No clear responsibility | Name who owns the chatbot, who fixes errors and how customers are compensated | Written escalation process | Proposed |

## Where to start
1. **Approved content and human handover (1 and 5):** they limit harm even when the model is wrong.
2. **Release testing (6):** catches errors before customers do.
3. **Retrieval improvements (3):** useful, but not enough alone.

## Limits
No single control guarantees correct answers. Our evidence comes from one handbook and 15 questions.
