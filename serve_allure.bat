@echo off
echo Starting Allure Report Server...
echo.
echo This will serve your existing Allure test results in an interactive web interface.
echo Press Ctrl+C to stop the server when you're done viewing the report.
echo.
python generate_reports.py --allure-only
pause
