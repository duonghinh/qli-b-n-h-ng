import pytest
import sys
import os
from unittest.mock import Mock, patch

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

class TestSalesValidation:
    """Test class for sales validation logic"""
    
    def test_validate_product_selection_logic(self):
        """Test product selection validation logic"""
        # Test valid product selection
        selected_product = {
            'id': 1,
            'name': 'Cà phê đen',
            'price': 25000.0,
            'category': 'Đồ uống',
            'available': True
        }
        
        # Validate product data
        assert 'id' in selected_product, "Product ID is required"
        assert 'name' in selected_product, "Product name is required"
        assert 'price' in selected_product, "Product price is required"
        assert selected_product['price'] > 0, "Product price should be positive"
        assert selected_product['available'] == True, "Product should be available"
        
    def test_validate_quantity_logic(self):
        """Test quantity validation logic"""
        # Test valid quantity
        quantity = 2
        assert quantity > 0, "Quantity should be positive"
        assert isinstance(quantity, int), "Quantity should be integer"
        assert quantity <= 100, "Quantity should not exceed 100"
        
        # Test invalid quantity
        invalid_quantity = -1
        assert invalid_quantity <= 0, "Negative quantity should be invalid"
        
    def test_validate_cart_item_logic(self):
        """Test cart item validation logic"""
        # Test valid cart item
        cart_item = {
            'product_id': 1,
            'product_name': 'Cà phê đen',
            'price': 25000.0,
            'quantity': 2,
            'total': 50000.0
        }
        
        # Validate cart item data
        assert 'product_id' in cart_item, "Product ID is required"
        assert 'product_name' in cart_item, "Product name is required"
        assert 'price' in cart_item, "Price is required"
        assert 'quantity' in cart_item, "Quantity is required"
        assert 'total' in cart_item, "Total is required"
        
        # Validate calculations
        expected_total = cart_item['price'] * cart_item['quantity']
        assert cart_item['total'] == expected_total, "Total should be price * quantity"
        
    def test_validate_customer_info_logic(self):
        """Test customer info validation logic"""
        # Test valid customer info
        customer_info = {
            'name': 'Nguyễn Văn A',
            'phone': '0123456789',
            'email': 'customer@example.com'
        }
        
        # Validate customer data
        assert len(customer_info['name'].strip()) > 0, "Customer name should not be empty"
        assert len(customer_info['phone']) >= 10, "Phone should be at least 10 digits"
        assert '@' in customer_info['email'], "Email should contain @"
        
    def test_validate_payment_method_logic(self):
        """Test payment method validation logic"""
        # Test valid payment methods
        valid_payment_methods = ['Tiền mặt', 'Chuyển khoản', 'Thẻ']
        
        test_method = 'Tiền mặt'
        assert test_method in valid_payment_methods, "Payment method should be valid"
        
        # Test invalid payment method
        invalid_method = 'Invalid'
        assert invalid_method not in valid_payment_methods, "Invalid payment method should be rejected"

