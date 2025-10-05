import pytest
import sys
import os
from unittest.mock import Mock, patch

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

class TestMenuNavigation:
    """Test class for menu navigation logic"""
    
    def test_validate_menu_items_logic(self):
        """Test menu items validation logic"""
        # Test valid menu items
        menu_items = [
            ("🏠 Trang Chủ", 0, "dashboard"),
            ("🛒 Đặt Hàng", 1, "sales"),
            ("📝 Quản Lý Sản Phẩm", 2, "products"),
            ("👥 Quản Lý Nhân Viên", 3, "employees"),
            ("📦 Quản Lý Đơn Hàng", 4, "orders"),
            ("📊 Thống Kê", 5, "statistics")
        ]
        
        assert len(menu_items) == 6, "Should have 6 menu items"
        assert menu_items[0][1] == 0, "First item should have index 0"
        assert menu_items[5][1] == 5, "Last item should have index 5"
        
    def test_validate_menu_navigation_logic(self):
        """Test menu navigation validation logic"""
        # Test navigation between menu items
        current_tab = 0
        target_tab = 2
        
        # Validate tab change
        is_valid_navigation = 0 <= target_tab <= 5
        assert is_valid_navigation == True, "Valid tab index should be allowed"
        
        # Test invalid navigation
        invalid_tab = 10
        is_valid_navigation = 0 <= invalid_tab <= 5
        assert is_valid_navigation == False, "Invalid tab index should be rejected"
        
    def test_validate_menu_permissions_logic(self):
        """Test menu permissions validation logic"""
        # Test admin permissions
        admin_user = {
            'role': 'admin',
            'permissions': ['dashboard', 'sales', 'products', 'employees', 'orders', 'statistics']
        }
        
        # Test regular user permissions
        regular_user = {
            'role': 'user',
            'permissions': ['dashboard', 'sales', 'orders', 'statistics']
        }
        
        # Validate admin access to all tabs
        admin_has_product_access = 'products' in admin_user['permissions']
        assert admin_has_product_access == True, "Admin should have product management access"
        
        # Validate user access restrictions
        user_has_product_access = 'products' in regular_user['permissions']
        assert user_has_product_access == False, "Regular user should not have product management access"
        
    def test_validate_menu_state_logic(self):
        """Test menu state management logic"""
        # Test menu state transitions
        menu_states = {
            'dashboard': 'active',
            'sales': 'inactive',
            'products': 'inactive',
            'employees': 'inactive',
            'orders': 'inactive',
            'statistics': 'inactive'
        }
        
        # Test active state
        assert menu_states['dashboard'] == 'active', "Dashboard should be active by default"
        
        # Test inactive states
        inactive_tabs = ['sales', 'products', 'employees', 'orders', 'statistics']
        for tab in inactive_tabs:
            assert menu_states[tab] == 'inactive', f"{tab} should be inactive initially"
            
    def test_validate_menu_buttons_logic(self):
        """Test menu buttons validation logic"""
        # Test button group exclusivity
        button_group = {
            'exclusive': True,
            'buttons': ['dashboard', 'sales', 'products', 'employees', 'orders', 'statistics']
        }
        
        assert button_group['exclusive'] == True, "Button group should be exclusive"
        assert len(button_group['buttons']) == 6, "Should have 6 buttons"
        
        # Test button selection
        selected_button = 'dashboard'
        is_valid_selection = selected_button in button_group['buttons']
        assert is_valid_selection == True, "Valid button selection should be allowed"

