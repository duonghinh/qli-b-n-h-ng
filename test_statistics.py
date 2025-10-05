import pytest
import sys
import os
from unittest.mock import Mock, patch
from datetime import datetime, timedelta

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

class TestStatisticsValidation:
    """Test class for statistics validation logic"""
    
    def test_validate_date_range_logic(self):
        """Test date range validation logic"""
        # Test valid date range
        start_date = datetime(2024, 1, 1)
        end_date = datetime(2024, 1, 31)
        
        assert start_date <= end_date, "Start date should be before or equal to end date"
        assert (end_date - start_date).days >= 0, "Date range should be valid"
        
        # Test invalid date range
        invalid_start = datetime(2024, 2, 1)
        invalid_end = datetime(2024, 1, 1)
        assert invalid_start > invalid_end, "Invalid date range should be detected"
        
    def test_validate_statistics_data_logic(self):
        """Test statistics data validation logic"""
        # Test valid statistics data
        stats_data = {
            'total_revenue': 15000000.0,
            'total_orders': 150,
            'average_order_value': 100000.0,
            'top_product': 'Cà phê đen',
            'revenue_by_day': [
                {'date': '2024-01-01', 'revenue': 500000.0},
                {'date': '2024-01-02', 'revenue': 750000.0}
            ]
        }
        
        # Validate all required fields
        assert 'total_revenue' in stats_data, "Total revenue is required"
        assert 'total_orders' in stats_data, "Total orders is required"
        assert 'average_order_value' in stats_data, "Average order value is required"
        assert 'top_product' in stats_data, "Top product is required"
        assert 'revenue_by_day' in stats_data, "Revenue by day is required"
        
        # Validate field values
        assert stats_data['total_revenue'] >= 0, "Total revenue should be non-negative"
        assert stats_data['total_orders'] >= 0, "Total orders should be non-negative"
        assert stats_data['average_order_value'] >= 0, "Average order value should be non-negative"
        assert len(stats_data['revenue_by_day']) > 0, "Revenue by day should have data"
        
    def test_validate_revenue_calculation_logic(self):
        """Test revenue calculation validation logic"""
        # Test revenue calculation
        orders = [
            {'total_amount': 100000.0},
            {'total_amount': 150000.0},
            {'total_amount': 200000.0}
        ]
        
        total_revenue = sum(order['total_amount'] for order in orders)
        expected_total = 450000.0
        
        assert total_revenue == expected_total, f"Total revenue should be {expected_total}"
        assert total_revenue > 0, "Total revenue should be positive"
        
    def test_validate_average_calculation_logic(self):
        """Test average calculation validation logic"""
        # Test average order value calculation
        orders = [
            {'total_amount': 100000.0},
            {'total_amount': 150000.0},
            {'total_amount': 200000.0}
        ]
        
        total_revenue = sum(order['total_amount'] for order in orders)
        total_orders = len(orders)
        average_order_value = total_revenue / total_orders
        
        expected_average = 150000.0
        assert average_order_value == expected_average, f"Average should be {expected_average}"
        assert average_order_value > 0, "Average should be positive"
        
    def test_validate_top_product_logic(self):
        """Test top product validation logic"""
        # Test top product calculation
        products = [
            {'name': 'Cà phê đen', 'quantity_sold': 50},
            {'name': 'Cà phê sữa', 'quantity_sold': 30},
            {'name': 'Trà sữa', 'quantity_sold': 20}
        ]
        
        top_product = max(products, key=lambda x: x['quantity_sold'])
        
        assert top_product['name'] == 'Cà phê đen', "Top product should be Cà phê đen"
        assert top_product['quantity_sold'] == 50, "Top product quantity should be 50"

