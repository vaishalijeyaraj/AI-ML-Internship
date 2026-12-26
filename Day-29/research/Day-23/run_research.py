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
from communication_log import run_and_record, save
from critic_agent import critique
from research_agent import research
from research_graph import build_graph
from writer_agent import write_report

question = " ".join(sys.argv[1:]) or "What benefits does our employee handbook give full-time staff?"
graph = build_graph({
    "planner": plan_research, "research": research, "analyzer": analyze,
    "critic": critique, "writer": write_report,
})
result, steps = run_and_record(graph, question)  # also records every agent step

folder = Path(__file__).resolve().parent / "runs" / datetime.now().strftime("%Y%m%d-%H%M%S")
folder.mkdir(parents=True)
(folder / "log.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
(folder / "report.md").write_text(result["report"], encoding="utf-8")
save(folder, question, result, steps)  # steps.json, communication_log.md, sequence_diagram.md

print("\n".join(result["trace"]))
print(f"\nstatus: {result['status']}   revisions: {result['revision_count']}")
for error in result["errors"]:
    print(f"ERROR: {error[:200]}")
print(f"\nSaved report.md, log.json and the communication log in {folder}")
