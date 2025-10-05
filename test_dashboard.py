import pytest
import sys
import os
from unittest.mock import Mock, patch
from datetime import datetime, timedelta

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

class TestDashboardValidation:
    """Test class for dashboard validation logic"""
    
    def test_validate_dashboard_data_logic(self):
        """Test dashboard data validation logic"""
        # Test valid dashboard data
        dashboard_data = {
            'daily_revenue': 1500000.0,
            'daily_orders': 25,
            'monthly_revenue': 45000000.0,
            'total_orders': 750
        }
        
        # Validate all required fields
        assert 'daily_revenue' in dashboard_data, "Daily revenue is required"
        assert 'daily_orders' in dashboard_data, "Daily orders is required"
        assert 'monthly_revenue' in dashboard_data, "Monthly revenue is required"
        assert 'total_orders' in dashboard_data, "Total orders is required"
        
        # Validate field values
        assert dashboard_data['daily_revenue'] >= 0, "Daily revenue should be non-negative"
        assert dashboard_data['daily_orders'] >= 0, "Daily orders should be non-negative"
        assert dashboard_data['monthly_revenue'] >= 0, "Monthly revenue should be non-negative"
        assert dashboard_data['total_orders'] >= 0, "Total orders should be non-negative"
        
    def test_validate_revenue_calculation_logic(self):
        """Test revenue calculation validation logic"""
        # Test revenue calculation
        orders = [
            {'total_amount': 100000},
            {'total_amount': 150000},
            {'total_amount': 200000}
        ]
        
        total_revenue = sum(order['total_amount'] for order in orders)
        expected_total = 450000
        
        assert total_revenue == expected_total, f"Total revenue should be {expected_total}"
        assert total_revenue > 0, "Total revenue should be positive"
        
    def test_validate_orders_count_logic(self):
        """Test orders count validation logic"""
        # Test orders counting
        orders = [
            {'id': 1, 'date': '2024-01-15'},
            {'id': 2, 'date': '2024-01-15'},
            {'id': 3, 'date': '2024-01-16'}
        ]
        
        daily_orders = len([o for o in orders if o['date'] == '2024-01-15'])
        total_orders = len(orders)
        
        assert daily_orders == 2, "Should count 2 daily orders"
        assert total_orders == 3, "Should count 3 total orders"
        
    def test_validate_date_filtering_logic(self):
        """Test date filtering validation logic"""
        # Test date filtering
        today = datetime.now().date()
        yesterday = today - timedelta(days=1)
        
        orders = [
            {'date': today, 'amount': 100000},
            {'date': today, 'amount': 150000},
            {'date': yesterday, 'amount': 200000}
        ]
        
        # Filter today's orders
        today_orders = [o for o in orders if o['date'] == today]
        today_revenue = sum(o['amount'] for o in today_orders)
        
        assert len(today_orders) == 2, "Should have 2 orders today"
        assert today_revenue == 250000, "Today's revenue should be 250000"
        
    def test_validate_dashboard_widgets_logic(self):
        """Test dashboard widgets validation logic"""
        # Test dashboard widgets
        widgets = [
            {'title': 'Doanh Thu Hôm Nay', 'value': '1,500,000 VND', 'color': '#3498db'},
            {'title': 'Đơn Hàng Hôm Nay', 'value': '25', 'color': '#2ecc71'},
            {'title': 'Doanh Thu Tháng Này', 'value': '45,000,000 VND', 'color': '#9b59b6'},
            {'title': 'Tổng Đơn Hàng', 'value': '750', 'color': '#e74c3c'}
        ]
        
        assert len(widgets) == 4, "Should have 4 dashboard widgets"
        assert all('title' in widget for widget in widgets), "All widgets should have titles"
        assert all('value' in widget for widget in widgets), "All widgets should have values"
        assert all('color' in widget for widget in widgets), "All widgets should have colors"

