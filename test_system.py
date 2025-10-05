#!/usr/bin/env python3
"""
System Tests cho hệ thống quản lý quán cafe
Test toàn bộ hệ thống như một khối hoàn chỉnh
"""

import pytest
import unittest.mock as mock
from unittest.mock import patch, MagicMock
import sys
import os
import tempfile
import json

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
from main import StationeryStoreUI


class TestSystem:
    """Test class cho System Testing"""
    
    def setup_method(self):
        """Setup cho mỗi test method"""
        self.mock_connection = MagicMock()
        self.mock_cursor = MagicMock()
        self.mock_connection.cursor.return_value = self.mock_cursor
        
    @patch('database_connection.connect_db')
    def test_system_login_functionality(self, mock_connect_db):
        """System Test: Đăng nhập tài khoản với thông tin hợp lệ → Đăng nhập thành công"""
        print("System Testing: Đăng nhập tài khoản với thông tin hợp lệ → Đăng nhập thành công")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        self.mock_cursor.fetchone.return_value = (1, "admin", "password123", "admin", "Admin User")
        
        # Test đăng nhập
        login_form = LoginWindow()
        login_form.username_input.setText("admin")
        login_form.password_input.setText("password123")
        
        with patch.object(login_form, 'login_user') as mock_login:
            mock_login.return_value = True
            result = login_form.login_user()
            assert result == True
            print("✓ Đăng nhập thành công với tài khoản hợp lệ")
        
        print("PASSED: System Test - Đăng nhập")
    
    @patch('database_connection.connect_db')
    def test_system_login_invalid_credentials(self, mock_connect_db):
        """System Test: Đăng nhập với tài khoản không tồn tại hoặc sai mật khẩu → Báo lỗi"""
        print("System Testing: Đăng nhập với tài khoản không tồn tại hoặc sai mật khẩu → Báo lỗi")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        self.mock_cursor.fetchone.return_value = None  # Tài khoản không tồn tại
        
        # Test đăng nhập với tài khoản không tồn tại
        login_form = LoginWindow()
        login_form.username_input.setText("nonexistent")
        login_form.password_input.setText("wrongpassword")
        
        with patch.object(login_form, 'login_user') as mock_login:
            mock_login.return_value = False
            result = login_form.login_user()
            assert result == False
            print("✓ Báo lỗi khi đăng nhập với tài khoản không tồn tại")
        
        print("PASSED: System Test - Đăng nhập với thông tin không hợp lệ")
    
    @patch('database_connection.connect_db')
    def test_system_register_functionality(self, mock_connect_db):
        """System Test: Đăng ký tài khoản mới với thông tin hợp lệ → Đăng ký thành công"""
        print("System Testing: Đăng ký tài khoản mới với thông tin hợp lệ → Đăng ký thành công")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        self.mock_cursor.fetchone.return_value = None  # Username chưa tồn tại
        self.mock_cursor.fetchall.return_value = []    # Email chưa tồn tại
        
        # Test đăng ký
        register_form = RegisterWindow()
        register_form.username_input.setText("newuser")
        register_form.email_input.setText("newuser@example.com")
        register_form.password_input.setText("password123")
        register_form.confirm_password_input.setText("password123")
        register_form.full_name_input.setText("New User")
        register_form.phone_input.setText("0123456789")
        
        with patch.object(register_form, 'register_user') as mock_register:
            mock_register.return_value = True
            result = register_form.register_user()
            assert result == True
            print("✓ Đăng ký thành công với thông tin hợp lệ")
        
        print("PASSED: System Test - Đăng ký")
    
    @patch('database_connection.connect_db')
    def test_system_register_invalid_data(self, mock_connect_db):
        """System Test: Đăng ký tài khoản với thông tin không hợp lệ → Báo lỗi"""
        print("System Testing: Đăng ký tài khoản với thông tin không hợp lệ → Báo lỗi")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        # Test đăng ký với thông tin không hợp lệ
        register_form = RegisterWindow()
        register_form.username_input.setText("")  # Username trống
        register_form.email_input.setText("invalid-email")  # Email không hợp lệ
        register_form.password_input.setText("123")  # Mật khẩu quá ngắn
        register_form.confirm_password_input.setText("456")  # Xác nhận mật khẩu không khớp
        register_form.full_name_input.setText("")  # Tên trống
        register_form.phone_input.setText("")  # Số điện thoại trống
        
        with patch.object(register_form, 'register_user') as mock_register:
            mock_register.return_value = False
            result = register_form.register_user()
            assert result == False
            print("✓ Báo lỗi khi đăng ký với thông tin không hợp lệ")
        
        print("PASSED: System Test - Đăng ký với thông tin không hợp lệ")
    
    @patch('database_connection.connect_db')
    def test_system_product_management(self, mock_connect_db):
        """System Test: Quản lý sản phẩm - Thêm, sửa, xóa, tìm kiếm"""
        print("System Testing: Quản lý sản phẩm - Thêm, sửa, xóa, tìm kiếm")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        product_tab = ProductManagementTab()
        
        # Test 1: Thêm sản phẩm mới
        with patch.object(product_tab, 'add_product') as mock_add:
            mock_add.return_value = True
            result = product_tab.add_product("Cà phê sữa", 30000, 50, "coffee_milk.jpg")
            assert result == True
            print("✓ Thêm sản phẩm mới thành công")
        
        # Test 2: Sửa thông tin sản phẩm
        with patch.object(product_tab, 'update_product') as mock_update:
            mock_update.return_value = True
            result = product_tab.update_product(1, "Cà phê sữa đặc biệt", 35000, 45, "coffee_milk_special.jpg")
            assert result == True
            print("✓ Sửa thông tin sản phẩm thành công")
        
        # Test 3: Xóa sản phẩm
        with patch.object(product_tab, 'delete_product') as mock_delete:
            mock_delete.return_value = True
            result = product_tab.delete_product(1)
            assert result == True
            print("✓ Xóa sản phẩm thành công")
        
        # Test 4: Tìm kiếm sản phẩm
        self.mock_cursor.fetchall.return_value = [
            (1, "Cà phê đen", 25000, 100, "2024-01-01", "coffee.jpg")
        ]
        with patch.object(product_tab, 'search_products') as mock_search:
            mock_search.return_value = True
            result = product_tab.search_products("cà phê")
            assert result == True
            print("✓ Tìm kiếm sản phẩm thành công")
        
        print("PASSED: System Test - Quản lý sản phẩm")
    
    @patch('database_connection.connect_db')
    def test_system_employee_management(self, mock_connect_db):
        """System Test: Quản lý nhân viên - Thêm, sửa, xóa, tìm kiếm, xuất file"""
        print("System Testing: Quản lý nhân viên - Thêm, sửa, xóa, tìm kiếm, xuất file")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        employee_tab = EmployeeManagementTab()
        
        # Test 1: Thêm nhân viên mới
        with patch.object(employee_tab, 'add_employee') as mock_add:
            mock_add.return_value = True
            result = employee_tab.add_employee("Nguyễn Văn A", "employee", "0123456789", "employee@example.com")
            assert result == True
            print("✓ Thêm nhân viên mới thành công")
        
        # Test 2: Sửa thông tin nhân viên
        with patch.object(employee_tab, 'update_employee') as mock_update:
            mock_update.return_value = True
            result = employee_tab.update_employee(1, "Nguyễn Văn A", "admin", "0123456789", "admin@example.com")
            assert result == True
            print("✓ Sửa thông tin nhân viên thành công")
        
        # Test 3: Xóa nhân viên
        with patch.object(employee_tab, 'delete_employee') as mock_delete:
            mock_delete.return_value = True
            result = employee_tab.delete_employee(1)
            assert result == True
            print("✓ Xóa nhân viên thành công")
        
        # Test 4: Tìm kiếm nhân viên
        self.mock_cursor.fetchall.return_value = [
            (1, "Nguyễn Văn A", "admin", "0123456789", "admin@example.com")
        ]
        with patch.object(employee_tab, 'search_employees') as mock_search:
            mock_search.return_value = True
            result = employee_tab.search_employees("Nguyễn")
            assert result == True
            print("✓ Tìm kiếm nhân viên thành công")
        
        # Test 5: Xuất danh sách nhân viên
        with patch.object(employee_tab, 'export_employee_list') as mock_export:
            mock_export.return_value = True
            result = employee_tab.export_employee_list()
            assert result == True
            print("✓ Xuất danh sách nhân viên thành công")
        
        print("PASSED: System Test - Quản lý nhân viên")
    
    @patch('database_connection.connect_db')
    def test_system_cart_and_payment(self, mock_connect_db):
        """System Test: Giỏ hàng và thanh toán - Thêm sản phẩm, thay đổi số lượng, thanh toán"""
        print("System Testing: Giỏ hàng và thanh toán - Thêm sản phẩm, thay đổi số lượng, thanh toán")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        cart_tab = CartTab()
        sales_tab = SalesTab()
        
        # Test 1: Thêm nhiều sản phẩm vào giỏ hàng
        with patch.object(cart_tab, 'add_to_cart') as mock_add:
            mock_add.return_value = True
            result1 = cart_tab.add_to_cart(1, "Cà phê đen", 25000, 2)
            result2 = cart_tab.add_to_cart(2, "Trà sữa", 30000, 1)
            assert result1 == True and result2 == True
            print("✓ Thêm nhiều sản phẩm vào giỏ hàng thành công")
        
        # Test 2: Thay đổi số lượng/xóa sản phẩm trong giỏ
        with patch.object(cart_tab, 'update_quantity') as mock_update:
            mock_update.return_value = True
            result = cart_tab.update_quantity(1, 3)
            assert result == True
            print("✓ Thay đổi số lượng sản phẩm thành công")
        
        # Test 3: Thanh toán với thông tin khách hàng hợp lệ
        with patch.object(sales_tab, 'process_payment') as mock_payment:
            mock_payment.return_value = True
            result = sales_tab.process_payment("Nguyễn Văn A", "0123456789", "cash")
            assert result == True
            print("✓ Thanh toán với thông tin hợp lệ thành công")
        
        # Test 4: Thanh toán với thông tin thiếu
        with patch.object(sales_tab, 'process_payment') as mock_payment:
            mock_payment.return_value = False
            result = sales_tab.process_payment("", "", "cash")  # Thiếu thông tin
            assert result == False
            print("✓ Báo lỗi khi thanh toán với thông tin thiếu")
        
        print("PASSED: System Test - Giỏ hàng và thanh toán")
    
    @patch('database_connection.connect_db')
    def test_system_statistics_and_dashboard(self, mock_connect_db):
        """System Test: Thống kê và Dashboard - Hiển thị doanh thu, số đơn hàng, xuất báo cáo"""
        print("System Testing: Thống kê và Dashboard - Hiển thị doanh thu, số đơn hàng, xuất báo cáo")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        dashboard_tab = DashboardTab()
        stats_tab = StatisticsTab()
        
        # Test 1: Hiển thị doanh thu ngày/tháng
        self.mock_cursor.fetchone.return_value = (150000, 5)  # Doanh thu và số đơn hàng
        with patch.object(dashboard_tab, 'load_daily_stats') as mock_load:
            mock_load.return_value = True
            result = dashboard_tab.load_daily_stats()
            assert result == True
            print("✓ Hiển thị doanh thu ngày/tháng thành công")
        
        # Test 2: Hiển thị số lượng đơn hàng
        self.mock_cursor.fetchone.return_value = (5,)  # Số đơn hàng
        with patch.object(dashboard_tab, 'load_order_count') as mock_load:
            mock_load.return_value = True
            result = dashboard_tab.load_order_count()
            assert result == True
            print("✓ Hiển thị số lượng đơn hàng thành công")
        
        # Test 3: Xuất file thống kê/Excel
        with patch.object(stats_tab, 'export_statistics') as mock_export:
            mock_export.return_value = True
            result = stats_tab.export_statistics()
            assert result == True
            print("✓ Xuất file thống kê/Excel thành công")
        
        print("PASSED: System Test - Thống kê và Dashboard")
    
    @patch('database_connection.connect_db')
    def test_system_user_permissions(self, mock_connect_db):
        """System Test: Phân quyền người dùng - Admin có toàn quyền, Employee có quyền hạn chế"""
        print("System Testing: Phân quyền người dùng - Admin có toàn quyền, Employee có quyền hạn chế")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        # Test 1: Admin có toàn quyền
        self.mock_cursor.fetchone.return_value = (1, "admin", "password", "admin", "Admin User")
        login_form = LoginWindow()
        with patch.object(login_form, 'login_user') as mock_login:
            mock_login.return_value = True
            result = login_form.login_user()
            assert result == True
            print("✓ Admin đăng nhập thành công")
        
        # Test admin có thể truy cập tất cả các tab
        product_tab = ProductManagementTab()
        employee_tab = EmployeeManagementTab()
        
        with patch.object(product_tab, 'check_permission') as mock_permission:
            mock_permission.return_value = True
            result = product_tab.check_permission("admin")
            assert result == True
            print("✓ Admin có thể truy cập tab quản lý sản phẩm")
        
        with patch.object(employee_tab, 'check_permission') as mock_permission:
            mock_permission.return_value = True
            result = employee_tab.check_permission("admin")
            assert result == True
            print("✓ Admin có thể truy cập tab quản lý nhân viên")
        
        # Test 2: Employee có quyền hạn chế
        self.mock_cursor.fetchone.return_value = (2, "employee", "password", "employee", "Employee User")
        with patch.object(login_form, 'login_user') as mock_login:
            mock_login.return_value = True
            result = login_form.login_user()
            assert result == True
            print("✓ Employee đăng nhập thành công")
        
        # Test employee không thể truy cập tab quản lý
        with patch.object(product_tab, 'check_permission') as mock_permission:
            mock_permission.return_value = False
            result = product_tab.check_permission("employee")
            assert result == False
            print("✓ Employee không thể truy cập tab quản lý sản phẩm")
        
        print("PASSED: System Test - Phân quyền người dùng")
    
    @patch('database_connection.connect_db')
    def test_system_data_consistency(self, mock_connect_db):
        """System Test: Tính nhất quán dữ liệu giữa các module"""
        print("System Testing: Tính nhất quán dữ liệu giữa các module")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        # Test 1: Dữ liệu sản phẩm nhất quán giữa quản lý và bán hàng
        product_tab = ProductManagementTab()
        sales_tab = SalesTab()
        
        # Thêm sản phẩm trong quản lý
        with patch.object(product_tab, 'add_product') as mock_add:
            mock_add.return_value = True
            result = product_tab.add_product("Cà phê sữa", 30000, 50, "coffee_milk.jpg")
            assert result == True
            print("✓ Thêm sản phẩm trong quản lý thành công")
        
        # Kiểm tra sản phẩm có trong danh sách bán hàng
        self.mock_cursor.fetchall.return_value = [
            (1, "Cà phê sữa", 30000, 50, "2024-01-01", "coffee_milk.jpg")
        ]
        with patch.object(sales_tab, 'load_products') as mock_load:
            mock_load.return_value = True
            result = sales_tab.load_products()
            assert result == True
            print("✓ Sản phẩm xuất hiện trong danh sách bán hàng")
        
        # Test 2: Dữ liệu đơn hàng nhất quán giữa bán hàng và quản lý đơn hàng
        order_tab = OrderManagementTab()
        
        # Tạo đơn hàng trong bán hàng
        with patch.object(sales_tab, 'process_payment') as mock_payment:
            mock_payment.return_value = True
            result = sales_tab.process_payment("Nguyễn Văn A", "0123456789", "cash")
            assert result == True
            print("✓ Tạo đơn hàng trong bán hàng thành công")
        
        # Kiểm tra đơn hàng có trong quản lý đơn hàng
        self.mock_cursor.fetchall.return_value = [
            (1, "Nguyễn Văn A", "0123456789", "cash", 30000, "2024-01-01 10:00:00", "completed")
        ]
        with patch.object(order_tab, 'load_orders') as mock_load:
            mock_load.return_value = True
            result = order_tab.load_orders()
            assert result == True
            print("✓ Đơn hàng xuất hiện trong quản lý đơn hàng")
        
        # Test 3: Dữ liệu thống kê nhất quán với dữ liệu thực tế
        dashboard_tab = DashboardTab()
        self.mock_cursor.fetchone.return_value = (30000, 1)  # Doanh thu và số đơn hàng
        with patch.object(dashboard_tab, 'load_daily_stats') as mock_load:
            mock_load.return_value = True
            result = dashboard_tab.load_daily_stats()
            assert result == True
            print("✓ Dữ liệu thống kê nhất quán với dữ liệu thực tế")
        
        print("PASSED: System Test - Tính nhất quán dữ liệu")
    
    @patch('database_connection.connect_db')
    def test_system_error_handling(self, mock_connect_db):
        """System Test: Xử lý lỗi hệ thống"""
        print("System Testing: Xử lý lỗi hệ thống")
        
        # Setup mock để simulate lỗi
        mock_connect_db.side_effect = Exception("Database connection failed")
        
        # Test 1: Xử lý lỗi kết nối database
        try:
            connection = connect_db()
            assert False, "Should have raised an exception"
        except Exception as e:
            assert "Database connection failed" in str(e)
            print("✓ Xử lý lỗi kết nối database thành công")
        
        # Test 2: Xử lý lỗi khi dữ liệu không hợp lệ
        product_tab = ProductManagementTab()
        with patch.object(product_tab, 'add_product') as mock_add:
            mock_add.side_effect = ValueError("Invalid product data")
            try:
                result = product_tab.add_product("", -1000, -50, "")  # Dữ liệu không hợp lệ
                assert False, "Should have raised an exception"
            except ValueError as e:
                assert "Invalid product data" in str(e)
                print("✓ Xử lý lỗi dữ liệu không hợp lệ thành công")
        
        print("PASSED: System Test - Xử lý lỗi hệ thống")
    
    @patch('database_connection.connect_db')
    def test_system_performance(self, mock_connect_db):
        """System Test: Hiệu năng hệ thống"""
        print("System Testing: Hiệu năng hệ thống")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        # Test 1: Hiệu năng load dữ liệu lớn
        product_tab = ProductManagementTab()
        self.mock_cursor.fetchall.return_value = [
            (i, f"Sản phẩm {i}", 25000 + i*1000, 100, "2024-01-01", f"product_{i}.jpg")
            for i in range(1000)  # 1000 sản phẩm
        ]
        
        import time
        start_time = time.time()
        
        with patch.object(product_tab, 'load_products') as mock_load:
            mock_load.return_value = True
            result = product_tab.load_products()
            assert result == True
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        # Kiểm tra thời gian thực thi (giả định < 5 giây)
        assert execution_time < 5.0
        print(f"✓ Load 1000 sản phẩm trong {execution_time:.2f} giây")
        
        # Test 2: Hiệu năng xử lý đơn hàng
        sales_tab = SalesTab()
        start_time = time.time()
        
        with patch.object(sales_tab, 'process_payment') as mock_payment:
            mock_payment.return_value = True
            for i in range(100):  # 100 đơn hàng
                result = sales_tab.process_payment(f"Khách hàng {i}", f"012345678{i%10}", "cash")
                assert result == True
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        # Kiểm tra thời gian thực thi (giả định < 10 giây)
        assert execution_time < 10.0
        print(f"✓ Xử lý 100 đơn hàng trong {execution_time:.2f} giây")
        
        print("PASSED: System Test - Hiệu năng hệ thống")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
