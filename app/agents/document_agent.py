
import re
from typing import Any


class DocumentAgent:

    def extract_document(self, document: dict[str, Any]):

        doc_id = str(
            document.get("id")
            or document.get("document_id")
            or ""
        ).strip()

        content = str(
            document.get("content")
            or document.get("text")
            or document.get("body")
            or ""
        ).strip()

        if not doc_id:
            raise ValueError("Document ID is missing")

        if not content:
            raise ValueError(
                f"Document content missing: {doc_id}"
            )

        return {
            "id": doc_id,
            "content": content,
            "type": self.classify_document(content),
            "original": document
        }

    def classify_document(self, content: str):

        text = content.lower()

        # Official corrections
        if any(word in text for word in [
            "correction",
            "corrected record",
            "amended record",
            "supersedes record",
            "record updated"
        ]):
            return "correction"

        # Draft policies
        if any(word in text for word in [
            "draft policy",
            "proposed policy",
            "tentative policy",
            "subject to approval"
        ]):
            return "draft_policy"

        # Final policies
        if any(word in text for word in [
            "final policy",
            "official policy",
            "approved policy",
            "effective policy"
        ]):
            return "final_policy"

        # Student records
        if any(word in text for word in [
            "student cgpa",
            "student record",
            "academic record",
            "active backlogs",
            "student details"
        ]):
            return "student_record"

        return "unknown"

    def process_documents(self, documents):

        processed = []

        for document in documents:
            try:
                processed.append(
                    self.extract_document(document)
                )
            except ValueError:
                continue

        return processed