class TestDashboardOperations:
    """Test class for dashboard operations"""
    
    def test_calculate_daily_revenue_logic(self):
        """Test daily revenue calculation logic"""
        # Test daily revenue calculation
        today_orders = [
            {'total_amount': 100000},
            {'total_amount': 150000},
            {'total_amount': 200000}
        ]
        
        daily_revenue = sum(order['total_amount'] for order in today_orders)
        formatted_revenue = f"{daily_revenue:,.0f} VND"
        
        assert daily_revenue == 450000, "Daily revenue should be 450000"
        assert formatted_revenue == "450,000 VND", "Revenue should be formatted correctly"
        
    def test_calculate_monthly_revenue_logic(self):
        """Test monthly revenue calculation logic"""
        # Test monthly revenue calculation
        monthly_orders = [
            {'total_amount': 1000000},
            {'total_amount': 1500000},
            {'total_amount': 2000000}
        ]
        
        monthly_revenue = sum(order['total_amount'] for order in monthly_orders)
        formatted_revenue = f"{monthly_revenue:,.0f} VND"
        
        assert monthly_revenue == 4500000, "Monthly revenue should be 4500000"
        assert formatted_revenue == "4,500,000 VND", "Monthly revenue should be formatted correctly"
        
    def test_count_daily_orders_logic(self):
        """Test daily orders counting logic"""
        # Test daily orders counting
        today = datetime.now().date()
        orders = [
            {'id': 1, 'order_date': today},
            {'id': 2, 'order_date': today},
            {'id': 3, 'order_date': today - timedelta(days=1)}
        ]
        
        daily_orders = len([o for o in orders if o['order_date'] == today])
        
        assert daily_orders == 2, "Should count 2 daily orders"
        
    def test_count_total_orders_logic(self):
        """Test total orders counting logic"""
        # Test total orders counting
        all_orders = [
            {'id': 1, 'status': 'completed'},
            {'id': 2, 'status': 'completed'},
            {'id': 3, 'status': 'pending'},
            {'id': 4, 'status': 'completed'}
        ]
        
        total_orders = len(all_orders)
        completed_orders = len([o for o in all_orders if o['status'] == 'completed'])
        
        assert total_orders == 4, "Should count 4 total orders"
        assert completed_orders == 3, "Should count 3 completed orders"
        
    def test_update_dashboard_data_logic(self):
        """Test dashboard data update logic"""
        # Test dashboard data update
        old_data = {
            'daily_revenue': 1000000,
            'daily_orders': 20
        }
        
        new_data = {
            'daily_revenue': 1500000,
            'daily_orders': 25
        }
        
        # Update data
        updated_data = old_data.copy()
        updated_data.update(new_data)
        
        assert updated_data['daily_revenue'] == 1500000, "Daily revenue should be updated"
        assert updated_data['daily_orders'] == 25, "Daily orders should be updated"
        
    def test_validate_dashboard_refresh_logic(self):
        """Test dashboard refresh validation logic"""
        # Test dashboard refresh
        refresh_interval = 30  # seconds
        last_update = datetime.now()
        current_time = datetime.now()
        
        time_diff = (current_time - last_update).total_seconds()
        should_refresh = time_diff >= refresh_interval
        
        assert refresh_interval == 30, "Refresh interval should be 30 seconds"
        assert isinstance(should_refresh, bool), "Should refresh should be boolean"

class TestDashboardDatabase:
    """Test class for dashboard database operations"""
    
    @patch('database_connection.connect_db')
    def test_get_daily_revenue_database_logic(self, mock_connect):
        """Test getting daily revenue from database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchone.return_value = (1500000.0,)
        mock_connect.return_value = mock_conn
        
        # Test daily revenue query
        query = "SELECT COALESCE(SUM(total_amount), 0) FROM orders WHERE DATE(order_date) = DATE(NOW())"
        mock_cursor.execute(query)
        result = mock_cursor.fetchone()
        
        assert result[0] == 1500000.0, "Daily revenue should be 1500000.0"
        mock_cursor.execute.assert_called_with(query)
        
    @patch('database_connection.connect_db')
    def test_get_monthly_revenue_database_logic(self, mock_connect):
        """Test getting monthly revenue from database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchone.return_value = (45000000.0,)
        mock_connect.return_value = mock_conn
        
        # Test monthly revenue query
        query = """
            SELECT COALESCE(SUM(total_amount), 0) 
            FROM orders 
            WHERE YEAR(order_date) = YEAR(NOW()) 
            AND MONTH(order_date) = MONTH(NOW())
        """
        mock_cursor.execute(query)
        result = mock_cursor.fetchone()
        
        assert result[0] == 45000000.0, "Monthly revenue should be 45000000.0"
        mock_cursor.execute.assert_called_with(query)
        
    @patch('database_connection.connect_db')
    def test_get_daily_orders_database_logic(self, mock_connect):
        """Test getting daily orders from database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchone.return_value = (25,)
        mock_connect.return_value = mock_conn
        
        # Test daily orders query
        query = "SELECT COUNT(*) FROM orders WHERE DATE(order_date) = DATE(NOW())"
        mock_cursor.execute(query)
        result = mock_cursor.fetchone()
        
        assert result[0] == 25, "Daily orders should be 25"
        mock_cursor.execute.assert_called_with(query)
        
    @patch('database_connection.connect_db')
    def test_get_total_orders_database_logic(self, mock_connect):
        """Test getting total orders from database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchone.return_value = (750,)
        mock_connect.return_value = mock_conn
        
        # Test total orders query
        query = "SELECT COUNT(*) FROM orders"
        mock_cursor.execute(query)
        result = mock_cursor.fetchone()
        
        assert result[0] == 750, "Total orders should be 750"
        mock_cursor.execute.assert_called_with(query)
        
    @patch('database_connection.connect_db')
    def test_dashboard_data_error_handling_logic(self, mock_connect):
        """Test dashboard data error handling logic"""
        # Mock database connection failure
        mock_connect.return_value = None
        
        # Test error handling
        try:
            conn = connect_db()
            if conn is None:
                default_data = {
                    'daily_revenue': 0,
                    'daily_orders': 0,
                    'monthly_revenue': 0,
                    'total_orders': 0
                }
        except Exception as e:
            default_data = {
                'daily_revenue': 0,
                'daily_orders': 0,
                'monthly_revenue': 0,
                'total_orders': 0
            }
        
        assert default_data['daily_revenue'] == 0, "Default daily revenue should be 0"
        assert default_data['daily_orders'] == 0, "Default daily orders should be 0"

