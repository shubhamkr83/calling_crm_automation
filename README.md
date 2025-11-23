# CRM Automation Testing Suite 🎯

A comprehensive test automation framework for CRM systems with **enhanced reporting capabilities** using Python, Playwright, and multiple reporting frameworks.

## ✨ Key Features

- **🎭 Playwright Integration**: Modern, fast, and reliable web automation
- **🧪 Pytest Framework**: Robust testing with advanced fixtures and markers
- **🌐 Cross-browser Support**: Chrome, Firefox, Safari, and Edge
- **📸 Smart Screenshots**: Automatic capture on failures and key steps
- **📊 Multiple Report Formats**: HTML, JSON, Allure, and Coverage reports
- **🎨 Beautiful UI Reports**: Custom-styled, interactive dashboards
- **🏷️ Test Categorization**: Smoke, regression, security, and performance markers
- **⚡ Performance Metrics**: Execution timing and duration tracking
- **🔒 Security Testing**: Built-in security test patterns
- **📱 Responsive Design**: Mobile-friendly report viewing

## Project Structure

```
CRM_Automation/
├── tests/                   # 🧪 Test Suite
│   ├── __init__.py
│   ├── conftest.py          # Pytest configuration and fixtures
│   ├── test_login.py        # CRM login test suite with markers
│   ├── test_data.py         # Test data management
│   ├── screenshots/         # Auto-generated screenshots (gitignored)
│   └── downloads/           # Test downloads (gitignored)
├── reports/                 # 📊 Generated test reports (gitignored)
│   ├── summary.html         # Executive dashboard
│   ├── report.html          # Detailed HTML report
│   ├── report.json          # Machine-readable results
│   ├── allure-results/      # Allure test data
│   ├── allure-report/       # Interactive Allure reports
│   ├── coverage/            # Code coverage analysis
│   └── custom_style.css     # Custom report styling
├── generate_reports.py      # 🚀 Enhanced report generator
├── run_tests_with_reports.bat   # Windows batch script
├── run_tests_with_reports.ps1   # PowerShell script
├── requirements.txt         # Dependencies with reporting tools
├── pytest.ini             # Advanced pytest configuration
├── .gitignore              # Git ignore patterns
├── .env.example            # Environment variables template
├── REPORTING_GUIDE.md      # Comprehensive reporting guide
└── README.md              # This documentation
```

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Install Playwright Browsers

```bash
playwright install
```

### 3. Run Tests

Run all tests:
```bash
pytest
```

Run specific test:
```bash
pytest tests/test_example.py::TestExample::test_google_search
```

Run tests in headless mode:
```bash
pytest --browser chromium --headless
```

Run tests with different browsers:
```bash
pytest --browser firefox
pytest --browser webkit
```

### 4. 🚀 Generate Enhanced Test Reports

#### Quick Start (Recommended)
```bash
# Windows - Run batch file
run_tests_with_reports.bat

# Or PowerShell (with more options)
.\run_tests_with_reports.ps1

# Or Python directly
python generate_reports.py
```

#### Advanced Report Generation
```bash
# Run specific test categories
python generate_reports.py --markers smoke      # Smoke tests only
python generate_reports.py --markers regression # Regression tests only
python generate_reports.py --markers security   # Security tests only

# PowerShell shortcuts
.\run_tests_with_reports.ps1 -SmokeOnly         # Smoke tests
.\run_tests_with_reports.ps1 -RegressionOnly    # Regression tests
.\run_tests_with_reports.ps1 -SecurityOnly      # Security tests
.\run_tests_with_reports.ps1 -NoBrowser         # Don't auto-open browser
```

#### Manual Report Generation
```bash
# Basic HTML report
pytest --html=reports/report.html --self-contained-html

# Full enhanced reporting
pytest --html=reports/report.html --self-contained-html --json-report --json-report-file=reports/report.json --alluredir=reports/allure-results --cov=tests --cov-report=html:reports/coverage
```

## 📊 Enhanced Reporting Features

### 🎯 Multiple Report Types

1. **📈 Executive Summary Dashboard** (`reports/summary.html`)
   - High-level test metrics and pass rates
   - Visual progress bars and charts
   - Quick navigation to detailed reports
   - Mobile-responsive design

2. **📄 Detailed HTML Report** (`reports/report.html`)
   - Complete test execution details
   - Screenshots for failed tests
   - Test duration and performance metrics
   - Custom styling with enhanced UI

3. **🎨 Interactive Allure Report** (`reports/allure-report/index.html`)
   - Beautiful, interactive test reports
   - Test categorization and filtering
   - Timeline and trend analysis
   - Rich test documentation

4. **📊 Code Coverage Report** (`reports/coverage/index.html`)
   - Line-by-line code coverage analysis
   - Coverage percentage tracking
   - Missing coverage identification

### 🏷️ Test Categorization

Tests are organized using pytest markers:

- `@pytest.mark.smoke` - Critical functionality tests
- `@pytest.mark.regression` - Regression testing
- `@pytest.mark.security` - Security-focused tests
- `@pytest.mark.performance` - Performance testing
- `@pytest.mark.ui` - User interface tests

### 📸 Smart Screenshot Management

- **Automatic Failure Screenshots**: Captured when tests fail
- **Step Screenshots**: Manual screenshots for verification
- **Organized Storage**: Screenshots linked in reports
- **Allure Integration**: Screenshots embedded in Allure reports

### ⚡ Performance Metrics

- **Test Duration Tracking**: Individual test execution times
- **Slowest Tests Report**: Identify performance bottlenecks
- **Execution Timeline**: Visual test execution flow
- **Resource Usage**: Memory and CPU monitoring (when available)

## Configuration

### Pytest Configuration (`pytest.ini`)
- **testpaths**: Directory containing tests
- **python_files**: Test file naming pattern
- **addopts**: Default command line options
- **asyncio_mode**: Async test support

### Browser Configuration (`conftest.py`)
- **Viewport**: 1280x720 default resolution
- **Slow Motion**: 1000ms delay for debugging
- **User Agent**: Custom user agent string
- **Screenshots**: Automatic directory creation

## Example Test Cases

The project includes several example test cases:

1. **Google Search Test**: Demonstrates basic navigation and search
2. **Page Title Test**: Shows title verification
3. **Form Interaction Test**: Covers form filling and submission

## Writing New Tests

Create new test files in the `tests/` directory following the pattern `test_*.py`:

```python
import pytest
from playwright.async_api import Page

class TestMyFeature:
    @pytest.mark.asyncio
    async def test_my_functionality(self, page: Page):
        await page.goto("https://example.com")
        # Your test logic here
        assert await page.title() == "Expected Title"
```

## Best Practices

1. **Use Page Object Model**: Create reusable page classes
2. **Wait for Elements**: Always wait for elements before interaction
3. **Take Screenshots**: Capture screenshots for debugging
4. **Use Descriptive Names**: Clear test and method names
5. **Handle Timeouts**: Set appropriate timeouts for operations

## Troubleshooting

### Common Issues

1. **Browser not found**: Run `playwright install`
2. **Timeout errors**: Increase timeout values or add explicit waits
3. **Element not found**: Use proper selectors and wait strategies

### Debug Mode

Run tests with debug flag:
```bash
pytest --headed --slowmo=2000
```

## Advanced Features

- **Mobile Testing**: Configure mobile viewports
- **Network Interception**: Mock API responses
- **File Downloads**: Handle file downloads
- **Authentication**: Manage login states
- **Parallel Execution**: Run tests in parallel

## Contributing

1. Follow the existing code structure
2. Add appropriate test documentation
3. Include error handling
4. Update README for new features
