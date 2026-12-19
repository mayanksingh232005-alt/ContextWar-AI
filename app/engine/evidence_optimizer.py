
import re


class EvidenceOptimizer:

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

    def get_best_source(self, documents, extractor):

        corrections = []
        regular_records = []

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
                regular_records.append(item)

        # Explicit correction takes precedence
        if corrections:

            values = {item["value"] for item in corrections}

            if len(values) != 1:
                return None

            return corrections[-1]

        # Conflicting records cannot establish a fact
        if regular_records:

            values = {item["value"] for item in regular_records}

            if len(values) != 1:
                return None

            return regular_records[0]

        return None

    def select_evidence(
        self,
        policy,
        student_record,
        documents,
        decision
    ):

        if not policy:
            return []

        evidence = [policy["id"]]

        # Find authoritative CGPA evidence
        cgpa_source = self.get_best_source(
            documents,
            self.extract_cgpa
        )

        # Find authoritative backlog evidence
        backlog_source = self.get_best_source(
            documents,
            self.extract_backlogs
        )

        if decision == "insufficient_info":
            if cgpa_source:
                evidence.append(cgpa_source["id"])

            if backlog_source:
                evidence.append(backlog_source["id"])

        elif decision == "eligible":

            if cgpa_source:
                evidence.append(cgpa_source["id"])

            if backlog_source:
                evidence.append(backlog_source["id"])

        elif decision == "ineligible":

            # A proven CGPA disqualifier is sufficient
            if cgpa_source and cgpa_source["value"] < self._required_cgpa(policy):
                evidence.append(cgpa_source["id"])

            # Otherwise a proven active backlog is sufficient
            elif backlog_source and backlog_source["value"] > 0:
                evidence.append(backlog_source["id"])

        # Remove duplicate IDs while preserving order
        evidence = list(dict.fromkeys(evidence))

        return evidence[:5]

    def _required_cgpa(self, policy):

        match = re.search(
            r"CGPA\s+must\s+be\s+at\s+least\s+([0-9]+(?:\.[0-9]+)?)",
            policy["content"],
            re.IGNORECASE
        )

        if match:
            return float(match.group(1))

        return float("inf")
