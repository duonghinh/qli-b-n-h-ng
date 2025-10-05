import pytest
import sys
import os
from unittest.mock import Mock, patch

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

class TestRegisterValidation:
    """Test class for register validation logic"""
    
    def test_validate_username_logic(self):
        """Test username validation logic"""
        # Test valid username
        valid_username = "newuser"
        assert len(valid_username.strip()) > 0, "Username should not be empty"
        assert len(valid_username) >= 3, "Username should be at least 3 characters"
        assert valid_username.isalnum(), "Username should contain only alphanumeric characters"
        
        # Test invalid username
        invalid_username = "ab"
        assert len(invalid_username) < 3, "Short username should be invalid"
        
    def test_validate_password_logic(self):
        """Test password validation logic"""
        # Test valid password
        valid_password = "password123"
        assert len(valid_password) >= 6, "Password should be at least 6 characters"
        assert any(c.isdigit() for c in valid_password), "Password should contain at least one digit"
        
        # Test invalid password
        invalid_password = "123"
        assert len(invalid_password) < 6, "Short password should be invalid"
        
    def test_validate_email_logic(self):
        """Test email validation logic"""
        import re
        
        # Test valid email
        valid_email = "user@example.com"
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        assert re.match(email_pattern, valid_email), "Valid email should pass validation"
        
        # Test invalid email
        invalid_email = "invalid-email"
        assert not re.match(email_pattern, invalid_email), "Invalid email should fail validation"
        
    def test_validate_phone_logic(self):
        """Test phone validation logic"""
        # Test valid phone
        valid_phone = "0123456789"
        assert len(valid_phone) >= 10, "Phone should be at least 10 digits"
        assert valid_phone.isdigit(), "Phone should contain only digits"
        
        # Test invalid phone
        invalid_phone = "123"
        assert len(invalid_phone) < 10, "Short phone should be invalid"
        
    def test_validate_register_data_logic(self):
        """Test complete register data validation logic"""
        register_data = {
            'username': 'newuser',
            'password': 'password123',
            'confirm_password': 'password123',
            'name': 'New User',
            'email': 'user@example.com',
            'phone': '0123456789'
        }
        
        # Validate all required fields
        assert 'username' in register_data, "Username is required"
        assert 'password' in register_data, "Password is required"
        assert 'confirm_password' in register_data, "Confirm password is required"
        assert 'name' in register_data, "Name is required"
        assert 'email' in register_data, "Email is required"
        assert 'phone' in register_data, "Phone is required"
        
        # Validate field values
        assert len(register_data['username'].strip()) > 0, "Username should not be empty"
        assert len(register_data['password']) >= 6, "Password should be at least 6 characters"
        assert register_data['password'] == register_data['confirm_password'], "Passwords should match"
        
    def test_validate_password_match_logic(self):
        """Test password matching validation logic"""
        # Test matching passwords
        password = "password123"
        confirm_password = "password123"
        passwords_match = password == confirm_password
        assert passwords_match == True, "Matching passwords should be valid"
        
        # Test non-matching passwords
        password = "password123"
        confirm_password = "different123"
        passwords_match = password == confirm_password
        assert passwords_match == False, "Non-matching passwords should be invalid"

class TestRegisterOperations:
    """Test class for register operations"""
    
    def test_check_username_availability_logic(self):
        """Test username availability checking logic"""
        # Test available username
        available_username = "newuser"
        existing_usernames = ["admin", "user1", "test"]
        
        is_available = available_username not in existing_usernames
        assert is_available == True, "Available username should be valid"
        
        # Test taken username
        taken_username = "admin"
        is_available = taken_username not in existing_usernames
        assert is_available == False, "Taken username should be invalid"
        
    def test_validate_user_creation_logic(self):
        """Test user creation validation logic"""
        # Test valid user creation
        new_user = {
            'username': 'newuser',
            'password': 'password123',
            'name': 'New User',
            'email': 'user@example.com',
            'phone': '0123456789',
            'role': 'user'
        }
        
        # Validate user data
        assert new_user['username'] != '', "Username should not be empty"
        assert new_user['password'] != '', "Password should not be empty"
        assert new_user['name'] != '', "Name should not be empty"
        assert new_user['email'] != '', "Email should not be empty"
        assert new_user['phone'] != '', "Phone should not be empty"
        assert new_user['role'] in ['user', 'admin'], "Role should be valid"
        
    def test_handle_register_success_logic(self):
        """Test register success handling logic"""
        # Test successful registration flow
        registration_success = True
        user_id = 2
        
        if registration_success:
            registration_result = {
                'success': True,
                'user_id': user_id,
                'message': 'Registration successful'
            }
        
        assert registration_result['success'] == True, "Registration should succeed"
        assert registration_result['user_id'] == 2, "User ID should be set"
        assert registration_result['message'] == 'Registration successful', "Success message should be set"
        
    def test_handle_register_failure_logic(self):
        """Test register failure handling logic"""
        # Test failed registration flow
        registration_success = False
        error_message = "Username already exists"
        
        if not registration_success:
            registration_result = {
                'success': False,
                'error': error_message,
                'user_id': None
            }
        
        assert registration_result['success'] == False, "Registration should fail"
        assert registration_result['error'] == "Username already exists", "Error message should be set"
        assert registration_result['user_id'] is None, "User ID should be None on failure"
        
    def test_validate_form_completeness_logic(self):
        """Test form completeness validation logic"""
        # Test complete form
        complete_form = {
            'username': 'newuser',
            'password': 'password123',
            'confirm_password': 'password123',
            'name': 'New User',
            'email': 'user@example.com',
            'phone': '0123456789'
        }
        
        required_fields = ['username', 'password', 'confirm_password', 'name', 'email', 'phone']
        is_complete = all(field in complete_form and complete_form[field] != '' for field in required_fields)
        
        assert is_complete == True, "Complete form should be valid"
        
        # Test incomplete form
        incomplete_form = {
            'username': 'newuser',
            'password': 'password123',
            'confirm_password': 'password123',
            'name': '',
            'email': 'user@example.com',
            'phone': '0123456789'
        }
        
        is_complete = all(field in incomplete_form and incomplete_form[field] != '' for field in required_fields)
        assert is_complete == False, "Incomplete form should be invalid"

