from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

class ShoppingListCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str = Field(min_length=1)

class ShoppingListUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1)
    description: Optional[str] = Field(default=None, min_length=1)

class ShoppingListResponse(BaseModel):
    id: int
    title: str
    description: str
    user_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    items: Optional[List[dict]] = None

    model_config = ConfigDict(from_attributes=True)
