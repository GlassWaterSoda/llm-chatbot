from pydantic import BaseModel, Field, field_validator


class ExplanationRequest(BaseModel):
    topic:str = Field(
        min_length=3,
        max_length=100,
        description="The topic submitted by the user to explain"
    )

    @field_validator("topic", mode="before")
    @classmethod
    def strip_topic(cls, value:object)->object:
        if isinstance(value, str):
            return value.strip()
        return value

class ExplanationResponse(BaseModel):
    reply:str