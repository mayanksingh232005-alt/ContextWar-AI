
import re


class UnifiedReasoningEngine:

    def extract_cgpa(self, text):

        match = re.search(
            r"\bCGPA\s*(?:is|:|=)\s*([0-9]+(?:\.[0-9]+)?)",
            text,
            re.IGNORECASE
        )

        return float(match.group(1)) if match else None

    def extract_backlogs(self, text):

        match = re.search(
            r"(?:has|have|with)\s+(zero|[0-9]+)\s+active backlogs",
            text,
            re.IGNORECASE
        )

        if not match:
            return None

        value = match.group(1).lower()

        return 0 if value == "zero" else int(value)

    def extract_required_cgpa(self, text):

        match = re.search(
            r"CGPA\s+must\s+be\s+at\s+least\s+([0-9]+(?:\.[0-9]+)?)",
            text,
            re.IGNORECASE
        )

        return float(match.group(1)) if match else None

    def resolve_fact(self, documents, extractor):

        regular = []
        corrections = []

        for doc in documents:

            value = extractor(doc["content"])

            if value is None:
                continue

            item = {
                "id": doc["id"],
                "value": value
            }

            if doc["type"] == "correction":
                corrections.append(item)

            elif doc["type"] == "student_record":
                regular.append(item)

        # Conflicting corrections
        if corrections:

            values = {x["value"] for x in corrections}

            if len(values) > 1:
                return None

            return corrections[-1]

        # Conflicting ordinary records
        if regular:

            values = {x["value"] for x in regular}

            if len(values) > 1:
                return None

            return regular[0]

        return None

    def evaluate(self, documents):

        policies = [
            doc for doc in documents
            if doc["type"] == "final_policy"
        ]

        if not policies:
            return {
                "decision": "insufficient_info",
                "evidence": []
            }

        # Select final policy
        policy = policies[-1]

        required_cgpa = self.extract_required_cgpa(
            policy["content"]
        )

        if required_cgpa is None:
            return {
                "decision": "insufficient_info",
                "evidence": [policy["id"]]
            }

        cgpa = self.resolve_fact(
            documents,
            self.extract_cgpa
        )

        backlogs = self.resolve_fact(
            documents,
            self.extract_backlogs
        )

        # Resolve both facts before deciding
        if cgpa is None or backlogs is None:

            evidence = [policy["id"]]

            if cgpa:
                evidence.append(cgpa["id"])

            if backlogs:
                evidence.append(backlogs["id"])

            return {
                "decision": "insufficient_info",
                "evidence": evidence[:5]
            }

        # CGPA is a sufficient disqualifying reason
        if cgpa["value"] < required_cgpa:

            return {
                "decision": "ineligible",
                "evidence": [
                    policy["id"],
                    cgpa["id"]
                ]
            }

        # Backlog is a sufficient disqualifying reason
        if backlogs["value"] > 0:

            return {
                "decision": "ineligible",
                "evidence": [
                    policy["id"],
                    backlogs["id"]
                ]
            }

        # Both conditions satisfied
        return {
            "decision": "eligible",
            "evidence": [
                policy["id"],
                cgpa["id"],
                backlogs["id"]
            ]
        }
