"""
Dashboard Page Object Model
Contains all locators and methods related to the main dashboard/navigation page
"""

from playwright.sync_api import Page, expect
from .base_page import BasePage


class DashboardPage(BasePage):
    """Dashboard page object containing navigation and common elements"""
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    # ==================== LOCATORS ====================
    @property
    def dashboard_title(self):
        return self.page.locator("//h1[contains(text(), 'Dashboard')]")
    
    @property
    def create_lead_link(self):
        return self.page.locator('//a[@href="createlead"]')
    
    @property
    def leads_list_link(self):
        return self.page.locator('//a[contains(@href, "leads")]')
    
    @property
    def daily_tasks_link(self):
        return self.page.locator('//a[contains(@href, "dailytasks")]')
    
    @property
    def profile_menu(self):
        return self.page.locator("//div[contains(@class, 'profile-menu')]")
    
    @property
    def logout_button(self):
        return self.page.locator("//a[contains(text(), 'Logout')]")
    
    @property
    def user_name_display(self):
        return self.page.locator("//span[contains(@class, 'user-name')]")
    
    @property
    def notification_bell(self):
        return self.page.locator("//i[contains(@class, 'notification')]")
    
    @property
    def search_box(self):
        return self.page.locator("//input[contains(@placeholder, 'Search')]")
    
    # ==================== NAVIGATION METHODS ====================
    def navigate_to_create_lead(self):
        """Navigate to create lead page"""
        self.create_lead_link.click()
        self.wait_for_page_load()
        return self
    
    def navigate_to_leads_list(self):
        """Navigate to leads list page"""
        self.leads_list_link.click()
        self.wait_for_page_load()
        return self
    
    def navigate_to_daily_tasks(self):
        """Navigate to daily tasks page"""
        self.daily_tasks_link.click()
        self.wait_for_page_load()
        return self
    
    def open_profile_menu(self):
        """Open the profile menu"""
        self.profile_menu.click()
        return self
    
    def logout(self):
        """Logout from the application"""
        self.open_profile_menu()
        self.logout_button.click()
        self.wait_for_page_load()
        return self
    
    def search(self, search_term: str):
        """Perform a search"""
        self.search_box.fill(search_term)
        self.page.keyboard.press("Enter")
        self.wait_for_page_load()
        return self
    
    # ==================== VERIFICATION METHODS ====================
    def is_dashboard_loaded(self):
        """Check if dashboard is properly loaded"""
        return self.dashboard_title.is_visible()
    
    def verify_dashboard_elements(self):
        """Verify all dashboard elements are present"""
        expect(self.create_lead_link).to_be_visible()
        expect(self.leads_list_link).to_be_visible()
        expect(self.daily_tasks_link).to_be_visible()
        return self
    
    def get_user_name(self):
        """Get the displayed user name"""
        return self.user_name_display.text_content()
    
    def is_user_logged_in(self):
        """Check if user is logged in (dashboard visible)"""
        return self.is_dashboard_loaded()
    
    def verify_successful_login(self):
        """Verify that login was successful"""
        expect(self.dashboard_title).to_be_visible()
        return self
