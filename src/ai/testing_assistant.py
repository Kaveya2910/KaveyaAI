"""
AI Testing Assistant Chatbot
Chat-based testing assistant for requirement analysis and test artifact generation
"""

import logging
from typing import Optional, Dict, List
from datetime import datetime
import json

logger = logging.getLogger(__name__)


class TestingAssistant:
    """AI-powered testing assistant chatbot"""
    
    def __init__(self, llm_model=None):
        """
        Initialize testing assistant
        
        Args:
            llm_model: LLM instance for AI capabilities
        """
        self.llm_model = llm_model
        self.conversation_history = []
        self.generated_artifacts = {}
        logger.info("TestingAssistant initialized")
    
    def process_query(self, user_query: str) -> str:
        """
        Process user query and generate response
        
        Args:
            user_query: User's question or command
            
        Returns:
            Assistant's response
        """
        try:
            # Store query in history
            self.conversation_history.append({
                "timestamp": datetime.now().isoformat(),
                "type": "user",
                "content": user_query
            })
            
            # Classify query type
            query_type = self._classify_query(user_query)
            
            # Generate response based on query type
            if "test case" in user_query.lower():
                response = self._handle_test_case_query(user_query)
            elif "requirement" in user_query.lower():
                response = self._handle_requirement_query(user_query)
            elif "scenario" in user_query.lower():
                response = self._handle_scenario_query(user_query)
            elif "selenium" in user_query.lower() or "code" in user_query.lower():
                response = self._handle_code_generation_query(user_query)
            else:
                response = self._handle_general_query(user_query)
            
            # Store response in history
            self.conversation_history.append({
                "timestamp": datetime.now().isoformat(),
                "type": "assistant",
                "content": response
            })
            
            logger.info(f"Query processed: {user_query[:50]}...")
            return response
            
        except Exception as e:
            logger.error(f"Error processing query: {e}")
            return f"Sorry, I encountered an error processing your query: {str(e)}"
    
    def _classify_query(self, query: str) -> str:
        """Classify query type"""
        query_lower = query.lower()
        
        if "test case" in query_lower:
            return "test_case"
        elif "requirement" in query_lower:
            return "requirement"
        elif "scenario" in query_lower:
            return "scenario"
        elif "code" in query_lower or "selenium" in query_lower:
            return "code_generation"
        else:
            return "general"
    
    def _handle_test_case_query(self, query: str) -> str:
        """Handle test case related queries"""
        try:
            if "login" in query.lower():
                test_cases = self._generate_login_test_cases()
                return self._format_test_cases(test_cases)
            elif "booking" in query.lower():
                test_cases = self._generate_booking_test_cases()
                return self._format_test_cases(test_cases)
            elif "search" in query.lower():
                test_cases = self._generate_search_test_cases()
                return self._format_test_cases(test_cases)
            else:
                return "I can help you generate test cases. Please specify the feature (login, booking, search, etc.)"
        except Exception as e:
            logger.error(f"Error handling test case query: {e}")
            return f"Error generating test cases: {str(e)}"
    
    def _handle_requirement_query(self, query: str) -> str:
        """Handle requirement analysis queries"""
        try:
            response = """
I can analyze requirements and extract:
1. **Functional Requirements** - System features and functions
2. **Non-Functional Requirements** - Performance, security, usability
3. **Test Scenarios** - Possible test cases
4. **Requirement Traceability Matrix** - Links between requirements and test cases

Please provide the requirement document or describe the feature you want me to analyze.
            """
            return response
        except Exception as e:
            logger.error(f"Error handling requirement query: {e}")
            return f"Error processing requirement query: {str(e)}"
    
    def _handle_scenario_query(self, query: str) -> str:
        """Handle test scenario queries"""
        try:
            if "multi-city" in query.lower() or "flight" in query.lower():
                scenarios = self._generate_flight_booking_scenarios()
                return self._format_scenarios(scenarios)
            else:
                return "I can generate test scenarios for various features. Which feature would you like scenarios for? (e.g., login, booking, search, payment)"
        except Exception as e:
            logger.error(f"Error handling scenario query: {e}")
            return f"Error generating scenarios: {str(e)}"
    
    def _handle_code_generation_query(self, query: str) -> str:
        """Handle code generation queries"""
        try:
            if "search" in query.lower():
                code = self._generate_search_functionality_code()
            elif "login" in query.lower():
                code = self._generate_login_functionality_code()
            elif "booking" in query.lower():
                code = self._generate_booking_functionality_code()
            else:
                return "I can generate Selenium code for various functionalities. Please specify (login, search, booking, etc.)"
            
            return f"```python\n{code}\n```"
        except Exception as e:
            logger.error(f"Error generating code: {e}")
            return f"Error generating code: {str(e)}"
    
    def _handle_general_query(self, query: str) -> str:
        """Handle general queries"""
        return """
I'm your AI Testing Assistant. I can help you with:

1. **Generate Test Cases** - "Generate test cases for login"
2. **Analyze Requirements** - "Analyze this requirement document"
3. **Create Test Scenarios** - "Generate scenarios for flight booking"
4. **Generate Selenium Code** - "Write Selenium code for search functionality"
5. **Test Data Management** - "Create test data for multi-city booking"
6. **Test Reports** - "Generate test execution report"

What would you like help with?
        """
    
    def _generate_login_test_cases(self) -> List[Dict]:
        """Generate login test cases"""
        return [
            {
                "id": "TC_001",
                "title": "Verify successful login with valid credentials",
                "steps": [
                    "Navigate to login page",
                    "Enter valid username",
                    "Enter valid password",
                    "Click login button"
                ],
                "expected_result": "User should be logged in successfully"
            },
            {
                "id": "TC_002",
                "title": "Verify login failure with invalid password",
                "steps": [
                    "Navigate to login page",
                    "Enter valid username",
                    "Enter invalid password",
                    "Click login button"
                ],
                "expected_result": "Error message should display"
            }
        ]
    
    def _generate_booking_test_cases(self) -> List[Dict]:
        """Generate booking test cases"""
        return [
            {
                "id": "TC_BK_001",
                "title": "Verify booking with all mandatory details",
                "steps": [
                    "Select flight",
                    "Fill traveller details",
                    "Select seat",
                    "Add baggage",
                    "Proceed to payment"
                ],
                "expected_result": "Booking should be confirmed"
            }
        ]
    
    def _generate_search_test_cases(self) -> List[Dict]:
        """Generate search test cases"""
        return [
            {
                "id": "TC_SEARCH_001",
                "title": "Verify search results load within timeout",
                "expected_result": "Results should load within 10 seconds"
            }
        ]
    
    def _generate_flight_booking_scenarios(self) -> List[Dict]:
        """Generate flight booking scenarios"""
        return [
            {
                "scenario": "Multi-city flight booking",
                "description": "Book flights for 3 different routes",
                "test_cases_count": 20
            }
        ]
    
    def _generate_search_functionality_code(self) -> str:
        """Generate search functionality code"""
        return """
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

def search_flights(driver, from_city, to_city, date):
    wait = WebDriverWait(driver, 10)
    
    # Click from city
    from_input = driver.find_element(By.ID, "fromCity")
    from_input.send_keys(from_city)
    
    # Click to city
    to_input = driver.find_element(By.ID, "toCity")
    to_input.send_keys(to_city)
    
    # Set date
    date_input = driver.find_element(By.ID, "departureDate")
    date_input.send_keys(date)
    
    # Click search
    search_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Search')]")
    search_btn.click()
"""
        
    def _generate_login_functionality_code(self) -> str:
        """Generate login functionality code"""
        return "# Login functionality code"
    
    def _generate_booking_functionality_code(self) -> str:
        """Generate booking functionality code"""
        return "# Booking functionality code"
    
    def _format_test_cases(self, test_cases: List[Dict]) -> str:
        """Format test cases for display"""
        formatted = "## Generated Test Cases\n\n"
        for tc in test_cases:
            formatted += f"### {tc.get('id', 'Unknown')}: {tc.get('title', 'Untitled')}\n"
            formatted += f"**Steps:**\n"
            for step in tc.get('steps', []):
                formatted += f"- {step}\n"
            formatted += f"**Expected Result:** {tc.get('expected_result', 'N/A')}\n\n"
        return formatted
    
    def _format_scenarios(self, scenarios: List[Dict]) -> str:
        """Format scenarios for display"""
        formatted = "## Generated Test Scenarios\n\n"
        for scenario in scenarios:
            formatted += f"**Scenario:** {scenario.get('scenario', 'Unknown')}\n"
            formatted += f"**Description:** {scenario.get('description', 'N/A')}\n"
            formatted += f"**Test Cases:** {scenario.get('test_cases_count', 0)}\n\n"
        return formatted
    
    def get_conversation_history(self) -> List[Dict]:
        """Get conversation history"""
        return self.conversation_history
    
    def save_conversation(self, filename: str) -> bool:
        """Save conversation to file"""
        try:
            with open(filename, 'w') as f:
                json.dump(self.conversation_history, f, indent=2)
            logger.info(f"Conversation saved to {filename}")
            return True
        except Exception as e:
            logger.error(f"Error saving conversation: {e}")
            return False
