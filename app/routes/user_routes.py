from fastapi import APIRouter, Depends, HTTPException, Query, Path
from sqlalchemy.orm import Session, selectinload
from sqlalchemy.exc import IntegrityError
from typing import Optional

from app.database import get_db
from app.models.users import User
from app.schemas.user import UserCreate, UserUpdate
from app.utils.auth import get_password_hash, get_current_user

user_router = APIRouter()

@user_router.get("/users", response_model=dict)
def list_users(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    email: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    """List users with optional email filter and pagination.
    Returns a JSON object ``{"items": [...], "total": <int>}``.
    """
    query = db.query(User)
    if email:
        query = query.filter(User.email.ilike(f"%{email}%"))
    total = query.count()
    users = (
        query.offset(offset)
        .limit(limit)
          # example relationship, safe even if none
        .all()
    )
    return {"items": users, "total": total}

@user_router.get("/users/{user_id}", response_model=UserCreate)
def get_user(
    user_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    """Retrieve a single user by ID."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Not found")
    return user

@user_router.post("/users", response_model=UserCreate, status_code=201)
def create_user(
    user_in: UserCreate,
    db: Session = Depends(get_db),
):
    """Create a new user account. Password is hashed before storage."""
    hashed_password = get_password_hash(user_in.password)
    new_user = User(
        username=user_in.username,
        email=user_in.email,
        full_name=user_in.full_name,
        hashed_password=hashed_password,
    )
    db.add(new_user)
    try:
        db.commit()
        db.refresh(new_user)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="User with this email or username already exists")
    return new_user

@user_router.put("/users/{user_id}", response_model=UserCreate)
def update_user(
    user_in: UserUpdate,
    user_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    """Update an existing user's information."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Not found")
    update_data = user_in.dict(exclude_unset=True)
    if "password" in update_data:
        update_data["hashed_password"] = get_password_hash(update_data.pop("password"))
    for field, value in update_data.items():
        setattr(user, field, value)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@user_router.delete("/users/{user_id}", status_code=204)
def delete_user(
    user_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    """Delete a user account."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(user)
    db.commit()
    return None
