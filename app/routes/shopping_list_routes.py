from fastapi import APIRouter, Depends, HTTPException, Query, Path
from sqlalchemy.orm import Session, selectinload
from typing import Optional

from pydantic import BaseModel, Field, EmailStr

from app.database import get_db
from app.models.shopping_list import ShoppingList  # noqa: F401
from app.schemas.shopping_list import ShoppingListCreate, ShoppingListUpdate

# ---------------------------------------------------------------------------
# Auth‑related schemas (defined inline as required by the contract)
# ---------------------------------------------------------------------------
class LoginRequest(BaseModel):
    username: str = Field(min_length=1)
    password: str = Field(
        min_length=8,
        pattern=r"^.+$",
    )

class RegisterRequest(BaseModel):
    username: str = Field(min_length=1)
    email: EmailStr
    password: str = Field(
        min_length=8,
        pattern=r"^.+$",
    )
    full_name: Optional[str] = None

class Token(BaseModel):
    access_token: str
    token_type: str

# ---------------------------------------------------------------------------
# Router definition
# ---------------------------------------------------------------------------
shopping_list_router = APIRouter()

# ---------------------------------------------------------------------------
# List shopping lists (public, pagination, optional filters)
# ---------------------------------------------------------------------------
@shopping_list_router.get("/shopping_lists")
def list_shopping_lists(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    user_id: Optional[int] = Query(None),
    meal_plan_id: Optional[int] = Query(None),
    db: Session = Depends(get_db),
):
    query = db.query(ShoppingList)
    if user_id is not None:
        query = query.filter(ShoppingList.user_id == user_id)
    if meal_plan_id is not None:
        query = query.filter(ShoppingList.meal_plan_id == meal_plan_id)
    total = query.count()
    items = (
        query
        .offset(offset)
        .limit(limit)
        .all()
    )
    return {"items": items, "total": total}

# ---------------------------------------------------------------------------
# Get a specific shopping list
# ---------------------------------------------------------------------------
@shopping_list_router.get("/shopping_lists/{shopping_list_id}")
def get_shopping_list(
    shopping_list_id: int = Path(...),
    db: Session = Depends(get_db),
):
    shopping_list = (
        db.query(ShoppingList)
        .filter(ShoppingList.id == shopping_list_id)
        .first()
    )
    if not shopping_list:
        raise HTTPException(status_code=404, detail="Not found")
    return shopping_list

# ---------------------------------------------------------------------------
# Create a new shopping list
# ---------------------------------------------------------------------------
@shopping_list_router.post("/shopping_lists", status_code=201)
def create_shopping_list(
    payload: ShoppingListCreate,
    db: Session = Depends(get_db),
):
    new_list = ShoppingList(
        title=payload.title,
        description=payload.description,
        user_id=payload.user_id,
        meal_plan_id=payload.meal_plan_id,
    )
    db.add(new_list)
    db.commit()
    db.refresh(new_list)
    return new_list

# ---------------------------------------------------------------------------
# Update an existing shopping list
# ---------------------------------------------------------------------------
@shopping_list_router.put("/shopping_lists/{shopping_list_id}")
def update_shopping_list(
    payload: ShoppingListUpdate,
    shopping_list_id: int = Path(...),
    db: Session = Depends(get_db),
):
    shopping_list = (
        db.query(ShoppingList)
        .filter(ShoppingList.id == shopping_list_id)
        .first()
    )
    if not shopping_list:
        raise HTTPException(status_code=404, detail="Not found")
    if payload.title is not None:
        shopping_list.title = payload.title
    if payload.description is not None:
        shopping_list.description = payload.description
    db.commit()
    db.refresh(shopping_list)
    return shopping_list

# ---------------------------------------------------------------------------
# Delete a shopping list
# ---------------------------------------------------------------------------
@shopping_list_router.delete("/shopping_lists/{shopping_list_id}", status_code=204)
def delete_shopping_list(
    shopping_list_id: int = Path(...),
    db: Session = Depends(get_db),
):
    shopping_list = (
        db.query(ShoppingList)
        .filter(ShoppingList.id == shopping_list_id)
        .first()
    )
    if not shopping_list:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(shopping_list)
    db.commit()
    return
