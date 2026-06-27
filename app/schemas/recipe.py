from typing import List, Optional

from pydantic import BaseModel, Field, ConfigDict


class RecipeCreate(BaseModel):
    title: str = Field(min_length=1)
    description: Optional[str] = Field(default=None, min_length=1)
    cuisine: Optional[str] = Field(default=None, min_length=1)
    diet: Optional[str] = Field(default=None, min_length=1)
    preparation_time_minutes: int = Field(gt=0)
    ingredients: List[str] = Field(default_factory=list)
    steps: List[str] = Field(default_factory=list)


class RecipeUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1)
    description: Optional[str] = Field(default=None, min_length=1)
    cuisine: Optional[str] = Field(default=None, min_length=1)
    diet: Optional[str] = Field(default=None, min_length=1)
    preparation_time_minutes: Optional[int] = Field(default=None, gt=0)
    ingredients: Optional[List[str]] = None
    steps: Optional[List[str]] = None


class RecipeResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    cuisine: Optional[str]
    diet: Optional[str]
    preparation_time_minutes: int
    ingredients: List[str]
    steps: List[str]

    model_config = ConfigDict(from_attributes=True)


class RecipeRead(RecipeResponse):
    """Alias for response schema used in routes."""
    pass