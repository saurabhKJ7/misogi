#!/usr/bin/env python3
"""
Demo script for the Restaurant Food Ordering System API
This script demonstrates various API operations and showcases the system's capabilities.
"""

import requests
import json
from decimal import Decimal

# API base URL
BASE_URL = "http://localhost:8000"

def print_separator(title):
    """Print a formatted separator with title"""
    print(f"\n{'='*60}")
    print(f" {title}")
    print(f"{'='*60}")

def print_response(response, operation):
    """Print formatted API response"""
    print(f"\n{operation}:")
    print(f"Status Code: {response.status_code}")
    if response.status_code != 204:  # No content for DELETE
        try:
            data = response.json()
            if isinstance(data, list):
                print(f"Items returned: {len(data)}")
                for item in data[:3]:  # Show first 3 items
                    print(f"  - {item.get('name', 'N/A')} (${item.get('price', 'N/A')})")
                if len(data) > 3:
                    print(f"  ... and {len(data) - 3} more items")
            else:
                print(f"Response: {json.dumps(data, indent=2, default=str)}")
        except json.JSONDecodeError:
            print(f"Response: {response.text}")
    print()

def test_api_connection():
    """Test basic API connection"""
    print_separator("Testing API Connection")
    
    try:
        response = requests.get(f"{BASE_URL}/")
        print_response(response, "Root endpoint")
        return True
    except requests.exceptions.ConnectionError:
        print("❌ Error: Cannot connect to the API. Make sure the server is running.")
        print("   Run: python main.py")
        return False

def demo_get_all_menu_items():
    """Demonstrate getting all menu items"""
    print_separator("Getting All Menu Items")
    
    response = requests.get(f"{BASE_URL}/menu")
    print_response(response, "GET /menu")
    return response.json() if response.status_code == 200 else []

def demo_get_specific_item():
    """Demonstrate getting a specific menu item"""
    print_separator("Getting Specific Menu Item")
    
    response = requests.get(f"{BASE_URL}/menu/1")
    print_response(response, "GET /menu/1")

def demo_get_items_by_category():
    """Demonstrate getting items by category"""
    print_separator("Getting Items by Category")
    
    categories = ["appetizer", "main_course", "dessert", "beverage", "salad"]
    
    for category in categories:
        response = requests.get(f"{BASE_URL}/menu/category/{category}")
        print_response(response, f"GET /menu/category/{category}")

def demo_search_functionality():
    """Demonstrate search functionality"""
    print_separator("Search Functionality")
    
    search_queries = ["pizza", "chicken", "salad", "juice"]
    
    for query in search_queries:
        response = requests.get(f"{BASE_URL}/menu/search/{query}")
        print_response(response, f"GET /menu/search/{query}")

def demo_price_range_filter():
    """Demonstrate price range filtering"""
    print_separator("Price Range Filtering")
    
    price_ranges = [
        (0, 10, "Budget items ($0-$10)"),
        (10, 25, "Mid-range items ($10-$25)"),
        (25, 100, "Premium items ($25+)")
    ]
    
    for min_price, max_price, description in price_ranges:
        response = requests.get(f"{BASE_URL}/menu/price-range/{min_price}/{max_price}")
        print_response(response, f"GET /menu/price-range/{min_price}/{max_price} - {description}")

def demo_dietary_filters():
    """Demonstrate dietary preference filtering"""
    print_separator("Dietary Preference Filtering")
    
    dietary_types = ["vegetarian", "spicy"]
    
    for dietary_type in dietary_types:
        response = requests.get(f"{BASE_URL}/menu/dietary/{dietary_type}")
        print_response(response, f"GET /menu/dietary/{dietary_type}")

def demo_create_menu_item():
    """Demonstrate creating a new menu item"""
    print_separator("Creating New Menu Item")
    
    new_item = {
        "name": "Grilled Salmon",
        "description": "Fresh Atlantic salmon grilled to perfection with herbs and lemon",
        "category": "main_course",
        "price": "28.50",
        "is_available": True,
        "preparation_time": 25,
        "ingredients": ["salmon", "herbs", "lemon", "olive oil", "garlic"],
        "calories": 450,
        "is_vegetarian": False,
        "is_spicy": False
    }
    
    response = requests.post(f"{BASE_URL}/menu", json=new_item)
    print_response(response, "POST /menu - Grilled Salmon")
    
    if response.status_code == 201:
        created_item = response.json()
        return created_item.get('id')
    return None

