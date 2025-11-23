"""Test data for login tests"""

class LoginTestData:
    """Test data constants for login functionality"""
    
    # Valid credentials
    VALID_PHONE = '+916204843730'
    VALID_PASSWORD = '123456789'
    
    # Invalid credentials for negative testing
    INVALID_PHONES = [
        '+911234567890',  # Different valid format but wrong number
        '1234567890',     # Without country code
        '+91-620-484-3730',  # With dashes
        '+91 620 484 3730',  # With spaces
        'abcdefghij',     # Non-numeric
        '123',            # Too short
        '+91' + '1234567890' * 10,  # Too long
        '',               # Empty
        '   ',            # Only spaces
        '+91@620#484$3730',  # Special characters
        "'; DROP TABLE users; --",  # SQL injection attempt
    ]
    
    INVALID_PASSWORDS = [
        'wrongpassword',  # Wrong password
        '12345',          # Too short
        'a' * 100,        # Too long
        '',               # Empty
        '   ',            # Only spaces
        'password with spaces',  # With spaces
        'пароль',         # Non-English characters
        '🔒🔑',           # Emojis
        "'; DROP TABLE users; --",  # SQL injection attempt
    ]
    
    # URLs
    LOGIN_URL = "https://crm.navofashion.in/crm/buyers/dailytasks"
    
    # Expected success URLs (adjust based on your application)
    SUCCESS_URL_PATTERNS = [
        r".*/dashboard.*",
        r".*/home.*",
        r".*/main.*"
    ]
    
    # Locators
    WELCOME_HEADING = "//h1[contains(text(),'Welcome to Bizup! 👋')]"
    PHONE_INPUT = "//input[@id='phone']"
    PASSWORD_INPUT = "//input[@id='password-field']"
    LOGIN_BUTTON = "//button[normalize-space()='Sign In']"
    
    # Error message locators (adjust based on your application)
    ERROR_MESSAGE_SELECTORS = [
        ".error-message",
        ".alert-danger",
        "[data-testid='error']",
        ".validation-error"
    ]
    
    # Timeout values
    DEFAULT_TIMEOUT = 30000  # 30 seconds
    SLOW_TIMEOUT = 60000     # 60 seconds for slow operations
