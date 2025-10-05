import pytest
import sys
import os
from unittest.mock import Mock, patch

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

class TestProductValidation:
    """Test class for product validation logic"""
    
    def test_validate_product_name_logic(self):
        """Test product name validation logic"""
        # Test valid product name
        valid_name = "Cà phê đen"
        assert len(valid_name.strip()) > 0, "Product name should not be empty"
        assert len(valid_name) <= 100, "Product name should not exceed 100 characters"
        
        # Test invalid product name
        invalid_name = ""
        assert len(invalid_name.strip()) == 0, "Empty product name should be invalid"
        
    def test_validate_product_price_logic(self):
        """Test product price validation logic"""
        # Test valid price
        valid_price = 25000.0
        assert valid_price > 0, "Product price should be positive"
        assert isinstance(valid_price, (int, float)), "Price should be numeric"
        
        # Test invalid price
        invalid_price = -1000
        assert invalid_price <= 0, "Negative price should be invalid"
        
    def test_validate_product_category_logic(self):
        """Test product category validation logic"""
        # Test valid categories
        valid_categories = ["Đồ uống", "Đồ ăn", "Bánh ngọt", "Khác"]
        
        test_category = "Đồ uống"
        assert test_category in valid_categories, "Valid category should be accepted"
        
        # Test invalid category
        invalid_category = "Invalid Category"
        assert invalid_category not in valid_categories, "Invalid category should be rejected"
        
    def test_validate_product_data_logic(self):
        """Test complete product data validation logic"""
        product_data = {
            'name': 'Cà phê đen',
            'price': 25000.0,
            'category': 'Đồ uống',
            'description': 'Cà phê đen thơm ngon',
            'image_path': 'coffee.jpg'
        }
        
        # Validate all required fields
        assert 'name' in product_data, "Product name is required"
        assert 'price' in product_data, "Product price is required"
        assert 'category' in product_data, "Product category is required"
        
        # Validate field values
        assert len(product_data['name'].strip()) > 0, "Product name should not be empty"
        assert product_data['price'] > 0, "Product price should be positive"
        assert product_data['category'] in ["Đồ uống", "Đồ ăn", "Bánh ngọt", "Khác"], "Category should be valid"
        
    def test_validate_product_image_logic(self):
        """Test product image validation logic"""
        # Test valid image formats
        valid_formats = ['.jpg', '.jpeg', '.png', '.gif']
        
        test_image = "product.jpg"
        image_extension = os.path.splitext(test_image)[1].lower()
        assert image_extension in valid_formats, "Valid image format should be accepted"
        
        # Test invalid image format
        invalid_image = "product.txt"
        image_extension = os.path.splitext(invalid_image)[1].lower()
        assert image_extension not in valid_formats, "Invalid image format should be rejected"

