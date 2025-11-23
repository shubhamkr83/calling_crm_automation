"""
Base Page Object Model
Contains common methods and properties that can be inherited by all page objects
"""

from playwright.sync_api import Page, expect
import os


class BasePage:
    """Base page object containing common methods for all pages"""
    
    def __init__(self, page: Page):
        self.page = page
    
    # ==================== COMMON NAVIGATION METHODS ====================
    def navigate_to_url(self, url: str):
        """Navigate to a specific URL"""
        self.page.goto(url)
        self.page.wait_for_load_state("networkidle")
        return self
    
    def refresh_page(self):
        """Refresh the current page"""
        self.page.reload()
        self.page.wait_for_load_state("networkidle")
        return self
    
    def go_back(self):
        """Go back to the previous page"""
        self.page.go_back()
        self.page.wait_for_load_state("networkidle")
        return self
    
    def go_forward(self):
        """Go forward to the next page"""
        self.page.go_forward()
        self.page.wait_for_load_state("networkidle")
        return self
    
    # ==================== COMMON ELEMENT METHODS ====================
    def click_element(self, selector: str):
        """Click an element by selector"""
        self.page.click(selector)
        return self
    
    def fill_element(self, selector: str, text: str):
        """Fill an element with text"""
        self.page.locator(selector).fill(text)
        return self
    
    def clear_and_fill(self, selector: str, text: str):
        """Clear an element and fill with new text"""
        self.page.locator(selector).fill("")
        self.page.locator(selector).fill(text)
        return self
    
    def type_text(self, selector: str, text: str):
        """Type text into an element"""
        self.page.type(selector, text)
        return self
    
    def select_dropdown_option(self, selector: str, option_text: str):
        """Select an option from dropdown by label"""
        self.page.select_option(selector, label=option_text)
        return self
    
    def select_dropdown_by_value(self, selector: str, value: str):
        """Select an option from dropdown by value"""
        self.page.select_option(selector, value=value)
        return self
    
    # ==================== WAIT METHODS ====================
    def wait_for_element(self, selector: str, timeout: int = 5000):
        """Wait for an element to be visible"""
        self.page.wait_for_selector(selector, timeout=timeout)
        return self
    
    def wait_for_element_to_disappear(self, selector: str, timeout: int = 5000):
        """Wait for an element to disappear"""
        self.page.wait_for_selector(selector, state="hidden", timeout=timeout)
        return self
    
    def wait_for_page_load(self):
        """Wait for page to load completely"""
        self.page.wait_for_load_state("networkidle")
        return self
    
    # ==================== VERIFICATION METHODS ====================
    def is_element_visible(self, selector: str):
        """Check if an element is visible"""
        return self.page.locator(selector).is_visible()
    
    def is_element_enabled(self, selector: str):
        """Check if an element is enabled"""
        return self.page.locator(selector).is_enabled()
    
    def get_element_text(self, selector: str):
        """Get text content of an element"""
        return self.page.locator(selector).text_content()
    
    def get_element_attribute(self, selector: str, attribute: str):
        """Get attribute value of an element"""
        return self.page.locator(selector).get_attribute(attribute)
    
    def verify_element_visible(self, selector: str):
        """Verify an element is visible"""
        expect(self.page.locator(selector)).to_be_visible()
        return self
    
    def verify_element_text(self, selector: str, expected_text: str):
        """Verify element contains expected text"""
        expect(self.page.locator(selector)).to_contain_text(expected_text)
        return self
    
    def verify_page_title(self, expected_title: str):
        """Verify page title"""
        expect(self.page).to_have_title(expected_title)
        return self
    
    def verify_page_url(self, expected_url: str):
        """Verify page URL"""
        expect(self.page).to_have_url(expected_url)
        return self
    
    # ==================== SCREENSHOT METHODS ====================
    def take_screenshot(self, filename: str, path: str = "tests/screenshots/"):
        """Take a screenshot and save it"""
        # Ensure directory exists
        os.makedirs(path, exist_ok=True)
        screenshot_path = os.path.join(path, filename)
        self.page.screenshot(path=screenshot_path)
        return screenshot_path
    
    def take_element_screenshot(self, selector: str, filename: str, path: str = "tests/screenshots/"):
        """Take a screenshot of a specific element"""
        os.makedirs(path, exist_ok=True)
        screenshot_path = os.path.join(path, filename)
        self.page.locator(selector).screenshot(path=screenshot_path)
        return screenshot_path
    
    # ==================== UTILITY METHODS ====================
    def get_current_url(self):
        """Get the current page URL"""
        return self.page.url
    
    def get_page_title(self):
        """Get the current page title"""
        return self.page.title()
    
    def scroll_to_element(self, selector: str):
        """Scroll to a specific element"""
        self.page.locator(selector).scroll_into_view_if_needed()
        return self
    
    def scroll_to_top(self):
        """Scroll to the top of the page"""
        self.page.evaluate("window.scrollTo(0, 0)")
        return self
    
    def scroll_to_bottom(self):
        """Scroll to the bottom of the page"""
        self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        return self
    
    def execute_javascript(self, script: str):
        """Execute JavaScript on the page"""
        return self.page.evaluate(script)
    
    def get_page_source(self):
        """Get the page source HTML"""
        return self.page.content()
    
    def close_page(self):
        """Close the current page"""
        self.page.close()
        return self
