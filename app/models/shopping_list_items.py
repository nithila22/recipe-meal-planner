from sqlalchemy import Column, Integer, Float, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class ShoppingListItem(Base):
    __tablename__ = "shopping_list_items"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, nullable=False)
    shopping_list_id = Column(Integer, ForeignKey("shopping_lists.id"), nullable=False)
    ingredient_id = Column(Integer, ForeignKey("ingredients.id"), nullable=False)
    quantity = Column(Float)
    unit = Column(String)
    is_checked = Column(Boolean, nullable=False)
    store_section = Column(String)

    shopping_list = relationship("ShoppingList" )
    ingredient = relationship("Ingredient" )