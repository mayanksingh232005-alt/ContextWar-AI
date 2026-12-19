
from typing import Any, Literal
from pydantic import BaseModel, Field, field_validator


class ContextWarRequest(BaseModel):
    case_id: str
    question: str
    documents: list[dict[str, Any]]


class ContextWarResponse(BaseModel):
    decision: Literal[
        "eligible",
        "ineligible",
        "insufficient_info"
    ]

    evidence: list[str] = Field(
        min_length=1,
        max_length=5
    )

    @field_validator("evidence")
    @classmethod
    def validate_evidence(cls, value):

        if len(value) != len(set(value)):
            raise ValueError("Duplicate evidence IDs")

        if any(not item.strip() for item in value):
            raise ValueError("Evidence IDs cannot be empty")

        return value

