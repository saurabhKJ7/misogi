import pytest
from fastapi.testclient import TestClient
from decimal import Decimal
from main import app

client = TestClient(app)

class TestFoodMenuAPI:
    """Test cases for the Food Menu Management API"""
    
    def test_get_all_menu_items(self):
        """Test getting all menu items"""
        response = client.get("/menu")
        assert response.status_code == 200
        items = response.json()
        assert len(items) == 5  # Should have 5 sample items
        assert all("id" in item for item in items)
        assert all("name" in item for item in items)
    
    def test_get_specific_menu_item(self):
        """Test getting a specific menu item by ID"""
        response = client.get("/menu/1")
        assert response.status_code == 200
        item = response.json()
        assert item["id"] == 1
        assert item["name"] == "Margherita Pizza"
    
    def test_get_nonexistent_menu_item(self):
        """Test getting a menu item that doesn't exist"""
        response = client.get("/menu/999")
        assert response.status_code == 404
        assert "Menu item not found" in response.json()["detail"]
    
    def test_get_items_by_category(self):
        """Test getting items by category"""
        response = client.get("/menu/category/main_course")
        assert response.status_code == 200
        items = response.json()
        assert len(items) == 1
        assert items[0]["category"] == "main_course"
    
    def test_valid_data_creation(self):
        """Test creating a valid Margherita Pizza"""
        valid_item = {
            "name": "Margherita Pizza",
            "description": "Classic pizza with tomato sauce, mozzarella cheese, and fresh basil",
            "category": "main_course",
            "price": "15.99",
            "is_available": True,
            "preparation_time": 20,
            "ingredients": ["pizza dough", "tomato sauce", "mozzarella", "basil", "olive oil"],
            "calories": 650,
            "is_vegetarian": True,
            "is_spicy": False
        }
        
        response = client.post("/menu", json=valid_item)
        assert response.status_code == 201
        item = response.json()
        assert item["name"] == "Margherita Pizza"
        assert item["price_category"] == "Mid-range"
        assert "Vegetarian" in item["dietary_info"]
    
    def test_invalid_price_too_low(self):
        """Test creating item with price $0.50 (should fail)"""
        invalid_item = {
            "name": "Test Item",
            "description": "A test item with invalid price",
            "category": "appetizer",
            "price": "0.50",
            "is_available": True,
            "preparation_time": 10,
            "ingredients": ["test ingredient"],
            "is_vegetarian": False,
            "is_spicy": False
        }
        
        response = client.post("/menu", json=invalid_item)
        assert response.status_code == 422  # Validation error
    
    def test_invalid_price_too_high(self):
        """Test creating item with price over $100 (should fail)"""
        invalid_item = {
            "name": "Test Item",
            "description": "A test item with invalid price",
            "category": "appetizer",
            "price": "150.00",
            "is_available": True,
            "preparation_time": 10,
            "ingredients": ["test ingredient"],
            "is_vegetarian": False,
            "is_spicy": False
        }
        
        response = client.post("/menu", json=invalid_item)
        assert response.status_code == 422  # Validation error
    
    def test_invalid_category_spicy_beverage(self):
        """Test marking a beverage as spicy (should fail)"""
        invalid_item = {
            "name": "Spicy Coffee",
            "description": "Coffee that is spicy",
            "category": "beverage",
            "price": "5.99",
            "is_available": True,
            "preparation_time": 5,
            "ingredients": ["coffee beans", "spices"],
            "is_vegetarian": True,
            "is_spicy": True  # This should fail for beverages
        }
        
        response = client.post("/menu", json=invalid_item)
        assert response.status_code == 400
        assert "beverages cannot be marked as spicy" in response.json()["detail"]
    
    def test_invalid_category_spicy_dessert(self):
        """Test marking a dessert as spicy (should fail)"""
        invalid_item = {
            "name": "Spicy Cake",
            "description": "A cake that is spicy",
            "category": "dessert",
            "price": "8.99",
            "is_available": True,
            "preparation_time": 15,
            "ingredients": ["flour", "sugar", "spices"],
            "is_vegetarian": True,
            "is_spicy": True  # This should fail for desserts
        }
        
        response = client.post("/menu", json=invalid_item)
        assert response.status_code == 400
        assert "Desserts and beverages cannot be marked as spicy" in response.json()["detail"]
    
    def test_missing_ingredients(self):
        """Test creating item with empty ingredients list (should fail)"""
        invalid_item = {
            "name": "Test Item",
            "description": "A test item with no ingredients",
            "category": "appetizer",
            "price": "10.00",
            "is_available": True,
            "preparation_time": 10,
            "ingredients": [],  # Empty list should fail
            "is_vegetarian": False,
            "is_spicy": False
        }
        
        response = client.post("/menu", json=invalid_item)
        assert response.status_code == 422  # Validation error
    
    def test_invalid_name_with_numbers(self):
        """Test creating item with name 'Pizza123!' (should fail)"""
        invalid_item = {
            "name": "Pizza123!",
            "description": "A pizza with invalid name",
            "category": "main_course",
            "price": "15.00",
            "is_available": True,
            "preparation_time": 20,
            "ingredients": ["dough", "sauce"],
            "is_vegetarian": True,
            "is_spicy": False
        }
        
        response = client.post("/menu", json=invalid_item)
        assert response.status_code == 422  # Validation error
    
    def test_invalid_name_with_special_characters(self):
        """Test creating item with name containing special characters (should fail)"""
        invalid_item = {
            "name": "Pizza@#$%",
            "description": "A pizza with special characters in name",
            "category": "main_course",
            "price": "15.00",
            "is_available": True,
            "preparation_time": 20,
            "ingredients": ["dough", "sauce"],
            "is_vegetarian": True,
            "is_spicy": False
        }
        
        response = client.post("/menu", json=invalid_item)
        assert response.status_code == 422  # Validation error
    
    def test_vegetarian_high_calories(self):
        """Test creating vegetarian item with calories >= 800 (should fail)"""
        invalid_item = {
            "name": "High Calorie Salad",
            "description": "A very high calorie vegetarian item",
            "category": "salad",
            "price": "12.00",
            "is_available": True,
            "preparation_time": 10,
            "ingredients": ["lettuce", "nuts", "cheese"],
            "calories": 850,  # Should fail for vegetarian items
            "is_vegetarian": True,
            "is_spicy": False
        }
        
        response = client.post("/menu", json=invalid_item)
        assert response.status_code == 400
        assert "Vegetarian items should have calories < 800" in response.json()["detail"]
    
    def test_beverage_long_prep_time(self):
        """Test creating beverage with preparation time > 10 minutes (should fail)"""
        invalid_item = {
            "name": "Complex Beverage",
            "description": "A beverage that takes too long to prepare",
            "category": "beverage",
            "price": "8.00",
            "is_available": True,
            "preparation_time": 15,  # Should fail for beverages
            "ingredients": ["tea leaves", "spices"],
            "is_vegetarian": True,
            "is_spicy": False
        }
        
        response = client.post("/menu", json=invalid_item)
        assert response.status_code == 400
        assert "Preparation time for beverages should be ≤ 10 minutes" in response.json()["detail"]
    
    def test_price_category_calculation(self):
        """Test price category computation"""
        # Budget item
        budget_item = {
            "name": "Budget Item",
            "description": "A cheap item",
            "category": "appetizer",
            "price": "5.99",
            "is_available": True,
            "preparation_time": 10,
            "ingredients": ["ingredient"],
            "is_vegetarian": False,
            "is_spicy": False
        }
        
        response = client.post("/menu", json=budget_item)
        assert response.status_code == 201
        item = response.json()
        assert item["price_category"] == "Budget"
        
        # Premium item
        premium_item = {
            "name": "Premium Item",
            "description": "An expensive item",
            "category": "main_course",
            "price": "45.00",
            "is_available": True,
            "preparation_time": 30,
            "ingredients": ["premium ingredient"],
            "is_vegetarian": False,
            "is_spicy": False
        }
        
        response = client.post("/menu", json=premium_item)
        assert response.status_code == 201
        item = response.json()
        assert item["price_category"] == "Premium"
    
    def test_dietary_info_calculation(self):
        """Test dietary info computation"""
        spicy_vegetarian_item = {
            "name": "Spicy Vegetarian Item",
            "description": "A spicy vegetarian item",
            "category": "main_course",
            "price": "18.00",
            "is_available": True,
            "preparation_time": 25,
            "ingredients": ["vegetables", "spices"],
            "is_vegetarian": True,
            "is_spicy": True
        }
        
        response = client.post("/menu", json=spicy_vegetarian_item)
        assert response.status_code == 201
        item = response.json()
        assert "Vegetarian" in item["dietary_info"]
        assert "Spicy" in item["dietary_info"]
        assert len(item["dietary_info"]) == 2
    
    def test_update_menu_item(self):
        """Test updating an existing menu item"""
        # First create an item
        original_item = {
            "name": "Original Item",
            "description": "An original item to update",
            "category": "appetizer",
            "price": "10.00",
            "is_available": True,
            "preparation_time": 15,
            "ingredients": ["original ingredient"],
            "is_vegetarian": False,
            "is_spicy": False
        }
        
        create_response = client.post("/menu", json=original_item)
        assert create_response.status_code == 201
        created_item = create_response.json()
        item_id = created_item["id"]
        
        # Update the item
        updated_item = {
            "name": "Updated Item",
            "description": "An updated item description",
            "category": "main_course",
            "price": "20.00",
            "is_available": False,
            "preparation_time": 25,
            "ingredients": ["updated ingredient 1", "updated ingredient 2"],
            "calories": 500,
            "is_vegetarian": True,
            "is_spicy": False
        }
        
        update_response = client.put(f"/menu/{item_id}", json=updated_item)
        assert update_response.status_code == 200
        updated_item_response = update_response.json()
        assert updated_item_response["name"] == "Updated Item"
        assert updated_item_response["price"] == "20.00"
        assert updated_item_response["is_available"] == False
    
    def test_delete_menu_item(self):
        """Test deleting a menu item"""
        # First create an item
        item_to_delete = {
            "name": "Item to Delete",
            "description": "An item that will be deleted",
            "category": "appetizer",
            "price": "8.00",
            "is_available": True,
            "preparation_time": 10,
            "ingredients": ["delete ingredient"],
            "is_vegetarian": False,
            "is_spicy": False
        }
        
        create_response = client.post("/menu", json=item_to_delete)
        assert create_response.status_code == 201
        created_item = create_response.json()
        item_id = created_item["id"]
        
        # Delete the item
        delete_response = client.delete(f"/menu/{item_id}")
        assert delete_response.status_code == 204
        
        # Verify it's deleted
        get_response = client.get(f"/menu/{item_id}")
        assert get_response.status_code == 404
    
    def test_search_functionality(self):
        """Test search functionality"""
        response = client.get("/menu/search/pizza")
        assert response.status_code == 200
        items = response.json()
        assert len(items) >= 1
        assert any("pizza" in item["name"].lower() for item in items)
    
    def test_price_range_filter(self):
        """Test price range filtering"""
        response = client.get("/menu/price-range/10.0/20.0")
        assert response.status_code == 200
        items = response.json()
        for item in items:
            price = float(item["price"])
            assert 10.0 <= price <= 20.0
    
    def test_dietary_filter(self):
        """Test dietary preference filtering"""
        # Test vegetarian filter
        response = client.get("/menu/dietary/vegetarian")
        assert response.status_code == 200
        items = response.json()
        for item in items:
            assert item["is_vegetarian"] == True
        
        # Test spicy filter
        response = client.get("/menu/dietary/spicy")
        assert response.status_code == 200
        items = response.json()
        for item in items:
            assert item["is_spicy"] == True
    
    def test_invalid_dietary_type(self):
        """Test invalid dietary type filter"""
        response = client.get("/menu/dietary/invalid")
        assert response.status_code == 400
        assert "Invalid dietary type" in response.json()["detail"]

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
