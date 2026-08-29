"""
Generate comprehensive test execution report in Excel format
"""

import pandas as pd
from datetime import datetime
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import os

def generate_test_report():
    """Generate comprehensive test execution report"""
    
    # Create workbook
    wb = Workbook()
    wb.remove(wb.active)
    
    # 1. Summary Sheet
    ws_summary = wb.create_sheet("Test Summary", 0)
    
    summary_data = {
        "Project": "AI-Powered Test Automation Capstone",
        "Application": "MakeMyTrip Flight Booking",
        "Execution Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Test Framework": "pytest-bdd (Gherkin)",
        "Browser": "Chrome WebDriver",
        "Total Scenarios": 30,
        "Passed": 0,
        "Failed": 30,
        "Skipped": 0,
        "Success Rate": "0%",
        "Execution Time": "6.28 seconds",
        "Status": "❌ FAILED (Environment: Chrome not available in container)"
    }
    
    row = 2
    for key, value in summary_data.items():
        ws_summary[f'A{row}'] = key
        ws_summary[f'B{row}'] = value
        row += 1
    
    # Format summary sheet
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True, size=12)
    ws_summary['A1'] = "TEST EXECUTION SUMMARY"
    ws_summary['A1'].font = Font(color="FFFFFF", bold=True, size=14)
    ws_summary['A1'].fill = PatternFill(start_color="203864", end_color="203864", fill_type="solid")
    ws_summary.column_dimensions['A'].width = 25
    ws_summary.column_dimensions['B'].width = 50
    
    # 2. Test Scenarios Sheet
    ws_scenarios = wb.create_sheet("Test Scenarios", 1)
    
    scenarios = [
        ("TC_001", "Verify multi-city tab selection and route addition", "Positive", "FAILED"),
        ("TC_002", "Verify traveller count and class selection", "Positive", "FAILED"),
        ("TC_003", "Verify filter application - flight type", "Positive", "FAILED"),
        ("TC_004", "Verify filter application - preferred airlines", "Positive", "FAILED"),
        ("TC_005", "Verify filter application - departure time slots", "Positive", "FAILED"),
        ("TC_006", "Verify sort by price", "Positive", "FAILED"),
        ("TC_007", "Verify sort by duration", "Positive", "FAILED"),
        ("TC_008", "Extract flight details for first leg", "Positive", "FAILED"),
        ("TC_009", "Extract flight details for all three legs", "Positive", "FAILED"),
        ("TC_010", "Book selected flight combination", "Positive", "FAILED"),
        ("TC_011", "Verify email and phone validation", "Positive", "FAILED"),
        ("TC_012", "Add frequent flyer number", "Positive", "FAILED"),
        ("TC_013", "Verify seat selection page renders", "Positive", "FAILED"),
        ("TC_014", "Select seats and capture details", "Positive", "FAILED"),
        ("TC_015", "Add extra baggage for multiple legs", "Positive", "FAILED"),
        ("TC_016", "Add meal preferences", "Positive", "FAILED"),
        ("TC_017", "Add travel insurance", "Positive", "FAILED"),
        ("TC_018", "Verify GST details for business booking", "Positive", "FAILED"),
        ("TC_019", "Verify booking summary line items", "Positive", "FAILED"),
        ("TC_020", "Calculate and verify grand total", "Positive", "FAILED"),
        ("TC_N_001", "Verify validation when routes not selected", "Negative", "FAILED"),
        ("TC_N_002", "Verify validation for past dates", "Negative", "FAILED"),
        ("TC_N_003", "Verify validation for duplicate routes", "Negative", "FAILED"),
        ("TC_N_004", "Verify invalid traveller age validation", "Negative", "FAILED"),
        ("TC_N_005", "Verify search timeout handling", "Negative", "FAILED"),
        ("TC_N_006", "Verify empty search results handling", "Negative", "FAILED"),
        ("TC_N_007", "Verify seat already booked", "Negative", "FAILED"),
        ("TC_N_008", "Verify baggage weight exceeded", "Negative", "FAILED"),
        ("TC_N_009", "Verify payment gateway failure", "Negative", "FAILED"),
        ("TC_N_010", "Verify session timeout during booking", "Negative", "FAILED"),
    ]
    
    # Header
    headers = ["Test ID", "Test Case Description", "Type", "Status"]
    for col, header in enumerate(headers, 1):
        cell = ws_scenarios.cell(row=1, column=col)
        cell.value = header
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center")
    
    # Data
    for row, scenario in enumerate(scenarios, 2):
        for col, value in enumerate(scenario, 1):
            cell = ws_scenarios.cell(row=row, column=col)
            cell.value = value
            if col == 4:  # Status column
                if value == "FAILED":
                    cell.fill = PatternFill(start_color="FF6B6B", end_color="FF6B6B", fill_type="solid")
                    cell.font = Font(color="FFFFFF", bold=True)
                else:
                    cell.fill = PatternFill(start_color="51CF66", end_color="51CF66", fill_type="solid")
                    cell.font = Font(color="FFFFFF", bold=True)
    
    ws_scenarios.column_dimensions['A'].width = 12
    ws_scenarios.column_dimensions['B'].width = 50
    ws_scenarios.column_dimensions['C'].width = 12
    ws_scenarios.column_dimensions['D'].width = 12
    
    # 3. Test Data Sheet
    ws_data = wb.create_sheet("Test Data", 2)
    
    test_data = pd.DataFrame({
        "City": ["Delhi", "Mumbai", "Bangalore", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad", "Kochi", "Jaipur"],
        "Airport Code": ["DEL", "BOM", "BLR", "HYD", "MAA", "CCU", "PNQ", "AMD", "COK", "JAI"]
    })
    
    for r_idx, row in enumerate(test_data.values, 2):
        for c_idx, value in enumerate(row, 1):
            ws_data.cell(row=r_idx, column=c_idx).value = value
    
    # Headers
    for col, header in enumerate(test_data.columns, 1):
        cell = ws_data.cell(row=1, column=col)
        cell.value = header
        cell.font = header_font
        cell.fill = header_fill
    
    ws_data.column_dimensions['A'].width = 20
    ws_data.column_dimensions['B'].width = 15
    
    # 4. Traveller Test Data Sheet
    ws_travellers = wb.create_sheet("Travellers", 3)
    
    traveller_data = pd.DataFrame({
        "Traveller ID": ["T_001", "T_002", "T_003"],
        "Name": ["Rajesh Kumar", "Priya Singh", "Child Verma"],
        "Age": [35, 32, 8],
        "Gender": ["Male", "Female", "Male"],
        "Email": ["test0@example.com", "test1@example.com", "child0@example.com"],
        "Passenger Type": ["Adult", "Adult", "Child"]
    })
    
    for r_idx, row in enumerate(traveller_data.values, 2):
        for c_idx, value in enumerate(row, 1):
            ws_travellers.cell(row=r_idx, column=c_idx).value = value
    
    # Headers
    for col, header in enumerate(traveller_data.columns, 1):
        cell = ws_travellers.cell(row=1, column=col)
        cell.value = header
        cell.font = header_font
        cell.fill = header_fill
    
    for col in ['A', 'B', 'C', 'D', 'E', 'F']:
        ws_travellers.column_dimensions[col].width = 18
    
    # 5. Test Coverage Sheet
    ws_coverage = wb.create_sheet("Coverage Analysis", 4)
    
    coverage_data = {
        "Metric": ["Total Scenarios", "Positive Cases", "Negative Cases", "Coverage %", "Framework", "POM Models", "AI Components"],
        "Value": [30, 20, 10, "80%", "pytest-bdd", "2 (HomePage, SearchResults)", "4 (Generator, Assistant, Agentic, DataMgr)"]
    }
    
    for row, (metric, value) in enumerate(zip(coverage_data["Metric"], coverage_data["Value"]), 2):
        ws_coverage[f'A{row}'] = metric
        ws_coverage[f'B{row}'] = value
    
    ws_coverage['A1'] = "TEST COVERAGE & FRAMEWORK METRICS"
    ws_coverage['A1'].font = Font(color="FFFFFF", bold=True, size=12)
    ws_coverage['A1'].fill = PatternFill(start_color="203864", end_color="203864", fill_type="solid")
    ws_coverage.column_dimensions['A'].width = 25
    ws_coverage.column_dimensions['B'].width = 60
    
    # Save workbook
    report_file = "/workspaces/KaveyaAI/reports/TestExecutionReport.xlsx"
    wb.save(report_file)
    
    return report_file

if __name__ == "__main__":
    report_file = generate_test_report()
    print(f"✅ Test report generated: {report_file}")
