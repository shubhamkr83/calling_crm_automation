import pytest
import os
import time
from datetime import datetime
from playwright.sync_api import Page, BrowserContext
from pathlib import Path


@pytest.fixture(autouse=True)
def setup_test_environment():
    """Setup that runs before each test"""
    # Create necessary directories
    os.makedirs("tests/screenshots", exist_ok=True)
    os.makedirs("tests/downloads", exist_ok=True)
    os.makedirs("reports", exist_ok=True)


@pytest.fixture
def browser_context_args(browser_context_args):
    """Configure browser context arguments"""
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 720},
        "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    """Configure browser launch arguments"""
    return {
        **browser_type_launch_args,
        "headless": False,
        "slow_mo": 1000
    }


def pytest_html_report_title(report):
    """Customize HTML report title"""
    report.title = "CRM Automation Test Report - Enhanced Edition"


def pytest_configure(config):
    """Configure pytest with custom metadata"""
    config._metadata = {
        "Project": "CRM Automation Testing",
        "Test Environment": "Development", 
        "Browser": "Chromium",
        "Platform": "Windows",
        "Python Version": "3.x",
        "Playwright Version": "1.40.0",
        "Test Framework": "Pytest + Playwright",
        "Report Generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Enhanced Features": "✓ Custom Styling, ✓ Screenshots, ✓ Performance Metrics"
    }
