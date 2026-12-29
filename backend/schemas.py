from pydantic import BaseModel, Field, field_validator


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


class Brief(BaseModel):
    confirmed: list[Item] = []
    unclear: list[Item] = []
    missing: list[Item] = []
    questions: list[str] = []
