"""Real Coordinator, Research, Analyzer and Critic; the Writer is still a dummy.

Start the RAG API first, then run:  python run_phase3.py
"""
import json
import sys

from analyzer_agent import analyze
from coordinator_agent import plan_research
from critic_agent import critique
from research_agent import research
from research_graph import build_graph, initial_state

QUESTIONS = [
    "What benefits does our employee handbook give full-time staff?",
    "How are AI agents being used in banking, and what are the risks?",
]

graph = build_graph({"planner": plan_research, "research": research, "analyzer": analyze, "critic": critique})
log = []
for question in sys.argv[1:] or QUESTIONS:
    result = graph.invoke(initial_state(question), {"recursion_limit": 40})
    log.append(result)
    print(f"\n{'=' * 70}\n{question}")
    print(f"source_scope: {result['source_scope']}   status: {result['status']}")
    for number, sub_question in enumerate(result["sub_questions"], 1):
        found = [f for f in result["findings"] if f["sub_question"] == sub_question]
        print(f"\n{number}. {sub_question}")
        if not found:
            print("   no new evidence found")
        for f in found:
            print(f"   {f['evidence_id']} [{f['source_type']}] {f['source_reference']}")
    references = {f["evidence_id"]: f["source_reference"] for f in result["findings"]}
    print("\nCLAIMS")
    for claim in result["claims"]:
        sources = {references[i] for i in claim["evidence_ids"]}
        note = "  (single source)" if len(sources) == 1 else ""
        print(f"{claim['claim_id']} {claim['text']} {claim['evidence_ids']}{note}")
    print(f"\nCRITIC: {result['verdict'] or 'did not run'}  scores={result['review_scores']}  "
          f"rejected={result['unsupported_claim_ids']}  revisions={result['revision_count']}")
    for error in result["errors"]:
        print(f"ERROR: {error}")

# Full evidence text and claims, so every claim can be checked by hand.
with open("run_log.json", "w", encoding="utf-8") as file:
    json.dump(log, file, indent=2, ensure_ascii=False)
print("\nSaved run_log.json")
