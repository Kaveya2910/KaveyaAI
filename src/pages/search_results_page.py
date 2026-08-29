"""
Page Object Model for MakeMyTrip Search Results Page
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import logging
import json
from datetime import datetime

logger = logging.getLogger(__name__)


class SearchResultsPage:
    """Page Object Model for MakeMyTrip Search Results"""
    
    # Locators
    SEARCH_RESULTS_CONTAINER = (By.XPATH, "//div[@class='flights-results']")
    FLIGHT_ITEMS = (By.XPATH, "//div[@class='fli-list']//div[@class='flightCardContainer']")
    
    # Filter Locators
    NONSTOP_FILTER = (By.XPATH, "//span[contains(text(), 'Non stop')]")
    AIRLINE_FILTER = (By.XPATH, "//div[@class='filterWrapper']//input[@type='checkbox']")
    DEPARTURE_TIME_FILTER = (By.XPATH, "//span[contains(text(), 'Early Morning')]")
    
    # Sort Locators
    SORT_BY_PRICE = (By.XPATH, "//span[contains(text(), 'Price: Low to High')]")
    SORT_BY_DURATION = (By.XPATH, "//span[contains(text(), 'Duration: Short to Long')]")
    
    # Flight Details Locators
    AIRLINE_NAME = (By.XPATH, ".//div[@class='airline-name']")
    FLIGHT_NUMBER = (By.XPATH, ".//div[@class='flight-number']")
    DEPARTURE_TIME = (By.XPATH, ".//div[@class='departure-time']")
    ARRIVAL_TIME = (By.XPATH, ".//div[@class='arrival-time']")
    DURATION = (By.XPATH, ".//div[@class='duration']")
    PRICE = (By.XPATH, ".//div[@class='price']")
    
    def __init__(self, driver):
        """Initialize with WebDriver instance"""
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        logger.info("SearchResultsPage initialized")
    
    def wait_for_results_to_load(self, timeout=10):
        """Wait for search results to load"""
        try:
            self.wait.until(EC.presence_of_all_elements_located(self.FLIGHT_ITEMS))
            logger.info("Search results loaded successfully")
            return True
        except TimeoutException:
            logger.error(f"Results did not load within {timeout} seconds")
            return False
    
    def get_route_summary_header(self):
        """Get route summary from header"""
        try:
            header = self.driver.find_element(By.XPATH, "//div[@class='route-summary']").text
            logger.info(f"Route summary: {header}")
            return header
        except Exception as e:
            logger.error(f"Error getting route summary: {e}")
            return None
    
    def apply_nonstop_filter(self):
        """Apply nonstop filter"""
        try:
            element = self.wait.until(EC.element_to_be_clickable(self.NONSTOP_FILTER))
            element.click()
            logger.info("Nonstop filter applied")
            return True
        except TimeoutException:
            logger.error("Nonstop filter not found")
            return False
    
    def select_airlines(self, airline_names):
        """Select specific airlines"""
        try:
            checkboxes = self.driver.find_elements(*self.AIRLINE_FILTER)
            for checkbox in checkboxes:
                airline_text = checkbox.text.lower()
                if any(airline.lower() in airline_text for airline in airline_names):
                    checkbox.click()
                    logger.info(f"Selected airline: {airline_text}")
            return True
        except Exception as e:
            logger.error(f"Error selecting airlines: {e}")
            return False
    
    def apply_departure_time_filter(self, time_slot):
        """Apply departure time filter"""
        try:
            filter_xpath = f"//span[contains(text(), '{time_slot}')]"
            element = self.wait.until(EC.element_to_be_clickable((By.XPATH, filter_xpath)))
            element.click()
            logger.info(f"Applied departure time filter: {time_slot}")
            return True
        except TimeoutException:
            logger.error(f"Departure time filter '{time_slot}' not found")
            return False
    
    def sort_by_price(self, order="low_to_high"):
        """Sort results by price"""
        try:
            element = self.wait.until(EC.element_to_be_clickable(self.SORT_BY_PRICE))
            element.click()
            logger.info(f"Sorted by price: {order}")
            return True
        except TimeoutException:
            logger.error("Sort by price option not found")
            return False
    
    def sort_by_duration(self, order="short_to_long"):
        """Sort results by duration"""
        try:
            element = self.wait.until(EC.element_to_be_clickable(self.SORT_BY_DURATION))
            element.click()
            logger.info(f"Sorted by duration: {order}")
            return True
        except TimeoutException:
            logger.error("Sort by duration option not found")
            return False
    
    def extract_flight_details(self, flight_count=3, leg=1):
        """
        Extract details of flights
        
        Returns:
            List of dictionaries with flight details
        """
        try:
            flights = self.driver.find_elements(*self.FLIGHT_ITEMS)[:flight_count]
            flight_data = []
            
            for idx, flight in enumerate(flights):
                flight_info = {
                    "flight_number": idx + 1,
                    "airline_name": flight.find_element(By.XPATH, ".//div[@class='airline-name']").text,
                    "flight_code": flight.find_element(By.XPATH, ".//div[@class='flight-number']").text,
                    "departure_time": flight.find_element(By.XPATH, ".//div[@class='departure-time']").text,
                    "arrival_time": flight.find_element(By.XPATH, ".//div[@class='arrival-time']").text,
                    "duration": flight.find_element(By.XPATH, ".//div[@class='duration']").text,
                    "price": flight.find_element(By.XPATH, ".//div[@class='price']").text,
                }
                flight_data.append(flight_info)
                logger.info(f"Extracted flight {idx + 1}: {flight_info}")
            
            return {f"leg{leg}": flight_data}
            
        except Exception as e:
            logger.error(f"Error extracting flight details: {e}")
            return None
    
    def get_active_filter_count(self):
        """Get count of active filters"""
        try:
            active_filters = self.driver.find_elements(By.XPATH, "//span[@class='filter-chip active']")
            count = len(active_filters)
            logger.info(f"Active filters count: {count}")
            return count
        except Exception as e:
            logger.error(f"Error getting filter count: {e}")
            return 0
    
    def click_book_flight(self, flight_index=0):
        """Click book button for a flight"""
        try:
            flights = self.driver.find_elements(*self.FLIGHT_ITEMS)
            book_btn = flights[flight_index].find_element(By.XPATH, ".//button[contains(text(), 'Book')]")
            book_btn.click()
            logger.info(f"Book button clicked for flight {flight_index + 1}")
            return True
        except Exception as e:
            logger.error(f"Error clicking book button: {e}")
            return False
