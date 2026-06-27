from fastapi import APIRouter, Depends, HTTPException, Query, Path, status
from sqlalchemy.orm import Session, selectinload
from sqlalchemy import func
from app.database import get_db
from app.models.recipe import Recipe
from app.schemas.recipe import RecipeCreate, RecipeUpdate, RecipeRead
from app.utils.auth import get_current_user, oauth2_scheme

recipe_router = APIRouter()

@recipe_router.get("/recipes", response_model=dict)
def list_recipes(
    title: str | None = Query(None),
    cuisine: str | None = Query(None),
    diet: str | None = Query(None),
    max_preparation_time: int | None = Query(None, ge=0),
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
):
    query = db.query(Recipe)
    if title:
        query = query.filter(Recipe.title.ilike(f"%{title}%"))
    if cuisine:
        query = query.filter(Recipe.cuisine.ilike(f"%{cuisine}%"))
    if diet:
        query = query.filter(Recipe.diet.ilike(f"%{diet}%"))
    if max_preparation_time is not None:
        query = query.filter(Recipe.preparation_time_minutes <= max_preparation_time)

    total = query.with_entities(func.count(Recipe.id)).scalar()
    items = (
        query
        .offset(offset)
        .limit(limit)
        .all()
    )
    return {"items": [RecipeRead.from_orm(r) for r in items], "total": total}

@recipe_router.get("/recipes/{recipe_id}", response_model=RecipeRead)
def get_recipe(
    recipe_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
):
    recipe = (
        db.query(Recipe)
        
        .filter(Recipe.id == recipe_id)
        .first()
    )
    if not recipe:
        raise HTTPException(status_code=404, detail="Not found")
    return RecipeRead.from_orm(recipe)

@recipe_router.post("/recipes", response_model=RecipeRead, status_code=status.HTTP_201_CREATED)
def create_recipe(
    recipe_in: RecipeCreate,
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    recipe = Recipe(**recipe_in.model_dump())
    db.add(recipe)
    db.commit()
    db.refresh(recipe)
    return RecipeRead.from_orm(recipe)

@recipe_router.put("/recipes/{recipe_id}", response_model=RecipeRead)
def update_recipe(
    recipe_in: RecipeUpdate,
    recipe_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Not found")
    for field, value in recipe_in.model_dump(exclude_unset=True).items():
        setattr(recipe, field, value)
    db.commit()
    db.refresh(recipe)
    return RecipeRead.from_orm(recipe)

@recipe_router.delete("/recipes/{recipe_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_recipe(
    recipe_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user),
):
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(recipe)
    db.commit()
    return