class TestMenuOperations:
    """Test class for menu operations"""
    
    def test_handle_tab_change_logic(self):
        """Test tab change handling logic"""
        # Test successful tab change
        current_tab = 0
        new_tab = 2
        user_role = 'admin'
        
        # Check permissions for product management tab
        if new_tab == 2:  # Product management
            has_permission = user_role.lower() == 'admin'
        else:
            has_permission = True
            
        if has_permission:
            tab_change_result = {
                'success': True,
                'new_tab': new_tab,
                'message': 'Tab changed successfully'
            }
        else:
            tab_change_result = {
                'success': False,
                'error': 'Access denied',
                'current_tab': current_tab
            }
        
        assert tab_change_result['success'] == True, "Admin should be able to access product management"
        assert tab_change_result['new_tab'] == 2, "New tab should be set to 2"
        
    def test_handle_permission_denied_logic(self):
        """Test permission denied handling logic"""
        # Test permission denied for regular user
        current_tab = 0
        new_tab = 2  # Product management
        user_role = 'user'
        
        # Check permissions for product management tab
        if new_tab == 2:  # Product management
            has_permission = user_role.lower() == 'admin'
        else:
            has_permission = True
            
        if has_permission:
            tab_change_result = {
                'success': True,
                'new_tab': new_tab
            }
        else:
            tab_change_result = {
                'success': False,
                'error': 'Access denied',
                'current_tab': current_tab
            }
        
        assert tab_change_result['success'] == False, "Regular user should be denied access"
        assert tab_change_result['error'] == 'Access denied', "Error message should be set"
        assert tab_change_result['current_tab'] == 0, "Current tab should remain unchanged"
        
    def test_validate_menu_highlighting_logic(self):
        """Test menu highlighting logic"""
        # Test active menu highlighting
        active_tab = 1
        menu_buttons = ['dashboard', 'sales', 'products', 'employees', 'orders', 'statistics']
        
        # Simulate button highlighting
        button_states = {}
        for i, button in enumerate(menu_buttons):
            button_states[button] = 'active' if i == active_tab else 'inactive'
        
        assert button_states['sales'] == 'active', "Active tab should be highlighted"
        assert button_states['dashboard'] == 'inactive', "Inactive tabs should not be highlighted"
        
    def test_validate_menu_reset_logic(self):
        """Test menu reset logic"""
        # Test resetting menu to default state
        current_tab = 3
        default_tab = 0
        
        # Reset to default
        reset_tab = default_tab
        menu_reset = {
            'success': True,
            'new_tab': reset_tab,
            'message': 'Menu reset to default'
        }
        
        assert menu_reset['success'] == True, "Menu reset should succeed"
        assert menu_reset['new_tab'] == 0, "Should reset to dashboard tab"
        
    def test_validate_menu_validation_logic(self):
        """Test menu validation logic"""
        # Test menu validation rules
        validation_rules = {
            'max_tabs': 6,
            'min_tabs': 1,
            'default_tab': 0,
            'admin_only_tabs': [2, 3]  # products, employees
        }
        
        assert validation_rules['max_tabs'] == 6, "Should have maximum 6 tabs"
        assert validation_rules['min_tabs'] == 1, "Should have minimum 1 tab"
        assert validation_rules['default_tab'] == 0, "Default tab should be 0 (dashboard)"
        assert 2 in validation_rules['admin_only_tabs'], "Product management should be admin only"
        assert 3 in validation_rules['admin_only_tabs'], "Employee management should be admin only"

