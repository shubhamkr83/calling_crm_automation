# 🚀 CRM Automation - Quick Reference

## 📋 Common Commands

### 🎯 Run All Tests with Full Reporting
```bash
# Windows (Recommended)
run_tests_with_reports.bat

# PowerShell
.\run_tests_with_reports.ps1

# Python
python generate_reports.py
```

### 🔥 Run Specific Test Categories
```bash
# Smoke Tests (Critical functionality)
.\run_tests_with_reports.ps1 -SmokeOnly
python generate_reports.py --markers smoke

# Regression Tests
.\run_tests_with_reports.ps1 -RegressionOnly
python generate_reports.py --markers regression

# Security Tests
.\run_tests_with_reports.ps1 -SecurityOnly
python generate_reports.py --markers security

# UI Tests
python generate_reports.py --markers ui

# Performance Tests
python generate_reports.py --markers performance
```

### 🎨 Manual Pytest Commands
```bash
# Basic HTML report
pytest --html=reports/report.html --self-contained-html

# With JSON output
pytest --html=reports/report.html --json-report --json-report-file=reports/report.json

# With coverage
pytest --html=reports/report.html --cov=tests --cov-report=html:reports/coverage

# Specific test file
pytest tests/test_login.py --html=reports/login_report.html

# Specific test method
pytest tests/test_login.py::TestLogin::test_successful_login_with_valid_credentials -v
```

## 📊 Generated Reports

### 📁 Report Locations
- **📈 Executive Summary**: `reports/summary.html`
- **📄 Detailed Report**: `reports/report.html`
- **🎨 Allure Interactive**: `reports/allure-report/index.html`
- **📊 Coverage Analysis**: `reports/coverage/index.html`
- **📋 JSON Data**: `reports/report.json`
- **📸 Screenshots**: `tests/screenshots/`

### 🌐 Open Reports Manually
```bash
# Windows
start reports\summary.html
start reports\report.html

# Open all reports folder
explorer reports
```

## 🏷️ Test Markers

### Available Markers
- `@pytest.mark.smoke` - Critical functionality tests
- `@pytest.mark.regression` - Regression testing
- `@pytest.mark.security` - Security-focused tests
- `@pytest.mark.ui` - User interface tests
- `@pytest.mark.performance` - Performance testing

### Filter by Markers
```bash
# Run only smoke tests
pytest -m smoke

# Run smoke OR regression tests
pytest -m "smoke or regression"

# Run smoke AND ui tests
pytest -m "smoke and ui"

# Exclude security tests
pytest -m "not security"
```

## 🛠️ Troubleshooting

### Common Issues

#### Dependencies Not Installed
```bash
pip install -r requirements.txt
```

#### Allure Reports Not Generated
```bash
# Install Allure CLI
npm install -g allure-commandline

# Or download from GitHub
# https://github.com/allure-framework/allure2/releases
```

#### Reports Not Opening
- Check browser pop-up settings
- Manually navigate to `reports/summary.html`
- Use `--no-browser` flag to skip auto-opening

#### Permission Issues
```bash
# Run as administrator (Windows)
# Or check file permissions
```

### Clean Up
```bash
# Remove generated reports
Remove-Item -Recurse -Force reports -ErrorAction SilentlyContinue

# Remove cache files
Remove-Item -Recurse -Force .pytest_cache -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force __pycache__ -ErrorAction SilentlyContinue
```

## 📖 Documentation

- **📋 README.md** - Project overview and setup
- **📊 REPORTING_GUIDE.md** - Comprehensive reporting guide
- **📝 CHANGELOG.md** - What's new and enhanced
- **⚙️ pytest.ini** - Configuration settings

## 🎯 Quick Tips

1. **Always run from project root** - Ensure you're in the CRM_Automation folder
2. **Check requirements** - Make sure all dependencies are installed
3. **Use markers** - Organize tests with appropriate markers
4. **Review reports** - Check multiple report formats for different insights
5. **Customize styling** - Modify `reports/custom_style.css` for branding

---

**💡 Pro Tip**: Bookmark `reports/summary.html` for quick access to your latest test results!
