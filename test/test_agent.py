
from app.agents.document_agent import DocumentAgent

agent = DocumentAgent()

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

results = agent.process_documents(documents)

for doc in results:
    print(doc["id"], "->", doc["type"])