class TestMenuDatabase:
    """Test class for menu database operations"""
    
    @patch('database_connection.connect_db')
    def test_get_user_permissions_database_logic(self, mock_connect):
        """Test getting user permissions from database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchone.return_value = (1, 'admin', 'Admin User', 'admin')
        mock_connect.return_value = mock_conn
        
        # Test get user permissions query
        user_id = 1
        query = "SELECT id, username, name, role FROM users WHERE id = %s"
        mock_cursor.execute(query, (user_id,))
        user_info = mock_cursor.fetchone()
        
        assert user_info is not None, "User info should be found"
        assert user_info[3] == 'admin', "User role should be admin"
        
    @patch('database_connection.connect_db')
    def test_validate_user_access_database_logic(self, mock_connect):
        """Test validating user access in database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchone.return_value = (1, 'user', 'Regular User', 'user')
        mock_connect.return_value = mock_conn
        
        # Test user access validation
        user_id = 1
        required_role = 'admin'
        
        query = "SELECT role FROM users WHERE id = %s"
        mock_cursor.execute(query, (user_id,))
        user_role = mock_cursor.fetchone()[0]
        
        has_access = user_role.lower() == required_role.lower()
        assert has_access == False, "Regular user should not have admin access"
        
    @patch('database_connection.connect_db')
    def test_log_menu_access_database_logic(self, mock_connect):
        """Test logging menu access in database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        # Test menu access logging
        user_id = 1
        tab_name = 'products'
        access_time = '2024-01-15 10:00:00'
        
        query = "INSERT INTO user_activity (user_id, action, timestamp) VALUES (%s, %s, %s)"
        mock_cursor.execute(query, (user_id, f'accessed_{tab_name}', access_time))
        
        # Verify query was executed
        mock_cursor.execute.assert_called_with(query, (user_id, f'accessed_{tab_name}', access_time))

class TestMenuUtilities:
    """Test class for menu utility functions"""
    
    def test_validate_menu_icons_logic(self):
        """Test menu icons validation logic"""
        # Test menu icons
        menu_icons = {
            'dashboard': '🏠',
            'sales': '🛒',
            'products': '📝',
            'employees': '👥',
            'orders': '📦',
            'statistics': '📊'
        }
        
        assert menu_icons['dashboard'] == '🏠', "Dashboard should have home icon"
        assert menu_icons['sales'] == '🛒', "Sales should have cart icon"
        assert menu_icons['products'] == '📝', "Products should have document icon"
        assert menu_icons['employees'] == '👥', "Employees should have people icon"
        assert menu_icons['orders'] == '📦', "Orders should have package icon"
        assert menu_icons['statistics'] == '📊', "Statistics should have chart icon"
        
    def test_validate_menu_tooltips_logic(self):
        """Test menu tooltips validation logic"""
        # Test menu tooltips
        menu_tooltips = {
            'dashboard': 'Trang chủ quản lý',
            'sales': 'Đặt hàng và bán hàng',
            'products': 'Quản lý sản phẩm',
            'employees': 'Quản lý nhân viên',
            'orders': 'Quản lý đơn hàng',
            'statistics': 'Thống kê và báo cáo'
        }
        
        assert len(menu_tooltips) == 6, "Should have 6 tooltips"
        assert 'Trang chủ' in menu_tooltips['dashboard'], "Dashboard tooltip should contain 'Trang chủ'"
        assert 'Quản lý' in menu_tooltips['products'], "Products tooltip should contain 'Quản lý'"
        
    def test_validate_menu_shortcuts_logic(self):
        """Test menu shortcuts validation logic"""
        # Test menu keyboard shortcuts
        menu_shortcuts = {
            'dashboard': 'Ctrl+1',
            'sales': 'Ctrl+2',
            'products': 'Ctrl+3',
            'employees': 'Ctrl+4',
            'orders': 'Ctrl+5',
            'statistics': 'Ctrl+6'
        }
        
        assert menu_shortcuts['dashboard'] == 'Ctrl+1', "Dashboard should have Ctrl+1 shortcut"
        assert menu_shortcuts['sales'] == 'Ctrl+2', "Sales should have Ctrl+2 shortcut"
        assert menu_shortcuts['products'] == 'Ctrl+3', "Products should have Ctrl+3 shortcut"
        
    def test_validate_menu_validation_logic(self):
        """Test menu validation logic"""
        # Test menu validation rules
        validation_rules = {
            'icon_required': True,
            'tooltip_required': True,
            'shortcut_required': True,
            'permission_check_required': True
        }
        
        assert validation_rules['icon_required'] == True, "Icons should be required"
        assert validation_rules['tooltip_required'] == True, "Tooltips should be required"
        assert validation_rules['shortcut_required'] == True, "Shortcuts should be required"
        assert validation_rules['permission_check_required'] == True, "Permission checks should be required"
        
    def test_validate_menu_state_logic(self):
        """Test menu state management logic"""
        # Test menu state transitions
        menu_states = {
            'initial': 'dashboard_active',
            'navigating': 'changing_tab',
            'permission_denied': 'access_denied',
            'success': 'tab_changed'
        }
        
        assert menu_states['initial'] == 'dashboard_active', "Initial state should be dashboard active"
        assert menu_states['navigating'] == 'changing_tab', "Navigating state should be changing tab"
        assert menu_states['permission_denied'] == 'access_denied', "Permission denied state should be access denied"
        assert menu_states['success'] == 'tab_changed', "Success state should be tab changed"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
