from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime

class FavoriteCreate(BaseModel):
    recipe_id: int
    title: str = Field(min_length=1)
    description: str = Field(min_length=1)
    tags: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

class FavoriteUpdate(BaseModel):
    recipe_id: Optional[int] = None
    title: Optional[str] = Field(default=None, min_length=1)
    description: Optional[str] = Field(default=None, min_length=1)
    tags: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

class FavoriteResponse(BaseModel):
    id: int
    recipe_id: int
    title: str
    description: str
    tags: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)