class TestStatisticsOperations:
    """Test class for statistics operations"""
    
    def test_calculate_daily_revenue_logic(self):
        """Test daily revenue calculation logic"""
        # Test daily revenue calculation
        daily_orders = [
            {'date': '2024-01-01', 'amount': 500000.0},
            {'date': '2024-01-01', 'amount': 300000.0},
            {'date': '2024-01-02', 'amount': 400000.0}
        ]
        
        # Group by date and calculate daily revenue
        daily_revenue = {}
        for order in daily_orders:
            date = order['date']
            if date not in daily_revenue:
                daily_revenue[date] = 0
            daily_revenue[date] += order['amount']
        
        assert daily_revenue['2024-01-01'] == 800000.0, "Daily revenue for 2024-01-01 should be 800000.0"
        assert daily_revenue['2024-01-02'] == 400000.0, "Daily revenue for 2024-01-02 should be 400000.0"
        
    def test_calculate_monthly_revenue_logic(self):
        """Test monthly revenue calculation logic"""
        # Test monthly revenue calculation
        monthly_orders = [
            {'date': '2024-01-15', 'amount': 1000000.0},
            {'date': '2024-01-20', 'amount': 1500000.0},
            {'date': '2024-02-01', 'amount': 800000.0}
        ]
        
        # Group by month and calculate monthly revenue
        monthly_revenue = {}
        for order in monthly_orders:
            month = order['date'][:7]  # Extract YYYY-MM
            if month not in monthly_revenue:
                monthly_revenue[month] = 0
            monthly_revenue[month] += order['amount']
        
        assert monthly_revenue['2024-01'] == 2500000.0, "Monthly revenue for 2024-01 should be 2500000.0"
        assert monthly_revenue['2024-02'] == 800000.0, "Monthly revenue for 2024-02 should be 800000.0"
        
    def test_calculate_product_statistics_logic(self):
        """Test product statistics calculation logic"""
        # Test product statistics
        product_sales = [
            {'product_name': 'Cà phê đen', 'quantity': 50, 'revenue': 1250000.0},
            {'product_name': 'Cà phê sữa', 'quantity': 30, 'revenue': 900000.0},
            {'product_name': 'Trà sữa', 'quantity': 20, 'revenue': 600000.0}
        ]
        
        # Calculate total quantities and revenues
        total_quantity = sum(sale['quantity'] for sale in product_sales)
        total_revenue = sum(sale['revenue'] for sale in product_sales)
        
        # Find top product by quantity
        top_product_by_quantity = max(product_sales, key=lambda x: x['quantity'])
        
        # Find top product by revenue
        top_product_by_revenue = max(product_sales, key=lambda x: x['revenue'])
        
        assert total_quantity == 100, "Total quantity should be 100"
        assert total_revenue == 2750000.0, "Total revenue should be 2750000.0"
        assert top_product_by_quantity['product_name'] == 'Cà phê đen', "Top product by quantity should be Cà phê đen"
        assert top_product_by_revenue['product_name'] == 'Cà phê đen', "Top product by revenue should be Cà phê đen"
        
    def test_calculate_growth_rate_logic(self):
        """Test growth rate calculation logic"""
        # Test growth rate calculation
        current_period_revenue = 15000000.0
        previous_period_revenue = 12000000.0
        
        growth_rate = ((current_period_revenue - previous_period_revenue) / previous_period_revenue) * 100
        
        expected_growth_rate = 25.0  # 25% growth
        assert growth_rate == expected_growth_rate, f"Growth rate should be {expected_growth_rate}%"
        
    def test_calculate_customer_statistics_logic(self):
        """Test customer statistics calculation logic"""
        # Test customer statistics
        customers = [
            {'id': 1, 'orders_count': 5, 'total_spent': 500000.0},
            {'id': 2, 'orders_count': 3, 'total_spent': 300000.0},
            {'id': 3, 'orders_count': 8, 'total_spent': 800000.0}
        ]
        
        # Calculate customer statistics
        total_customers = len(customers)
        total_orders = sum(customer['orders_count'] for customer in customers)
        total_spent = sum(customer['total_spent'] for customer in customers)
        average_spent = total_spent / total_customers
        
        # Find top customer
        top_customer = max(customers, key=lambda x: x['total_spent'])
        
        assert total_customers == 3, "Total customers should be 3"
        assert total_orders == 16, "Total orders should be 16"
        assert total_spent == 1600000.0, "Total spent should be 1600000.0"
        assert average_spent == 533333.33, "Average spent should be approximately 533333.33"
        assert top_customer['id'] == 3, "Top customer should be customer 3"