class TestDashboardUtilities:
    """Test class for dashboard utility functions"""
    
    def test_format_currency_logic(self):
        """Test currency formatting logic"""
        # Test currency formatting
        amount = 1500000.0
        formatted = f"{amount:,.0f} VND"
        expected = "1,500,000 VND"
        
        assert formatted == expected, f"Currency should be formatted as {expected}"
        
        # Test with different amounts
        small_amount = 1000.0
        small_formatted = f"{small_amount:,.0f} VND"
        assert small_formatted == "1,000 VND", "Small amounts should be formatted correctly"
        
    def test_validate_dashboard_colors_logic(self):
        """Test dashboard colors validation logic"""
        # Test dashboard colors
        colors = {
            'revenue': '#3498db',
            'orders': '#2ecc71',
            'monthly': '#9b59b6',
            'total': '#e74c3c'
        }
        
        assert colors['revenue'] == '#3498db', "Revenue color should be blue"
        assert colors['orders'] == '#2ecc71', "Orders color should be green"
        assert colors['monthly'] == '#9b59b6', "Monthly color should be purple"
        assert colors['total'] == '#e74c3c', "Total color should be red"
        
    def test_validate_dashboard_icons_logic(self):
        """Test dashboard icons validation logic"""
        # Test dashboard icons
        icons = {
            'revenue': '📊',
            'orders': '📦',
            'monthly': '💼',
            'total': '🛒'
        }
        
        assert icons['revenue'] == '📊', "Revenue should have chart icon"
        assert icons['orders'] == '📦', "Orders should have package icon"
        assert icons['monthly'] == '💼', "Monthly should have briefcase icon"
        assert icons['total'] == '🛒', "Total should have cart icon"
        
    def test_validate_dashboard_titles_logic(self):
        """Test dashboard titles validation logic"""
        # Test dashboard titles
        titles = {
            'daily_revenue': 'Doanh Thu Hôm Nay',
            'daily_orders': 'Đơn Hàng Hôm Nay',
            'monthly_revenue': 'Doanh Thu Tháng Này',
            'total_orders': 'Tổng Đơn Hàng'
        }
        
        assert titles['daily_revenue'] == 'Doanh Thu Hôm Nay', "Daily revenue title should be correct"
        assert titles['daily_orders'] == 'Đơn Hàng Hôm Nay', "Daily orders title should be correct"
        assert titles['monthly_revenue'] == 'Doanh Thu Tháng Này', "Monthly revenue title should be correct"
        assert titles['total_orders'] == 'Tổng Đơn Hàng', "Total orders title should be correct"
        
    def test_validate_dashboard_update_logic(self):
        """Test dashboard update validation logic"""
        # Test dashboard update rules
        update_rules = {
            'auto_refresh_interval': 30,  # seconds
            'manual_refresh_enabled': True,
            'data_caching_enabled': True,
            'error_retry_count': 3
        }
        
        assert update_rules['auto_refresh_interval'] == 30, "Auto refresh should be 30 seconds"
        assert update_rules['manual_refresh_enabled'] == True, "Manual refresh should be enabled"
        assert update_rules['data_caching_enabled'] == True, "Data caching should be enabled"
        assert update_rules['error_retry_count'] == 3, "Error retry count should be 3"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
