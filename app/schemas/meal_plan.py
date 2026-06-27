from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import date

class MealPlanCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str = Field(min_length=1)
    start_date: Optional[date] = None
    end_date: Optional[date] = None

class MealPlanUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1)
    description: Optional[str] = Field(default=None, min_length=1)
    start_date: Optional[date] = None
    end_date: Optional[date] = None

class MealPlanResponse(BaseModel):
    id: int
    title: str
    description: str
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    user_id: int

    model_config = ConfigDict(from_attributes=True)

# Alias for read schema
class MealPlanRead(MealPlanResponse):
    """Schema used for reading meal plans; identical to MealPlanResponse."""
    pass

# Auth related schemas (included here as required)