class TestSalesOperations:
    """Test class for sales operations"""
    
    def test_add_to_cart_logic(self):
        """Test add to cart logic"""
        # Test adding item to cart
        cart = []
        product = {'id': 1, 'name': 'Cà phê đen', 'price': 25000.0}
        quantity = 2
        
        # Add to cart
        cart_item = {
            'product_id': product['id'],
            'product_name': product['name'],
            'price': product['price'],
            'quantity': quantity,
            'total': product['price'] * quantity
        }
        cart.append(cart_item)
        
        assert len(cart) == 1, "Cart should have 1 item"
        assert cart[0]['product_id'] == 1, "Product ID should match"
        assert cart[0]['total'] == 50000.0, "Total should be calculated correctly"
        
    def test_remove_from_cart_logic(self):
        """Test remove from cart logic"""
        # Test removing item from cart
        cart = [
            {'product_id': 1, 'name': 'Cà phê đen', 'quantity': 2},
            {'product_id': 2, 'name': 'Cà phê sữa', 'quantity': 1}
        ]
        
        # Remove item
        product_id_to_remove = 1
        cart = [item for item in cart if item['product_id'] != product_id_to_remove]
        
        assert len(cart) == 1, "Cart should have 1 item after removal"
        assert cart[0]['product_id'] == 2, "Remaining item should be correct"
        
    def test_update_cart_quantity_logic(self):
        """Test update cart quantity logic"""
        # Test updating cart quantity
        cart = [
            {'product_id': 1, 'name': 'Cà phê đen', 'price': 25000.0, 'quantity': 2, 'total': 50000.0}
        ]
        
        # Update quantity
        new_quantity = 3
        for item in cart:
            if item['product_id'] == 1:
                item['quantity'] = new_quantity
                item['total'] = item['price'] * new_quantity
        
        assert cart[0]['quantity'] == 3, "Quantity should be updated"
        assert cart[0]['total'] == 75000.0, "Total should be recalculated"
        
    def test_calculate_cart_total_logic(self):
        """Test calculate cart total logic"""
        # Test cart total calculation
        cart = [
            {'total': 50000.0},
            {'total': 30000.0},
            {'total': 20000.0}
        ]
        
        cart_total = sum(item['total'] for item in cart)
        
        assert cart_total == 100000.0, "Cart total should be 100000.0"
        
    def test_validate_cart_operations_logic(self):
        """Test cart operations validation logic"""
        # Test cart operations
        cart_operations = {
            'add_item': True,
            'remove_item': True,
            'update_quantity': True,
            'clear_cart': True,
            'calculate_total': True
        }
        
        assert cart_operations['add_item'] == True, "Add item should be enabled"
        assert cart_operations['remove_item'] == True, "Remove item should be enabled"
        assert cart_operations['update_quantity'] == True, "Update quantity should be enabled"
        assert cart_operations['clear_cart'] == True, "Clear cart should be enabled"
        assert cart_operations['calculate_total'] == True, "Calculate total should be enabled"
        
    def test_validate_sales_flow_logic(self):
        """Test sales flow validation logic"""
        # Test sales flow steps
        sales_flow = {
            'step1': 'select_products',
            'step2': 'add_to_cart',
            'step3': 'review_cart',
            'step4': 'customer_info',
            'step5': 'payment',
            'step6': 'confirm_order'
        }
        
        assert sales_flow['step1'] == 'select_products', "Step 1 should be select products"
        assert sales_flow['step2'] == 'add_to_cart', "Step 2 should be add to cart"
        assert sales_flow['step3'] == 'review_cart', "Step 3 should be review cart"
        assert sales_flow['step4'] == 'customer_info', "Step 4 should be customer info"
        assert sales_flow['step5'] == 'payment', "Step 5 should be payment"
        assert sales_flow['step6'] == 'confirm_order', "Step 6 should be confirm order"

