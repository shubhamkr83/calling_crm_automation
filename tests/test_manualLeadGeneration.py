import pytest
from playwright.sync_api import Page, expect
from .pages.page_factory import create_page_factory

class TestManualLeadGeneration:

    def test_manual_lead_generation(self, page: Page):
        """Test manual lead generation using Page Object Model with Page Factory"""

        # Initialize page factory
        pages = create_page_factory(page)

        # Login using page object
        pages.login_page.login()

        # Create lead using page object with typing simulation
        pages.lead_creation_page.create_lead_with_assignee_to_caller(
            phone='+916204843730',
            name="Test User",
            caller="Nikhil",
            notes="Test notes",
            use_typing=True
        )
        
        pages.lead_creation_page.navigate_to_created_leads()

        phone_number = '+916204843730'
        pages.lead_creation_page.check_phone_number(phone_number)

        assignee = "Nikhil"
        pages.lead_creation_page.check_assignee(assignee)

    def test_blank_lead_submit(self, page: Page):
        """Test blank lead submission"""
        pages = create_page_factory(page)
        pages.login_page.login()
        
        pages.lead_creation_page.navigate_to_create_lead_page()
        pages.lead_creation_page.create_lead_with_assignee_to_caller(
            phone='',
            name='',
            caller='',
            notes='',
            use_typing=True
        )

        pages.lead_creation_page.submit_button.click()

        pages.lead_creation_page.check_required_name_field()
        pages.lead_creation_page.check_required_phone_field()
        pages.lead_creation_page.check_required_caller_field()
        pages.lead_creation_page.check_required_notes_field()

    def test_wrong_phone_number(self, page: Page):
        """Test wrong phone number"""
        pages = create_page_factory(page)
        pages.login_page.login()
        
        pages.lead_creation_page.navigate_to_create_lead_page()
        pages.lead_creation_page.create_lead_with_assignee_to_caller(
            phone='1234567890',
            name='Test User',
            caller='Nikhil',
            notes='Test notes',
            use_typing=True
        )

        pages.lead_creation_page.submit_button.click()

        pages.lead_creation_page.check_wrong_phone_number()

    def test_long_phone_number(self, page: Page):
        """Test long phone number"""
        pages = create_page_factory(page)
        pages.login_page.login()
        
        pages.lead_creation_page.navigate_to_create_lead_page()
        pages.lead_creation_page.create_lead_with_assignee_to_caller(
            phone='12345678901234567890',
            name='Test User',
            caller='Nikhil',
            notes='Test notes',
            use_typing=True
        )

        pages.lead_creation_page.submit_button.click()

        pages.lead_creation_page.check_long_phone_number()

    def test_short_phone_number(self, page: Page):
        """Test short phone number"""
        pages = create_page_factory(page)
        pages.login_page.login()
        
        pages.lead_creation_page.navigate_to_create_lead_page()
        pages.lead_creation_page.create_lead_with_assignee_to_caller(
            phone='123456789',
            name='Test User',
            caller='Nikhil',
            notes='Test notes',
            use_typing=True
        )

        pages.lead_creation_page.submit_button.click()

        pages.lead_creation_page.check_short_phone_number()

    def test_invalid_phone_number(self, page: Page):
        """Test invalid phone number"""
        pages = create_page_factory(page)
        pages.login_page.login()
        
        pages.lead_creation_page.navigate_to_create_lead_page()
        pages.lead_creation_page.create_lead_with_assignee_to_caller(
            phone='invalid123',
            name='Test User',
            caller='Nikhil',
            notes='Test notes',
            use_typing=True
        )

        pages.lead_creation_page.submit_button.click()

        pages.lead_creation_page.check_invalid_phone_number()

    def test_check_required_number_field(self, page: Page):
        """Test required number field"""
        pages = create_page_factory(page)
        pages.login_page.login()
        
        pages.lead_creation_page.navigate_to_create_lead_page()
        pages.lead_creation_page.create_lead_with_assignee_to_caller(
            phone='',
            name='Test User',
            caller='Nikhil',
            notes='Test notes',
            use_typing=True
        )

        pages.lead_creation_page.submit_button.click()

        pages.lead_creation_page.check_required_number_field()

    def test_check_required_name_field(self, page: Page):
        """Test required name field"""
        pages = create_page_factory(page)
        pages.login_page.login()
        
        pages.lead_creation_page.navigate_to_create_lead_page()
        pages.lead_creation_page.create_lead_with_assignee_to_caller(
            phone='+916204843730',
            name='',
            caller='Nikhil',
            notes='Test notes',
            use_typing=True
        )

        pages.lead_creation_page.submit_button.click()

        pages.lead_creation_page.check_required_name_field()

    def test_check_required_caller_field(self, page: Page):
        """Test required caller field"""
        pages = create_page_factory(page)
        pages.login_page.login()
        
        pages.lead_creation_page.navigate_to_create_lead_page()
        pages.lead_creation_page.create_lead_with_assignee_to_caller(
            phone='+916204843730',
            name='Test User',
            caller='',
            notes='Test notes',
            use_typing=True
        )

        pages.lead_creation_page.submit_button.click()

        pages.lead_creation_page.check_required_caller_field()

    def test_check_required_notes_field(self, page: Page):
        """Test required notes field"""
        pages = create_page_factory(page)
        pages.login_page.login()
        
        pages.lead_creation_page.navigate_to_create_lead_page()
        pages.lead_creation_page.create_lead_with_assignee_to_caller(
            phone='+916204843730',
            name='Test User',
            caller='Nikhil',
            notes='',
            use_typing=True
        )

        pages.lead_creation_page.submit_button.click()

        pages.lead_creation_page.check_required_notes_field()

    def test_check_required_assignee_to_caller_field(self, page: Page):
        """Test required assignee to caller field"""
        pages = create_page_factory(page)
        pages.login_page.login()
        
        pages.lead_creation_page.navigate_to_create_lead_page()
        pages.lead_creation_page.create_lead_with_assignee_to_caller(
            phone='+916204843730',
            name='Test User',
            caller='',
            notes='Test notes',
            use_typing=True
        )

        pages.lead_creation_page.submit_button.click()

        pages.lead_creation_page.check_required_assignee_to_caller_field()

    def test_check_required_assignee_to_category_field(self, page: Page):
        """Test required assignee to category field"""
        pages = create_page_factory(page)
        pages.login_page.login()
        
        pages.lead_creation_page.navigate_to_create_lead_page()
        pages.lead_creation_page.create_lead_with_assignee_to_category(
            phone='+916204843730',
            name='Test User',
            category='',
            notes='Test notes',
            use_typing=True
        )

        pages.lead_creation_page.submit_button.click()

        pages.lead_creation_page.check_required_assignee_to_category_field()
 





