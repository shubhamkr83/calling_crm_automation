"""
Page Factory - Central place to initialize and manage all page objects
"""

from playwright.sync_api import Page
from .login_page import LoginPage
from .lead_creation_page import LeadCreationPage
from .dashboard_page import DashboardPage
from .base_page import BasePage



class PageFactory:
    """Factory class to create and manage page objects"""
    
    def __init__(self, page: Page):
        self.page = page
        self._login_page = None
        self._lead_creation_page = None
        self._dashboard_page = None
        self._base_page = None
        self._created_leads = None
    
    @property
    def login_page(self) -> LoginPage:
        """Get or create LoginPage instance"""
        if self._login_page is None:
            self._login_page = LoginPage(self.page)
        return self._login_page
    
    @property
    def lead_creation_page(self) -> LeadCreationPage:
        """Get or create LeadCreationPage instance"""
        if self._lead_creation_page is None:
            self._lead_creation_page = LeadCreationPage(self.page)
        return self._lead_creation_page

  
    
    @property
    def dashboard_page(self) -> DashboardPage:
        """Get or create DashboardPage instance"""
        if self._dashboard_page is None:
            self._dashboard_page = DashboardPage(self.page)
        return self._dashboard_page
    
    @property
    def base_page(self) -> BasePage:
        """Get or create BasePage instance"""
        if self._base_page is None:
            self._base_page = BasePage(self.page)
        return self._base_page
    
    def get_all_pages(self):
        """Get all page objects as a dictionary"""
        return {
            'login': self.login_page,
            'lead_creation': self.lead_creation_page,
            'dashboard': self.dashboard_page,
            
            'base': self.base_page
        }
    
    def take_screenshot(self, filename: str):
        """Take a screenshot using base page functionality"""
        return self.base_page.take_screenshot(filename)
    
    def wait_for_page_load(self):
        """Wait for page load using base page functionality"""
        return self.base_page.wait_for_page_load()


# Convenience function for quick page factory creation
def create_page_factory(page: Page) -> PageFactory:
    """Create a new PageFactory instance"""
    return PageFactory(page)
