
from app.agents.document_agent import DocumentAgent
from app.engine.conflict_resolver import ConflictResolver
from app.engine.eligibility import EligibilityEngine
from app.engine.evidence_optimizer import EvidenceOptimizer


agent = DocumentAgent()
resolver = ConflictResolver()
engine = EligibilityEngine()
optimizer = EvidenceOptimizer()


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
        "id": "D4",
        "content": "Correction: Student CGPA is 6.8"
    },
    {
        "id": "D5",
        "content": "Correction: Student has 0 active backlogs"
    },
    {
        "id": "D6",
        "content": "Student participated in a coding competition"
    }
]


processed = agent.process_documents(documents)

resolved = resolver.resolve(processed)

decision = engine.evaluate(
    resolved["policy"],
    resolved["student_record"],
    processed
)

evidence = optimizer.select_evidence(
    resolved["policy"],
    resolved["student_record"],
    processed,
    decision
)


print("DECISION:", decision)
print("EVIDENCE:", evidence)
