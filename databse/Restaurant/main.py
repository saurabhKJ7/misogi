from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, validator
from typing import List, Optional
from enum import Enum
from decimal import Decimal, ROUND_HALF_UP
import re

# Initialize FastAPI app
app = FastAPI(
    title="Restaurant Food Ordering System",
    description="A comprehensive API for managing restaurant menu items and orders",
    version="1.0.0"
)

# Food Category Enum
class FoodCategory(str, Enum):
    APPETIZER = "appetizer"
    MAIN_COURSE = "main_course"
    DESSERT = "dessert"
    BEVERAGE = "beverage"
    SALAD = "salad"

# Food Item Model
class FoodItem(BaseModel):
    id: Optional[int] = None
    name: str = Field(..., min_length=3, max_length=100)
    description: str = Field(..., min_length=10, max_length=500)
    category: FoodCategory
    price: Decimal = Field(..., gt=0, le=100)
    is_available: bool = True
    preparation_time: int = Field(..., ge=1, le=120)
    ingredients: List[str] = Field(..., min_items=1)
    calories: Optional[int] = Field(None, gt=0)
    is_vegetarian: bool = False
    is_spicy: bool = False

    @validator('name')
    def validate_name(cls, v):
        if not re.match(r'^[a-zA-Z\s]+$', v):
            raise ValueError('Name should only contain letters and spaces')
        return v

    @validator('price')
    def validate_price(cls, v):
        # Round to 2 decimal places
        return v.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

    @validator('is_spicy')
    def validate_spicy_for_category(cls, v, values):
        if v and 'category' in values:
            if values['category'] in [FoodCategory.DESSERT, FoodCategory.BEVERAGE]:
                raise ValueError('Desserts and beverages cannot be marked as spicy')
        return v

    @validator('calories')
    def validate_vegetarian_calories(cls, v, values):
        if v and 'is_vegetarian' in values and values['is_vegetarian']:
            if v >= 800:
                raise ValueError('Vegetarian items should have calories < 800')
        return v

    @validator('preparation_time')
    def validate_beverage_prep_time(cls, v, values):
        if 'category' in values and values['category'] == FoodCategory.BEVERAGE:
            if v > 10:
                raise ValueError('Preparation time for beverages should be ≤ 10 minutes')
        return v

    @property
    def price_category(self) -> str:
        if self.price < Decimal('10.00'):
            return "Budget"
        elif self.price <= Decimal('25.00'):
            return "Mid-range"
        else:
            return "Premium"

    @property
    def dietary_info(self) -> List[str]:
        info = []
        if self.is_vegetarian:
            info.append("Vegetarian")
        if self.is_spicy:
            info.append("Spicy")
        return info

# In-memory database
menu_db = {}
next_id = 1

# Sample data initialization
def initialize_sample_data():
    global next_id
    sample_items = [
        {
            "name": "Margherita Pizza",
            "description": "Classic pizza with tomato sauce, mozzarella cheese, and fresh basil",
            "category": FoodCategory.MAIN_COURSE,
            "price": Decimal("15.99"),
            "is_available": True,
            "preparation_time": 20,
            "ingredients": ["pizza dough", "tomato sauce", "mozzarella", "basil", "olive oil"],
            "calories": 650,
            "is_vegetarian": True,
            "is_spicy": False
        },
        {
            "name": "Spicy Chicken Wings",
            "description": "Crispy chicken wings tossed in our signature hot sauce",
            "category": FoodCategory.APPETIZER,
            "price": Decimal("12.50"),
            "is_available": True,
            "preparation_time": 15,
            "ingredients": ["chicken wings", "hot sauce", "butter", "celery salt"],
            "calories": 420,
            "is_vegetarian": False,
            "is_spicy": True
        },
        {
            "name": "Caesar Salad",
            "description": "Fresh romaine lettuce with Caesar dressing, croutons, and parmesan cheese",
            "category": FoodCategory.SALAD,
            "price": Decimal("8.99"),
            "is_available": True,
            "preparation_time": 8,
            "ingredients": ["romaine lettuce", "Caesar dressing", "croutons", "parmesan cheese"],
            "calories": 320,
            "is_vegetarian": True,
            "is_spicy": False
        },
        {
            "name": "Chocolate Lava Cake",
            "description": "Warm chocolate cake with molten center, served with vanilla ice cream",
            "category": FoodCategory.DESSERT,
            "price": Decimal("7.50"),
            "is_available": True,
            "preparation_time": 12,
            "ingredients": ["chocolate", "flour", "eggs", "butter", "sugar", "vanilla ice cream"],
            "calories": 450,
            "is_vegetarian": True,
            "is_spicy": False
        },
        {
            "name": "Fresh Orange Juice",
            "description": "Freshly squeezed orange juice, served cold",
            "category": FoodCategory.BEVERAGE,
            "price": Decimal("3.99"),
            "is_available": True,
            "preparation_time": 3,
            "ingredients": ["oranges"],
            "calories": 110,
            "is_vegetarian": True,
            "is_spicy": False
        }
    ]
    
    for item_data in sample_items:
        item = FoodItem(**item_data)
        item.id = next_id
        menu_db[next_id] = item
        next_id += 1