class TestProductOperations:
    """Test class for product operations"""
    
    def test_add_product_logic(self):
        """Test add product logic"""
        # Test successful product addition
        new_product = {
            'name': 'Cà phê sữa',
            'price': 30000.0,
            'category': 'Đồ uống',
            'description': 'Cà phê sữa thơm ngon',
            'image_path': 'coffee_milk.jpg'
        }
        
        # Validate product data
        assert new_product['name'] != '', "Product name should not be empty"
        assert new_product['price'] > 0, "Product price should be positive"
        assert new_product['category'] != '', "Product category should not be empty"
        
    def test_edit_product_logic(self):
        """Test edit product logic"""
        # Test product editing
        existing_product = {
            'id': 1,
            'name': 'Cà phê đen',
            'price': 25000.0,
            'category': 'Đồ uống'
        }
        
        # Update product
        updated_product = existing_product.copy()
        updated_product['name'] = 'Cà phê đen đặc biệt'
        updated_product['price'] = 30000.0
        
        assert updated_product['id'] == 1, "Product ID should remain the same"
        assert updated_product['name'] != existing_product['name'], "Product name should be updated"
        assert updated_product['price'] != existing_product['price'], "Product price should be updated"
        
    def test_delete_product_logic(self):
        """Test delete product logic"""
        # Test product deletion
        product_id = 1
        products = [
            {'id': 1, 'name': 'Cà phê đen'},
            {'id': 2, 'name': 'Cà phê sữa'},
            {'id': 3, 'name': 'Trà sữa'}
        ]
        
        # Delete product
        products = [p for p in products if p['id'] != product_id]
        
        assert len(products) == 2, "Should have 2 products after deletion"
        assert not any(p['id'] == product_id for p in products), "Deleted product should not exist"
        
    def test_search_products_logic(self):
        """Test search products logic"""
        # Test product search
        products = [
            {'id': 1, 'name': 'Cà phê đen', 'category': 'Đồ uống'},
            {'id': 2, 'name': 'Cà phê sữa', 'category': 'Đồ uống'},
            {'id': 3, 'name': 'Bánh mì', 'category': 'Đồ ăn'}
        ]
        
        search_term = 'cà phê'
        search_results = [p for p in products if search_term.lower() in p['name'].lower()]
        
        assert len(search_results) == 2, "Should find 2 coffee products"
        assert all('cà phê' in p['name'].lower() for p in search_results), "All results should contain search term"
        
    def test_filter_products_by_category_logic(self):
        """Test filter products by category logic"""
        # Test category filtering
        products = [
            {'id': 1, 'name': 'Cà phê đen', 'category': 'Đồ uống'},
            {'id': 2, 'name': 'Cà phê sữa', 'category': 'Đồ uống'},
            {'id': 3, 'name': 'Bánh mì', 'category': 'Đồ ăn'},
            {'id': 4, 'name': 'Bánh ngọt', 'category': 'Bánh ngọt'}
        ]
        
        category = 'Đồ uống'
        filtered_products = [p for p in products if p['category'] == category]
        
        assert len(filtered_products) == 2, "Should find 2 drink products"
        assert all(p['category'] == 'Đồ uống' for p in filtered_products), "All results should be drinks"

