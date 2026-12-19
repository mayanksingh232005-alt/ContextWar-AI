
from app.agents.document_agent import DocumentAgent
from app.engine.conflict_resolver import ConflictResolver
from app.engine.eligibility import EligibilityEngine

agent = DocumentAgent()
resolver = ConflictResolver()
engine = EligibilityEngine()

documents = [
    {"id": "D1", "content": "Final policy: CGPA must be at least 7.0 and zero active backlogs"},
    {"id": "D2", "content": "Draft policy: CGPA must be at least 7.5"},
    {"id": "D3", "content": "Student CGPA is 7.2"},
    {"id": "D5", "content": "Correction: Student has 0 active backlogs"}
]

processed = agent.process_documents(documents)

print("\n--- DOCUMENT CLASSIFICATION ---")

for doc in processed:
    print(doc["id"], ":", doc["type"])

resolved = resolver.resolve(processed)

print("\n--- RESOLVED DOCUMENTS ---")
print("Policy:", resolved["policy"]["id"] if resolved["policy"] else None)
print("Student:", resolved["student_record"]["id"] if resolved["student_record"] else None)

policy_text = resolved["policy"]["content"]

print("\n--- CGPA EXTRACTION ---")
print(engine.extract_number(
    policy_text,
    r"CGPA\s*(?:must be|should be|at least|>=|greater than or equal to)\s*([0-9]+(?:\.[0-9]+)?)"
))

print("\n--- STUDENT CGPA ---")

for doc in processed:
    if doc["type"] == "student_record":
        print(engine.extract_number(
            doc["content"],
            r"CGPA\s*(?:is|:|=)\s*([0-9]+(?:\.[0-9]+)?)"
        ))

print("\n--- FINAL DECISION ---")

print(engine.evaluate(
    resolved["policy"],
    resolved["student_record"],
    processed
))
