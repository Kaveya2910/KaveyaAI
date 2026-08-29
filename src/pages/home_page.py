"""
Page Object Model for MakeMyTrip Home Page
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import logging

logger = logging.getLogger(__name__)


class HomePage:
    """Page Object Model for MakeMyTrip Homepage"""
    
    # URL
    URL = "https://www.makemytrip.com"
    
    # Locators
    MULTI_CITY_TAB = (By.XPATH, "//span[contains(text(), 'Multi-city')]")
    ONE_WAY_TAB = (By.XPATH, "//span[contains(text(), 'One way')]")
    ROUND_TRIP_TAB = (By.XPATH, "//span[contains(text(), 'Round trip')]")
    
    # Popup/Modal Locators
    CLOSE_POPUP_BTN = (By.XPATH, "//button[contains(@aria-label, 'close')]")
    POPUP_OVERLAY = (By.XPATH, "//div[@class='pb20']//button[1]")
    
    # Route/Segment Locators
    FROM_CITY_INPUT = (By.ID, "fromCity")
    TO_CITY_INPUT = (By.ID, "toCity")
    DEPARTURE_DATE_INPUT = (By.ID, "departureDate")
    
    # Add Route Button
    ADD_ROUTE_BTN = (By.XPATH, "//button[contains(text(), 'Add another city')]")
    
    # Traveller Selection
    ADULT_COUNT = (By.XPATH, "//input[@aria-label='Adults']")
    CHILD_COUNT = (By.XPATH, "//input[@aria-label='Childs']")
    CHILD_AGE_INPUT = (By.XPATH, "//input[@placeholder='Age']")
    
    # Travel Class
    ECONOMY_CLASS = (By.XPATH, "//span[contains(text(), 'Economy')]")
    BUSINESS_CLASS = (By.XPATH, "//span[contains(text(), 'Business')]")
    FIRST_CLASS = (By.XPATH, "//span[contains(text(), 'First')]")
    
    # Search Button
    SEARCH_BTN = (By.XPATH, "//button[contains(text(), 'Search')]")
    
    def __init__(self, driver):
        """Initialize with WebDriver instance"""
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        logger.info("HomePage initialized")
    
    def navigate_to_homepage(self):
        """Navigate to MakeMyTrip homepage"""
        try:
            self.driver.get(self.URL)
            self.driver.maximize_window()
            logger.info("Navigated to MakeMyTrip homepage")
            return True
        except Exception as e:
            logger.error(f"Error navigating to homepage: {e}")
            return False
    
    def dismiss_all_popups(self):
        """Dismiss all popups and notifications"""
        try:
            popups = self.driver.find_elements(*self.CLOSE_POPUP_BTN)
            for popup in popups:
                try:
                    popup.click()
                    logger.info("Popup dismissed")
                except:
                    pass
            return True
        except Exception as e:
            logger.warning(f"Error dismissing popups: {e}")
            return False
    
    def select_multi_city_tab(self):
        """Select multi-city tab"""
        try:
            element = self.wait.until(EC.element_to_be_clickable(self.MULTI_CITY_TAB))
            element.click()
            logger.info("Multi-city tab selected")
            return True
        except TimeoutException:
            logger.error("Multi-city tab not found or not clickable")
            return False
    
    def set_from_city(self, city_name, segment=1):
        """Set departure city for a segment"""
        try:
            from_input = self.driver.find_elements(*self.FROM_CITY_INPUT)[segment - 1]
            from_input.clear()
            from_input.send_keys(city_name)
            logger.info(f"Set departure city to {city_name} for segment {segment}")
            return True
        except Exception as e:
            logger.error(f"Error setting from city: {e}")
            return False
    
    def set_to_city(self, city_name, segment=1):
        """Set arrival city for a segment"""
        try:
            to_input = self.driver.find_elements(*self.TO_CITY_INPUT)[segment - 1]
            to_input.clear()
            to_input.send_keys(city_name)
            logger.info(f"Set arrival city to {city_name} for segment {segment}")
            return True
        except Exception as e:
            logger.error(f"Error setting to city: {e}")
            return False
    
    def set_departure_date(self, date_string, segment=1):
        """Set departure date for a segment"""
        try:
            date_input = self.driver.find_elements(*self.DEPARTURE_DATE_INPUT)[segment - 1]
            date_input.clear()
            date_input.send_keys(date_string)
            logger.info(f"Set departure date to {date_string} for segment {segment}")
            return True
        except Exception as e:
            logger.error(f"Error setting departure date: {e}")
            return False
    
    def add_route(self):
        """Click add route button"""
        try:
            element = self.wait.until(EC.element_to_be_clickable(self.ADD_ROUTE_BTN))
            element.click()
            logger.info("Add route button clicked")
            return True
        except TimeoutException:
            logger.error("Add route button not found")
            return False
    
    def set_adult_count(self, count):
        """Set number of adults"""
        try:
            adult_input = self.driver.find_element(*self.ADULT_COUNT)
            adult_input.clear()
            adult_input.send_keys(str(count))
            logger.info(f"Set adult count to {count}")
            return True
        except Exception as e:
            logger.error(f"Error setting adult count: {e}")
            return False
    
    def set_child_count(self, count):
        """Set number of children"""
        try:
            child_input = self.driver.find_element(*self.CHILD_COUNT)
            child_input.clear()
            child_input.send_keys(str(count))
            logger.info(f"Set child count to {count}")
            return True
        except Exception as e:
            logger.error(f"Error setting child count: {e}")
            return False
    
    def select_travel_class(self, class_name):
        """Select travel class"""
        try:
            if class_name.lower() == "economy":
                locator = self.ECONOMY_CLASS
            elif class_name.lower() == "business":
                locator = self.BUSINESS_CLASS
            else:
                locator = self.FIRST_CLASS
            
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
            logger.info(f"Selected travel class: {class_name}")
            return True
        except TimeoutException:
            logger.error(f"Travel class {class_name} not found")
            return False
    
    def click_search(self):
        """Click search button"""
        try:
            element = self.wait.until(EC.element_to_be_clickable(self.SEARCH_BTN))
            element.click()
            logger.info("Search button clicked")
            return True
        except TimeoutException:
            logger.error("Search button not found or not clickable")
            return False
