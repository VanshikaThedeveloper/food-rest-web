import requests
import sys
import json
from datetime import datetime

class RestaurantAPITester:
    def __init__(self, base_url="https://foodease-order.preview.emergentagent.com"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.token = None
        self.user_id = None
        self.tests_run = 0
        self.tests_passed = 0
        self.test_results = []

    def log_test(self, name, success, details=""):
        """Log test result"""
        self.tests_run += 1
        if success:
            self.tests_passed += 1
        
        result = {
            "test_name": name,
            "success": success,
            "details": details,
            "timestamp": datetime.now().isoformat()
        }
        self.test_results.append(result)
        
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} - {name}")
        if details:
            print(f"    Details: {details}")

    def run_test(self, name, method, endpoint, expected_status, data=None, headers=None):
        """Run a single API test"""
        url = f"{self.api_url}/{endpoint}"
        test_headers = {'Content-Type': 'application/json'}
        
        if self.token:
            test_headers['Authorization'] = f'Bearer {self.token}'
        
        if headers:
            test_headers.update(headers)

        try:
            if method == 'GET':
                response = requests.get(url, headers=test_headers, timeout=10)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=test_headers, timeout=10)
            elif method == 'PUT':
                response = requests.put(url, json=data, headers=test_headers, timeout=10)
            elif method == 'DELETE':
                response = requests.delete(url, headers=test_headers, timeout=10)

            success = response.status_code == expected_status
            details = f"Status: {response.status_code}, Expected: {expected_status}"
            
            if not success:
                try:
                    error_data = response.json()
                    details += f", Response: {error_data}"
                except:
                    details += f", Response: {response.text[:200]}"
            
            self.log_test(name, success, details)
            
            if success:
                try:
                    return response.json()
                except:
                    return {}
            return None

        except Exception as e:
            self.log_test(name, False, f"Exception: {str(e)}")
            return None

    def test_user_registration(self):
        """Test user registration"""
        timestamp = datetime.now().strftime('%H%M%S')
        user_data = {
            "email": f"test_user_{timestamp}@example.com",
            "password": "TestPass123!",
            "name": f"Test User {timestamp}",
            "phone": "+1234567890"
        }
        
        response = self.run_test(
            "User Registration",
            "POST",
            "auth/register",
            200,
            data=user_data
        )
        
        if response and 'token' in response:
            self.token = response['token']
            self.user_id = response.get('user', {}).get('id')
            return True
        return False

    def test_user_login(self):
        """Test user login with existing credentials"""
        # First register a user
        timestamp = datetime.now().strftime('%H%M%S')
        user_data = {
            "email": f"login_test_{timestamp}@example.com",
            "password": "TestPass123!",
            "name": f"Login Test {timestamp}",
            "phone": "+1234567890"
        }
        
        # Register first
        register_response = self.run_test(
            "User Registration for Login Test",
            "POST",
            "auth/register",
            200,
            data=user_data
        )
        
        if not register_response:
            return False
        
        # Now test login
        login_data = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        
        response = self.run_test(
            "User Login",
            "POST",
            "auth/login",
            200,
            data=login_data
        )
        
        if response and 'token' in response:
            self.token = response['token']
            self.user_id = response.get('user', {}).get('id')
            return True
        return False

    def test_get_user_profile(self):
        """Test getting current user profile"""
        if not self.token:
            self.log_test("Get User Profile", False, "No authentication token")
            return False
        
        response = self.run_test(
            "Get User Profile",
            "GET",
            "auth/me",
            200
        )
        
        return response is not None

    def test_get_menu(self):
        """Test getting menu items"""
        response = self.run_test(
            "Get Full Menu",
            "GET",
            "menu",
            200
        )
        
        if response and isinstance(response, list):
            self.log_test("Menu Items Count", True, f"Found {len(response)} menu items")
            return response
        return None

    def test_get_menu_by_category(self):
        """Test getting menu items by category"""
        categories = ['appetizers', 'mains', 'desserts', 'beverages']
        
        for category in categories:
            response = self.run_test(
                f"Get Menu - {category.title()}",
                "GET",
                f"menu?category={category}",
                200
            )
            
            if response and isinstance(response, list):
                self.log_test(f"Menu {category} Count", True, f"Found {len(response)} items")

    def test_cart_operations(self):
        """Test cart operations"""
        if not self.token:
            self.log_test("Cart Operations", False, "No authentication token")
            return False
        
        # Get menu first to have items to add
        menu_items = self.test_get_menu()
        if not menu_items or len(menu_items) == 0:
            self.log_test("Cart Operations", False, "No menu items available")
            return False
        
        # Test getting empty cart
        self.run_test(
            "Get Empty Cart",
            "GET",
            "cart",
            200
        )
        
        # Add item to cart
        test_item = menu_items[0]
        cart_item = {
            "menu_item_id": test_item["id"],
            "quantity": 2,
            "name": test_item["name"],
            "price": test_item["price"],
            "image": test_item["image"]
        }
        
        add_response = self.run_test(
            "Add Item to Cart",
            "POST",
            "cart/add",
            200,
            data=cart_item
        )
        
        if not add_response:
            return False
        
        # Get cart with items
        cart_response = self.run_test(
            "Get Cart with Items",
            "GET",
            "cart",
            200
        )
        
        if cart_response and cart_response.get('items'):
            self.log_test("Cart Items Verification", True, f"Cart has {len(cart_response['items'])} items")
        
        # Update cart item quantity
        self.run_test(
            "Update Cart Item Quantity",
            "PUT",
            f"cart/update/{test_item['id']}?quantity=3",
            200
        )
        
        # Remove item from cart
        self.run_test(
            "Remove Item from Cart",
            "DELETE",
            f"cart/remove/{test_item['id']}",
            200
        )
        
        # Clear cart
        self.run_test(
            "Clear Cart",
            "DELETE",
            "cart/clear",
            200
        )
        
        return True

    def test_order_operations(self):
        """Test order operations"""
        if not self.token:
            self.log_test("Order Operations", False, "No authentication token")
            return False
        
        # Get menu items first
        menu_items = self.test_get_menu()
        if not menu_items or len(menu_items) == 0:
            self.log_test("Order Operations", False, "No menu items available")
            return False
        
        # Add items to cart first
        test_item = menu_items[0]
        cart_item = {
            "menu_item_id": test_item["id"],
            "quantity": 1,
            "name": test_item["name"],
            "price": test_item["price"],
            "image": test_item["image"]
        }
        
        add_response = self.run_test(
            "Add Item to Cart for Order",
            "POST",
            "cart/add",
            200,
            data=cart_item
        )
        
        if not add_response:
            return False
        
        # Create order
        order_data = {
            "delivery_address": "123 Test Street, Test City, TC 12345",
            "phone": "+1234567890"
        }
        
        order_response = self.run_test(
            "Create Order",
            "POST",
            "orders",
            200,
            data=order_data
        )
        
        if not order_response:
            return False
        
        order_id = order_response.get('id')
        
        # Get all orders
        self.run_test(
            "Get All Orders",
            "GET",
            "orders",
            200
        )
        
        # Get specific order
        if order_id:
            self.run_test(
                "Get Specific Order",
                "GET",
                f"orders/{order_id}",
                200
            )
        
        return True

    def test_user_address_update(self):
        """Test updating user address"""
        if not self.token:
            self.log_test("Update User Address", False, "No authentication token")
            return False
        
        address_data = {
            "address": "456 Updated Street, New City, NC 67890"
        }
        
        response = self.run_test(
            "Update User Address",
            "PUT",
            "user/address",
            200,
            data=address_data
        )
        
        return response is not None

    def test_error_cases(self):
        """Test error handling"""
        # Test registration with existing email
        if self.token:
            # Get current user to use their email
            user_response = self.run_test(
                "Get User for Duplicate Test",
                "GET",
                "auth/me",
                200
            )
            
            if user_response and user_response.get('email'):
                duplicate_user = {
                    "email": user_response['email'],
                    "password": "TestPass123!",
                    "name": "Duplicate User",
                    "phone": "+9876543210"
                }
                
                self.run_test(
                    "Registration with Existing Email",
                    "POST",
                    "auth/register",
                    400,
                    data=duplicate_user
                )
        
        # Test login with invalid credentials
        invalid_login = {
            "email": "nonexistent@example.com",
            "password": "wrongpassword"
        }
        
        self.run_test(
            "Login with Invalid Credentials",
            "POST",
            "auth/login",
            401,
            data=invalid_login
        )
        
        # Test accessing protected route without token
        old_token = self.token
        self.token = None
        
        self.run_test(
            "Access Cart without Authentication",
            "GET",
            "cart",
            401
        )
        
        self.token = old_token

    def run_all_tests(self):
        """Run all API tests"""
        print("🚀 Starting Restaurant API Tests...")
        print(f"Testing against: {self.base_url}")
        print("=" * 50)
        
        # Authentication tests
        print("\n📝 Testing Authentication...")
        if not self.test_user_registration():
            print("❌ Registration failed, stopping tests")
            return False
        
        self.test_user_login()
        self.test_get_user_profile()
        
        # Menu tests
        print("\n🍽️ Testing Menu...")
        self.test_get_menu()
        self.test_get_menu_by_category()
        
        # Cart tests
        print("\n🛒 Testing Cart Operations...")
        self.test_cart_operations()
        
        # Order tests
        print("\n📦 Testing Order Operations...")
        self.test_order_operations()
        
        # User profile tests
        print("\n👤 Testing User Profile...")
        self.test_user_address_update()
        
        # Error handling tests
        print("\n⚠️ Testing Error Cases...")
        self.test_error_cases()
        
        # Print summary
        print("\n" + "=" * 50)
        print(f"📊 Test Summary:")
        print(f"   Total Tests: {self.tests_run}")
        print(f"   Passed: {self.tests_passed}")
        print(f"   Failed: {self.tests_run - self.tests_passed}")
        print(f"   Success Rate: {(self.tests_passed/self.tests_run*100):.1f}%")
        
        return self.tests_passed == self.tests_run

def main():
    tester = RestaurantAPITester()
    success = tester.run_all_tests()
    
    # Save detailed results
    with open('/app/backend_test_results.json', 'w') as f:
        json.dump({
            'summary': {
                'total_tests': tester.tests_run,
                'passed_tests': tester.tests_passed,
                'failed_tests': tester.tests_run - tester.tests_passed,
                'success_rate': (tester.tests_passed/tester.tests_run*100) if tester.tests_run > 0 else 0
            },
            'test_results': tester.test_results,
            'timestamp': datetime.now().isoformat()
        }, f, indent=2)
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())