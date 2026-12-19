
import re


class EligibilityEngine:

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

        regular_values = []
        correction_values = []

        for doc in documents:

            value = extractor(doc["content"])

            if value is None:
                continue

            if doc["type"] == "correction":
                correction_values.append(value)
            elif doc["type"] == "student_record":
                regular_values.append(value)

        # Multiple corrections with different values
        if len(set(correction_values)) > 1:
            return None

        # An explicit correction overrides the earlier field value
        if correction_values:
            return correction_values[0]

        # Equal-authority conflicting records
        if len(set(regular_values)) > 1:
            return None

        if regular_values:
            return regular_values[0]

        return None

    def evaluate(self, policy, student_record, documents):

        if not policy:
            return "insufficient_info"

        required_cgpa = self.extract_required_cgpa(
            policy["content"]
        )

        if required_cgpa is None:
            return "insufficient_info"

        cgpa = self.resolve_fact(
            documents,
            self.extract_cgpa
        )

        backlogs = self.resolve_fact(
            documents,
            self.extract_backlogs
        )

        if cgpa is None or backlogs is None:
            return "insufficient_info"

        if cgpa < required_cgpa:
            return "ineligible"

        if backlogs != 0:
            return "ineligible"

        return "eligible"
