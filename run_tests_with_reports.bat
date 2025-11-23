@echo off
echo ========================================
echo CRM Automation - Enhanced Test Reports
echo ========================================
echo.

REM Install/Update dependencies
echo Installing required packages...
pip install -r requirements.txt

echo.
echo ========================================
echo Running Tests and Generating Reports...
echo ========================================
echo.

REM Run the report generator
python generate_reports.py %*

echo.
echo ========================================
echo Report Generation Complete!
echo ========================================
echo.
echo Reports are available in the 'reports' folder:
echo - summary.html (Overview Dashboard)
echo - report.html (Detailed HTML Report)
echo - allure-report/index.html (Allure Report)
echo - coverage/index.html (Code Coverage)
echo.
pause
