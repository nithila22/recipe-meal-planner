from typing import Optional

from pydantic import BaseModel, Field, ConfigDict

class SeedCreate(BaseModel):
    name: str = Field(min_length=1)
    description: str = Field(min_length=1)

    model_config = ConfigDict(from_attributes=True)

class SeedUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

class SeedResponse(BaseModel):
    id: int
    name: str
    description: str

    model_config = ConfigDict(from_attributes=True)

