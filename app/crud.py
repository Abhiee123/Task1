from sqlalchemy.orm import Session
from app.db.models import Pet
from app.schemas import PetCreate,PetUpdate
from app.logging import setup_logger

logger=setup_logger(name="crud")
logger.info("CRUD operations module initialized.")


def get_all_pets(db: Session):
    logger.info("Fetched all pets from the database.")
    return db.query(Pet).all()


def get_pet_by_id(db: Session, pet_id: int):
    logger.info(f"Fetching pet with ID: {pet_id}")
    return db.query(Pet).filter(Pet.id == pet_id).first()#return first matching row or None


def create_pet(db: Session, pet: PetCreate):
    logger.info(f"Creating a new pet with name: {pet.name}, type: {pet.type}")
    new_pet = Pet(**pet.model_dump())
    db.add(new_pet) ## Add new object to the session not yet saved 
    db.commit() ## commit transaction to persist changes
    db.refresh(new_pet) ## refresh instance with db state (e.g., auto-generated ID)
    return new_pet


def update_pet(db: Session, pet_id: int, pet: PetCreate):
    logger.info(f"Updating pet with ID: {pet_id}")
    db_pet = get_pet_by_id(db, pet_id) ## Fetch existing pet
    if not db_pet: ## If pet does not exist, return None
        return None

    for key, value in pet.model_dump().items(): ## Loop over all fields sent in request
        setattr(db_pet, key, value) ## setattr updates each column on ORM object

    db.commit() ## commit changes
    db.refresh(db_pet) ## refresh object with latest db state
    return db_pet


def patch_pet(db: Session, pet_id: int, pet_data: dict):
    logger.info(f"Patching pet with ID: {pet_id}")
    db_pet = get_pet_by_id(db, pet_id) ## Fetch existing pet
    if not db_pet:
        return None

    for key, value in pet_data.items(): ## Update only fields that are NOT None
        if value is not None:
            setattr(db_pet, key, value)
 
    db.commit() ## Save partial updates
    db.refresh(db_pet)  ## Refresh from DB
    return db_pet


def delete_pet(db: Session, pet_id: int):
    logger.info(f"Deleting pet with ID: {pet_id}")
    pet = get_pet_by_id(db, pet_id) ## Fetch pet from DB
    if pet:
        db.delete(pet) ## Mark object for deletion
        db.commit() ##Commit transaction
    return pet
