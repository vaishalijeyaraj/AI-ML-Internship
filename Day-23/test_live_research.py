
from coordinator_agent import plan_research
from research_agent import research

question = "What benefits does our employee handbook give full-time staff?"

print("Generating research plan...")
plan = plan_research(question)

print("\nPLAN:")
print(plan)

print("\nRunning live research...")
state = {
    **plan,
    "feedback": "",
    "revision_count": 0,
    "findings": []
}

result = research(state)

print("\nFINDINGS:", len(result["findings"]))

for item in result["findings"]:
    print(
        item["evidence_id"],
        "|",
        item["source_reference"],
        "|",
        item["text"][:250]
    )

print("\nERRORS:")
print(result["errors"])
