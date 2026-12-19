
import re


class UnifiedReasoningEngine:

    def extract_cgpa(self, text):
        patterns = [
            r"\bCGPA\s*(?:is|:|=)\s*([0-9]+(?:\.[0-9]+)?)",
            r"\bCGPA\s+of\s+([0-9]+(?:\.[0-9]+)?)"
        ]

        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                value = float(match.group(1))
                if 0 <= value <= 10:
                    return value

        return None

    def extract_backlogs(self, text):
        patterns = [
            r"(?:has|have|with)\s+(zero|[0-9]+)\s+active backlogs",
            r"active backlogs\s*(?:are|:|=)\s*(zero|[0-9]+)"
        ]

        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)

            if match:
                value = match.group(1).lower()
                return 0 if value == "zero" else int(value)

        return None

    def extract_required_cgpa(self, text):
        patterns = [
            r"CGPA\s+must\s+be\s+at\s+least\s+([0-9]+(?:\.[0-9]+)?)",
            r"CGPA\s+of\s+at\s+least\s+([0-9]+(?:\.[0-9]+)?)",
            r"minimum\s+CGPA\s*(?:of|is|:)?\s*([0-9]+(?:\.[0-9]+)?)"
        ]

        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)

            if match:
                value = float(match.group(1))
                if 0 <= value <= 10:
                    return value

        return None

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

        if corrections:
            values = {x["value"] for x in corrections}

            if len(values) > 1:
                return None

            return corrections[-1]

        if regular:
            values = {x["value"] for x in regular}

            if len(values) > 1:
                return None

            return regular[0]

        return None

    def build_result(self, decision, evidence):
        unique_evidence = list(dict.fromkeys(evidence))

        return {
            "decision": decision,
            "evidence": unique_evidence[:5]
        }

    def evaluate(self, documents):

        policies = [
            doc for doc in documents
            if doc["type"] == "final_policy"
        ]

        if not policies:
            return self.build_result(
                "insufficient_info", []
            )

        policy = policies[-1]

        required_cgpa = self.extract_required_cgpa(
            policy["content"]
        )

        if required_cgpa is None:
            return self.build_result(
                "insufficient_info", [policy["id"]]
            )

        cgpa = self.resolve_fact(
            documents, self.extract_cgpa
        )

        backlogs = self.resolve_fact(
            documents, self.extract_backlogs
        )

        if cgpa is None or backlogs is None:

            evidence = [policy["id"]]

            if cgpa is not None:
                evidence.append(cgpa["id"])

            if backlogs is not None:
                evidence.append(backlogs["id"])

            return self.build_result(
                "insufficient_info", evidence
            )

        if cgpa["value"] < required_cgpa:
            return self.build_result(
                "ineligible",
                [policy["id"], cgpa["id"]]
            )

        if backlogs["value"] > 0:
            return self.build_result(
                "ineligible",
                [policy["id"], backlogs["id"]]
            )

        return self.build_result(
            "eligible",
            [policy["id"], cgpa["id"], backlogs["id"]]
        )