# Initialize sample data on startup
@app.on_event("startup")
async def startup_event():
    initialize_sample_data()

# API Endpoints

@app.get("/")
async def root():
    return {"message": "Welcome to Restaurant Food Ordering System"}

@app.get("/menu", response_model=List[FoodItem])
async def get_all_menu_items():
    """Get all menu items"""
    return list(menu_db.values())

@app.get("/menu/{item_id}", response_model=FoodItem)
async def get_menu_item(item_id: int):
    """Get a specific menu item by ID"""
    if item_id not in menu_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found"
        )
    return menu_db[item_id]

@app.post("/menu", response_model=FoodItem, status_code=status.HTTP_201_CREATED)
async def add_menu_item(item: FoodItem):
    """Add a new menu item (staff only)"""
    global next_id
    
    # Validate business rules
    if item.category in [FoodCategory.DESSERT, FoodCategory.BEVERAGE] and item.is_spicy:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Desserts and beverages cannot be marked as spicy"
        )
    
    if item.category == FoodCategory.BEVERAGE and item.preparation_time > 10:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Preparation time for beverages should be ≤ 10 minutes"
        )
    
    if item.calories and item.is_vegetarian and item.calories >= 800:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Vegetarian items should have calories < 800"
        )
    
    # Assign ID and add to database
    item.id = next_id
    menu_db[next_id] = item
    next_id += 1
    
    return item

@app.put("/menu/{item_id}", response_model=FoodItem)
async def update_menu_item(item_id: int, item: FoodItem):
    """Update an existing menu item"""
    if item_id not in menu_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found"
        )
    
    # Validate business rules
    if item.category in [FoodCategory.DESSERT, FoodCategory.BEVERAGE] and item.is_spicy:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Desserts and beverages cannot be marked as spicy"
        )
    
    if item.category == FoodCategory.BEVERAGE and item.preparation_time > 10:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Preparation time for beverages should be ≤ 10 minutes"
        )
    
    if item.calories and item.is_vegetarian and item.calories >= 800:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Vegetarian items should have calories < 800"
        )
    
    # Update item
    item.id = item_id
    menu_db[item_id] = item
    return item

@app.delete("/menu/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_menu_item(item_id: int):
    """Remove a menu item"""
    if item_id not in menu_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found"
        )
    
    del menu_db[item_id]
    return None

@app.get("/menu/category/{category}", response_model=List[FoodItem])
async def get_items_by_category(category: FoodCategory):
    """Get menu items by category"""
    items = [item for item in menu_db.values() if item.category == category]
    return items

# Additional utility endpoints

@app.get("/menu/search/{query}")
async def search_menu_items(query: str):
    """Search menu items by name or description"""
    query_lower = query.lower()
    results = []
    
    for item in menu_db.values():
        if (query_lower in item.name.lower() or 
            query_lower in item.description.lower()):
            results.append(item)
    
    return results

@app.get("/menu/price-range/{min_price}/{max_price}")
async def get_items_by_price_range(min_price: float, max_price: float):
    """Get menu items within a price range"""
    results = []
    
    for item in menu_db.values():
        if min_price <= float(item.price) <= max_price:
            results.append(item)
    
    return results

@app.get("/menu/dietary/{dietary_type}")
async def get_items_by_dietary(dietary_type: str):
    """Get menu items by dietary preference"""
    if dietary_type.lower() == "vegetarian":
        return [item for item in menu_db.values() if item.is_vegetarian]
    elif dietary_type.lower() == "spicy":
        return [item for item in menu_db.values() if item.is_spicy]
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid dietary type. Use 'vegetarian' or 'spicy'"
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