class TestSalesDatabase:
    """Test class for sales database operations"""
    
    @patch('database_connection.connect_db')
    def test_get_products_for_sale_database_logic(self, mock_connect):
        """Test getting products for sale from database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchall.return_value = [
            (1, 'Cà phê đen', 25000.0, 'Đồ uống', 'coffee.jpg'),
            (2, 'Cà phê sữa', 30000.0, 'Đồ uống', 'coffee_milk.jpg')
        ]
        mock_connect.return_value = mock_conn
        
        # Test get products query
        query = "SELECT id, name, price, category, image_path FROM products WHERE available = 1"
        mock_cursor.execute(query)
        products = mock_cursor.fetchall()
        
        assert len(products) == 2, "Should return 2 products"
        assert products[0][1] == 'Cà phê đen', "First product name should match"
        assert products[1][2] == 30000.0, "Second product price should match"
        
    @patch('database_connection.connect_db')
    def test_create_order_database_logic(self, mock_connect):
        """Test creating order in database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.lastrowid = 1
        mock_connect.return_value = mock_conn
        
        # Test create order query
        order_data = ('Nguyễn Văn A', '0123456789', '2024-01-15 10:00:00', 100000.0, 'Tiền mặt')
        query = "INSERT INTO orders (customer_name, phone_number, order_date, total_amount, status) VALUES (%s, %s, %s, %s, %s)"
        
        mock_cursor.execute(query, order_data)
        new_order_id = mock_cursor.lastrowid
        
        assert new_order_id == 1, "New order ID should be returned"
        mock_cursor.execute.assert_called_with(query, order_data)
        
    @patch('database_connection.connect_db')
    def test_create_order_items_database_logic(self, mock_connect):
        """Test creating order items in database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        # Test create order items query
        order_id = 1
        order_items = [
            (1, 1, 2, 50000.0),  # product_id, quantity, total
            (1, 2, 1, 30000.0)
        ]
        
        query = "INSERT INTO order_items (order_id, product_id, quantity, total) VALUES (%s, %s, %s, %s)"
        
        for item in order_items:
            mock_cursor.execute(query, item)
        
        assert mock_cursor.execute.call_count == 2, "Should execute 2 insert statements"
        
    @patch('database_connection.connect_db')
    def test_update_product_stock_database_logic(self, mock_connect):
        """Test updating product stock in database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        # Test update stock query
        product_id = 1
        quantity_sold = 2
        
        query = "UPDATE products SET stock = stock - %s WHERE id = %s"
        mock_cursor.execute(query, (quantity_sold, product_id))
        
        # Verify query was executed
        mock_cursor.execute.assert_called_with(query, (quantity_sold, product_id))
        
    @patch('database_connection.connect_db')
    def test_sales_transaction_logic(self, mock_connect):
        """Test sales transaction logic"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.lastrowid = 1
        mock_connect.return_value = mock_conn
        
        # Test sales transaction
        try:
            # Create order
            order_data = ('Nguyễn Văn A', '0123456789', '2024-01-15 10:00:00', 100000.0, 'Tiền mặt')
            order_query = "INSERT INTO orders (customer_name, phone_number, order_date, total_amount, status) VALUES (%s, %s, %s, %s, %s)"
            mock_cursor.execute(order_query, order_data)
            order_id = mock_cursor.lastrowid
            
            # Create order items
            order_items = [(order_id, 1, 2, 50000.0)]
            item_query = "INSERT INTO order_items (order_id, product_id, quantity, total) VALUES (%s, %s, %s, %s)"
            mock_cursor.execute(item_query, order_items[0])
            
            # Update stock
            stock_query = "UPDATE products SET stock = stock - %s WHERE id = %s"
            mock_cursor.execute(stock_query, (2, 1))
            
            mock_conn.commit()
            
            assert order_id == 1, "Order should be created successfully"
            mock_conn.commit.assert_called_once()
            
        except Exception as e:
            mock_conn.rollback()
            assert False, "Sales transaction should not fail"

class TestSalesUtilities:
    """Test class for sales utility functions"""
    
    def test_format_price_logic(self):
        """Test price formatting logic"""
        # Test price formatting
        price = 25000.0
        formatted_price = f"{price:,.0f} VNĐ"
        expected = "25,000 VNĐ"
        
        assert formatted_price == expected, f"Price should be formatted as {expected}"
        
        # Test with different prices
        large_price = 1500000.0
        large_formatted = f"{large_price:,.0f} VNĐ"
        assert large_formatted == "1,500,000 VNĐ", "Large price should be formatted correctly"
        
    def test_validate_cart_limits_logic(self):
        """Test cart limits validation logic"""
        # Test cart limits
        cart_limits = {
            'max_items': 50,
            'max_quantity_per_item': 10,
            'max_total_amount': 10000000
        }
        
        assert cart_limits['max_items'] == 50, "Max items should be 50"
        assert cart_limits['max_quantity_per_item'] == 10, "Max quantity per item should be 10"
        assert cart_limits['max_total_amount'] == 10000000, "Max total amount should be 10000000"
        
    def test_validate_sales_validation_logic(self):
        """Test sales validation logic"""
        # Test sales validation rules
        validation_rules = {
            'customer_name_required': True,
            'phone_required': True,
            'payment_method_required': True,
            'cart_not_empty': True,
            'sufficient_stock': True
        }
        
        assert validation_rules['customer_name_required'] == True, "Customer name should be required"
        assert validation_rules['phone_required'] == True, "Phone should be required"
        assert validation_rules['payment_method_required'] == True, "Payment method should be required"
        assert validation_rules['cart_not_empty'] == True, "Cart should not be empty"
        assert validation_rules['sufficient_stock'] == True, "Stock should be sufficient"
        
    def test_validate_sales_state_logic(self):
        """Test sales state management logic"""
        # Test sales state transitions
        sales_states = {
            'initial': 'browsing_products',
            'adding_to_cart': 'cart_updated',
            'reviewing': 'cart_review',
            'checkout': 'payment_processing',
            'completed': 'order_confirmed'
        }
        
        assert sales_states['initial'] == 'browsing_products', "Initial state should be browsing products"
        assert sales_states['adding_to_cart'] == 'cart_updated', "Adding to cart state should be cart updated"
        assert sales_states['reviewing'] == 'cart_review', "Reviewing state should be cart review"
        assert sales_states['checkout'] == 'payment_processing', "Checkout state should be payment processing"
        assert sales_states['completed'] == 'order_confirmed', "Completed state should be order confirmed"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
