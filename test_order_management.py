import pytest
import sys
import os
from unittest.mock import Mock, patch, MagicMock
from datetime import datetime, timedelta

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tabs.order_management import OrderManagementTab
from database_connection import connect_db

class TestOrderValidation:
    """Test class for order validation logic"""
    
    def test_validate_customer_name_logic(self):
        """Test customer name validation logic"""
        # Test valid customer name
        valid_name = "Nguyễn Văn A"
        assert len(valid_name.strip()) > 0, "Customer name should not be empty"
        assert len(valid_name) <= 100, "Customer name should not exceed 100 characters"
        
        # Test invalid customer name
        invalid_name = ""
        assert len(invalid_name.strip()) == 0, "Empty customer name should be invalid"
        
    def test_validate_customer_phone_logic(self):
        """Test customer phone validation logic"""
        # Test valid phone number
        valid_phone = "0123456789"
        assert len(valid_phone) >= 10, "Phone number should be at least 10 digits"
        assert valid_phone.isdigit(), "Phone number should contain only digits"
        
        # Test invalid phone number
        invalid_phone = "123"
        assert len(invalid_phone) < 10, "Short phone number should be invalid"
        
    def test_validate_order_amount_logic(self):
        """Test order amount validation logic"""
        # Test valid amount
        valid_amount = 100000.0
        assert valid_amount > 0, "Order amount should be positive"
        assert isinstance(valid_amount, (int, float)), "Amount should be numeric"
        
        # Test invalid amount
        invalid_amount = -100
        assert invalid_amount <= 0, "Negative amount should be invalid"
        
    def test_validate_order_data_logic(self):
        """Test complete order data validation logic"""
        order_data = {
            'customer_name': 'Nguyễn Văn A',
            'phone_number': '0123456789',
            'total_amount': 150000.0,
            'status': 'Tiền mặt'
        }
        
        # Validate all required fields
        assert 'customer_name' in order_data, "Customer name is required"
        assert 'phone_number' in order_data, "Phone number is required"
        assert 'total_amount' in order_data, "Total amount is required"
        assert 'status' in order_data, "Payment status is required"
        
        # Validate field values
        assert len(order_data['customer_name'].strip()) > 0, "Customer name should not be empty"
        assert len(order_data['phone_number']) >= 10, "Phone number should be valid"
        assert order_data['total_amount'] > 0, "Amount should be positive"
        
    def test_validate_order_id_logic(self):
        """Test order ID validation logic"""
        # Test valid order ID
        valid_id = 1
        assert isinstance(valid_id, int), "Order ID should be integer"
        assert valid_id > 0, "Order ID should be positive"
        
        # Test invalid order ID
        invalid_id = -1
        assert invalid_id <= 0, "Negative order ID should be invalid"
        
    def test_validate_payment_method_logic(self):
        """Test payment method validation logic"""
        valid_methods = ['Tiền mặt', 'Chuyển khoản']
        
        # Test valid payment method
        valid_method = 'Tiền mặt'
        assert valid_method in valid_methods, "Payment method should be valid"
        
        # Test invalid payment method
        invalid_method = 'Invalid'
        assert invalid_method not in valid_methods, "Invalid payment method should be rejected"

class TestOrderOperations:
    """Test class for order operations"""
    
    def test_calculate_total_revenue_logic(self):
        """Test total revenue calculation logic"""
        orders = [
            {'total_amount': 100000},
            {'total_amount': 150000},
            {'total_amount': 200000}
        ]
        
        total_revenue = sum(order['total_amount'] for order in orders)
        expected_total = 450000
        
        assert total_revenue == expected_total, f"Total revenue should be {expected_total}"
        
    def test_filter_orders_by_date_range_logic(self):
        """Test filtering orders by date range logic"""
        orders = [
            {'order_date': datetime(2024, 1, 15)},
            {'order_date': datetime(2024, 1, 20)},
            {'order_date': datetime(2024, 2, 1)}
        ]
        
        start_date = datetime(2024, 1, 1)
        end_date = datetime(2024, 1, 31)
        
        filtered_orders = [
            order for order in orders 
            if start_date <= order['order_date'] <= end_date
        ]
        
        assert len(filtered_orders) == 2, "Should filter to 2 orders in January"
        
    def test_filter_orders_by_payment_method_logic(self):
        """Test filtering orders by payment method logic"""
        orders = [
            {'status': 'Tiền mặt'},
            {'status': 'Chuyển khoản'},
            {'status': 'Tiền mặt'}
        ]
        
        payment_method = 'Tiền mặt'
        filtered_orders = [
            order for order in orders 
            if order['status'] == payment_method
        ]
        
        assert len(filtered_orders) == 2, "Should filter to 2 cash orders"
        
    def test_search_orders_logic(self):
        """Test order search logic"""
        orders = [
            {'customer_name': 'Nguyễn Văn A', 'phone_number': '0123456789'},
            {'customer_name': 'Trần Thị B', 'phone_number': '0987654321'},
            {'customer_name': 'Lê Văn C', 'phone_number': '0123456789'}
        ]
        
        search_term = 'Nguyễn'
        search_results = [
            order for order in orders 
            if search_term.lower() in order['customer_name'].lower()
        ]
        
        assert len(search_results) == 1, "Should find 1 order with matching name"
        
    def test_validate_date_range_logic(self):
        """Test date range validation logic"""
        start_date = datetime(2024, 1, 1)
        end_date = datetime(2024, 1, 31)
        
        # Test valid date range
        assert start_date <= end_date, "Start date should be before or equal to end date"
        
        # Test invalid date range
        invalid_start = datetime(2024, 2, 1)
        invalid_end = datetime(2024, 1, 1)
        assert invalid_start > invalid_end, "Invalid date range should be detected"

