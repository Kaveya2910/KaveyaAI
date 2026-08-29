"""
Test Data Management with AI Integration
Handles test data creation, validation, and storage
"""

import pandas as pd
import logging
import json
from pathlib import Path
from datetime import datetime, timedelta
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill
import random

logger = logging.getLogger(__name__)


class TestDataManager:
    """Manages test data for flight booking scenarios"""
    
    def __init__(self, data_dir="test_data"):
        """Initialize test data manager"""
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
        self.test_data = {}
        logger.info("TestDataManager initialized")
    
    def create_test_cities_data(self):
        """Create test data for cities"""
        cities_data = {
            "Delhi": "DEL",
            "Mumbai": "BOM",
            "Bangalore": "BLR",
            "Hyderabad": "HYD",
            "Chennai": "MAA",
            "Kolkata": "CCU",
            "Pune": "PNQ",
            "Ahmedabad": "AMD",
            "Kochi": "COK",
            "Jaipur": "JAI"
        }
        
        # Save to Excel
        df = pd.DataFrame(list(cities_data.items()), columns=["City", "Airport Code"])
        excel_file = self.data_dir / "cities.xlsx"
        df.to_excel(excel_file, index=False)
        logger.info(f"Cities test data saved to {excel_file}")
        
        return cities_data
    
    def create_traveller_data(self, num_adults=2, num_children=1):
        """Create traveller test data"""
        travellers = []
        
        # Adults
        first_names = ["Rajesh", "Priya", "Amit", "Neha", "Vikram"]
        last_names = ["Kumar", "Singh", "Patel", "Sharma", "Verma"]
        
        for i in range(num_adults):
            traveller = {
                "name": f"{random.choice(first_names)} {random.choice(last_names)}",
                "age": random.randint(25, 60),
                "gender": random.choice(["Male", "Female"]),
                "email": f"test{i}@example.com",
                "phone": f"98765{str(i).zfill(5)}",
                "passport": f"A{random.randint(10000000, 99999999)}",
                "frequent_flyer": f"FF{random.randint(1000000, 9999999)}"
            }
            travellers.append(traveller)
        
        # Children
        for i in range(num_children):
            traveller = {
                "name": f"Child{i+1} {random.choice(last_names)}",
                "age": random.randint(2, 11),
                "gender": random.choice(["Male", "Female"]),
                "email": f"child{i}@example.com",
                "phone": f"98765{str(i+100000).zfill(5)}",
                "passport": f"C{random.randint(10000000, 99999999)}",
                "frequent_flyer": ""
            }
            travellers.append(traveller)
        
        # Save to Excel
        df = pd.DataFrame(travellers)
        excel_file = self.data_dir / "travellers.xlsx"
        df.to_excel(excel_file, index=False)
        logger.info(f"Traveller test data saved to {excel_file}")
        
        return travellers
    
    def create_route_data(self):
        """Create route test data"""
        routes = [
            {"from": "Delhi", "to": "Mumbai", "days_ahead": 15},
            {"from": "Mumbai", "to": "Bangalore", "days_ahead": 20},
            {"from": "Bangalore", "to": "Delhi", "days_ahead": 30},
        ]
        
        # Convert days to actual dates
        for route in routes:
            route["date"] = (datetime.now() + timedelta(days=route["days_ahead"])).strftime("%d-%m-%Y")
        
        # Save to Excel
        df = pd.DataFrame(routes)
        excel_file = self.data_dir / "routes.xlsx"
        df.to_excel(excel_file, index=False)
        logger.info(f"Route test data saved to {excel_file}")
        
        return routes
    
    def create_booking_summary_data(self):
        """Create booking summary template"""
        summary_template = {
            "base_fare": 0,
            "seat_charges": 0,
            "baggage_fees": 0,
            "meal_charges": 0,
            "insurance_premium": 0,
            "convenience_fee": 0,
            "taxes": 0,
            "grand_total": 0
        }
        
        # Save as JSON
        json_file = self.data_dir / "booking_summary_template.json"
        with open(json_file, 'w') as f:
            json.dump(summary_template, f, indent=2)
        logger.info(f"Booking summary template saved to {json_file}")
        
        return summary_template
    
    def save_flight_extraction_data(self, leg_data):
        """Save extracted flight data"""
        json_file = self.data_dir / f"flight_extraction_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(json_file, 'w') as f:
            json.dump(leg_data, f, indent=2)
        logger.info(f"Flight extraction data saved to {json_file}")
        return json_file
    
    def create_test_execution_report(self, test_results):
        """Create test execution report in Excel"""
        df = pd.DataFrame(test_results)
        
        # Create Excel with formatting
        excel_file = self.data_dir / f"test_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        df.to_excel(excel_file, index=False, sheet_name="Test Results")
        
        # Add formatting
        workbook = load_workbook(excel_file)
        worksheet = workbook.active
        
        # Header formatting
        header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
        header_font = Font(color="FFFFFF", bold=True)
        
        for cell in worksheet[1]:
            cell.fill = header_fill
            cell.font = header_font
        
        workbook.save(excel_file)
        logger.info(f"Test execution report saved to {excel_file}")
        
        return excel_file
    
    def load_test_data_from_excel(self, filename):
        """Load test data from Excel file"""
        try:
            excel_file = self.data_dir / filename
            df = pd.read_excel(excel_file)
            data = df.to_dict(orient='records')
            logger.info(f"Loaded test data from {excel_file}")
            return data
        except Exception as e:
            logger.error(f"Error loading test data: {e}")
            return None
    
    def get_test_data_summary(self):
        """Get summary of all test data"""
        summary = {
            "total_cities": len(self.create_test_cities_data()),
            "total_travellers": 3,  # 2 adults + 1 child
            "total_routes": 3,
            "test_data_location": str(self.data_dir)
        }
        logger.info(f"Test data summary: {summary}")
        return summary
