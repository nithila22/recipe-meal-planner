from fastapi import FastAPI

# Router imports
from app.routes.stats_routes import stats_router
from app.routes.user_routes import user_router
from app.routes.recipe_routes import recipe_router
from app.routes.meal_plan_routes import meal_plan_router
from app.routes.favorite_routes import favorite_router
from app.routes.seed_routes import seed_router
from app.routes.shopping_list_routes import shopping_list_router

# Model imports
from app.models.ingredients import *  # noqa: F401
from app.models.recipe_ingredients import *  # noqa: F401
from app.models.users import *  # noqa: F401
from app.models.meal_plan_items import *  # noqa: F401
from app.models.shopping_list_items import *  # noqa: F401
from app.models.meal_plans import *  # noqa: F401
from app.models.recipes import *  # noqa: F401
from app.models.favorites import *  # noqa: F401
from app.models.shopping_lists import *  # noqa: F401

from app.database import Base, engine

app = FastAPI()

# Create tables
Base.metadata.create_all(bind=engine)

# Register routers
app.include_router(stats_router)
app.include_router(user_router)
app.include_router(recipe_router)
app.include_router(meal_plan_router)
app.include_router(favorite_router)
app.include_router(seed_router)
app.include_router(shopping_list_router)

# CORS (required for frontend access)
from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health endpoint (required for deployment health checks)
@app.get("/health")
def health():
    return {"status": "ok"}
