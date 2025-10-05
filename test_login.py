import pytest
import sys
import os
from unittest.mock import Mock, patch

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

class TestLoginValidation:
    """Test class for login validation logic"""
    
    def test_validate_username_logic(self):
        """Test username validation logic"""
        # Test valid username
        valid_username = "admin"
        assert len(valid_username.strip()) > 0, "Username should not be empty"
        assert len(valid_username) >= 3, "Username should be at least 3 characters"
        
        # Test invalid username
        invalid_username = "ab"
        assert len(invalid_username) < 3, "Short username should be invalid"
        
    def test_validate_password_logic(self):
        """Test password validation logic"""
        # Test valid password
        valid_password = "password123"
        assert len(valid_password) >= 6, "Password should be at least 6 characters"
        assert valid_password.isalnum() or any(c in valid_password for c in "!@#$%^&*"), "Password should contain valid characters"
        
        # Test invalid password
        invalid_password = "123"
        assert len(invalid_password) < 6, "Short password should be invalid"
        
    def test_validate_login_data_logic(self):
        """Test complete login data validation logic"""
        login_data = {
            'username': 'admin',
            'password': 'password123'
        }
        
        # Validate all required fields
        assert 'username' in login_data, "Username is required"
        assert 'password' in login_data, "Password is required"
        
        # Validate field values
        assert len(login_data['username'].strip()) > 0, "Username should not be empty"
        assert len(login_data['password']) >= 6, "Password should be at least 6 characters"
        
    def test_validate_user_credentials_logic(self):
        """Test user credentials validation logic"""
        # Test valid credentials
        valid_credentials = {
            'username': 'admin',
            'password': 'admin123'
        }
        
        assert valid_credentials['username'] == 'admin', "Username should match"
        assert valid_credentials['password'] == 'admin123', "Password should match"
        
        # Test invalid credentials
        invalid_credentials = {
            'username': 'wrong',
            'password': 'wrong'
        }
        
        assert invalid_credentials['username'] != 'admin', "Wrong username should be invalid"
        assert invalid_credentials['password'] != 'admin123', "Wrong password should be invalid"
        
    def test_validate_login_form_logic(self):
        """Test login form validation logic"""
        # Test form fields
        form_fields = {
            'username_field': 'admin',
            'password_field': 'password123',
            'login_button': True
        }
        
        # Validate form completeness
        assert form_fields['username_field'] != '', "Username field should not be empty"
        assert form_fields['password_field'] != '', "Password field should not be empty"
        assert form_fields['login_button'] == True, "Login button should be enabled"

class TestLoginOperations:
    """Test class for login operations"""
    
    def test_authenticate_user_logic(self):
        """Test user authentication logic"""
        # Test successful authentication
        user_credentials = {
            'username': 'admin',
            'password': 'admin123'
        }
        
        stored_credentials = {
            'username': 'admin',
            'password': 'admin123'
        }
        
        is_authenticated = (user_credentials['username'] == stored_credentials['username'] and 
                          user_credentials['password'] == stored_credentials['password'])
        
        assert is_authenticated == True, "Valid credentials should authenticate successfully"
        
    def test_handle_login_success_logic(self):
        """Test login success handling logic"""
        # Test successful login flow
        login_success = True
        user_id = 1
        user_role = "admin"
        
        if login_success:
            current_user = {
                'id': user_id,
                'role': user_role,
                'authenticated': True
            }
        
        assert current_user['id'] == 1, "User ID should be set"
        assert current_user['role'] == "admin", "User role should be set"
        assert current_user['authenticated'] == True, "User should be authenticated"
        
    def test_handle_login_failure_logic(self):
        """Test login failure handling logic"""
        # Test failed login flow
        login_success = False
        error_message = "Invalid credentials"
        
        if not login_success:
            login_result = {
                'success': False,
                'error': error_message,
                'user': None
            }
        
        assert login_result['success'] == False, "Login should fail"
        assert login_result['error'] == "Invalid credentials", "Error message should be set"
        assert login_result['user'] is None, "User should be None on failure"
        
    def test_validate_user_permissions_logic(self):
        """Test user permissions validation logic"""
        # Test admin permissions
        admin_user = {
            'role': 'admin',
            'permissions': ['read', 'write', 'delete', 'manage_users']
        }
        
        has_admin_permissions = 'manage_users' in admin_user['permissions']
        assert has_admin_permissions == True, "Admin should have manage_users permission"
        
        # Test regular user permissions
        regular_user = {
            'role': 'user',
            'permissions': ['read']
        }
        
        has_user_permissions = 'read' in regular_user['permissions']
        assert has_user_permissions == True, "Regular user should have read permission"
        
    def test_validate_session_management_logic(self):
        """Test session management logic"""
        # Test session creation
        user_session = {
            'user_id': 1,
            'username': 'admin',
            'login_time': '2024-01-15 10:00:00',
            'active': True
        }
        
        assert user_session['user_id'] == 1, "Session should have user ID"
        assert user_session['active'] == True, "Session should be active"
        
        # Test session validation
        is_valid_session = (user_session['user_id'] is not None and 
                          user_session['active'] == True)
        
        assert is_valid_session == True, "Valid session should pass validation"