def demo_update_menu_item(item_id):
    """Demonstrate updating a menu item"""
    if not item_id:
        return
        
    print_separator("Updating Menu Item")
    
    updated_item = {
        "name": "Premium Grilled Salmon",
        "description": "Fresh Atlantic salmon grilled to perfection with premium herbs and lemon",
        "category": "main_course",
        "price": "32.00",
        "is_available": True,
        "preparation_time": 30,
        "ingredients": ["premium salmon", "fresh herbs", "lemon", "extra virgin olive oil", "garlic"],
        "calories": 480,
        "is_vegetarian": False,
        "is_spicy": False
    }
    
    response = requests.put(f"{BASE_URL}/menu/{item_id}", json=updated_item)
    print_response(response, f"PUT /menu/{item_id} - Updated Salmon")

def demo_delete_menu_item(item_id):
    """Demonstrate deleting a menu item"""
    if not item_id:
        return
        
    print_separator("Deleting Menu Item")
    
    response = requests.delete(f"{BASE_URL}/menu/{item_id}")
    print_response(response, f"DELETE /menu/{item_id} - Salmon")
    
    # Verify deletion
    verify_response = requests.get(f"{BASE_URL}/menu/{item_id}")
    print_response(verify_response, f"Verification GET /menu/{item_id} (should be 404)")

def demo_validation_errors():
    """Demonstrate various validation errors"""
    print_separator("Validation Error Examples")
    
    # Test invalid price (too low)
    invalid_item_low_price = {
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
    
    response = requests.post(f"{BASE_URL}/menu", json=invalid_item_low_price)
    print_response(response, "POST /menu - Invalid price ($0.50)")
    
    # Test spicy beverage (invalid category rule)
    invalid_item_spicy_beverage = {
        "name": "Spicy Coffee",
        "description": "Coffee that is spicy",
        "category": "beverage",
        "price": "5.99",
        "is_available": True,
        "preparation_time": 5,
        "ingredients": ["coffee beans", "spices"],
        "is_vegetarian": True,
        "is_spicy": True
    }
    
    response = requests.post(f"{BASE_URL}/menu", json=invalid_item_spicy_beverage)
    print_response(response, "POST /menu - Spicy beverage (invalid business rule)")
    
    # Test invalid name with numbers
    invalid_item_name = {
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
    
    response = requests.post(f"{BASE_URL}/menu", json=invalid_item_name)
    print_response(response, "POST /menu - Invalid name (Pizza123!)")

def demo_computed_properties():
    """Demonstrate computed properties"""
    print_separator("Computed Properties Demo")
    
    # Get a few items to show their computed properties
    response = requests.get(f"{BASE_URL}/menu")
    if response.status_code == 200:
        items = response.json()
        print("Sample items with computed properties:")
        for item in items[:3]:  # Show first 3 items
            print(f"\n{item['name']}:")
            print(f"  Price: ${item['price']} ({item['price_category']})")
            print(f"  Dietary: {item['dietary_info']}")

def main():
    """Main demo function"""
    print("🍽️  Restaurant Food Ordering System - API Demo")
    print("=" * 60)
    
    # Test API connection first
    if not test_api_connection():
        return
    
    try:
        # Run all demos
        demo_get_all_menu_items()
        demo_get_specific_item()
        demo_get_items_by_category()
        demo_search_functionality()
        demo_price_range_filter()
        demo_dietary_filters()
        demo_computed_properties()
        
        # Create, update, and delete operations
        created_item_id = demo_create_menu_item()
        demo_update_menu_item(created_item_id)
        demo_delete_menu_item(created_item_id)
        
        # Validation error examples
        demo_validation_errors()
        
        print_separator("Demo Complete")
        print("✅ All demonstrations completed successfully!")
        print("\n💡 Tips:")
        print("   - Visit http://localhost:8000/docs for interactive API documentation")
        print("   - Run pytest test_api.py -v to execute the test suite")
        print("   - Check the README.md for detailed usage instructions")
        
    except Exception as e:
        print(f"❌ Error during demo: {e}")
        print("Make sure the API server is running and accessible.")

if __name__ == "__main__":
    main()