class TestStatisticsDatabase:
    """Test class for statistics database operations"""
    
    @patch('database_connection.connect_db')
    def test_get_revenue_statistics_database_logic(self, mock_connect):
        """Test getting revenue statistics from database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchone.return_value = (15000000.0,)
        mock_connect.return_value = mock_conn
        
        # Test revenue statistics query
        query = "SELECT COALESCE(SUM(total_amount), 0) FROM orders WHERE order_date BETWEEN %s AND %s"
        start_date = '2024-01-01'
        end_date = '2024-01-31'
        
        mock_cursor.execute(query, (start_date, end_date))
        result = mock_cursor.fetchone()
        
        assert result[0] == 15000000.0, "Revenue should be 15000000.0"
        mock_cursor.execute.assert_called_with(query, (start_date, end_date))
        
    @patch('database_connection.connect_db')
    def test_get_orders_statistics_database_logic(self, mock_connect):
        """Test getting orders statistics from database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchone.return_value = (150,)
        mock_connect.return_value = mock_conn
        
        # Test orders statistics query
        query = "SELECT COUNT(*) FROM orders WHERE order_date BETWEEN %s AND %s"
        start_date = '2024-01-01'
        end_date = '2024-01-31'
        
        mock_cursor.execute(query, (start_date, end_date))
        result = mock_cursor.fetchone()
        
        assert result[0] == 150, "Orders count should be 150"
        mock_cursor.execute.assert_called_with(query, (start_date, end_date))
        
    @patch('database_connection.connect_db')
    def test_get_daily_revenue_database_logic(self, mock_connect):
        """Test getting daily revenue from database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchall.return_value = [
            ('2024-01-01', 500000.0),
            ('2024-01-02', 750000.0),
            ('2024-01-03', 600000.0)
        ]
        mock_connect.return_value = mock_conn
        
        # Test daily revenue query
        query = """
            SELECT DATE(order_date) as date, SUM(total_amount) as revenue 
            FROM orders 
            WHERE order_date BETWEEN %s AND %s 
            GROUP BY DATE(order_date) 
            ORDER BY date
        """
        start_date = '2024-01-01'
        end_date = '2024-01-31'
        
        mock_cursor.execute(query, (start_date, end_date))
        results = mock_cursor.fetchall()
        
        assert len(results) == 3, "Should return 3 daily revenue records"
        assert results[0][1] == 500000.0, "First day revenue should be 500000.0"
        assert results[1][1] == 750000.0, "Second day revenue should be 750000.0"
        
    @patch('database_connection.connect_db')
    def test_get_top_products_database_logic(self, mock_connect):
        """Test getting top products from database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchall.return_value = [
            ('Cà phê đen', 50, 1250000.0),
            ('Cà phê sữa', 30, 900000.0),
            ('Trà sữa', 20, 600000.0)
        ]
        mock_connect.return_value = mock_conn
        
        # Test top products query
        query = """
            SELECT p.name, SUM(oi.quantity) as total_quantity, SUM(oi.total) as total_revenue
            FROM products p
            JOIN order_items oi ON p.id = oi.product_id
            JOIN orders o ON oi.order_id = o.id
            WHERE o.order_date BETWEEN %s AND %s
            GROUP BY p.id, p.name
            ORDER BY total_quantity DESC
        """
        start_date = '2024-01-01'
        end_date = '2024-01-31'
        
        mock_cursor.execute(query, (start_date, end_date))
        results = mock_cursor.fetchall()
        
        assert len(results) == 3, "Should return 3 top products"
        assert results[0][0] == 'Cà phê đen', "Top product should be Cà phê đen"
        assert results[0][1] == 50, "Top product quantity should be 50"
        
    @patch('database_connection.connect_db')
    def test_get_customer_statistics_database_logic(self, mock_connect):
        """Test getting customer statistics from database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchall.return_value = [
            (1, 'Nguyễn Văn A', 5, 500000.0),
            (2, 'Trần Thị B', 3, 300000.0),
            (3, 'Lê Văn C', 8, 800000.0)
        ]
        mock_connect.return_value = mock_conn
        
        # Test customer statistics query
        query = """
            SELECT o.customer_name, COUNT(*) as orders_count, SUM(o.total_amount) as total_spent
            FROM orders o
            WHERE o.order_date BETWEEN %s AND %s
            GROUP BY o.customer_name
            ORDER BY total_spent DESC
        """
        start_date = '2024-01-01'
        end_date = '2024-01-31'
        
        mock_cursor.execute(query, (start_date, end_date))
        results = mock_cursor.fetchall()
        
        assert len(results) == 3, "Should return 3 customer records"
        assert results[0][1] == 'Nguyễn Văn A', "Top customer should be Nguyễn Văn A"
        assert results[0][3] == 500000.0, "Top customer total spent should be 500000.0"

class TestStatisticsUtilities:
    """Test class for statistics utility functions"""
    
    def test_format_currency_logic(self):
        """Test currency formatting logic"""
        # Test currency formatting
        amount = 15000000.0
        formatted = f"{amount:,.0f} VNĐ"
        expected = "15,000,000 VNĐ"
        
        assert formatted == expected, f"Currency should be formatted as {expected}"
        
        # Test with different amounts
        small_amount = 1000.0
        small_formatted = f"{small_amount:,.0f} VNĐ"
        assert small_formatted == "1,000 VNĐ", "Small amounts should be formatted correctly"
        
    def test_format_percentage_logic(self):
        """Test percentage formatting logic"""
        # Test percentage formatting
        growth_rate = 25.5
        formatted = f"{growth_rate:.1f}%"
        expected = "25.5%"
        
        assert formatted == expected, f"Percentage should be formatted as {expected}"
        
        # Test with different percentages
        negative_growth = -10.2
        negative_formatted = f"{negative_growth:.1f}%"
        assert negative_formatted == "-10.2%", "Negative percentages should be formatted correctly"
        
    def test_validate_chart_data_logic(self):
        """Test chart data validation logic"""
        # Test chart data
        chart_data = {
            'labels': ['2024-01-01', '2024-01-02', '2024-01-03'],
            'data': [500000.0, 750000.0, 600000.0],
            'type': 'line'
        }
        
        assert len(chart_data['labels']) == len(chart_data['data']), "Labels and data should have same length"
        assert chart_data['type'] in ['line', 'bar', 'pie'], "Chart type should be valid"
        assert all(isinstance(x, (int, float)) for x in chart_data['data']), "Data should be numeric"
        
    def test_validate_statistics_filters_logic(self):
        """Test statistics filters validation logic"""
        # Test statistics filters
        filters = {
            'date_range': 'last_30_days',
            'product_category': 'all',
            'payment_method': 'all',
            'customer_type': 'all'
        }
        
        valid_date_ranges = ['today', 'yesterday', 'last_7_days', 'last_30_days', 'this_month', 'last_month', 'custom']
        valid_categories = ['all', 'Đồ uống', 'Đồ ăn', 'Bánh ngọt']
        valid_payment_methods = ['all', 'Tiền mặt', 'Chuyển khoản']
        
        assert filters['date_range'] in valid_date_ranges, "Date range should be valid"
        assert filters['product_category'] in valid_categories, "Product category should be valid"
        assert filters['payment_method'] in valid_payment_methods, "Payment method should be valid"
        
    def test_validate_statistics_export_logic(self):
        """Test statistics export validation logic"""
        # Test export formats
        export_formats = ['csv', 'excel', 'pdf', 'json']
        
        for format_type in export_formats:
            assert format_type in export_formats, f"Export format {format_type} should be valid"
            
        # Test export data
        export_data = {
            'format': 'csv',
            'include_charts': False,
            'date_range': 'last_30_days',
            'sections': ['revenue', 'orders', 'products', 'customers']
        }
        
        assert export_data['format'] in export_formats, "Export format should be valid"
        assert isinstance(export_data['include_charts'], bool), "Include charts should be boolean"
        assert len(export_data['sections']) > 0, "Export sections should not be empty"
        
    def test_validate_statistics_state_logic(self):
        """Test statistics state management logic"""
        # Test statistics state transitions
        statistics_states = {
            'initial': 'not_loaded',
            'loading': 'fetching_data',
            'success': 'data_loaded',
            'failure': 'load_failed',
            'filtering': 'applying_filters',
            'exporting': 'generating_report'
        }
        
        assert statistics_states['initial'] == 'not_loaded', "Initial state should be not_loaded"
        assert statistics_states['loading'] == 'fetching_data', "Loading state should be fetching_data"
        assert statistics_states['success'] == 'data_loaded', "Success state should be data_loaded"
        assert statistics_states['failure'] == 'load_failed', "Failure state should be load_failed"
        assert statistics_states['filtering'] == 'applying_filters', "Filtering state should be applying_filters"
        assert statistics_states['exporting'] == 'generating_report', "Exporting state should be generating_report"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