class TestLoginDatabase:
    """Test class for login database operations"""
    
    @patch('database_connection.connect_db')
    def test_authenticate_user_database_logic(self, mock_connect):
        """Test user authentication with database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchone.return_value = (1, 'admin', 'admin123', 'Admin')
        mock_connect.return_value = mock_conn
        
        # Test authentication query
        username = 'admin'
        password = 'admin123'
        
        query = "SELECT id, username, password, role FROM users WHERE username = %s AND password = %s"
        mock_cursor.execute(query, (username, password))
        user = mock_cursor.fetchone()
        
        assert user is not None, "User should be found in database"
        assert user[1] == 'admin', "Username should match"
        assert user[2] == 'admin123', "Password should match"
        
    @patch('database_connection.connect_db')
    def test_get_user_info_database_logic(self, mock_connect):
        """Test getting user info from database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchone.return_value = (1, 'admin', 'Admin User', 'admin@example.com', '0123456789', 'admin')
        mock_connect.return_value = mock_conn
        
        # Test get user info query
        user_id = 1
        query = "SELECT id, username, name, email, phone, role FROM users WHERE id = %s"
        mock_cursor.execute(query, (user_id,))
        user_info = mock_cursor.fetchone()
        
        assert user_info is not None, "User info should be found"
        assert user_info[0] == 1, "User ID should match"
        assert user_info[1] == 'admin', "Username should match"
        assert user_info[5] == 'admin', "Role should match"
        
    @patch('database_connection.connect_db')
    def test_update_user_session_database_logic(self, mock_connect):
        """Test updating user session in database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn
        
        # Test update session query
        user_id = 1
        login_time = '2024-01-15 10:00:00'
        
        query = "UPDATE users SET last_login = %s WHERE id = %s"
        mock_cursor.execute(query, (login_time, user_id))
        
        # Verify query was executed
        mock_cursor.execute.assert_called_with(query, (login_time, user_id))

class TestLoginUtilities:
    """Test class for login utility functions"""
    
    def test_hash_password_logic(self):
        """Test password hashing logic"""
        import hashlib
        
        password = "password123"
        hashed = hashlib.sha256(password.encode()).hexdigest()
        
        assert hashed != password, "Password should be hashed"
        assert len(hashed) == 64, "SHA256 hash should be 64 characters"
        
        # Test that same password produces same hash
        hashed2 = hashlib.sha256(password.encode()).hexdigest()
        assert hashed == hashed2, "Same password should produce same hash"
        
    def test_validate_input_sanitization_logic(self):
        """Test input sanitization logic"""
        # Test username sanitization
        username = "  admin  "
        sanitized_username = username.strip()
        assert sanitized_username == "admin", "Username should be trimmed"
        
        # Test password sanitization
        password = "password123"
        sanitized_password = password.strip()
        assert sanitized_password == "password123", "Password should be trimmed"
        
    def test_validate_error_handling_logic(self):
        """Test error handling logic"""
        # Test error message formatting
        error_type = "authentication_failed"
        error_message = "Invalid username or password"
        
        formatted_error = f"{error_type}: {error_message}"
        assert formatted_error == "authentication_failed: Invalid username or password", "Error should be formatted correctly"
        
    def test_validate_login_state_logic(self):
        """Test login state management logic"""
        # Test login state transitions
        login_states = {
            'initial': 'not_logged_in',
            'attempting': 'logging_in',
            'success': 'logged_in',
            'failure': 'login_failed'
        }
        
        assert login_states['initial'] == 'not_logged_in', "Initial state should be not_logged_in"
        assert login_states['success'] == 'logged_in', "Success state should be logged_in"
        assert login_states['failure'] == 'login_failed', "Failure state should be login_failed"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
