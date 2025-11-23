"""
Login Page Object Model
Contains all locators and methods related to the login page
"""

from playwright.sync_api import Page, expect
from ..test_data import LoginTestData
from .base_page import BasePage


class LoginPage(BasePage):
    """Login page object containing locators and methods"""
    
    def __init__(self, page: Page):
        super().__init__(page)
        self.test_data = LoginTestData()
    
    # ==================== LOCATORS ====================
    @property
    def phone_input(self):
        return self.page.locator(self.test_data.PHONE_INPUT)
    
    @property
    def password_input(self):
        return self.page.locator(self.test_data.PASSWORD_INPUT)
    
    @property
    def login_button(self):
        return self.page.locator(self.test_data.LOGIN_BUTTON)
    
    @property
    def welcome_heading(self):
        return self.page.locator(self.test_data.WELCOME_HEADING)
    
    @property
    def error_message(self):
        return self.page.locator(self.test_data.ERROR_MESSAGE)
    
    @property
    def forgot_password_link(self):
        return self.page.locator(self.test_data.FORGOT_PASSWORD_LINK)
    
    # ==================== METHODS ====================
    def navigate_to_login_page(self):
        """Navigate to the login page"""
        self.page.goto(self.test_data.LOGIN_URL)
        self.page.wait_for_load_state("networkidle")
        expect(self.welcome_heading).to_be_visible()
        return self
    
    def fill_phone_number(self, phone: str):
        """Fill the phone number field"""
        self.phone_input.fill("")  # Clear first
        self.phone_input.fill(phone)
        return self
    
    def fill_password(self, password: str):
        """Fill the password field"""
        self.password_input.fill(password)
        return self
    
    def click_login_button(self):
        """Click the login button"""
        self.login_button.click()
        self.page.wait_for_load_state("networkidle")
        return self
    
    def click_forgot_password(self):
        """Click the forgot password link"""
        self.forgot_password_link.click()
        return self
    
    def fill_login_form(self, phone: str, password: str):
        """Fill the complete login form"""
        self.fill_phone_number(phone)
        self.fill_password(password)
        return self
    
    def login(self, phone: str = None, password: str = None):
        """Complete login process"""
        phone = phone or self.test_data.VALID_PHONE
        password = password or self.test_data.VALID_PASSWORD
        
        self.navigate_to_login_page()
        self.fill_login_form(phone, password)
        self.click_login_button()
        return self
    
    def login_with_invalid_credentials(self, phone: str, password: str):
        """Login with invalid credentials and expect error"""
        self.navigate_to_login_page()
        self.fill_login_form(phone, password)
        self.click_login_button()
        return self
    
    # ==================== VERIFICATION METHODS ====================
    def is_login_page_loaded(self):
        """Check if login page is properly loaded"""
        return self.welcome_heading.is_visible()
    
    def is_error_message_visible(self):
        """Check if error message is visible"""
        return self.error_message.is_visible()
    
    def get_error_message_text(self):
        """Get the error message text"""
        return self.error_message.text_content()
    
    def is_login_successful(self):
        """Check if login was successful (no longer on login page)"""
        return not self.is_login_page_loaded()
    
    def verify_login_page_elements(self):
        """Verify all login page elements are present"""
        expect(self.welcome_heading).to_be_visible()
        expect(self.phone_input).to_be_visible()
        expect(self.password_input).to_be_visible()
        expect(self.login_button).to_be_visible()
        expect(self.forgot_password_link).to_be_visible()
        return self
