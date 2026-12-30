
from app.agents.document_agent import DocumentAgent
from app.engine.conflict_resolver import ConflictResolver
from app.engine.eligibility import EligibilityEngine


agent = DocumentAgent()
resolver = ConflictResolver()
engine = EligibilityEngine()

documents = [
    {
        "id": "D1",
        "content": "Final policy: CGPA must be at least 7.0 and zero active backlogs"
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
        "content": "Correction: Student has 0 active backlogs"
    }
]

processed = agent.process_documents(documents)

resolved = resolver.resolve(processed)

decision = engine.evaluate(
    resolved["policy"],
    resolved["student_record"],
    processed
)

print("FINAL DECISION:", decision)
