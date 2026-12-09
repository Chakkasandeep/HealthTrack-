from sqlalchemy.orm import Session

from backend.models import SymptomLog
from backend.schemas import SymptomCreate


def create_symptom(db: Session, symptom: SymptomCreate):

    db_symptom = SymptomLog(
        patient_id=symptom.patient_id,
        symptom_description=symptom.symptom_description,
        severity=symptom.severity
    )

    db.add(db_symptom)

    db.commit()

    db.refresh(db_symptom)

    return db_symptom


def get_patient_symptoms(db: Session, patient_id: str):

    return (
        db.query(SymptomLog)
        .filter(SymptomLog.patient_id == patient_id)
        .order_by(SymptomLog.timestamp.asc(), SymptomLog.id.asc())
        .all()
    )
def delete_symptom(db: Session, symptom_id: int):
    symptom = db.query(SymptomLog).filter(
        SymptomLog.id == symptom_id
    ).first()

    if symptom is None:
        return False

    db.delete(symptom)
    db.commit()
    return True