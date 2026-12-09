from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


class SymptomCreate(BaseModel):

    patient_id: str = Field(min_length=1, max_length=50)

    symptom_description: str = Field(
        min_length=1,
        max_length=500
    )

    severity: int = Field(ge=1, le=10)


class SymptomResponse(BaseModel):

    id: int

    patient_id: str

    symptom_description: str

    severity: int

    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)