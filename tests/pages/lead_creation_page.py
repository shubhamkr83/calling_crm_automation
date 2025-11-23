"""
Lead Creation Page Object Model
Contains all locators and methods related to the lead creation page
"""

from playwright.sync_api import Page, expect
from .base_page import BasePage


class LeadCreationPage(BasePage):
    """Lead creation page object containing locators and methods"""
    
    def __init__(self, page: Page):
        super().__init__(page)

    MY_CREATED_LEADS_URL = "https://crm.navofashion.in/crm/buyers/myleads"
    
    # ==================== LOCATORS ====================
    @property
    def create_lead_link(self):
        return self.page.locator('//a[@href="createlead"]')
    
    @property
    def page_title(self):
        return self.page.locator("//h1[normalize-space()='Create Lead']")
    
    @property
    def phone_input(self):
        return self.page.locator("//input[@placeholder='Enter phone number']")
    
    @property
    def name_input(self):
        return self.page.locator("//input[@placeholder='Enter name']")
    
    @property
    def assignee_to_caller(self):
        return self.page.locator('//select[@name="assign_to_caller"]')

    @property
    def assignee_to_category(self):
        return self.page.locator('//select[@name="assign_to_category"]')
    
    @property
    def notes_textarea(self):
        return self.page.locator("//textarea[@placeholder='Enter notes...']")
    
    @property
    def create_lead_button(self):
        return self.page.locator("//button[normalize-space()='Create Lead']")

    @property
    def required_phone_field(self):
        return self.page.locator('//p[normalize-space()="Phone number is required"]')

    @property
    def required_name_field(self):
        return self.page.locator('//p[normalize-space()="Name is required"]')

    @property
    def required_caller_field(self):
        return self.page.locator('(//p[@class="text-red-500 text-sm mt-1"][contains(text(),"Please select either Assign To Caller or Assign To")])[1]')

    @property
    def required_notes_field(self):
        return self.page.locator('//p[normalize-space()="Please enter notes"]')

    @property
    def wrong_phone_number(self):
        return self.page.locator('//p[@class="text-red-500 text-sm mt-1"]')
    
    @property
    def my_created_leads_assignee(self):
        return self.page.locator("//span[@class='text-slate-600']")

    @property
    def my_created_leads_phone_number(self):
        return self.page.locator("//h3[normalize-space()='+916204843730']")

    @property
    def my_created_leads_notes(self):
        return self.page.locator("//p[@class='text-sm text-slate-600 mt-1 leading-relaxed']")

    @property
    def my_created_leads_status(self):
        return self.page.locator("//span[@class='text-sm text-slate-600 font-medium truncate']")

    @property
    def my_created_leads_sources(self):
        return self.page.locator("(//span[@class='mr-1'])[1]")


    
    # ==================== NAVIGATION METHODS ====================
    def navigate_to_create_lead_page(self):
        
        """Navigate to the create lead page"""
        self.create_lead_link.click()
        self.page.wait_for_load_state("networkidle")
        expect(self.page_title).to_be_visible()
        return self
    
    # ==================== FORM FILLING METHODS ====================
    def fill_phone_number(self, phone: str):
        """Fill the phone number field"""
        self.phone_input.fill("")  # Clear first
        self.phone_input.fill(phone)
        return self
    
    def type_phone_number(self, phone: str):
        """Type phone number (for fields that need typing simulation)"""
        self.phone_input.fill("")  # Clear first
        self.page.type('//input[@placeholder="Enter phone number"]', phone)
        return self
    
    def fill_name(self, name: str):
        """Fill the name field"""
        self.name_input.fill("")  # Clear first
        self.name_input.fill(name)
        return self
    
    def type_name(self, name: str):
        """Type name (for fields that need typing simulation)"""
        self.name_input.fill("")  # Clear first
        self.page.type("//input[@placeholder='Enter name']", name)
        return self
    
    def select_assignee_to_caller(self, caller_name: str):
        """Select a caller from the dropdown"""
        self.assignee_to_caller.select_option(label=caller_name)
        return self
    
    def select_assignee_to_category(self, category_name: str):
        """Select a category from the dropdown"""
        self.assignee_to_category.select_option(label=category_name)
        return self
    
    def fill_notes(self, notes: str):
        """Fill the notes textarea"""
        self.notes_textarea.fill(notes)
        return self
    
    def type_notes(self, notes: str):
        """Type notes (for fields that need typing simulation)"""
        self.page.type("//textarea[@placeholder='Enter notes...']", notes)
        return self
    
    def click_create_lead_button(self):
        """Click the create lead button"""
        self.create_lead_button.click()
        self.page.wait_for_load_state("networkidle")
        return self
    
    # ==================== COMPLETE FORM METHODS ====================
    def fill_lead_form_with_assignee_to_caller(self, phone: str, name: str, caller: str, notes: str):
        """Fill the complete lead form using fill method"""
        self.fill_phone_number(phone)
        self.fill_name(name)
        self.select_assignee_to_caller(caller)
        self.fill_notes(notes)
        return self
    
    def type_lead_form_with_assignee_to_caller(self, phone: str, name: str, caller: str, notes: str):
        """Fill the complete lead form using type method"""
        self.type_phone_number(phone)
        self.type_name(name)
        self.select_assignee_to_caller(caller)
        self.type_notes(notes)
        return self

    def fill_lead_form_with_assignee_to_category(self, phone: str, name: str, category: str, notes: str):
        """Fill the complete lead form using fill method"""
        self.fill_phone_number(phone)
        self.fill_name(name)
        self.select_assignee_to_category(category)
        self.fill_notes(notes)
        return self
    
    def type_lead_form_with_assignee_to_category(self, phone: str, name: str, category: str, notes: str):
        """Fill the complete lead form using type method"""
        self.type_phone_number(phone)
        self.type_name(name)
        self.select_assignee_to_category(category)
        self.type_notes(notes)
        return self
    
    def create_lead_with_assignee_to_caller(self, phone: str, name: str, caller: str, notes: str, use_typing: bool = True):
        """Complete lead creation process"""
        self.navigate_to_create_lead_page()
        
        if use_typing:
            self.type_lead_form_with_assignee_to_caller(phone, name, caller, notes)
        else:
            self.fill_lead_form_with_assignee_to_caller(phone, name, caller, notes)
        
        self.click_create_lead_button()
        return self
    
    def create_lead_with_defaults(self, phone: str = "+916204843730", name: str = "Test User", 
                                 caller: str = "Nikhil", notes: str = "Test notes"):
        """Create a lead with default values"""
        return self.create_lead_with_assignee_to_caller(phone, name, caller, notes)

    def create_lead_with_assignee_to_category(self, phone: str, name: str, category: str, notes: str, use_typing: bool = True):
        """Complete lead creation process"""
        self.navigate_to_create_lead_page()
        
        if use_typing:
            self.type_lead_form_with_assignee_to_category(phone, name, category, notes)
        else:
            self.fill_lead_form_with_assignee_to_category(phone, name, category, notes)
        
        self.click_create_lead_button()
        return self
    
    # ==================== VERIFICATION METHODS ====================

    
    def verify_create_lead_page_title(self):
        """Verify the create lead page title"""
        expect(self.page_title).to_be_visible()
        return self
    

    def verify_form_elements(self):
        """Verify all form elements are present"""
        expect(self.phone_input).to_be_visible()
        expect(self.name_input).to_be_visible()
        expect(self.assignee_to_caller).to_be_visible()
        expect(self.assignee_to_category).to_be_visible()
        expect(self.notes_textarea).to_be_visible()
        expect(self.create_lead_button).to_be_visible()
        return self
    
    def clear_all_fields(self):
        """Clear all form fields"""
        self.phone_input.fill("")
        self.name_input.fill("")
        self.assignee_to_caller.select_option(label="")
        self.assignee_to_category.select_option(label="")
        self.notes_textarea.fill("")
        return self


    def get_phone_number(self):
        """Get the phone number text content"""
        return self.my_created_leads_phone_number.text_content()

    def check_phone_number(self, expected_phone):
        """Check if the phone number matches expected value"""
        actual_phone = self.get_phone_number()
        assert expected_phone in actual_phone, f"Expected '{expected_phone}' to be in '{actual_phone}'"
        return self
    
    def get_assinee_name(self):
        """Get the name text content"""
        return self.my_created_leads_assignee.text_content()

    def check_assinee_name(self, expected_name):
        """Check if the name matches expected value"""
        actual_name = self.get_assinee_name()
        assert expected_name in actual_name, f"Expected '{expected_name}' to be in '{actual_name}'"
        return self

    def get_assignee(self):
        """Get the assignee text content"""
        return self.my_created_leads_assignee.text_content()

    def check_assignee(self, expected_assignee):
        """Check if the assignee matches expected value"""
        actual_assignee = self.get_assignee()
        assert expected_assignee in actual_assignee, f"Expected '{expected_assignee}' to be in '{actual_assignee}'"
        return self

    def check_required_name_field(self):
        """Check if the name field is blank"""
        expect(self.required_name_field).to_be_visible()
        return self

    def check_required_phone_field(self):
        """Check if the phone field is blank"""
        expect(self.required_phone_field).to_be_visible()
        return self

    def check_required_caller_field(self):
        """Check if the caller field is blank"""
        expect(self.required_caller_field).to_be_visible()
        return self

    def check_required_notes_field(self):
        """Check if the notes field is blank"""
        expect(self.required_notes_field).to_be_visible()
        return self

    def get_wrong_phone_number(self):
        """Get the wrong phone number text content"""
        message = self.wrong_phone_number.text_content()
        return message
    
    def check_wrong_phone_number(self):
        """Check if the phone number is wrong"""
        actual_phone = self.get_wrong_phone_number()
        asspected_phone = "Phone number must be 10 digit including country code"
        assert actual_phone == asspected_phone, f"Expected wrong phone number to be '{asspected_phone}', but got '{actual_phone}'"
        return self

    # ==================== ADDITIONAL VALIDATION METHODS ====================
    
    @property
    def submit_button(self):
        """Alias for create_lead_button for backward compatibility"""
        return self.create_lead_button
    
    def navigate_to_created_leads(self):
        """Navigate to created leads page"""
        self.page.goto(self.MY_CREATED_LEADS_URL)
        self.page.wait_for_load_state("networkidle")
        return self
    
    def check_required_number_field(self):
        """Check if the phone number field is required"""
        expect(self.required_phone_field).to_be_visible()
        return self
    
    def check_long_phone_number(self):
        """Check if phone number is too long"""
        expect(self.wrong_phone_number).to_be_visible()
        return self
    
    def check_short_phone_number(self):
        """Check if phone number is too short"""
        expect(self.wrong_phone_number).to_be_visible()
        return self
    
    def check_invalid_phone_number(self):
        """Check if phone number is invalid"""
        expect(self.wrong_phone_number).to_be_visible()
        return self
    
    def check_required_assignee_to_caller_field(self):
        """Check if assignee to caller field is required"""
        expect(self.required_caller_field).to_be_visible()
        return self
    
    def check_required_assignee_to_category_field(self):
        """Check if assignee to category field is required"""
        expect(self.required_caller_field).to_be_visible()
        return self