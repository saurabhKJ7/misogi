# Restaurant Food Ordering System

A comprehensive FastAPI-based system for managing restaurant menu items and orders. This system provides a robust API for restaurant staff to manage menu items and for customers to browse available food options.

## Features

- **Complete CRUD Operations**: Create, Read, Update, and Delete menu items
- **Advanced Validation**: Comprehensive business rule validation for food items
- **Category Management**: Organize items by food categories (Appetizer, Main Course, Dessert, Beverage, Salad)
- **Search & Filtering**: Find items by name, description, category, price range, and dietary preferences
- **Computed Properties**: Automatic calculation of price categories and dietary information
- **In-Memory Database**: Simple dictionary-based storage for development and testing

## System Requirements

- Python 3.8+
- FastAPI
- Pydantic
- Uvicorn

## Installation & Setup

1. **Clone or create the project directory**
   ```bash
   cd Restaurant
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python main.py
   ```

   Or using uvicorn directly:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

5. **Access the API**
   - API Base URL: `http://localhost:8000`
   - Interactive Documentation: `http://localhost:8000/docs`
   - Alternative Documentation: `http://localhost:8000/redoc`

## API Endpoints

### Core Menu Management

| Method | Endpoint | Description | Status Code |
|--------|----------|-------------|-------------|
| `GET` | `/menu` | Get all menu items | 200 |
| `GET` | `/menu/{item_id}` | Get specific menu item | 200/404 |
| `POST` | `/menu` | Add new menu item | 201/400/422 |
| `PUT` | `/menu/{item_id}` | Update existing menu item | 200/400/404/422 |
| `DELETE` | `/menu/{item_id}` | Remove menu item | 204/404 |

### Advanced Features

| Method | Endpoint | Description | Status Code |
|--------|----------|-------------|-------------|
| `GET` | `/menu/category/{category}` | Get items by category | 200 |
| `GET` | `/menu/search/{query}` | Search items by name/description | 200 |
| `GET` | `/menu/price-range/{min}/{max}` | Filter by price range | 200 |
| `GET` | `/menu/dietary/{type}` | Filter by dietary preference | 200/400 |

## Data Model

### FoodItem Schema

```python
class FoodItem(BaseModel):
    id: Optional[int] = None                    # Auto-generated primary key
    name: str                                    # 3-100 characters, letters only
    description: str                             # 10-500 characters
    category: FoodCategory                       # Enum: appetizer, main_course, dessert, beverage, salad
    price: Decimal                               # $1.00 - $100.00, max 2 decimal places
    is_available: bool = True                    # Default: True
    preparation_time: int                        # 1-120 minutes
    ingredients: List[str]                       # At least 1 ingredient required
    calories: Optional[int] = None               # Optional, must be positive if provided
    is_vegetarian: bool = False                  # Default: False
    is_spicy: bool = False                       # Default: False
```

### FoodCategory Enum

```python
class FoodCategory(str, Enum):
    APPETIZER = "appetizer"
    MAIN_COURSE = "main_course"
    DESSERT = "dessert"
    BEVERAGE = "beverage"
    SALAD = "salad"
```

## Business Rules & Validation

### Custom Validations

1. **Name Validation**: Only letters and spaces allowed (no numbers or special characters)
2. **Price Validation**: Must be between $1.00 and $100.00
3. **Category Restrictions**: 
   - Desserts and beverages cannot be marked as spicy
   - Beverages must have preparation time ≤ 10 minutes
4. **Dietary Restrictions**: Vegetarian items must have calories < 800
5. **Ingredients**: At least one ingredient is required

### Computed Properties

- **`price_category`**: 
  - Budget: < $10.00
  - Mid-range: $10.00 - $25.00
  - Premium: > $25.00

- **`dietary_info`**: List of dietary characteristics (e.g., ["Vegetarian", "Spicy"])

## Sample Data

The system comes pre-loaded with 5 sample menu items:

1. **Margherita Pizza** - Main Course, $15.99, Vegetarian
2. **Spicy Chicken Wings** - Appetizer, $12.50, Spicy
3. **Caesar Salad** - Salad, $8.99, Vegetarian
4. **Chocolate Lava Cake** - Dessert, $7.50, Vegetarian
5. **Fresh Orange Juice** - Beverage, $3.99, Vegetarian

## Testing

Run the comprehensive test suite to validate all functionality:

```bash
# Install pytest if not already installed
pip install pytest

# Run all tests
pytest test_api.py -v

# Run specific test
pytest test_api.py::TestFoodMenuAPI::test_valid_data_creation -v
```

### Test Coverage

The test suite covers:
- ✅ Valid data creation and retrieval
- ✅ Invalid price scenarios (too low/high)
- ✅ Category-specific validation rules
- ✅ Missing or invalid ingredients
- ✅ Invalid name formats
- ✅ Dietary restriction validation
- ✅ Business rule enforcement
- ✅ CRUD operations
- ✅ Search and filtering functionality
- ✅ Computed properties

## API Usage Examples

### Create a New Menu Item

```bash
curl -X POST "http://localhost:8000/menu" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Grilled Salmon",
    "description": "Fresh Atlantic salmon grilled to perfection with herbs",
    "category": "main_course",
    "price": "28.50",
    "preparation_time": 25,
    "ingredients": ["salmon", "herbs", "lemon", "olive oil"],
    "calories": 450,
    "is_vegetarian": false,
    "is_spicy": false
  }'
```

### Get Items by Category

```bash
curl "http://localhost:8000/menu/category/appetizer"
```

### Search for Items

```bash
curl "http://localhost:8000/menu/search/pizza"
```

### Filter by Price Range

```bash
curl "http://localhost:8000/menu/price-range/10.0/20.0"
```

### Get Vegetarian Items

```bash
curl "http://localhost:8000/menu/dietary/vegetarian"
```

## Error Handling

The API provides comprehensive error handling with appropriate HTTP status codes:

- **400 Bad Request**: Business rule violations
- **404 Not Found**: Resource not found
- **422 Unprocessable Entity**: Validation errors
- **201 Created**: Successful creation
- **204 No Content**: Successful deletion

## Development

### Project Structure

```
Restaurant/
├── main.py              # Main FastAPI application
├── test_api.py          # Comprehensive test suite
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

### Adding New Features

1. **New Endpoints**: Add to `main.py` following the existing pattern
2. **New Validations**: Extend the `FoodItem` model with additional validators
3. **New Business Rules**: Implement in the appropriate endpoint handlers
4. **Testing**: Add corresponding test cases to `test_api.py`

## Future Enhancements

- **Authentication & Authorization**: Staff-only endpoints protection
- **Order Management**: Customer order processing system
- **Inventory Tracking**: Ingredient stock management
- **Persistence Layer**: Database integration (PostgreSQL, MongoDB)
- **Image Management**: Food item photos
- **Rating System**: Customer reviews and ratings
- **Allergen Information**: Detailed dietary restrictions

## License

This project is developed for educational and demonstration purposes.

## Support

For questions or issues, please refer to the FastAPI documentation or create an issue in the project repository.
