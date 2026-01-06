from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List ## Used for response_model typing (List[PetResponse])


from app.db.database import get_db
from app.schemas import PetCreate, PetResponse, PetUpdate
from app import crud

router = APIRouter()

@router.get("/")
def home():
    return{
        "message":"Welcome to the Pet Store API! Visit /docs for API documentation.",
        "task":"Task 1",
        "status":"Running Successfully"

    }
@router.get("/pets", response_model=List[PetResponse])
def get_pets(db: Session = Depends(get_db)):
    return crud.get_all_pets(db)

@router.get("/pets/{pet_id}", response_model=PetResponse)
def get_pet(pet_id: int, db: Session = Depends(get_db)):
    pet = crud.get_pet_by_id(db, pet_id)
    if not pet:
        raise HTTPException(status_code=404, detail="Pet not found")
    return pet

@router.post("/pets", response_model=PetResponse)
def create_pet(pet: PetCreate, db: Session = Depends(get_db)):
    return crud.create_pet(db, pet)

@router.put("/pets/{pet_id}", response_model=PetResponse)
def update_pet(pet_id: int, pet: PetCreate, db: Session = Depends(get_db)):
    updated_pet = crud.update_pet(db, pet_id, pet)
    if not updated_pet:
        raise HTTPException(status_code=404, detail="Pet not found")
    return updated_pet

@router.patch("/pets/{pet_id}", response_model=PetResponse)
def patch_pet(pet_id: int, pet: PetUpdate, db: Session = Depends(get_db)):
    updated_pet = crud.patch_pet(db, pet_id, pet.model_dump())
    if not updated_pet:
        raise HTTPException(status_code=404, detail="Pet not found")
    return updated_pet


@router.delete("/pets/{pet_id}")
def delete_pet(pet_id: int, db: Session = Depends(get_db)):
    pet = crud.delete_pet(db, pet_id)
    if not pet:
        raise HTTPException(status_code=404, detail="Pet not found")
    return {"message": "Pet deleted successfully"}
