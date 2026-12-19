
from app.agents.document_agent import DocumentAgent
from app.engine.conflict_resolver import ConflictResolver

agent = DocumentAgent()
resolver = ConflictResolver()

documents = [
    {
        "id": "D1",
        "content": "Final policy: CGPA must be at least 7.0"
    },
    {
        "id": "D2",
        "content": "Draft policy: CGPA must be at least 7.5"
    },
    {
        "id": "D3",
        "content": "Student CGPA is 7.2"
    },
    {
        "id": "D5",
        "content": "Correction: Student has zero active backlogs"
    }
]

processed = agent.process_documents(documents)

result = resolver.resolve(processed)

print("\nSELECTED POLICY:")
print(result["policy"]["id"])

print("\nSELECTED STUDENT RECORD:")
print(result["student_record"]["id"])
