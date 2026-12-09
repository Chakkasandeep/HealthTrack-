from datetime import datetime, timezone

from sqlalchemy import Column, Integer, String, DateTime

from backend.database import Base


class SymptomLog(Base):

    __tablename__ = "symptom_logs"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(String, nullable=False, index=True)

    symptom_description = Column(String, nullable=False)

    severity = Column(Integer, nullable=False)

    timestamp = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )