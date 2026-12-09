from typing import List
from fastapi import APIRouter, Depends, HTTPException
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.schemas import SymptomCreate, SymptomResponse
from backend import crud


router = APIRouter(tags=["Symptoms"])


@router.post("/symptoms", response_model=SymptomResponse)
def add_symptom(
    symptom: SymptomCreate,
    db: Session = Depends(get_db)
):

    return crud.create_symptom(db, symptom)


@router.get(
    "/patients/{patient_id}/symptoms",
    response_model=List[SymptomResponse]
)
def get_symptoms(
    patient_id: str,
    db: Session = Depends(get_db)
):

    return crud.get_patient_symptoms(db, patient_id)
@router.delete("/symptoms/{symptom_id}")
def delete_symptom(symptom_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_symptom(db, symptom_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Symptom record not found"
        )

    return {"message": "Symptom deleted successfully"}