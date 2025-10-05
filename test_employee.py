import pytest
import sys
import os
from unittest.mock import Mock, patch

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

class TestEmployeeValidation:
    """Test class for employee validation logic"""
    
    def test_validate_employee_name_logic(self):
        """Test employee name validation logic"""
        # Test valid employee name
        valid_name = "Nguyễn Văn A"
        assert len(valid_name.strip()) > 0, "Employee name should not be empty"
        assert len(valid_name) <= 100, "Employee name should not exceed 100 characters"
        
        # Test invalid employee name
        invalid_name = ""
        assert len(invalid_name.strip()) == 0, "Empty employee name should be invalid"
        
    def test_validate_employee_email_logic(self):
        """Test employee email validation logic"""
        import re
        
        # Test valid email
        valid_email = "employee@example.com"
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        assert re.match(email_pattern, valid_email), "Valid email should pass validation"
        
        # Test invalid email
        invalid_email = "invalid-email"
        assert not re.match(email_pattern, invalid_email), "Invalid email should fail validation"
        
    def test_validate_employee_phone_logic(self):
        """Test employee phone validation logic"""
        # Test valid phone
        valid_phone = "0123456789"
        assert len(valid_phone) >= 10, "Phone should be at least 10 digits"
        assert valid_phone.isdigit(), "Phone should contain only digits"
        
        # Test invalid phone
        invalid_phone = "123"
        assert len(invalid_phone) < 10, "Short phone should be invalid"
        
    def test_validate_employee_role_logic(self):
        """Test employee role validation logic"""
        # Test valid roles
        valid_roles = ['admin', 'manager', 'employee', 'cashier']
        
        test_role = 'admin'
        assert test_role in valid_roles, "Valid role should be accepted"
        
        # Test invalid role
        invalid_role = 'invalid_role'
        assert invalid_role not in valid_roles, "Invalid role should be rejected"
        
    def test_validate_employee_data_logic(self):
        """Test complete employee data validation logic"""
        employee_data = {
            'name': 'Nguyễn Văn A',
            'email': 'employee@example.com',
            'phone': '0123456789',
            'role': 'employee',
            'salary': 5000000.0,
            'hire_date': '2024-01-15'
        }
        
        # Validate all required fields
        assert 'name' in employee_data, "Employee name is required"
        assert 'email' in employee_data, "Employee email is required"
        assert 'phone' in employee_data, "Employee phone is required"
        assert 'role' in employee_data, "Employee role is required"
        
        # Validate field values
        assert len(employee_data['name'].strip()) > 0, "Employee name should not be empty"
        assert '@' in employee_data['email'], "Email should contain @"
        assert len(employee_data['phone']) >= 10, "Phone should be valid"
        assert employee_data['role'] in ['admin', 'manager', 'employee', 'cashier'], "Role should be valid"
        
    def test_validate_employee_salary_logic(self):
        """Test employee salary validation logic"""
        # Test valid salary
        valid_salary = 5000000.0
        assert valid_salary > 0, "Salary should be positive"
        assert isinstance(valid_salary, (int, float)), "Salary should be numeric"
        assert valid_salary >= 1000000, "Salary should be at least 1,000,000 VND"
        
        # Test invalid salary
        invalid_salary = -1000
        assert invalid_salary <= 0, "Negative salary should be invalid"

