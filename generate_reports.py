#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Enhanced Test Report Generator for CRM Automation
Generates multiple types of detailed test reports including HTML, JSON, and Allure reports
"""

import os
import sys
import subprocess
import json
import webbrowser
from datetime import datetime
from pathlib import Path

# Set UTF-8 encoding for Windows console
if sys.platform == "win32":
    import codecs
    try:
        sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
        sys.stderr = codecs.getwriter("utf-8")(sys.stderr.detach())
    except (AttributeError, OSError):
        pass  # Ignore encoding issues in different environments


class ReportGenerator:
    """Generate comprehensive test reports with multiple formats"""
    
    # Constants
    DEFAULT_TEST_PATH = "tests/"
    
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.reports_dir = self.project_root / "reports"
        self.ensure_directories()
    
    def ensure_directories(self):
        """Create necessary directories for reports"""
        directories = [
            self.reports_dir,
            self.reports_dir / "allure-results",
            self.reports_dir / "allure-report",
            self.reports_dir / "coverage",
            self.reports_dir / "screenshots"
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
    
    def run_tests_with_reports(self, test_path=None, markers=None):
        """Run tests and generate all reports"""
        if test_path is None:
            test_path = self.DEFAULT_TEST_PATH
            
        print("[START] Starting CRM Automation Test Execution...")
        print("=" * 60)
        
        # Build pytest command
        cmd = [
            sys.executable, "-m", "pytest",
            test_path,
            "--html=reports/report.html",
            "--self-contained-html",
            "--json-report",
            "--json-report-file=reports/report.json",
            "--alluredir=reports/allure-results",
            "--cov=tests",
            "--cov-report=html:reports/coverage",
            "--cov-report=term-missing",
            "--tb=short",
            "-v",
            "--durations=10"
        ]
        
        # Add marker filtering if specified
        if markers:
            cmd.extend(["-m", markers])
        
        # Run tests
        print(f"[CMD] Running command: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        # Display test results
        print("\n[RESULTS] Test Execution Results:")
        print("-" * 40)
        print(result.stdout)
        
        if result.stderr:
            print("[WARNINGS] Warnings/Errors:")
            print(result.stderr)
        
        return result.returncode == 0
    
    def generate_allure_report(self, serve=False):
        """Generate Allure HTML report or serve it directly"""
        print("\n[ALLURE] Generating Allure Report...")
        
        try:
            # Try different allure command paths for Windows compatibility
            allure_commands = [
                "allure",  # Standard path
                "C:\\Users\\HP\\AppData\\Roaming\\npm\\allure.cmd",  # npm global install path
                "allure.cmd"  # Alternative
            ]
            
            allure_cmd = None
            for cmd in allure_commands:
                try:
                    subprocess.run([cmd, "--version"], 
                                 capture_output=True, check=True)
                    allure_cmd = cmd
                    break
                except (subprocess.CalledProcessError, FileNotFoundError):
                    continue
            
            if not allure_cmd:
                raise FileNotFoundError("Allure command not found")
            
            if serve:
                # Serve Allure report directly (recommended for viewing)
                print("[ALLURE] Starting Allure server...")
                print("[INFO] This will open a local server to view the report properly")
                print("[INFO] Press Ctrl+C to stop the server when done")
                
                cmd = [allure_cmd, "serve", str(self.reports_dir / "allure-results")]
                subprocess.run(cmd)
                return True
            else:
                # Generate static Allure report
                cmd = [
                    allure_cmd, "generate", 
                    str(self.reports_dir / "allure-results"),
                    "-o", str(self.reports_dir / "allure-report"),
                    "--clean"
                ]
                
                result = subprocess.run(cmd, capture_output=True, text=True)
                
                if result.returncode == 0:
                    print("[SUCCESS] Allure report generated successfully!")
                    print("[NOTE] For best viewing experience, use 'allure serve' command")
                    print(f"[CMD] Run: {allure_cmd} serve {self.reports_dir / 'allure-results'}")
                    return True
                else:
                    print(f"[ERROR] Failed to generate Allure report: {result.stderr}")
                    return False
                
        except subprocess.CalledProcessError:
            print("[WARNING] Allure CLI not found. Install it with:")
            print("   npm install -g allure-commandline")
            print("   or download from: https://github.com/allure-framework/allure2/releases")
            return False
        except FileNotFoundError:
            print("[WARNING] Allure CLI not found in PATH")
            return False
    
    def generate_summary_report(self):
        """Generate a comprehensive summary report"""
        print("\n[SUMMARY] Generating Summary Report...")
        
        try:
            # Read JSON report
            json_report_path = self.reports_dir / "report.json"
            if not json_report_path.exists():
                print("[ERROR] JSON report not found")
                return False
            
            with open(json_report_path, 'r') as f:
                data = json.load(f)
            
            # Generate summary HTML
            summary_html = self.create_summary_html(data)
            
            # Write summary report
            summary_path = self.reports_dir / "summary.html"
            with open(summary_path, 'w', encoding='utf-8') as f:
                f.write(summary_html)
            
            print("[SUCCESS] Summary report generated successfully!")
            return True
            
        except Exception as e:
            print(f"[ERROR] Failed to generate summary report: {e}")
            return False
    
    def create_summary_html(self, test_data):
        """Create an enhanced summary HTML report"""
        summary = test_data.get('summary', {})
        
        # Calculate percentages
        total = summary.get('total', 0)
        passed = summary.get('passed', 0)
        failed = summary.get('failed', 0)
        skipped = summary.get('skipped', 0)
        
        pass_rate = (passed / total * 100) if total > 0 else 0
        
        html_content = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>CRM Automation Test Summary</title>
            <link rel="stylesheet" href="custom_style.css">
            <style>
                .dashboard {{
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                    gap: 20px;
                    margin: 20px 0;
                }}
                .card {{
                    background: white;
                    border-radius: 10px;
                    padding: 20px;
                    box-shadow: 0 5px 15px rgba(0,0,0,0.1);
                }}
                .metric {{
                    text-align: center;
                    margin: 10px 0;
                }}
                .metric-value {{
                    font-size: 2.5em;
                    font-weight: bold;
                    color: #2c3e50;
                }}
                .metric-label {{
                    color: #7f8c8d;
                    font-size: 1.1em;
                }}
                .pass-rate {{
                    background: linear-gradient(135deg, #27ae60, #2ecc71);
                    color: white;
                    padding: 15px;
                    border-radius: 10px;
                    text-align: center;
                    margin: 20px 0;
                }}
                .chart-container {{
                    position: relative;
                    height: 200px;
                    margin: 20px 0;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>🎯 CRM Automation Test Summary</h1>
                
                <div class="pass-rate">
                    <h2>Overall Pass Rate: {pass_rate:.1f}%</h2>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: {pass_rate}%"></div>
                    </div>
                </div>
                
                <div class="dashboard">
                    <div class="card">
                        <div class="metric">
                            <div class="metric-value passed">{passed}</div>
                            <div class="metric-label">Tests Passed</div>
                        </div>
                    </div>
                    
                    <div class="card">
                        <div class="metric">
                            <div class="metric-value failed">{failed}</div>
                            <div class="metric-label">Tests Failed</div>
                        </div>
                    </div>
                    
                    <div class="card">
                        <div class="metric">
                            <div class="metric-value skipped">{skipped}</div>
                            <div class="metric-label">Tests Skipped</div>
                        </div>
                    </div>
                    
                    <div class="card">
                        <div class="metric">
                            <div class="metric-value">{total}</div>
                            <div class="metric-label">Total Tests</div>
                        </div>
                    </div>
                </div>
                
                <div class="card">
                    <h3>📊 Test Execution Details</h3>
                    <ul>
                        <li><strong>Execution Time:</strong> {test_data.get('duration', 'N/A')} seconds</li>
                        <li><strong>Environment:</strong> {test_data.get('environment', {}).get('Python', 'N/A')}</li>
                        <li><strong>Platform:</strong> {test_data.get('environment', {}).get('Platform', 'N/A')}</li>
                        <li><strong>Generated:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</li>
                    </ul>
                </div>
                
                <div class="card">
                    <h3>📋 Quick Actions</h3>
                    <p>
                        <a href="report.html" class="btn">📄 View Detailed HTML Report</a> |
                        <a href="allure-report/index.html" class="btn">🎨 View Allure Report</a> |
                        <a href="coverage/index.html" class="btn">📈 View Coverage Report</a>
                    </p>
                </div>
            </div>
            
            <script>
                // Add some interactivity
                document.addEventListener('DOMContentLoaded', function() {{
                    const cards = document.querySelectorAll('.card');
                    cards.forEach(card => {{
                        card.classList.add('fade-in');
                    }});
                }});
            </script>
        </body>
        </html>
        """
        
        return html_content
    
    def open_reports(self):
        """Open generated reports in browser"""
        print("\n[BROWSER] Opening Reports...")
        
        reports_to_open = [
            ("Summary Report", self.reports_dir / "summary.html"),
            ("Detailed HTML Report", self.reports_dir / "report.html"),
            ("Allure Report", self.reports_dir / "allure-report" / "index.html"),
            ("Coverage Report", self.reports_dir / "coverage" / "index.html")
        ]
        
        for name, path in reports_to_open:
            if path.exists():
                print(f"[OPEN] Opening {name}...")
                webbrowser.open(f"file://{path.absolute()}")
            else:
                print(f"[MISSING] {name} not found at {path}")
    
    def serve_allure_report(self):
        """Serve Allure report using built-in server (recommended)"""
        print("[*] CRM Automation - Serve Allure Report")
        print("=" * 60)
        
        # Check if allure-results exist
        if not (self.reports_dir / "allure-results").exists() or not list((self.reports_dir / "allure-results").glob("*.json")):
            print("[ERROR] No Allure results found. Run tests first to generate results.")
            print("[CMD] Run: python generate_reports.py")
            return False
        
        # Serve the report
        return self.generate_allure_report(serve=True)
    
    def run_full_report_generation(self, test_path=None, markers=None, open_browser=True, serve_allure=False):
        """Run complete test and report generation workflow"""
        if test_path is None:
            test_path = self.DEFAULT_TEST_PATH
            
        print("[*] CRM Automation - Enhanced Test Report Generation")
        print("=" * 60)
        
        # Step 1: Run tests
        success = self.run_tests_with_reports(test_path, markers)
        
        # Step 2: Generate or serve Allure report
        if serve_allure:
            print("\n[INFO] Starting Allure server for interactive viewing...")
            self.generate_allure_report(serve=True)
        else:
            self.generate_allure_report()
        
        # Step 3: Generate summary report
        self.generate_summary_report()
        
        # Step 4: Open reports (only if not serving)
        if open_browser and not serve_allure:
            self.open_reports()
        
        print("\n" + "=" * 60)
        if success:
            print("[SUCCESS] Test execution and report generation completed successfully!")
        else:
            print("[WARNING] Test execution completed with some failures. Check reports for details.")
        
        if not serve_allure:
            print(f"\n[FOLDER] All reports saved in: {self.reports_dir.absolute()}")
            print("[TIP] For better Allure viewing, use: python generate_reports.py --serve-allure")
        
        return success


def main():
    """Main function to run the report generator"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Generate enhanced test reports for CRM Automation")
    parser.add_argument("--path", default=ReportGenerator.DEFAULT_TEST_PATH, help="Test path to run")
    parser.add_argument("--markers", help="Pytest markers to filter tests (e.g., 'smoke', 'regression')")
    parser.add_argument("--no-browser", action="store_true", help="Don't open browser automatically")
    parser.add_argument("--serve-allure", action="store_true", help="Serve Allure report using built-in server (recommended)")
    parser.add_argument("--allure-only", action="store_true", help="Only serve existing Allure report (don't run tests)")
    
    args = parser.parse_args()
    
    generator = ReportGenerator()
    
    if args.allure_only:
        # Just serve existing Allure results
        generator.serve_allure_report()
    else:
        # Run full workflow
        generator.run_full_report_generation(
            test_path=args.path,
            markers=args.markers,
            open_browser=not args.no_browser,
            serve_allure=args.serve_allure
        )


if __name__ == "__main__":
    main()
