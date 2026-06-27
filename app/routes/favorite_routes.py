from fastapi import APIRouter, Depends, HTTPException, Query, Path, Response, status
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

from app.database import get_db
from app.utils.auth import get_current_user
# Import the Favorite model – assume it exists in the models package
from app.models.favorite import Favorite  # noqa: F401
# Import shared Pydantic schemas for favorites
from app.schemas.favorite import FavoriteCreate, FavoriteUpdate, FavoriteResponse

favorite_router = APIRouter()

@favorite_router.get("/favorites", response_model=dict)
def list_favorites(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    """List a user's favorite recipes with pagination."""
    base_query = db.query(Favorite).filter(Favorite.user_id == current_user.id)
    total = base_query.count()
    items = (
        base_query
        .offset(offset)
        .limit(limit)
        .all()
    )
    return {"items": items, "total": total}

@favorite_router.get("/favorites/{favorite_id}", response_model=FavoriteResponse)
def get_favorite(
    favorite_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    """Retrieve a specific favorite entry."""
    fav = (
        db.query(Favorite)
        .filter(Favorite.id == favorite_id, Favorite.user_id == current_user.id)
        .first()
    )
    if not fav:
        raise HTTPException(status_code=404, detail="Not found")
    return fav

@favorite_router.post("/favorites", response_model=FavoriteResponse, status_code=status.HTTP_201_CREATED)
def create_favorite(
    fav_in: FavoriteCreate,
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    """Add a recipe to the user's favorites."""
    new_fav = Favorite(
        user_id=current_user.id,
        recipe_id=fav_in.recipe_id,
        tags=fav_in.tags,
    )
    db.add(new_fav)
    db.commit()
    db.refresh(new_fav)
    return new_fav

@favorite_router.put("/favorites/{favorite_id}", response_model=FavoriteResponse)
def update_favorite(
    fav_in: FavoriteUpdate,
    favorite_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    """Update a favorite entry (e.g., add tags)."""
    fav = (
        db.query(Favorite)
        .filter(Favorite.id == favorite_id, Favorite.user_id == current_user.id)
        .first()
    )
    if not fav:
        raise HTTPException(status_code=404, detail="Not found")
    if fav_in.tags is not None:
        fav.tags = fav_in.tags
    db.commit()
    db.refresh(fav)
    return fav

@favorite_router.delete("/favorites/{favorite_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_favorite(
    favorite_id: int = Path(..., ge=1),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    """Remove a favorite from the user's list."""
    fav = (
        db.query(Favorite)
        .filter(Favorite.id == favorite_id, Favorite.user_id == current_user.id)
        .first()
    )
    if not fav:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(fav)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
