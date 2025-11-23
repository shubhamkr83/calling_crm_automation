# CRM Automation - Enhanced Test Report Generator
# PowerShell script for advanced test execution and reporting

param(
    [string]$TestPath = "tests",
    [string]$Markers = "",
    [switch]$NoBrowser,
    [switch]$SmokeOnly,
    [switch]$RegressionOnly,
    [switch]$SecurityOnly,
    [switch]$Help
)

function Show-Help {
    Write-Host "CRM Automation Test Report Generator" -ForegroundColor Green
    Write-Host "====================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Usage: .\run_tests_with_reports.ps1 [OPTIONS]" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Options:" -ForegroundColor Cyan
    Write-Host "  -TestPath <path>    Specify test path (default: tests/)" -ForegroundColor White
    Write-Host "  -Markers <markers>  Filter tests by markers" -ForegroundColor White
    Write-Host "  -SmokeOnly          Run only smoke tests" -ForegroundColor White
    Write-Host "  -RegressionOnly     Run only regression tests" -ForegroundColor White
    Write-Host "  -SecurityOnly       Run only security tests" -ForegroundColor White
    Write-Host "  -NoBrowser          Don't open browser automatically" -ForegroundColor White
    Write-Host "  -Help               Show this help message" -ForegroundColor White
    Write-Host ""
    Write-Host "Examples:" -ForegroundColor Cyan
    Write-Host "  .\run_tests_with_reports.ps1                    # Run all tests" -ForegroundColor Gray
    Write-Host "  .\run_tests_with_reports.ps1 -SmokeOnly         # Run smoke tests only" -ForegroundColor Gray
    Write-Host "  .\run_tests_with_reports.ps1 -Markers 'ui'      # Run UI tests only" -ForegroundColor Gray
    Write-Host "  .\run_tests_with_reports.ps1 -NoBrowser         # Run without opening browser" -ForegroundColor Gray
}

function Write-Banner {
    param([string]$Message)
    Write-Host ""
    Write-Host "=" * 60 -ForegroundColor Green
    Write-Host $Message -ForegroundColor Yellow
    Write-Host "=" * 60 -ForegroundColor Green
    Write-Host ""
}

function Write-Step {
    param([string]$Message)
    Write-Host "🔄 $Message" -ForegroundColor Cyan
}

function Write-Success {
    param([string]$Message)
    Write-Host "✅ $Message" -ForegroundColor Green
}

function Write-Warning {
    param([string]$Message)
    Write-Host "⚠️  $Message" -ForegroundColor Yellow
}

function Write-Error {
    param([string]$Message)
    Write-Host "❌ $Message" -ForegroundColor Red
}

# Show help if requested
if ($Help) {
    Show-Help
    exit 0
}

# Set markers based on switches
if ($SmokeOnly) { $Markers = "smoke" }
elseif ($RegressionOnly) { $Markers = "regression" }
elseif ($SecurityOnly) { $Markers = "security" }

Write-Banner "CRM Automation - Enhanced Test Reports"

# Check Python installation
Write-Step "Checking Python installation..."
try {
    $pythonVersion = python --version 2>&1
    Write-Success "Python found: $pythonVersion"
} catch {
    Write-Error "Python not found. Please install Python and add it to PATH."
    exit 1
}

# Install/Update dependencies
Write-Step "Installing/Updating dependencies..."
try {
    pip install -r requirements.txt --quiet
    Write-Success "Dependencies installed successfully"
} catch {
    Write-Warning "Some dependencies may not have installed correctly"
}

# Build command arguments
$args = @("generate_reports.py", "--path", $TestPath)

if ($Markers) {
    $args += "--markers"
    $args += $Markers
}

if ($NoBrowser) {
    $args += "--no-browser"
}

# Run the report generator
Write-Banner "Running Tests and Generating Reports"
Write-Host "Command: python $($args -join ' ')" -ForegroundColor Gray
Write-Host ""

try {
    & python @args
    Write-Success "Report generation completed successfully!"
} catch {
    Write-Error "Report generation failed. Check the output above for details."
    exit 1
}

# Show report locations
Write-Banner "Reports Generated Successfully!"
Write-Host "📁 Reports are available in the 'reports' folder:" -ForegroundColor Cyan
Write-Host ""
Write-Host "  📊 summary.html           - Executive Dashboard" -ForegroundColor White
Write-Host "  📄 report.html            - Detailed HTML Report" -ForegroundColor White
Write-Host "  🎨 allure-report/         - Interactive Allure Report" -ForegroundColor White
Write-Host "  📈 coverage/              - Code Coverage Analysis" -ForegroundColor White
Write-Host "  📷 screenshots/           - Test Screenshots" -ForegroundColor White
Write-Host ""

# Show quick stats if JSON report exists
$jsonReportPath = "reports\report.json"
if (Test-Path $jsonReportPath) {
    try {
        $reportData = Get-Content $jsonReportPath | ConvertFrom-Json
        $summary = $reportData.summary
        
        Write-Host "📊 Quick Stats:" -ForegroundColor Cyan
        Write-Host "  Total Tests: $($summary.total)" -ForegroundColor White
        Write-Host "  Passed: $($summary.passed)" -ForegroundColor Green
        Write-Host "  Failed: $($summary.failed)" -ForegroundColor Red
        Write-Host "  Skipped: $($summary.skipped)" -ForegroundColor Yellow
        
        if ($summary.total -gt 0) {
            $passRate = [math]::Round(($summary.passed / $summary.total) * 100, 1)
            Write-Host "  Pass Rate: $passRate%" -ForegroundColor $(if ($passRate -ge 80) { "Green" } elseif ($passRate -ge 60) { "Yellow" } else { "Red" })
        }
    } catch {
        Write-Warning "Could not parse test results for quick stats"
    }
}

Write-Host ""
Write-Host "🎉 All done! Happy testing!" -ForegroundColor Green
