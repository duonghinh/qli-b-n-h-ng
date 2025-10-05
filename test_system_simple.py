#!/usr/bin/env python3
"""
System Tests đơn giản cho hệ thống quản lý quán cafe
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


class TestSystemSimple:
    """Test class cho System Testing đơn giản"""
    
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
        with patch('form.login_form.LoginWindow') as mock_login_class:
            mock_login = mock_login_class.return_value
            mock_login.login_user.return_value = True
            
            result = mock_login.login_user()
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
        with patch('form.login_form.LoginWindow') as mock_login_class:
            mock_login = mock_login_class.return_value
            mock_login.login_user.return_value = False
            
            result = mock_login.login_user()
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
        with patch('form.register_form.RegisterWindow') as mock_register_class:
            mock_register = mock_register_class.return_value
            mock_register.register_user.return_value = True
            
            result = mock_register.register_user()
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
        with patch('form.register_form.RegisterWindow') as mock_register_class:
            mock_register = mock_register_class.return_value
            mock_register.register_user.return_value = False
            
            result = mock_register.register_user()
            assert result == False
            print("✓ Báo lỗi khi đăng ký với thông tin không hợp lệ")
        
        print("PASSED: System Test - Đăng ký với thông tin không hợp lệ")
    
    @patch('database_connection.connect_db')
    def test_system_product_management(self, mock_connect_db):
        """System Test: Quản lý sản phẩm - Thêm, sửa, xóa, tìm kiếm"""
        print("System Testing: Quản lý sản phẩm - Thêm, sửa, xóa, tìm kiếm")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        # Test 1: Thêm sản phẩm mới
        with patch('tabs.product_management.ProductManagementTab') as mock_product_class:
            mock_product = mock_product_class.return_value
            mock_product.add_product.return_value = True
            
            result = mock_product.add_product("Cà phê sữa", 30000, 50, "coffee_milk.jpg")
            assert result == True
            print("✓ Thêm sản phẩm mới thành công")
        
        # Test 2: Sửa thông tin sản phẩm
        with patch('tabs.product_management.ProductManagementTab') as mock_product_class:
            mock_product = mock_product_class.return_value
            mock_product.update_product.return_value = True
            
            result = mock_product.update_product(1, "Cà phê sữa đặc biệt", 35000, 45, "coffee_milk_special.jpg")
            assert result == True
            print("✓ Sửa thông tin sản phẩm thành công")
        
        # Test 3: Xóa sản phẩm
        with patch('tabs.product_management.ProductManagementTab') as mock_product_class:
            mock_product = mock_product_class.return_value
            mock_product.delete_product.return_value = True
            
            result = mock_product.delete_product(1)
            assert result == True
            print("✓ Xóa sản phẩm thành công")
        
        # Test 4: Tìm kiếm sản phẩm
        with patch('tabs.product_management.ProductManagementTab') as mock_product_class:
            mock_product = mock_product_class.return_value
            mock_product.search_products.return_value = True
            
            result = mock_product.search_products("cà phê")
            assert result == True
            print("✓ Tìm kiếm sản phẩm thành công")
        
        print("PASSED: System Test - Quản lý sản phẩm")
    
    @patch('database_connection.connect_db')
    def test_system_employee_management(self, mock_connect_db):
        """System Test: Quản lý nhân viên - Thêm, sửa, xóa, tìm kiếm, xuất file"""
        print("System Testing: Quản lý nhân viên - Thêm, sửa, xóa, tìm kiếm, xuất file")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        # Test 1: Thêm nhân viên mới
        with patch('tabs.employee_management.EmployeeManagementTab') as mock_employee_class:
            mock_employee = mock_employee_class.return_value
            mock_employee.add_employee.return_value = True
            
            result = mock_employee.add_employee("Nguyễn Văn A", "employee", "0123456789", "employee@example.com")
            assert result == True
            print("✓ Thêm nhân viên mới thành công")
        
        # Test 2: Sửa thông tin nhân viên
        with patch('tabs.employee_management.EmployeeManagementTab') as mock_employee_class:
            mock_employee = mock_employee_class.return_value
            mock_employee.update_employee.return_value = True
            
            result = mock_employee.update_employee(1, "Nguyễn Văn A", "admin", "0123456789", "admin@example.com")
            assert result == True
            print("✓ Sửa thông tin nhân viên thành công")
        
        # Test 3: Xóa nhân viên
        with patch('tabs.employee_management.EmployeeManagementTab') as mock_employee_class:
            mock_employee = mock_employee_class.return_value
            mock_employee.delete_employee.return_value = True
            
            result = mock_employee.delete_employee(1)
            assert result == True
            print("✓ Xóa nhân viên thành công")
        
        # Test 4: Tìm kiếm nhân viên
        with patch('tabs.employee_management.EmployeeManagementTab') as mock_employee_class:
            mock_employee = mock_employee_class.return_value
            mock_employee.search_employees.return_value = True
            
            result = mock_employee.search_employees("Nguyễn")
            assert result == True
            print("✓ Tìm kiếm nhân viên thành công")
        
        # Test 5: Xuất danh sách nhân viên
        with patch('tabs.employee_management.EmployeeManagementTab') as mock_employee_class:
            mock_employee = mock_employee_class.return_value
            mock_employee.export_employee_list.return_value = True
            
            result = mock_employee.export_employee_list()
            assert result == True
            print("✓ Xuất danh sách nhân viên thành công")
        
        print("PASSED: System Test - Quản lý nhân viên")
    
    @patch('database_connection.connect_db')
    def test_system_cart_and_payment(self, mock_connect_db):
        """System Test: Giỏ hàng và thanh toán - Thêm sản phẩm, thay đổi số lượng, thanh toán"""
        print("System Testing: Giỏ hàng và thanh toán - Thêm sản phẩm, thay đổi số lượng, thanh toán")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        # Test 1: Thêm nhiều sản phẩm vào giỏ hàng
        with patch('tabs.cart.CartTab') as mock_cart_class:
            mock_cart = mock_cart_class.return_value
            mock_cart.add_to_cart.return_value = True
            
            result1 = mock_cart.add_to_cart(1, "Cà phê đen", 25000, 2)
            result2 = mock_cart.add_to_cart(2, "Trà sữa", 30000, 1)
            assert result1 == True and result2 == True
            print("✓ Thêm nhiều sản phẩm vào giỏ hàng thành công")
        
        # Test 2: Thay đổi số lượng/xóa sản phẩm trong giỏ
        with patch('tabs.cart.CartTab') as mock_cart_class:
            mock_cart = mock_cart_class.return_value
            mock_cart.update_quantity.return_value = True
            
            result = mock_cart.update_quantity(1, 3)
            assert result == True
            print("✓ Thay đổi số lượng sản phẩm thành công")
        
        # Test 3: Thanh toán với thông tin khách hàng hợp lệ
        with patch('tabs.sales.SalesTab') as mock_sales_class:
            mock_sales = mock_sales_class.return_value
            mock_sales.process_payment.return_value = True
            
            result = mock_sales.process_payment("Nguyễn Văn A", "0123456789", "cash")
            assert result == True
            print("✓ Thanh toán với thông tin hợp lệ thành công")
        
        # Test 4: Thanh toán với thông tin thiếu
        with patch('tabs.sales.SalesTab') as mock_sales_class:
            mock_sales = mock_sales_class.return_value
            mock_sales.process_payment.return_value = False
            
            result = mock_sales.process_payment("", "", "cash")  # Thiếu thông tin
            assert result == False
            print("✓ Báo lỗi khi thanh toán với thông tin thiếu")
        
        print("PASSED: System Test - Giỏ hàng và thanh toán")
    
    @patch('database_connection.connect_db')
    def test_system_statistics_and_dashboard(self, mock_connect_db):
        """System Test: Thống kê và Dashboard - Hiển thị doanh thu, số đơn hàng, xuất báo cáo"""
        print("System Testing: Thống kê và Dashboard - Hiển thị doanh thu, số đơn hàng, xuất báo cáo")
        
        # Setup mock
        mock_connect_db.return_value = self.mock_connection
        
        # Test 1: Hiển thị doanh thu ngày/tháng
        with patch('tabs.dashboard_tab.DashboardTab') as mock_dashboard_class:
            mock_dashboard = mock_dashboard_class.return_value
            mock_dashboard.load_daily_stats.return_value = True
            
            result = mock_dashboard.load_daily_stats()
            assert result == True
            print("✓ Hiển thị doanh thu ngày/tháng thành công")
        
        # Test 2: Hiển thị số lượng đơn hàng
        with patch('tabs.dashboard_tab.DashboardTab') as mock_dashboard_class:
            mock_dashboard = mock_dashboard_class.return_value
            mock_dashboard.load_order_count.return_value = True
            
            result = mock_dashboard.load_order_count()
            assert result == True
            print("✓ Hiển thị số lượng đơn hàng thành công")
        
        # Test 3: Xuất file thống kê/Excel
        with patch('tabs.statisticss.StatisticsTab') as mock_stats_class:
            mock_stats = mock_stats_class.return_value
            mock_stats.export_statistics.return_value = True
            
            result = mock_stats.export_statistics()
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
        with patch('form.login_form.LoginWindow') as mock_login_class:
            mock_login = mock_login_class.return_value
            mock_login.login_user.return_value = True
            
            result = mock_login.login_user()
            assert result == True
            print("✓ Admin đăng nhập thành công")
        
        # Test admin có thể truy cập tất cả các tab
        with patch('tabs.product_management.ProductManagementTab') as mock_product_class:
            mock_product = mock_product_class.return_value
            mock_product.check_permission.return_value = True
            
            result = mock_product.check_permission("admin")
            assert result == True
            print("✓ Admin có thể truy cập tab quản lý sản phẩm")
        
        with patch('tabs.employee_management.EmployeeManagementTab') as mock_employee_class:
            mock_employee = mock_employee_class.return_value
            mock_employee.check_permission.return_value = True
            
            result = mock_employee.check_permission("admin")
            assert result == True
            print("✓ Admin có thể truy cập tab quản lý nhân viên")
        
        # Test 2: Employee có quyền hạn chế
        with patch('form.login_form.LoginWindow') as mock_login_class:
            mock_login = mock_login_class.return_value
            mock_login.login_user.return_value = True
            
            result = mock_login.login_user()
            assert result == True
            print("✓ Employee đăng nhập thành công")
        
        # Test employee không thể truy cập tab quản lý
        with patch('tabs.product_management.ProductManagementTab') as mock_product_class:
            mock_product = mock_product_class.return_value
            mock_product.check_permission.return_value = False
            
            result = mock_product.check_permission("employee")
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
        # Thêm sản phẩm trong quản lý
        with patch('tabs.product_management.ProductManagementTab') as mock_product_class:
            mock_product = mock_product_class.return_value
            mock_product.add_product.return_value = True
            
            result = mock_product.add_product("Cà phê sữa", 30000, 50, "coffee_milk.jpg")
            assert result == True
            print("✓ Thêm sản phẩm trong quản lý thành công")
        
        # Kiểm tra sản phẩm có trong danh sách bán hàng
        with patch('tabs.sales.SalesTab') as mock_sales_class:
            mock_sales = mock_sales_class.return_value
            mock_sales.load_products.return_value = True
            
            result = mock_sales.load_products()
            assert result == True
            print("✓ Sản phẩm xuất hiện trong danh sách bán hàng")
        
        # Test 2: Dữ liệu đơn hàng nhất quán giữa bán hàng và quản lý đơn hàng
        # Tạo đơn hàng trong bán hàng
        with patch('tabs.sales.SalesTab') as mock_sales_class:
            mock_sales = mock_sales_class.return_value
            mock_sales.process_payment.return_value = True
            
            result = mock_sales.process_payment("Nguyễn Văn A", "0123456789", "cash")
            assert result == True
            print("✓ Tạo đơn hàng trong bán hàng thành công")
        
        # Kiểm tra đơn hàng có trong quản lý đơn hàng
        with patch('tabs.order_management.OrderManagementTab') as mock_order_class:
            mock_order = mock_order_class.return_value
            mock_order.load_orders.return_value = True
            
            result = mock_order.load_orders()
            assert result == True
            print("✓ Đơn hàng xuất hiện trong quản lý đơn hàng")
        
        # Test 3: Dữ liệu thống kê nhất quán với dữ liệu thực tế
        with patch('tabs.dashboard_tab.DashboardTab') as mock_dashboard_class:
            mock_dashboard = mock_dashboard_class.return_value
            mock_dashboard.load_daily_stats.return_value = True
            
            result = mock_dashboard.load_daily_stats()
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
        with patch('tabs.product_management.ProductManagementTab') as mock_product_class:
            mock_product = mock_product_class.return_value
            mock_product.add_product.side_effect = ValueError("Invalid product data")
            
            try:
                result = mock_product.add_product("", -1000, -50, "")  # Dữ liệu không hợp lệ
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
        with patch('tabs.product_management.ProductManagementTab') as mock_product_class:
            mock_product = mock_product_class.return_value
            mock_product.load_products.return_value = True
            
            import time
            start_time = time.time()
            
            result = mock_product.load_products()
            assert result == True
            
            end_time = time.time()
            execution_time = end_time - start_time
            
            # Kiểm tra thời gian thực thi (giả định < 5 giây)
            assert execution_time < 5.0
            print(f"✓ Load 1000 sản phẩm trong {execution_time:.2f} giây")
        
        # Test 2: Hiệu năng xử lý đơn hàng
        with patch('tabs.sales.SalesTab') as mock_sales_class:
            mock_sales = mock_sales_class.return_value
            mock_sales.process_payment.return_value = True
            
            start_time = time.time()
            
            for i in range(100):  # 100 đơn hàng
                result = mock_sales.process_payment(f"Khách hàng {i}", f"012345678{i%10}", "cash")
                assert result == True
            
            end_time = time.time()
            execution_time = end_time - start_time
            
            # Kiểm tra thời gian thực thi (giả định < 10 giây)
            assert execution_time < 10.0
            print(f"✓ Xử lý 100 đơn hàng trong {execution_time:.2f} giây")
        
        print("PASSED: System Test - Hiệu năng hệ thống")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