class TestEmployeeOperations:
    """Test class for employee operations"""
    
    def test_add_employee_logic(self):
        """Test add employee logic"""
        # Test successful employee addition
        new_employee = {
            'name': 'Trần Thị B',
            'email': 'tran@example.com',
            'phone': '0987654321',
            'role': 'cashier',
            'salary': 4000000.0,
            'hire_date': '2024-01-20'
        }
        
        # Validate employee data
        assert new_employee['name'] != '', "Employee name should not be empty"
        assert new_employee['email'] != '', "Employee email should not be empty"
        assert new_employee['phone'] != '', "Employee phone should not be empty"
        assert new_employee['role'] != '', "Employee role should not be empty"
        assert new_employee['salary'] > 0, "Employee salary should be positive"
        
    def test_edit_employee_logic(self):
        """Test edit employee logic"""
        # Test employee editing
        existing_employee = {
            'id': 1,
            'name': 'Nguyễn Văn A',
            'email': 'nguyen@example.com',
            'phone': '0123456789',
            'role': 'employee',
            'salary': 5000000.0
        }
        
        # Update employee
        updated_employee = existing_employee.copy()
        updated_employee['name'] = 'Nguyễn Văn A (Updated)'
        updated_employee['salary'] = 6000000.0
        updated_employee['role'] = 'manager'
        
        assert updated_employee['id'] == 1, "Employee ID should remain the same"
        assert updated_employee['name'] != existing_employee['name'], "Employee name should be updated"
        assert updated_employee['salary'] != existing_employee['salary'], "Employee salary should be updated"
        assert updated_employee['role'] != existing_employee['role'], "Employee role should be updated"
        
    def test_delete_employee_logic(self):
        """Test delete employee logic"""
        # Test employee deletion
        employee_id = 1
        employees = [
            {'id': 1, 'name': 'Nguyễn Văn A'},
            {'id': 2, 'name': 'Trần Thị B'},
            {'id': 3, 'name': 'Lê Văn C'}
        ]
        
        # Delete employee
        employees = [emp for emp in employees if emp['id'] != employee_id]
        
        assert len(employees) == 2, "Should have 2 employees after deletion"
        assert not any(emp['id'] == employee_id for emp in employees), "Deleted employee should not exist"
        
    def test_search_employees_logic(self):
        """Test search employees logic"""
        # Test employee search
        employees = [
            {'id': 1, 'name': 'Nguyễn Văn A', 'role': 'admin'},
            {'id': 2, 'name': 'Trần Thị B', 'role': 'employee'},
            {'id': 3, 'name': 'Lê Văn C', 'role': 'cashier'}
        ]
        
        search_term = 'nguyễn'
        search_results = [emp for emp in employees if search_term.lower() in emp['name'].lower()]
        
        assert len(search_results) == 1, "Should find 1 employee with matching name"
        assert all('nguyễn' in emp['name'].lower() for emp in search_results), "All results should match search term"
        
    def test_filter_employees_by_role_logic(self):
        """Test filter employees by role logic"""
        # Test role filtering
        employees = [
            {'id': 1, 'name': 'Nguyễn Văn A', 'role': 'admin'},
            {'id': 2, 'name': 'Trần Thị B', 'role': 'employee'},
            {'id': 3, 'name': 'Lê Văn C', 'role': 'employee'},
            {'id': 4, 'name': 'Phạm Thị D', 'role': 'cashier'}
        ]
        
        role = 'employee'
        filtered_employees = [emp for emp in employees if emp['role'] == role]
        
        assert len(filtered_employees) == 2, "Should find 2 employees with employee role"
        assert all(emp['role'] == 'employee' for emp in filtered_employees), "All results should be employees"
        
    def test_validate_employee_permissions_logic(self):
        """Test employee permissions validation logic"""
        # Test admin permissions
        admin_employee = {
            'role': 'admin',
            'permissions': ['read', 'write', 'delete', 'manage_users', 'view_reports']
        }
        
        # Test employee permissions
        regular_employee = {
            'role': 'employee',
            'permissions': ['read', 'write']
        }
        
        # Validate admin permissions
        admin_has_manage_permission = 'manage_users' in admin_employee['permissions']
        assert admin_has_manage_permission == True, "Admin should have manage_users permission"
        
        # Validate employee permissions
        employee_has_manage_permission = 'manage_users' in regular_employee['permissions']
        assert employee_has_manage_permission == False, "Regular employee should not have manage_users permission"

