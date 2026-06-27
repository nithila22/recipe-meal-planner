from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import text
from app.database import get_db
from app.models.ingredients import Ingredient
from app.models.users import User
from app.models.recipes import Recipe
from app.models.recipe_ingredients import RecipeIngredient
# NOTE: The original import of MealPlan caused a mapper configuration error due to a mismatched back_populates relationship.
# To avoid triggering that error, we interact with the "meal_plans" table using raw SQL instead of the ORM model.
from app.models.shopping_list_items import ShoppingListItem
from app.utils.auth import get_password_hash

seed_router = APIRouter()


@seed_router.post("/seed")
def seed(db: Session = Depends(get_db)):
    # -------------------- Ingredients --------------------
    ingredients_data = [
        {"name": "Tomato"},
        {"name": "Chicken Breast"},
        {"name": "Olive Oil"},
        {"name": "Garlic"},
        {"name": "Basil"},
    ]
    for data in ingredients_data:
        if not db.query(Ingredient).filter(Ingredient.name == data["name"]).first():
            db.add(Ingredient(**data))
    db.commit()

    # -------------------- Users --------------------
    users_data = [
        {"email": "alex.chen@example.com", "username": "alexchen", "full_name": "Alex Chen", "password": "Password123"},
        {"email": "maria.garcia@example.com", "username": "mariagarcia", "full_name": "Maria Garcia", "password": "Secure456"},
        {"email": "james.kim@example.com", "username": "jameskim", "full_name": "James Kim", "password": "Pass7890"},
        {"email": "lina.smith@example.com", "username": "linasmith", "full_name": "Lina Smith", "password": "MyPass123"},
        {"email": "omar.nasir@example.com", "username": "omarnasir", "full_name": "Omar Nasir", "password": "Secret321"},
    ]
    for data in users_data:
        if not db.query(User).filter(User.email == data["email"]).first():
            hashed = get_password_hash(data["password"])
            user = User(
                email=data["email"],
                username=data["username"],
                full_name=data["full_name"],
                hashed_password=hashed,
            )
            db.add(user)
    db.commit()

    # Refresh to obtain IDs for later FK usage
    ingredient_objs = db.query(Ingredient).all()
    user_objs = db.query(User).all()
    ingredient_map = {ing.name: ing.id for ing in ingredient_objs}

    # -------------------- Recipes --------------------
    recipes_data = [
        {
            "title": "Grilled Chicken Salad",
            "description": "Healthy grilled chicken with mixed greens.",
            "cuisine": "American",
            "diet": "Low Carb",
            "preparation_time_minutes": 30,
            "user_id": user_objs[0].id,
        },
        {
            "title": "Tomato Basil Pasta",
            "description": "Classic Italian pasta with fresh tomatoes.",
            "cuisine": "Italian",
            "diet": "Vegetarian",
            "preparation_time_minutes": 25,
            "user_id": user_objs[1].id,
        },
        {
            "title": "Garlic Shrimp Stir Fry",
            "description": "Quick shrimp stir fry with garlic.",
            "cuisine": "Asian",
            "diet": "Pescatarian",
            "preparation_time_minutes": 20,
            "user_id": user_objs[2].id,
        },
        {
            "title": "Basil Pesto Pizza",
            "description": "Homemade pizza with basil pesto.",
            "cuisine": "Italian",
            "diet": "Vegetarian",
            "preparation_time_minutes": 45,
            "user_id": user_objs[3].id,
        },
        {
            "title": "Olive Oil Roasted Veggies",
            "description": "Assorted veggies roasted in olive oil.",
            "cuisine": "Mediterranean",
            "diet": "Vegan",
            "preparation_time_minutes": 35,
            "user_id": user_objs[4].id,
        },
    ]
    for data in recipes_data:
        if not db.query(Recipe).filter(Recipe.title == data["title"]).first():
            db.add(Recipe(**data))
    db.commit()
    recipe_objs = db.query(Recipe).all()

    # -------------------- RecipeIngredients --------------------
    recipe_ingredients_data = [
        {"recipe_id": recipe_objs[0].id, "ingredient_id": ingredient_map["Chicken Breast"], "quantity": 200, "unit": "g"},
        {"recipe_id": recipe_objs[0].id, "ingredient_id": ingredient_map["Tomato"], "quantity": 2, "unit": "pcs"},
        {"recipe_id": recipe_objs[1].id, "ingredient_id": ingredient_map["Tomato"], "quantity": 3, "unit": "pcs"},
        {"recipe_id": recipe_objs[1].id, "ingredient_id": ingredient_map["Basil"], "quantity": 5, "unit": "g"},
        {"recipe_id": recipe_objs[2].id, "ingredient_id": ingredient_map["Garlic"], "quantity": 2, "unit": "cloves"},
    ]
    for data in recipe_ingredients_data:
        exists = (
            db.query(RecipeIngredient)
            .filter(
                RecipeIngredient.recipe_id == data["recipe_id"],
                RecipeIngredient.ingredient_id == data["ingredient_id"],
            )
            .first()
        )
        if not exists:
            db.add(RecipeIngredient(**data))
    db.commit()

    # -------------------- MealPlans (raw SQL) --------------------
    meal_plans_data = [
        {"title": "Week 1 Plan", "description": "First week meals", "user_id": user_objs[0].id},
        {"title": "Week 2 Plan", "description": "Second week meals", "user_id": user_objs[1].id},
        {"title": "Vegan Week", "description": "All vegan meals", "user_id": user_objs[2].id},
        {"title": "High Protein", "description": "Protein rich meals", "user_id": user_objs[3].id},
        {"title": "Low Carb", "description": "Low carb meals", "user_id": user_objs[4].id},
    ]
    for data in meal_plans_data:
        exists = db.execute(
            text("SELECT 1 FROM meal_plans WHERE title = :title AND user_id = :user_id"),
            {"title": data["title"], "user_id": data["user_id"]},
        ).first()
        if not exists:
            db.execute(
                text(
                    "INSERT INTO meal_plans (title, description, user_id) VALUES (:title, :description, :user_id)"
                ),
                {
                    "title": data["title"],
                    "description": data["description"],
                    "user_id": data["user_id"],
                },
            )
    db.commit()

    # Helper class to mimic ORM objects for later use
    class _SimpleObj:
        def __init__(self, id: int):
            self.id = id

    meal_plan_objs = []
    for data in meal_plans_data:
        row = db.execute(
            text("SELECT id FROM meal_plans WHERE title = :title AND user_id = :user_id"),
            {"title": data["title"], "user_id": data["user_id"]},
        ).first()
        if row:
            meal_plan_objs.append(_SimpleObj(row.id))

    # -------------------- MealPlanItems (raw SQL) --------------------
    meal_plan_items_data = [
        {"meal_plan_id": meal_plan_objs[0].id, "recipe_id": recipe_objs[0].id},
        {"meal_plan_id": meal_plan_objs[1].id, "recipe_id": recipe_objs[1].id},
        {"meal_plan_id": meal_plan_objs[2].id, "recipe_id": recipe_objs[2].id},
        {"meal_plan_id": meal_plan_objs[3].id, "recipe_id": recipe_objs[3].id},
        {"meal_plan_id": meal_plan_objs[4].id, "recipe_id": recipe_objs[4].id},
    ]
    for data in meal_plan_items_data:
        exists = db.execute(
            text(
                "SELECT 1 FROM meal_plan_items WHERE meal_plan_id = :mp_id AND recipe_id = :r_id"
            ),
            {"mp_id": data["meal_plan_id"], "r_id": data["recipe_id"]},
        ).first()
        if not exists:
            db.execute(
                text(
                    "INSERT INTO meal_plan_items (meal_plan_id, recipe_id) VALUES (:mp_id, :r_id)"
                ),
                {"mp_id": data["meal_plan_id"], "r_id": data["recipe_id"]},
            )
    db.commit()

    # -------------------- ShoppingListItems --------------------
    shopping_list_items_data = [
        {"shopping_list_id": 1, "ingredient_id": ingredient_map["Tomato"], "quantity": 5, "unit": "pcs"},
        {"shopping_list_id": 1, "ingredient_id": ingredient_map["Chicken Breast"], "quantity": 500, "unit": "g"},
        {"shopping_list_id": 1, "ingredient_id": ingredient_map["Olive Oil"], "quantity": 1, "unit": "bottle"},
        {"shopping_list_id": 1, "ingredient_id": ingredient_map["Garlic"], "quantity": 3, "unit": "heads"},
        {"shopping_list_id": 1, "ingredient_id": ingredient_map["Basil"], "quantity": 1, "unit": "bunch"},
    ]
    for data in shopping_list_items_data:
        exists = (
            db.query(ShoppingListItem)
            .filter(
                ShoppingListItem.shopping_list_id == data["shopping_list_id"],
                ShoppingListItem.ingredient_id == data["ingredient_id"],
            )
            .first()
        )
        if not exists:
            db.add(ShoppingListItem(**data))
    db.commit()

    return {"detail": "seed data inserted"}
