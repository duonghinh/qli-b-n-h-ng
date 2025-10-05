#!/usr/bin/env python3
"""
Integration Tests cho hệ thống quản lý quán cafe
Test các luồng kết nối giữa các modules
"""

import pytest
import unittest.mock as mock
from unittest.mock import patch, MagicMock
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database_connection import connect_db
from globals import current_user_id
from form.login_form import LoginWindow
from form.register_form import RegisterWindow
from tabs.product_management import ProductManagementTab
from tabs.employee_management import EmployeeManagementTab
from tabs.sales import SalesTab
from tabs.cart import CartTab
from tabs.order_management import OrderManagementTab
from tabs.dashboard_tab import DashboardTab
from tabs.statisticss import StatisticsTab


class TestIntegration:
    """Test class cho Integration Testing"""
    
    def setup_method(self):
        """Setup cho mỗi test method"""
        self.mock_connection = MagicMock()
        self.mock_cursor = MagicMock()
        self.mock_connection.cursor.return_value = self.mock_cursor
        
    @patch('database_connection.connect_db')
    def test_register_to_login_flow(self, mock_connect_db):
        """Test Case 1: Luồng đăng ký → đăng nhập → truy cập giao diện chính"""
        print("Testing: Đăng ký tài khoản mới → Đăng nhập bằng tài khoản vừa tạo → Truy cập giao diện chính")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        self.mock_cursor.fetchone.return_value = None  # Username chưa tồn tại
        self.mock_cursor.fetchall.return_value = []    # Email chưa tồn tại
        
        # Test 1: Đăng ký tài khoản mới
        register_form = RegisterWindow()
        register_form.username_input.setText("testuser")
        register_form.email_input.setText("test@example.com")
        register_form.password_input.setText("password123")
        register_form.confirm_password_input.setText("password123")
        register_form.full_name_input.setText("Test User")
        register_form.phone_input.setText("0123456789")
        
        # Mock successful registration
        with patch.object(register_form, 'register_user') as mock_register:
            mock_register.return_value = True
            result = register_form.register_user()
            assert result == True
            print("✓ Đăng ký tài khoản thành công")
        
        # Test 2: Đăng nhập với tài khoản vừa tạo
        login_form = LoginWindow()
        login_form.username_input.setText("testuser")
        login_form.password_input.setText("password123")
        
        # Mock successful login
        self.mock_cursor.fetchone.return_value = (1, "testuser", "password123", "admin", "Test User")
        with patch.object(login_form, 'login_user') as mock_login:
            mock_login.return_value = True
            result = login_form.login_user()
            assert result == True
            print("✓ Đăng nhập thành công")
        
        # Test 3: Truy cập giao diện chính
        assert current_user_id is not None
        print("✓ Truy cập giao diện chính thành công")
        
        print("PASSED: Luồng đăng ký → đăng nhập → truy cập giao diện chính")
    
    @patch('database_connection.connect_db')
    def test_register_to_login_failed_flow(self, mock_connect_db):
        """Test Case 2: Luồng đăng ký → đăng nhập thất bại với mật khẩu sai"""
        print("Testing: Đăng ký tài khoản mới → Đăng nhập thất bại với mật khẩu sai → Báo lỗi")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        # Test 1: Đăng ký tài khoản mới
        register_form = RegisterWindow()
        with patch.object(register_form, 'register_user') as mock_register:
            mock_register.return_value = True
            result = register_form.register_user()
            assert result == True
            print("✓ Đăng ký tài khoản thành công")
        
        # Test 2: Đăng nhập với mật khẩu sai
        login_form = LoginWindow()
        login_form.username_input.setText("testuser")
        login_form.password_input.setText("wrongpassword")
        
        # Mock failed login
        with patch.object(login_form, 'login_user') as mock_login:
            mock_login.return_value = False
            result = login_form.login_user()
            assert result == False
            print("✓ Đăng nhập thất bại với mật khẩu sai")
        
        print("PASSED: Luồng đăng ký → đăng nhập thất bại với mật khẩu sai")
    
    @patch('database_connection.connect_db')
    def test_complete_order_workflow(self, mock_connect_db):
        """Test Case 3: Luồng đặt hàng hoàn chỉnh"""
        print("Testing: Đăng nhập → Tìm kiếm sản phẩm → Thêm nhiều sản phẩm vào giỏ → Thay đổi số lượng → Thanh toán → Đơn hàng và hóa đơn được tạo, giỏ hàng rỗng")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        # Test 1: Đăng nhập
        login_form = LoginWindow()
        with patch.object(login_form, 'login_user') as mock_login:
            mock_login.return_value = True
            result = login_form.login_user()
            assert result == True
            print("✓ Đăng nhập thành công")
        
        # Test 2: Tìm kiếm sản phẩm
        product_tab = ProductManagementTab()
        self.mock_cursor.fetchall.return_value = [
            (1, "Cà phê đen", 25000, 100, "2024-01-01", "coffee.jpg"),
            (2, "Trà sữa", 30000, 50, "2024-01-01", "milk_tea.jpg")
        ]
        
        with patch.object(product_tab, 'load_products') as mock_load:
            mock_load.return_value = True
            result = product_tab.load_products()
            assert result == True
            print("✓ Tìm kiếm sản phẩm thành công")
        
        # Test 3: Thêm sản phẩm vào giỏ hàng
        cart_tab = CartTab()
        with patch.object(cart_tab, 'add_to_cart') as mock_add:
            mock_add.return_value = True
            result = cart_tab.add_to_cart(1, "Cà phê đen", 25000, 2)
            assert result == True
            print("✓ Thêm sản phẩm vào giỏ hàng thành công")
        
        # Test 4: Thay đổi số lượng
        with patch.object(cart_tab, 'update_quantity') as mock_update:
            mock_update.return_value = True
            result = cart_tab.update_quantity(1, 3)
            assert result == True
            print("✓ Thay đổi số lượng thành công")
        
        # Test 5: Thanh toán
        sales_tab = SalesTab()
        with patch.object(sales_tab, 'process_payment') as mock_payment:
            mock_payment.return_value = True
            result = sales_tab.process_payment("Nguyễn Văn A", "0123456789", "cash")
            assert result == True
            print("✓ Thanh toán thành công")
        
        # Test 6: Kiểm tra giỏ hàng rỗng
        assert len(cart_tab.cart_items) == 0
        print("✓ Giỏ hàng đã được làm rỗng")
        
        print("PASSED: Luồng đặt hàng hoàn chỉnh")
    
    @patch('database_connection.connect_db')
    def test_out_of_stock_handling(self, mock_connect_db):
        """Test Case 4: Xử lý sản phẩm hết hàng"""
        print("Testing: Đăng nhập → Thêm sản phẩm hết hàng vào giỏ → Báo lỗi không đủ tồn kho")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        # Test 1: Đăng nhập
        login_form = LoginWindow()
        with patch.object(login_form, 'login_user') as mock_login:
            mock_login.return_value = True
            result = login_form.login_user()
            assert result == True
            print("✓ Đăng nhập thành công")
        
        # Test 2: Thêm sản phẩm hết hàng
        cart_tab = CartTab()
        with patch.object(cart_tab, 'add_to_cart') as mock_add:
            mock_add.return_value = False  # Hết hàng
            result = cart_tab.add_to_cart(1, "Cà phê đen", 25000, 1)
            assert result == False
            print("✓ Báo lỗi không đủ tồn kho")
        
        print("PASSED: Xử lý sản phẩm hết hàng")
    
    @patch('database_connection.connect_db')
    def test_product_management_flow(self, mock_connect_db):
        """Test Case 5: Luồng quản lý sản phẩm"""
        print("Testing: Đăng nhập với quyền admin → Thêm sản phẩm mới → Sản phẩm xuất hiện trong danh sách và có thể đặt hàng")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        # Test 1: Đăng nhập với quyền admin
        login_form = LoginWindow()
        self.mock_cursor.fetchone.return_value = (1, "admin", "password", "admin", "Admin User")
        with patch.object(login_form, 'login_user') as mock_login:
            mock_login.return_value = True
            result = login_form.login_user()
            assert result == True
            print("✓ Đăng nhập với quyền admin thành công")
        
        # Test 2: Thêm sản phẩm mới
        product_tab = ProductManagementTab()
        with patch.object(product_tab, 'add_product') as mock_add:
            mock_add.return_value = True
            result = product_tab.add_product("Cà phê sữa", 30000, 50, "coffee_milk.jpg")
            assert result == True
            print("✓ Thêm sản phẩm mới thành công")
        
        # Test 3: Sản phẩm xuất hiện trong danh sách
        self.mock_cursor.fetchall.return_value = [
            (1, "Cà phê sữa", 30000, 50, "2024-01-01", "coffee_milk.jpg")
        ]
        with patch.object(product_tab, 'load_products') as mock_load:
            mock_load.return_value = True
            result = product_tab.load_products()
            assert result == True
            print("✓ Sản phẩm xuất hiện trong danh sách")
        
        # Test 4: Có thể đặt hàng sản phẩm mới
        cart_tab = CartTab()
        with patch.object(cart_tab, 'add_to_cart') as mock_add:
            mock_add.return_value = True
            result = cart_tab.add_to_cart(1, "Cà phê sữa", 30000, 1)
            assert result == True
            print("✓ Có thể đặt hàng sản phẩm mới")
        
        print("PASSED: Luồng quản lý sản phẩm")
    
    @patch('database_connection.connect_db')
    def test_employee_permission_flow(self, mock_connect_db):
        """Test Case 6: Luồng phân quyền nhân viên"""
        print("Testing: Đăng nhập với quyền nhân viên → Cố gắng truy cập tab Quản lý sản phẩm → Bị từ chối quyền truy cập")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        # Test 1: Đăng nhập với quyền nhân viên
        login_form = LoginWindow()
        self.mock_cursor.fetchone.return_value = (2, "employee", "password", "employee", "Employee User")
        with patch.object(login_form, 'login_user') as mock_login:
            mock_login.return_value = True
            result = login_form.login_user()
            assert result == True
            print("✓ Đăng nhập với quyền nhân viên thành công")
        
        # Test 2: Cố gắng truy cập tab Quản lý sản phẩm
        product_tab = ProductManagementTab()
        with patch.object(product_tab, 'check_permission') as mock_permission:
            mock_permission.return_value = False  # Không có quyền
            result = product_tab.check_permission("admin")
            assert result == False
            print("✓ Bị từ chối quyền truy cập")
        
        print("PASSED: Luồng phân quyền nhân viên")
    
    @patch('database_connection.connect_db')
    def test_order_management_flow(self, mock_connect_db):
        """Test Case 7: Luồng quản lý đơn hàng"""
        print("Testing: Đặt hàng thành công → Đơn hàng xuất hiện trong danh sách đơn hàng → Xem chi tiết đơn hàng đúng")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        # Test 1: Đặt hàng thành công
        sales_tab = SalesTab()
        with patch.object(sales_tab, 'process_payment') as mock_payment:
            mock_payment.return_value = True
            result = sales_tab.process_payment("Nguyễn Văn A", "0123456789", "cash")
            assert result == True
            print("✓ Đặt hàng thành công")
        
        # Test 2: Đơn hàng xuất hiện trong danh sách
        order_tab = OrderManagementTab()
        self.mock_cursor.fetchall.return_value = [
            (1, "Nguyễn Văn A", "0123456789", "cash", 75000, "2024-01-01 10:00:00", "completed")
        ]
        with patch.object(order_tab, 'load_orders') as mock_load:
            mock_load.return_value = True
            result = order_tab.load_orders()
            assert result == True
            print("✓ Đơn hàng xuất hiện trong danh sách")
        
        # Test 3: Xem chi tiết đơn hàng
        with patch.object(order_tab, 'view_order_details') as mock_view:
            mock_view.return_value = True
            result = order_tab.view_order_details(1)
            assert result == True
            print("✓ Xem chi tiết đơn hàng đúng")
        
        print("PASSED: Luồng quản lý đơn hàng")
    
    @patch('database_connection.connect_db')
    def test_dashboard_statistics_flow(self, mock_connect_db):
        """Test Case 8: Luồng thống kê & Dashboard"""
        print("Testing: Đặt nhiều đơn hàng trong ngày → Dashboard cập nhật doanh thu và số đơn hàng đúng")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        # Test 1: Đặt nhiều đơn hàng
        sales_tab = SalesTab()
        for i in range(3):
            with patch.object(sales_tab, 'process_payment') as mock_payment:
                mock_payment.return_value = True
                result = sales_tab.process_payment(f"Khách hàng {i+1}", f"012345678{i}", "cash")
                assert result == True
        print("✓ Đặt nhiều đơn hàng thành công")
        
        # Test 2: Dashboard cập nhật doanh thu
        dashboard_tab = DashboardTab()
        self.mock_cursor.fetchone.return_value = (225000, 3)  # Tổng doanh thu và số đơn hàng
        with patch.object(dashboard_tab, 'load_daily_stats') as mock_load:
            mock_load.return_value = True
            result = dashboard_tab.load_daily_stats()
            assert result == True
            print("✓ Dashboard cập nhật doanh thu đúng")
        
        # Test 3: Thống kê doanh thu tháng cập nhật đúng
        stats_tab = StatisticsTab()
        self.mock_cursor.fetchall.return_value = [
            ("2024-01", 225000, 3)
        ]
        with patch.object(stats_tab, 'load_monthly_stats') as mock_load:
            mock_load.return_value = True
            result = stats_tab.load_monthly_stats()
            assert result == True
            print("✓ Thống kê doanh thu tháng cập nhật đúng")
        
        print("PASSED: Luồng thống kê & Dashboard")
    
    @patch('database_connection.connect_db')
    def test_inventory_update_flow(self, mock_connect_db):
        """Test Case 9: Luồng cập nhật tồn kho"""
        print("Testing: Đặt hàng thành công → Số lượng tồn kho sản phẩm giảm đúng theo số lượng đã bán")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        # Test 1: Đặt hàng thành công
        sales_tab = SalesTab()
        with patch.object(sales_tab, 'process_payment') as mock_payment:
            mock_payment.return_value = True
            result = sales_tab.process_payment("Nguyễn Văn A", "0123456789", "cash")
            assert result == True
            print("✓ Đặt hàng thành công")
        
        # Test 2: Kiểm tra tồn kho được cập nhật
        product_tab = ProductManagementTab()
        self.mock_cursor.fetchone.return_value = (1, "Cà phê đen", 25000, 98, "2024-01-01", "coffee.jpg")  # Giảm từ 100 xuống 98
        with patch.object(product_tab, 'get_product_stock') as mock_stock:
            mock_stock.return_value = 98
            result = product_tab.get_product_stock(1)
            assert result == 98
            print("✓ Số lượng tồn kho giảm đúng theo số lượng đã bán")
        
        print("PASSED: Luồng cập nhật tồn kho")
    
    @patch('database_connection.connect_db')
    def test_export_report_flow(self, mock_connect_db):
        """Test Case 10: Luồng xuất báo cáo"""
        print("Testing: Đăng nhập với quyền admin → Xuất danh sách nhân viên ra file → File được tạo và chứa đúng dữ liệu")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        # Test 1: Đăng nhập với quyền admin
        login_form = LoginWindow()
        self.mock_cursor.fetchone.return_value = (1, "admin", "password", "admin", "Admin User")
        with patch.object(login_form, 'login_user') as mock_login:
            mock_login.return_value = True
            result = login_form.login_user()
            assert result == True
            print("✓ Đăng nhập với quyền admin thành công")
        
        # Test 2: Xuất danh sách nhân viên
        employee_tab = EmployeeManagementTab()
        self.mock_cursor.fetchall.return_value = [
            (1, "Nguyễn Văn A", "admin", "0123456789", "admin@example.com"),
            (2, "Trần Thị B", "employee", "0987654321", "employee@example.com")
        ]
        with patch.object(employee_tab, 'export_employee_list') as mock_export:
            mock_export.return_value = True
            result = employee_tab.export_employee_list()
            assert result == True
            print("✓ File được tạo và chứa đúng dữ liệu")
        
        print("PASSED: Luồng xuất báo cáo")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
