from pydantic import BaseModel,Field
from typing import Optional

class PetBase(BaseModel):
    name: str = Field(..., min_length=2, description="Pet name must be at least 2 characters")
    type: str = Field(..., min_length=3, description="Pet type must be valid (dog, cat, etc.)")
    age: int = Field(..., gt=0, description="Age must be greater than 0")
    price: float = Field(..., ge=0, description="Price must be zero or positive")
    available: bool = True

class PetCreate(PetBase):
    pass

class PetResponse(PetBase):
   id:int

class PetUpdate(PetBase):
    name:Optional[str]=Field(None,min_length=2)
    type:Optional[str]=Field(None,min_length=3)
    age:Optional[int]=Field(None,gt=0)
    price:Optional[float]=Field(None,ge=0)
    available:Optional[bool]=None