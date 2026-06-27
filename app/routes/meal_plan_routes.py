from fastapi import APIRouter, Depends, HTTPException, Query, Path, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.meal_plan import MealPlan
from app.schemas.meal_plan import MealPlanCreate, MealPlanUpdate, MealPlanRead

meal_plan_router = APIRouter()

@meal_plan_router.post(
    "/meal_plans",
    response_model=MealPlanRead,
    status_code=status.HTTP_201_CREATED,
)
def create_meal_plan(
    meal_plan_in: MealPlanCreate,
    db: Session = Depends(get_db),
):
    meal_plan = MealPlan(**meal_plan_in.dict())
    db.add(meal_plan)
    db.commit()
    db.refresh(meal_plan)
    return meal_plan

@meal_plan_router.get(
    "/meal_plans",
    response_model=List[MealPlanRead],
)
def list_meal_plans(
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
):
    return db.query(MealPlan).offset(offset).limit(limit).all()

@meal_plan_router.get(
    "/meal_plans/{meal_plan_id}",
    response_model=MealPlanRead,
)
def get_meal_plan(
    meal_plan_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
):
    meal_plan = db.query(MealPlan).filter(MealPlan.id == meal_plan_id).first()
    if not meal_plan:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Meal plan not found")
    return meal_plan

@meal_plan_router.put(
    "/meal_plans/{meal_plan_id}",
    response_model=MealPlanRead,
)
def update_meal_plan(
    meal_plan_in: MealPlanUpdate,
    meal_plan_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
):
    meal_plan = db.query(MealPlan).filter(MealPlan.id == meal_plan_id).first()
    if not meal_plan:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Meal plan not found")
    for field, value in meal_plan_in.dict(exclude_unset=True).items():
        setattr(meal_plan, field, value)
    db.commit()
    db.refresh(meal_plan)
    return meal_plan

@meal_plan_router.delete(
    "/meal_plans/{meal_plan_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_meal_plan(
    meal_plan_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
):
    meal_plan = db.query(MealPlan).filter(MealPlan.id == meal_plan_id).first()
    if not meal_plan:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Meal plan not found")
    db.delete(meal_plan)
    db.commit()
    return None
