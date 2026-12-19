
from app.agents.document_agent import DocumentAgent
from app.engine.conflict_resolver import ConflictResolver
from app.engine.eligibility import EligibilityEngine

agent = DocumentAgent()
resolver = ConflictResolver()
engine = EligibilityEngine()


def run_test(name, documents, expected):

    processed = agent.process_documents(documents)

    resolved = resolver.resolve(processed)

    decision = engine.evaluate(
        resolved["policy"],
        resolved["student_record"],
        processed
    )

    status = "PASS" if decision == expected else "FAIL"

    print(f"\n{name}")
    print(f"Expected: {expected}")
    print(f"Actual:   {decision}")
    print(f"Status:   {status}")

    return status == "PASS"


tests = []

# TEST 1: Final policy overrides draft

tests.append(run_test(
    "TEST 1 - Final policy vs draft",
    [
        {"id": "D1", "content":
         "Final policy: CGPA must be at least 7.0 and zero active backlogs"},
        {"id": "D2", "content":
         "Draft policy: CGPA must be at least 7.5"},
        {"id": "D3", "content":
         "Student CGPA is 7.2"},
        {"id": "D5", "content":
         "Correction: Student has 0 active backlogs"}
    ],
    "eligible"
))


# TEST 2: Corrected CGPA is below requirement

tests.append(run_test(
    "TEST 2 - Corrected CGPA",
    [
        {"id": "D1", "content":
         "Final policy: CGPA must be at least 7.0 and zero active backlogs"},
        {"id": "D3", "content":
         "Student CGPA is 7.2"},
        {"id": "D4", "content":
         "Correction: Student CGPA is 6.8"},
        {"id": "D5", "content":
         "Student has 0 active backlogs"}
    ],
    "ineligible"
))


# TEST 3: Missing CGPA

tests.append(run_test(
    "TEST 3 - Missing CGPA",
    [
        {"id": "D1", "content":
         "Final policy: CGPA must be at least 7.0 and zero active backlogs"},
        {"id": "D5", "content":
         "Correction: Student has 0 active backlogs"}
    ],
    "insufficient_info"
))


# TEST 4: Conflicting student records

tests.append(run_test(
    "TEST 4 - Conflicting records",
    [
        {"id": "D1", "content":
         "Final policy: CGPA must be at least 7.0 and zero active backlogs"},
        {"id": "D3", "content":
         "Student CGPA is 7.2"},
        {"id": "D4", "content":
         "Student CGPA is 6.8"},
        {"id": "D5", "content":
         "Correction: Student has 0 active backlogs"}
    ],
    "insufficient_info"
))


# TEST 5: Active backlog

tests.append(run_test(
    "TEST 5 - Active backlog",
    [
        {"id": "D1", "content":
         "Final policy: CGPA must be at least 7.0 and zero active backlogs"},
        {"id": "D3", "content":
         "Student CGPA is 8.5"},
        {"id": "D5", "content":
         "Correction: Student has 1 active backlogs"}
    ],
    "ineligible"
))


print("\n" + "=" * 40)
print("TEST SUMMARY")
print(f"Passed: {sum(tests)}/{len(tests)}")
print(f"Failed: {len(tests) - sum(tests)}/{len(tests)}")
print("=" * 40)
