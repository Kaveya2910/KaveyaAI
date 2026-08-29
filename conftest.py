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
    try:
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        
        driver = webdriver.Chrome(options=options)
        logger.info("Chrome WebDriver initialized")
        
        yield driver
        
    except Exception as e:
        logger.error(f"Error initializing Chrome WebDriver: {e}")
        raise
    finally:
        if driver:
            driver.quit()
            logger.info("Chrome WebDriver closed")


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
