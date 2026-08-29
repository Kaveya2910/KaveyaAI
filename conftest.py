"""
Pytest configuration and fixtures for the test automation framework.
"""

import pytest
import logging
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from datetime import datetime
import os

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f"logs/test_run_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


@pytest.fixture(scope="function")
def chrome_driver():
    """Fixture to provide Chrome WebDriver instance."""
    driver = None
    try:
        options = ChromeOptions()
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-sync")
        options.add_argument("--disable-web-resources")
        options.add_argument("--disable-software-rasterizer")
        options.add_argument("--disable-breakpad")
        options.add_argument("--disable-preconnect")
        options.add_argument("--disable-fre")
        options.add_argument("--disable-infobars")
        options.add_argument("--disable-features=TranslateUI")
        options.add_argument("--disable-component-extensions-with-background-pages")
        options.add_argument("--disable-background-networking")
        options.add_argument("--disable-backgrounding-occluded-windows")
        options.add_argument("--disable-breakpad")
        options.add_argument("--disable-client-side-phishing-detection")
        options.add_argument("--disable-component-extensions-with-background-pages")
        options.add_argument("--disable-default-apps")
        options.add_argument("--disable-default-extensions")
        options.add_argument("--disable-device-discovery-notifications")
        options.add_argument("--no-first-run")
        options.add_argument("--no-default-browser-check")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("headless=new")
        options.add_argument("--window-size=1920,1080")
        
        # Use Playwright Chrome binary
        chrome_binary = "/home/codespace/.cache/ms-playwright/chromium-1234/chrome-linux64/chrome"
        if os.path.exists(chrome_binary):
            options.binary_location = chrome_binary
            logger.info(f"Using Chrome binary: {chrome_binary}")
        
        driver = webdriver.Chrome(options=options)
        logger.info("Chrome WebDriver initialized successfully")
        
        yield driver
        
    except Exception as e:
        logger.error(f"Error initializing Chrome WebDriver: {e}")
        raise
    finally:
        if driver:
            try:
                driver.quit()
                logger.info("Chrome WebDriver closed")
            except:
                pass


@pytest.fixture(scope="function")
def edge_driver():
    """Fixture to provide Edge WebDriver instance."""
    try:
        options = EdgeOptions()
        options.add_argument("--start-maximized")
        options.add_argument("--disable-blink-features=AutomationControlled")
        
        driver = webdriver.Edge(options=options)
        logger.info("Edge WebDriver initialized")
        
        yield driver
        
    except Exception as e:
        logger.error(f"Error initializing Edge WebDriver: {e}")
        raise
    finally:
        if driver:
            driver.quit()
            logger.info("Edge WebDriver closed")


@pytest.fixture(autouse=True)
def setup_logging():
    """Setup logging directory."""
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    yield