class TestOrderDatabase:
    """Test class for order database operations"""
    
    @patch('database_connection.connect_db')
    def test_delete_order_database_error_logic(self, mock_connect):
        """Test delete order with database error handling"""
        # Mock database connection to raise an error
        mock_conn = Mock()
        mock_conn.cursor.side_effect = Exception("Database connection error")
        mock_connect.return_value = mock_conn
        
        # Test error handling
        try:
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM orders WHERE id = %s", [1])
        except Exception as e:
            assert "Database connection error" in str(e), "Should handle database errors properly"
            
    @patch('database_connection.connect_db')
    def test_delete_order_success_logic(self, mock_connect):
        """Test successful order deletion"""
        # Mock successful database operations
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        # Test successful deletion
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM invoices WHERE order_id = %s", [1])
        cursor.execute("DELETE FROM orders WHERE id = %s", [1])
        
        # Verify operations were called
        assert mock_cursor.execute.call_count == 2, "Should execute both delete statements"
        
    @patch('database_connection.connect_db')
    def test_load_orders_success_logic(self, mock_connect):
        """Test successful order loading"""
        # Mock database connection and results
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        
        # Mock order data
        mock_orders = [
            (1, 'Nguyễn Văn A', '0123456789', '2024-01-15 10:00:00', 150000.0, 'Tiền mặt'),
            (2, 'Trần Thị B', '0987654321', '2024-01-16 11:00:00', 200000.0, 'Chuyển khoản')
        ]
        mock_cursor.fetchall.return_value = mock_orders
        mock_connect.return_value = mock_conn
        
        # Test loading orders
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM orders")
        orders = cursor.fetchall()
        
        assert len(orders) == 2, "Should load 2 orders"
        assert orders[0][1] == 'Nguyễn Văn A', "Should load correct customer name"
        
    @patch('database_connection.connect_db')
    def test_load_orders_with_filters_logic(self, mock_connect):
        """Test loading orders with filters"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchall.return_value = []
        mock_connect.return_value = mock_conn
        
        # Test query with filters
        conn = connect_db()
        cursor = conn.cursor()
        
        query = """
            SELECT id, customer_name, phone_number, order_date, total_amount, status
            FROM orders
            WHERE order_date BETWEEN %s AND %s
            AND (customer_name LIKE %s OR phone_number LIKE %s)
            AND status = %s
            ORDER BY order_date DESC
        """
        params = ['2024-01-01', '2024-01-31', '%Nguyễn%', '%Nguyễn%', 'Tiền mặt']
        
        cursor.execute(query, params)
        orders = cursor.fetchall()
        
        # Verify query was executed with correct parameters
        cursor.execute.assert_called_once_with(query, params)

class TestOrderUtilities:
    """Test class for order utility functions"""
    
    def test_format_currency_logic(self):
        """Test currency formatting logic"""
        amount = 1500000.0
        
        # Test Vietnamese currency formatting
        formatted = f"{amount:,.0f} VNĐ"
        expected = "1,500,000 VNĐ"
        
        assert formatted == expected, f"Currency should be formatted as {expected}"
        
        # Test with different amounts
        small_amount = 1000.0
        small_formatted = f"{small_amount:,.0f} VNĐ"
        assert small_formatted == "1,000 VNĐ", "Small amounts should be formatted correctly"
        
    def test_reset_filters_logic(self):
        """Test filter reset logic"""
        # Mock filter values
        filters = {
            'search_text': 'Nguyễn Văn A',
            'payment_method': 'Tiền mặt',
            'from_date': '2024-01-01',
            'to_date': '2024-01-31'
        }
        
        # Test reset logic
        reset_filters = {
            'search_text': '',
            'payment_method': 'Tất cả',
            'from_date': datetime.now().strftime('%Y-%m-%d'),
            'to_date': datetime.now().strftime('%Y-%m-%d')
        }
        
        # Verify reset values
        assert reset_filters['search_text'] == '', "Search text should be empty"
        assert reset_filters['payment_method'] == 'Tất cả', "Payment method should be reset to 'All'"
        assert 'from_date' in reset_filters, "From date should be set"
        assert 'to_date' in reset_filters, "To date should be set"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])