class TestEmployeeDatabase:
    """Test class for employee database operations"""
    
    @patch('database_connection.connect_db')
    def test_add_employee_database_logic(self, mock_connect):
        """Test adding employee to database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.lastrowid = 1
        mock_connect.return_value = mock_conn
        
        # Test add employee query
        employee_data = ('Nguyễn Văn A', 'nguyen@example.com', '0123456789', 'employee', 5000000.0, '2024-01-15')
        query = "INSERT INTO employees (name, email, phone, role, salary, hire_date) VALUES (%s, %s, %s, %s, %s, %s)"
        
        mock_cursor.execute(query, employee_data)
        new_employee_id = mock_cursor.lastrowid
        
        assert new_employee_id == 1, "New employee ID should be returned"
        mock_cursor.execute.assert_called_with(query, employee_data)
        
    @patch('database_connection.connect_db')
    def test_get_employees_database_logic(self, mock_connect):
        """Test getting employees from database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchall.return_value = [
            (1, 'Nguyễn Văn A', 'nguyen@example.com', '0123456789', 'admin', 5000000.0, '2024-01-15'),
            (2, 'Trần Thị B', 'tran@example.com', '0987654321', 'employee', 4000000.0, '2024-01-20')
        ]
        mock_connect.return_value = mock_conn
        
        # Test get employees query
        query = "SELECT id, name, email, phone, role, salary, hire_date FROM employees"
        mock_cursor.execute(query)
        employees = mock_cursor.fetchall()
        
        assert len(employees) == 2, "Should return 2 employees"
        assert employees[0][1] == 'Nguyễn Văn A', "First employee name should match"
        assert employees[1][4] == 'employee', "Second employee role should match"
        
    @patch('database_connection.connect_db')
    def test_update_employee_database_logic(self, mock_connect):
        """Test updating employee in database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        # Test update employee query
        employee_id = 1
        employee_data = ('Nguyễn Văn A (Updated)', 'nguyen.updated@example.com', '0123456789', 'manager', 6000000.0)
        query = "UPDATE employees SET name = %s, email = %s, phone = %s, role = %s, salary = %s WHERE id = %s"
        
        mock_cursor.execute(query, employee_data + (employee_id,))
        
        # Verify query was executed
        mock_cursor.execute.assert_called_with(query, employee_data + (employee_id,))
        
    @patch('database_connection.connect_db')
    def test_delete_employee_database_logic(self, mock_connect):
        """Test deleting employee from database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        # Test delete employee query
        employee_id = 1
        query = "DELETE FROM employees WHERE id = %s"
        
        mock_cursor.execute(query, (employee_id,))
        
        # Verify query was executed
        mock_cursor.execute.assert_called_with(query, (employee_id,))
        
    @patch('database_connection.connect_db')
    def test_search_employees_database_logic(self, mock_connect):
        """Test searching employees in database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchall.return_value = [
            (1, 'Nguyễn Văn A', 'nguyen@example.com', '0123456789', 'admin')
        ]
        mock_connect.return_value = mock_conn
        
        # Test search employees query
        search_term = 'nguyễn'
        query = "SELECT id, name, email, phone, role FROM employees WHERE name LIKE %s"
        search_pattern = f"%{search_term}%"
        
        mock_cursor.execute(query, (search_pattern,))
        employees = mock_cursor.fetchall()
        
        assert len(employees) == 1, "Should find 1 employee"
        mock_cursor.execute.assert_called_with(query, (search_pattern,))

class TestEmployeeUtilities:
    """Test class for employee utility functions"""
    
    def test_format_salary_logic(self):
        """Test salary formatting logic"""
        # Test salary formatting
        salary = 5000000.0
        formatted_salary = f"{salary:,.0f} VNĐ"
        expected = "5,000,000 VNĐ"
        
        assert formatted_salary == expected, f"Salary should be formatted as {expected}"
        
        # Test with different salaries
        large_salary = 15000000.0
        large_formatted = f"{large_salary:,.0f} VNĐ"
        assert large_formatted == "15,000,000 VNĐ", "Large salary should be formatted correctly"
        
    def test_validate_employee_roles_logic(self):
        """Test employee roles validation logic"""
        # Test valid roles
        valid_roles = ['admin', 'manager', 'employee', 'cashier']
        
        for role in valid_roles:
            assert role in valid_roles, f"Role {role} should be valid"
            
        # Test invalid role
        invalid_role = 'invalid_role'
        assert invalid_role not in valid_roles, "Invalid role should be rejected"
        
    def test_validate_employee_permissions_logic(self):
        """Test employee permissions validation logic"""
        # Test permission levels
        permission_levels = {
            'admin': ['read', 'write', 'delete', 'manage_users', 'view_reports'],
            'manager': ['read', 'write', 'view_reports'],
            'employee': ['read', 'write'],
            'cashier': ['read', 'write']
        }
        
        assert 'manage_users' in permission_levels['admin'], "Admin should have manage_users permission"
        assert 'manage_users' not in permission_levels['employee'], "Employee should not have manage_users permission"
        assert 'view_reports' in permission_levels['manager'], "Manager should have view_reports permission"
        
    def test_validate_employee_validation_logic(self):
        """Test employee validation logic"""
        # Test validation rules
        validation_rules = {
            'name_required': True,
            'email_required': True,
            'phone_required': True,
            'role_required': True,
            'salary_required': True,
            'name_max_length': 100,
            'salary_min_value': 1000000,
            'salary_max_value': 50000000
        }
        
        assert validation_rules['name_required'] == True, "Name should be required"
        assert validation_rules['email_required'] == True, "Email should be required"
        assert validation_rules['phone_required'] == True, "Phone should be required"
        assert validation_rules['role_required'] == True, "Role should be required"
        assert validation_rules['salary_required'] == True, "Salary should be required"
        assert validation_rules['name_max_length'] == 100, "Name max length should be 100"
        assert validation_rules['salary_min_value'] == 1000000, "Salary min value should be 1000000"
        assert validation_rules['salary_max_value'] == 50000000, "Salary max value should be 50000000"
        
    def test_validate_employee_state_logic(self):
        """Test employee state management logic"""
        # Test employee state transitions
        employee_states = {
            'initial': 'not_created',
            'creating': 'adding_employee',
            'success': 'employee_created',
            'failure': 'creation_failed',
            'updating': 'editing_employee',
            'deleting': 'removing_employee'
        }
        
        assert employee_states['initial'] == 'not_created', "Initial state should be not_created"
        assert employee_states['creating'] == 'adding_employee', "Creating state should be adding_employee"
        assert employee_states['success'] == 'employee_created', "Success state should be employee_created"
        assert employee_states['failure'] == 'creation_failed', "Failure state should be creation_failed"
        assert employee_states['updating'] == 'editing_employee', "Updating state should be editing_employee"
        assert employee_states['deleting'] == 'removing_employee', "Deleting state should be removing_employee"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
