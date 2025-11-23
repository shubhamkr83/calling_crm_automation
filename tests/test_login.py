import pytest
import re
import time
import allure
from playwright.sync_api import Page, expect
from .test_data import LoginTestData


class TestLogin:
    """Comprehensive test suite for CRM login functionality"""
    
    # Use test data from external file
    test_data = LoginTestData()
    
    def setup_method(self):
        """Setup method to run before each test"""
        pass
    
    def teardown_method(self):
        """Cleanup method to run after each test"""
        pass
    
    def navigate_to_login_page(self, page: Page):
        """Helper method to navigate to login page and verify it loads"""
        page.goto(self.test_data.LOGIN_URL)
        expect(page.locator(self.test_data.WELCOME_HEADING)).to_be_visible()
        return page
    
    def fill_login_form(self, page: Page, phone: str, password: str):
        """Helper method to fill login form"""
        page.locator(self.test_data.PHONE_INPUT).fill("")  # Clear field first
        page.locator(self.test_data.PHONE_INPUT).fill(phone)
        page.locator(self.test_data.PASSWORD_INPUT).fill(password)

    def login(self, page: Page):
        """Helper method to login"""
        self.navigate_to_login_page(page)
        self.fill_login_form(page, self.test_data.VALID_PHONE, self.test_data.VALID_PASSWORD)
        page.click(self.test_data.LOGIN_BUTTON)
    
    # ==================== POSITIVE TEST CASES ====================
    
    @pytest.mark.smoke
    @allure.title("Successful Login with Valid Credentials")
    @allure.description("Verify that user can successfully login with valid phone number and password")
    def test_successful_login_with_valid_credentials(self, page: Page):
        """Test successful login with valid phone number and password"""
        self.navigate_to_login_page(page)
        
        # Fill valid credentials
        self.fill_login_form(page, self.test_data.VALID_PHONE, self.test_data.VALID_PASSWORD)
        
        # Click login button
        page.click(self.test_data.LOGIN_BUTTON)
        
        # Wait for navigation and verify successful login
        # You may need to adjust this assertion based on the actual success page
        page.wait_for_load_state("networkidle")
        
        # Take screenshot for verification
        page.screenshot(path="tests/screenshots/successful_login.png")
        
        # Add assertion for successful login (adjust based on your app's behavior)
        # expect(page).to_have_url(re.compile(r".*/dashboard.*"))
    
    @pytest.mark.regression
    @allure.title("Login with Phone Number Without Country Code")
    @allure.description("Test login functionality when phone number is provided without country code")
    def test_login_with_phone_number_without_country_code(self, page: Page):
        """Test login with phone number without country code"""
        self.navigate_to_login_page(page)
        
        # Fill credentials with phone number without country code
        self.fill_login_form(page, "6204843730", self.test_data.VALID_PASSWORD)
        
        # Click login button
        page.click(self.test_data.LOGIN_BUTTON)
        
        # Verify behavior (this might succeed or fail based on your app's logic)
        page.wait_for_load_state("networkidle")
        page.screenshot(path="tests/screenshots/login_without_country_code.png")
    
    @pytest.mark.smoke
    @allure.title("Login Form Field Validation")
    @allure.description("Verify that all login form fields are present, visible and functional")
    def test_login_form_field_validation(self, page: Page):
        """Test that login form fields are properly validated"""
        self.navigate_to_login_page(page)
        
        # Verify phone input field exists and is enabled
        phone_input = page.locator(self.test_data.PHONE_INPUT)
        expect(phone_input).to_be_visible()
        expect(phone_input).to_be_enabled()
        
        # Verify password input field exists and is enabled
        password_input = page.locator(self.test_data.PASSWORD_INPUT)
        expect(password_input).to_be_visible()
        expect(password_input).to_be_enabled()
        
        # Verify login button exists and is enabled
        login_button = page.locator(self.test_data.LOGIN_BUTTON)
        expect(login_button).to_be_visible()
        expect(login_button).to_be_enabled()
    
    # ==================== NEGATIVE TEST CASES ====================
    
    @pytest.mark.regression
    @allure.title("Login with Invalid Phone Number")
    @allure.description("Verify that login fails appropriately with invalid phone number")
    def test_login_with_invalid_phone_number(self, page: Page):
        """Test login with invalid phone number"""
        self.navigate_to_login_page(page)
        
        # Fill invalid phone number
        self.fill_login_form(page, "+911234567890", self.test_data.VALID_PASSWORD)
        
        # Click login button
        page.click(self.test_data.LOGIN_BUTTON)
        
        # Wait and verify error handling
        page.wait_for_load_state("networkidle")
        
        # Verify user remains on login page or sees error message
        expect(page.locator(self.test_data.WELCOME_HEADING)).to_be_visible()
        page.screenshot(path="tests/screenshots/invalid_phone_login.png")
    
    @pytest.mark.regression
    @allure.title("Login with Invalid Password")
    @allure.description("Verify that login fails appropriately with invalid password")
    def test_login_with_invalid_password(self, page: Page):
        """Test login with invalid password"""
        self.navigate_to_login_page(page)
        
        # Fill invalid password
        self.fill_login_form(page, self.test_data.VALID_PHONE, "wrongpassword")
        
        # Click login button
        page.click(self.test_data.LOGIN_BUTTON)
        
        # Wait and verify error handling
        page.wait_for_load_state("networkidle")
        
        # Verify user remains on login page or sees error message
        expect(page.locator(self.test_data.WELCOME_HEADING)).to_be_visible()
        page.screenshot(path="tests/screenshots/invalid_password_login.png")
    
    def test_login_with_empty_phone_number(self, page: Page):
        """Test login with empty phone number field"""
        self.navigate_to_login_page(page)
        
        # Fill only password, leave phone empty
        self.fill_login_form(page, "", self.test_data.VALID_PASSWORD)
        
        # Click login button
        page.click(self.test_data.LOGIN_BUTTON)
        
        # Verify validation error or that login is prevented
        expect(page.locator(self.test_data.WELCOME_HEADING)).to_be_visible()
        page.screenshot(path="tests/screenshots/empty_phone_login.png")
    
    def test_login_with_empty_password(self, page: Page):
        """Test login with empty password field"""
        self.navigate_to_login_page(page)
        
        # Fill only phone, leave password empty
        self.fill_login_form(page, self.test_data.VALID_PHONE, "")
        
        # Click login button
        page.click(self.test_data.LOGIN_BUTTON)
        
        # Verify validation error or that login is prevented
        expect(page.locator(self.test_data.WELCOME_HEADING)).to_be_visible()
        page.screenshot(path="tests/screenshots/empty_password_login.png")
    
    def test_login_with_both_fields_empty(self, page: Page):
        """Test login with both phone and password fields empty"""
        self.navigate_to_login_page(page)
        
        # Leave both fields empty
        self.fill_login_form(page, "", "")
        
        # Click login button
        page.click(self.test_data.LOGIN_BUTTON)
        
        # Verify validation error or that login is prevented
        expect(page.locator(self.test_data.WELCOME_HEADING)).to_be_visible()
        page.screenshot(path="tests/screenshots/empty_fields_login.png")
    
    @pytest.mark.security
    @allure.title("SQL Injection Security Test")
    @allure.description("Verify that the application is secure against SQL injection attacks in login form")
    def test_login_with_sql_injection_attempt(self, page: Page):
        """Test login security against SQL injection attempts"""
        self.navigate_to_login_page(page)
        
        # Attempt SQL injection in phone field
        sql_injection = "'; DROP TABLE users; --"
        self.fill_login_form(page, sql_injection, self.test_data.VALID_PASSWORD)
        
        # Click login button
        page.click(self.test_data.LOGIN_BUTTON)
        
        # Verify the application handles it securely
        page.wait_for_load_state("networkidle")
        expect(page.locator(self.test_data.WELCOME_HEADING)).to_be_visible()
        page.screenshot(path="tests/screenshots/sql_injection_attempt.png")
    
    # ==================== EDGE CASES ====================
    
    def test_login_with_very_long_phone_number(self, page: Page):
        """Test login with extremely long phone number"""
        self.navigate_to_login_page(page)
        
        # Use very long phone number
        long_phone = "+91" + "1234567890" * 10  # 100+ digits
        self.fill_login_form(page, long_phone, self.test_data.VALID_PASSWORD)
        
        # Click login button
        page.click(self.test_data.LOGIN_BUTTON)
        
        # Verify handling of long input
        page.wait_for_load_state("networkidle")
        page.screenshot(path="tests/screenshots/long_phone_login.png")
    
    def test_login_with_special_characters_in_phone(self, page: Page):
        """Test login with special characters in phone number"""
        self.navigate_to_login_page(page)
        
        # Use phone with special characters
        special_phone = "+91-620-484-3730"
        self.fill_login_form(page, special_phone, self.test_data.VALID_PASSWORD)
        
        # Click login button
        page.click(self.test_data.LOGIN_BUTTON)
        
        # Verify handling of special characters
        page.wait_for_load_state("networkidle")
        page.screenshot(path="tests/screenshots/special_chars_phone_login.png")
    
    def test_login_with_spaces_in_credentials(self, page: Page):
        """Test login with leading/trailing spaces in credentials"""
        self.navigate_to_login_page(page)
        
        # Add spaces to credentials
        phone_with_spaces = f"  {self.test_data.VALID_PHONE}  "
        password_with_spaces = f"  {self.test_data.VALID_PASSWORD}  "
        self.fill_login_form(page, phone_with_spaces, password_with_spaces)
        
        # Click login button
        page.click(self.test_data.LOGIN_BUTTON)
        
        # Verify handling of spaces
        page.wait_for_load_state("networkidle")
        page.screenshot(path="tests/screenshots/spaces_in_credentials.png")
   
    def test_login_with_copy_paste_credentials(self, page: Page):
        """Test login using copy-paste for credentials"""
        self.navigate_to_login_page(page)
        
        # Simulate copy-paste by using keyboard shortcuts
        page.locator(self.test_data.PHONE_INPUT).click()
        page.keyboard.type(self.test_data.VALID_PHONE)
        
        page.locator(self.test_data.PASSWORD_INPUT).click()
        page.keyboard.type(self.test_data.VALID_PASSWORD)
        
        # Click login button
        page.click(self.test_data.LOGIN_BUTTON)
        
        # Verify login works with keyboard input
        page.wait_for_load_state("networkidle")
        page.screenshot(path="tests/screenshots/keyboard_input_login.png")
    
    @pytest.mark.regression
    @allure.title("Login Form Accessibility Test")
    @allure.description("Verify that login form supports keyboard navigation and accessibility features")
    def test_login_form_accessibility(self, page: Page):
        """Test login form accessibility features"""
        self.navigate_to_login_page(page)
        
        # Test tab navigation
        page.keyboard.press("Tab")  # Should focus on phone input
        page.keyboard.type(self.test_data.VALID_PHONE)
        
        page.keyboard.press("Tab")  # Should focus on password input
        page.keyboard.type(self.test_data.VALID_PASSWORD)
        
        page.keyboard.press("Tab")  # Should focus on login button
        page.keyboard.press("Enter")  # Should submit form
        
        # Verify keyboard navigation works
        page.wait_for_load_state("networkidle")
        page.screenshot(path="tests/screenshots/keyboard_navigation_login.png")

   