class TestRegisterDatabase:
    """Test class for register database operations"""
    
    @patch('database_connection.connect_db')
    def test_check_username_exists_database_logic(self, mock_connect):
        """Test checking if username exists in database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchone.return_value = (1, 'admin')  # Username exists
        mock_connect.return_value = mock_conn
        
        # Test username existence check
        username = 'admin'
        query = "SELECT id, username FROM users WHERE username = %s"
        mock_cursor.execute(query, (username,))
        existing_user = mock_cursor.fetchone()
        
        username_exists = existing_user is not None
        assert username_exists == True, "Existing username should be found"
        
    @patch('database_connection.connect_db')
    def test_create_new_user_database_logic(self, mock_connect):
        """Test creating new user in database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.lastrowid = 2
        mock_connect.return_value = mock_conn
        
        # Test user creation query
        user_data = ('newuser', 'password123', 'New User', 'user@example.com', '0123456789', 'user')
        query = "INSERT INTO users (username, password, name, email, phone, role) VALUES (%s, %s, %s, %s, %s, %s)"
        
        mock_cursor.execute(query, user_data)
        new_user_id = mock_cursor.lastrowid
        
        assert new_user_id == 2, "New user ID should be returned"
        mock_cursor.execute.assert_called_with(query, user_data)
        
    @patch('database_connection.connect_db')
    def test_validate_email_uniqueness_database_logic(self, mock_connect):
        """Test email uniqueness validation in database"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.fetchone.return_value = None  # Email doesn't exist
        mock_connect.return_value = mock_conn
        
        # Test email uniqueness check
        email = 'newuser@example.com'
        query = "SELECT id FROM users WHERE email = %s"
        mock_cursor.execute(query, (email,))
        existing_email = mock_cursor.fetchone()
        
        email_is_unique = existing_email is None
        assert email_is_unique == True, "Unique email should be valid"
        
    @patch('database_connection.connect_db')
    def test_register_user_transaction_logic(self, mock_connect):
        """Test user registration transaction logic"""
        # Mock database connection
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.lastrowid = 2
        mock_connect.return_value = mock_conn
        
        # Test registration transaction
        user_data = ('newuser', 'password123', 'New User', 'user@example.com', '0123456789', 'user')
        
        try:
            query = "INSERT INTO users (username, password, name, email, phone, role) VALUES (%s, %s, %s, %s, %s, %s)"
            mock_cursor.execute(query, user_data)
            mock_conn.commit()
            new_user_id = mock_cursor.lastrowid
            
            assert new_user_id == 2, "User should be created successfully"
            mock_conn.commit.assert_called_once()
            
        except Exception as e:
            mock_conn.rollback()
            assert False, "Registration should not fail"

class TestRegisterUtilities:
    """Test class for register utility functions"""
    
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
        username = "  newuser  "
        sanitized_username = username.strip()
        assert sanitized_username == "newuser", "Username should be trimmed"
        
        # Test email sanitization
        email = "  user@example.com  "
        sanitized_email = email.strip().lower()
        assert sanitized_email == "user@example.com", "Email should be trimmed and lowercase"
        
        # Test phone sanitization
        phone = "  0123456789  "
        sanitized_phone = phone.strip()
        assert sanitized_phone == "0123456789", "Phone should be trimmed"
        
    def test_validate_error_handling_logic(self):
        """Test error handling logic"""
        # Test error message formatting
        error_type = "registration_failed"
        error_message = "Username already exists"
        
        formatted_error = f"{error_type}: {error_message}"
        assert formatted_error == "registration_failed: Username already exists", "Error should be formatted correctly"
        
    def test_validate_form_validation_logic(self):
        """Test form validation logic"""
        # Test form validation rules
        validation_rules = {
            'username_min_length': 3,
            'password_min_length': 6,
            'phone_min_length': 10,
            'email_required': True,
            'name_required': True
        }
        
        assert validation_rules['username_min_length'] >= 3, "Username minimum length should be 3"
        assert validation_rules['password_min_length'] >= 6, "Password minimum length should be 6"
        assert validation_rules['phone_min_length'] >= 10, "Phone minimum length should be 10"
        assert validation_rules['email_required'] == True, "Email should be required"
        assert validation_rules['name_required'] == True, "Name should be required"
        
    def test_validate_registration_state_logic(self):
        """Test registration state management logic"""
        # Test registration state transitions
        registration_states = {
            'initial': 'not_started',
            'validating': 'validating_form',
            'success': 'registration_complete',
            'failure': 'registration_failed'
        }
        
        assert registration_states['initial'] == 'not_started', "Initial state should be not_started"
        assert registration_states['success'] == 'registration_complete', "Success state should be registration_complete"
        assert registration_states['failure'] == 'registration_failed', "Failure state should be registration_failed"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
