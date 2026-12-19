
from datetime import datetime


class ConflictResolver:

    def resolve_policy(self, documents):

        policies = [
            doc for doc in documents
            if doc["type"] in ["final_policy", "draft_policy"]
        ]

        final_policies = [
            doc for doc in policies
            if doc["type"] == "final_policy"
        ]

        if final_policies:
            return final_policies[-1]

        if policies:
            return None

        return None

    def resolve_student_records(self, documents):

        records = [
            doc for doc in documents
            if doc["type"] in ["student_record", "correction"]
        ]

        corrections = [
            doc for doc in records
            if doc["type"] == "correction"
        ]

        if corrections:
            return corrections[-1]

        if records:
            return records[-1]

        return None

    def resolve(self, documents):

        policy = self.resolve_policy(documents)

        student_record = self.resolve_student_records(
            documents
        )

        return {
            "policy": policy,
            "student_record": student_record
        }
