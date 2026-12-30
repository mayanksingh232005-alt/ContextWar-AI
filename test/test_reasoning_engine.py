
from app.agents.document_agent import DocumentAgent
from app.engine.reasoning import UnifiedReasoningEngine


agent = DocumentAgent()
engine = UnifiedReasoningEngine()


def evaluate(documents):
    processed = agent.process_documents(documents)
    return engine.evaluate(processed)


# Test 1: Student is eligible
def test_eligible_student():
    result = evaluate([
        {"id": "D1", "content": "Final policy: CGPA must be at least 7.0 and students must have zero active backlogs."},
        {"id": "D2", "content": "Student academic record: CGPA is 8.2 and has zero active backlogs."}
    ])

    assert result["decision"] == "eligible"


# Test 2: CGPA below required limit
def test_ineligible_low_cgpa():
    result = evaluate([
        {"id": "D1", "content": "Final policy: CGPA must be at least 7.0 and students must have zero active backlogs."},
        {"id": "D2", "content": "Student academic record: CGPA is 6.2 and has zero active backlogs."}
    ])

    assert result["decision"] == "ineligible"


# Test 3: Student has active backlogs
def test_ineligible_active_backlogs():
    result = evaluate([
        {"id": "D1", "content": "Final policy: CGPA must be at least 7.0 and students must have zero active backlogs."},
        {"id": "D2", "content": "Student academic record: CGPA is 8.2 and has 2 active backlogs."}
    ])

    assert result["decision"] == "ineligible"


# Test 4: Backlog information is missing
def test_missing_backlog_information():
    result = evaluate([
        {"id": "D1", "content": "Final policy: CGPA must be at least 7.0 and students must have zero active backlogs."},
        {"id": "D2", "content": "Student academic record: CGPA is 8.2."}
    ])

    assert result["decision"] == "insufficient_info"


# Test 5: Student records conflict
def test_conflicting_student_records():
    result = evaluate([
        {"id": "D1", "content": "Final policy: CGPA must be at least 7.0 and students must have zero active backlogs."},
        {"id": "D2", "content": "Student academic record: CGPA is 8.2 and has zero active backlogs."},
        {"id": "D3", "content": "Student academic record: CGPA is 6.5 and has zero active backlogs."}
    ])

    assert result["decision"] == "insufficient_info"


# Test 6: Correction overrides old CGPA
def test_correction_priority():
    result = evaluate([
        {"id": "D1", "content": "Final policy: CGPA must be at least 7.0 and students must have zero active backlogs."},
        {"id": "D2", "content": "Student academic record: CGPA is 8.2 and has zero active backlogs."},
        {"id": "D3", "content": "Correction: Student CGPA is 6.5."}
    ])

    assert result["decision"] == "ineligible"
    assert "D3" in result["evidence"]