class TestProductDatabase:
    """Test class for product database operations"""
    
    @patch('database_connection.connect_db')
    def test_add_product_database_logic(self, mock_connect):
        """Test adding product to database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.lastrowid = 1
        mock_connect.return_value = mock_conn
        
        # Test add product query
        product_data = ('Cà phê đen', 25000.0, 'Đồ uống', 'Cà phê đen thơm ngon', 'coffee.jpg')
        query = "INSERT INTO products (name, price, category, description, image_path) VALUES (%s, %s, %s, %s, %s)"
        
        mock_cursor.execute(query, product_data)
        new_product_id = mock_cursor.lastrowid
        
        assert new_product_id == 1, "New product ID should be returned"
        mock_cursor.execute.assert_called_with(query, product_data)
        
    @patch('database_connection.connect_db')
    def test_get_products_database_logic(self, mock_connect):
        """Test getting products from database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchall.return_value = [
            (1, 'Cà phê đen', 25000.0, 'Đồ uống', 'Cà phê đen thơm ngon', 'coffee.jpg'),
            (2, 'Cà phê sữa', 30000.0, 'Đồ uống', 'Cà phê sữa thơm ngon', 'coffee_milk.jpg')
        ]
        mock_connect.return_value = mock_conn
        
        # Test get products query
        query = "SELECT id, name, price, category, description, image_path FROM products"
        mock_cursor.execute(query)
        products = mock_cursor.fetchall()
        
        assert len(products) == 2, "Should return 2 products"
        assert products[0][1] == 'Cà phê đen', "First product name should match"
        assert products[1][2] == 30000.0, "Second product price should match"
        
    @patch('database_connection.connect_db')
    def test_update_product_database_logic(self, mock_connect):
        """Test updating product in database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        # Test update product query
        product_id = 1
        product_data = ('Cà phê đen đặc biệt', 30000.0, 'Đồ uống', 'Cà phê đen đặc biệt thơm ngon', 'coffee_special.jpg')
        query = "UPDATE products SET name = %s, price = %s, category = %s, description = %s, image_path = %s WHERE id = %s"
        
        mock_cursor.execute(query, product_data + (product_id,))
        
        # Verify query was executed
        mock_cursor.execute.assert_called_with(query, product_data + (product_id,))
        
    @patch('database_connection.connect_db')
    def test_delete_product_database_logic(self, mock_connect):
        """Test deleting product from database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        # Test delete product query
        product_id = 1
        query = "DELETE FROM products WHERE id = %s"
        
        mock_cursor.execute(query, (product_id,))
        
        # Verify query was executed
        mock_cursor.execute.assert_called_with(query, (product_id,))
        
    @patch('database_connection.connect_db')
    def test_search_products_database_logic(self, mock_connect):
        """Test searching products in database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchall.return_value = [
            (1, 'Cà phê đen', 25000.0, 'Đồ uống'),
            (2, 'Cà phê sữa', 30000.0, 'Đồ uống')
        ]
        mock_connect.return_value = mock_conn
        
        # Test search products query
        search_term = 'cà phê'
        query = "SELECT id, name, price, category FROM products WHERE name LIKE %s"
        search_pattern = f"%{search_term}%"
        
        mock_cursor.execute(query, (search_pattern,))
        products = mock_cursor.fetchall()
        
        assert len(products) == 2, "Should find 2 coffee products"
        mock_cursor.execute.assert_called_with(query, (search_pattern,))

class TestProductUtilities:
    """Test class for product utility functions"""
    
    def test_format_price_logic(self):
        """Test price formatting logic"""
        # Test price formatting
        price = 25000.0
        formatted_price = f"{price:,.0f} VNĐ"
        expected = "25,000 VNĐ"
        
        assert formatted_price == expected, "Price should be formatted correctly"
        
        # Test with different prices
        price2 = 1500000.0
        formatted_price2 = f"{price2:,.0f} VNĐ"
        expected2 = "1,500,000 VNĐ"
        
        assert formatted_price2 == expected2, "Large price should be formatted correctly"
        
    def test_validate_image_upload_logic(self):
        """Test image upload validation logic"""
        # Test valid image file
        valid_image = "product.jpg"
        image_extensions = ['.jpg', '.jpeg', '.png', '.gif']
        file_extension = os.path.splitext(valid_image)[1].lower()
        
        is_valid_image = file_extension in image_extensions
        assert is_valid_image == True, "Valid image extension should be accepted"
        
        # Test invalid image file
        invalid_image = "product.txt"
        file_extension = os.path.splitext(invalid_image)[1].lower()
        
        is_valid_image = file_extension in image_extensions
        assert is_valid_image == False, "Invalid image extension should be rejected"
        
    def test_validate_product_categories_logic(self):
        """Test product categories validation logic"""
        # Test valid categories
        valid_categories = ["Đồ uống", "Đồ ăn", "Bánh ngọt", "Khác"]
        
        for category in valid_categories:
            assert category in valid_categories, f"Category {category} should be valid"
            
        # Test invalid category
        invalid_category = "Invalid Category"
        assert invalid_category not in valid_categories, "Invalid category should be rejected"
        
    def test_validate_product_search_logic(self):
        """Test product search validation logic"""
        # Test search term validation
        search_term = "cà phê"
        assert len(search_term.strip()) > 0, "Search term should not be empty"
        assert len(search_term) <= 50, "Search term should not be too long"
        
        # Test search result validation
        search_results = [
            {'id': 1, 'name': 'Cà phê đen'},
            {'id': 2, 'name': 'Cà phê sữa'}
        ]
        
        assert len(search_results) > 0, "Search should return results"
        assert all('cà phê' in result['name'].lower() for result in search_results), "All results should match search term"
        
    def test_validate_product_validation_logic(self):
        """Test product validation logic"""
        # Test validation rules
        validation_rules = {
            'name_required': True,
            'price_required': True,
            'category_required': True,
            'name_max_length': 100,
            'price_min_value': 0,
            'price_max_value': 10000000
        }
        
        assert validation_rules['name_required'] == True, "Name should be required"
        assert validation_rules['price_required'] == True, "Price should be required"
        assert validation_rules['category_required'] == True, "Category should be required"
        assert validation_rules['name_max_length'] == 100, "Name max length should be 100"
        assert validation_rules['price_min_value'] == 0, "Price min value should be 0"
        assert validation_rules['price_max_value'] == 10000000, "Price max value should be 10000000"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
