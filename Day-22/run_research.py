"""The full five-agent Research Assistant.

Start the RAG API first, then:  python run_research.py "your question"
One question per run, to save Groq requests. Each run is saved in runs/.
"""
import json
import sys
from datetime import datetime
from pathlib import Path

from analyzer_agent import analyze
from coordinator_agent import plan_research
from critic_agent import critique
from research_agent import research
from research_graph import build_graph, initial_state
from writer_agent import write_report

question = " ".join(sys.argv[1:]) or "What benefits does our employee handbook give full-time staff?"
graph = build_graph({
    "planner": plan_research, "research": research, "analyzer": analyze,
    "critic": critique, "writer": write_report,
})
result = graph.invoke(initial_state(question), {"recursion_limit": 40})

folder = Path(__file__).resolve().parent / "runs" / datetime.now().strftime("%Y%m%d-%H%M%S")
folder.mkdir(parents=True)
(folder / "log.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
(folder / "report.md").write_text(result["report"], encoding="utf-8")

print("\n".join(result["trace"]))
print(f"\nstatus: {result['status']}   revisions: {result['revision_count']}")
for error in result["errors"]:
    print(f"ERROR: {error[:200]}")
print(f"\nSaved report.md and log.json in {folder}")
