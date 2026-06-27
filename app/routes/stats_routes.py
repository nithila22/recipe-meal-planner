from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import time

from app.database import get_db
from app.models.users import User
from app.models.ingredients import Ingredient
from app.models.recipe_ingredients import RecipeIngredient
from app.models.meal_plan_items import MealPlanItems
from app.models.shopping_list_items import ShoppingListItem

# Optional import of the Recipe model – it may not exist in every project
try:
    from app.models.recipe import Recipe  # noqa: F401
except Exception:
    Recipe = None

stats_router = APIRouter()

# Simple in‑memory cache for the summary endpoint (60‑second TTL)
_stats_cache: dict | None = None
_stats_cache_timestamp: float = 0.0

@stats_router.get("/stats/summary")
def get_stats_summary(db: Session = Depends(get_db)):
    """Return aggregate counts and key metrics for the dashboard.

    The result is cached for 60 seconds to reduce database load.
    """
    global _stats_cache, _stats_cache_timestamp

    # Return cached result if it is still fresh
    if _stats_cache is not None and (time.time() - _stats_cache_timestamp) < 60:
        return _stats_cache

    # Compute counts safely – any missing table will raise an exception which
    # we surface as a 500 error (this should never happen in a correctly wired app).
    total_users = db.query(User).count()
    total_ingredients = db.query(Ingredient).count()
    total_recipe_ingredients = db.query(RecipeIngredient).count()
    total_meal_plan_items = db.query(MealPlanItems).count()
    total_shopping_list_items = db.query(ShoppingListItem).count()

    total_recipes = None
    if Recipe is not None:
        total_recipes = db.query(Recipe).count()

    # Build the response payload – at least four numeric fields are required.
    summary = {
        "total_users": total_users,
        "total_ingredients": total_ingredients,
        "total_recipes": total_recipes,
        "total_recipe_ingredients": total_recipe_ingredients,
        "total_meal_plan_items": total_meal_plan_items,
        "total_shopping_list_items": total_shopping_list_items,
    }

    # Update cache
    _stats_cache = summary
    _stats_cache_timestamp = time.time()
    return summary
