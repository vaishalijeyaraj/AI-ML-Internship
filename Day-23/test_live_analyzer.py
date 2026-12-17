
from coordinator_agent import plan_research
from research_agent import research
from analyzer_agent import analyze

question = "What benefits does our employee handbook give full-time staff?"

print("1. Generating research plan...")
plan = plan_research(question)
print("Source scope:", plan["source_scope"])

print("\n2. Retrieving evidence...")
research_result = research({
    **plan,
    "feedback": "",
    "revision_count": 0,
    "findings": []
})

findings = research_result["findings"]
print("Findings:", len(findings))

print("\n3. Analyzing evidence...")
state = {
    "question": question,
    "sub_questions": plan["sub_questions"],
    "findings": findings,
    "claims": [],
    "feedback": "",
}

result = analyze(state)

print("\nCLAIMS:", len(result["claims"]))

for claim in result["claims"]:
    print(f"\n{claim['claim_id']}: {claim['text']}")
    print("Evidence IDs:", claim["evidence_ids"])

print("\nERRORS:")
print(result["errors"])
