"""
Utility functions for test automation
Contains common helper functions that can be reused across different test files
"""

import pytest
from playwright.sync_api import Page, expect
from .test_data import LoginTestData


class TestUtils:
    """Utility class containing common test helper functions"""
    
    def __init__(self):
        self.test_data = LoginTestData()
    
    def navigate_to_login_page(self, page: Page):
        """Navigate to the login page"""
        page.goto(self.test_data.BASE_URL)
        page.wait_for_load_state("networkidle")
    
    def fill_login_form(self, page: Page, phone: str, password: str):
        """Helper method to fill login form"""
        page.locator(self.test_data.PHONE_INPUT).fill("")  # Clear field first
        page.locator(self.test_data.PHONE_INPUT).fill(phone)
        page.locator(self.test_data.PASSWORD_INPUT).fill(password)
    
    def login(self, page: Page, phone: str = None, password: str = None):
        """Complete login process with optional custom credentials"""
        phone = phone or self.test_data.VALID_PHONE
        password = password or self.test_data.VALID_PASSWORD
        
        self.navigate_to_login_page(page)
        self.fill_login_form(page, phone, password)
        page.click(self.test_data.LOGIN_BUTTON)
        page.wait_for_load_state("networkidle")
    
    def take_screenshot(self, page: Page, filename: str):
        """Take a screenshot and save it to the screenshots directory"""
        screenshot_path = f"tests/screenshots/{filename}"
        page.screenshot(path=screenshot_path)
        return screenshot_path
    
    def wait_for_element(self, page: Page, selector: str, timeout: int = 5000):
        """Wait for an element to be visible"""
        page.wait_for_selector(selector, timeout=timeout)
    
    def clear_and_fill(self, page: Page, selector: str, text: str):
        """Clear a field and fill it with new text"""
        page.locator(selector).fill("")
        page.locator(selector).fill(text)
    
    def type_text(self, page: Page, selector: str, text: str):
        """Type text into a field (useful for fields that need typing simulation)"""
        page.type(selector, text)
    
    def select_dropdown_option(self, page: Page, selector: str, option_text: str):
        """Select an option from a dropdown by label"""
        page.select_option(selector, label=option_text)
    
    def verify_page_title(self, page: Page, expected_title: str):
        """Verify that a page element with specific title is visible"""
        title_locator = page.locator(f"//h1[normalize-space()='{expected_title}']")
        expect(title_locator).to_be_visible()
    
    def click_element(self, page: Page, selector: str):
        """Click an element with error handling"""
        try:
            page.click(selector)
        except Exception as e:
            print(f"Failed to click element {selector}: {e}")
            raise
    
    def navigate_to_create_lead(self, page: Page):
        """Navigate to the create lead page"""
        page.click('//a[@href="createlead"]')
        self.verify_page_title(page, "Create Lead")
    
    def fill_lead_form(self, page: Page, phone: str, name: str, caller: str, notes: str):
        """Fill the lead creation form"""
        # Clear and fill phone number
        self.clear_and_fill(page, "//input[@placeholder='Enter phone number']", phone)
        
        # Clear and fill name
        self.clear_and_fill(page, "//input[@placeholder='Enter name']", name)
        
        # Select caller
        self.select_dropdown_option(page, '//select[@name="assign_to_caller"]', caller)
        
        # Fill notes
        page.type("//textarea[@placeholder='Enter notes...']", notes)
    
    def create_lead(self, page: Page, phone: str, name: str, caller: str, notes: str):
        """Complete lead creation process"""
        self.navigate_to_create_lead(page)
        self.fill_lead_form(page, phone, name, caller, notes)
        page.click("//button[normalize-space()='Create Lead']")


    # Convenience functions for direct import
    def login_user(page: Page, phone: str = None, password: str = None):
        """Standalone function for quick login"""
        utils = TestUtils()
        utils.login(page, phone, password)

    def create_test_lead(page: Page, phone: str = "+916204843730", name: str = "Test User", 
                        caller: str = "Nikhil", notes: str = "Test notes"):
        """Standalone function for quick lead creation"""
        utils = TestUtils()
        utils.create_lead(page, phone, name, caller, notes)

    def take_test_screenshot(page: Page, filename: str):
        """Standalone function for taking screenshots"""
        utils = TestUtils()
        return utils.take_screenshot(page, filename)
