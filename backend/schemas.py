from typing import Literal

from pydantic import BaseModel, Field, field_validator

Category = Literal["deliverable", "feature", "constraint", "date", "responsibility", "other"]


class AnalyseRequest(BaseModel):
    request: str = Field(..., max_length=5000)

    @field_validator("request")
    @classmethod
    def not_blank(cls, value: str) -> str:
        value = value.strip()
        if len(value) < 5:
            raise ValueError("Please describe the project in at least 5 characters.")
        return value


class Item(BaseModel):
    title: str
    detail: str
    quote: str = ""
    category: Category = "other"

    @field_validator("category", mode="before")
    @classmethod
    def known_category(cls, value):
        value = str(value or "").strip().lower()
        return value if value in Category.__args__ else "other"


class Brief(BaseModel):
    confirmed: list[Item] = []
    unclear: list[Item] = []
    missing: list[Item] = []
    questions: list[str] = []
    brief: str = ""
    checklist: list[str] = []
