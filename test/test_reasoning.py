
from app.agents.document_agent import DocumentAgent
from app.engine.reasoning import UnifiedReasoningEngine


agent = DocumentAgent()
engine = UnifiedReasoningEngine()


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

result = engine.evaluate(processed)

print("FINAL DECISION:", result["decision"])
print("FINAL EVIDENCE:", result["evidence"])
