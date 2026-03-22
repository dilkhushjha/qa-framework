# utils/driver.py
# Selenium WebDriver factory used by every test via the conftest fixture.

from config.settings import HEADLESS
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def get_driver() -> webdriver.Chrome:
    opts = Options()
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--disable-gpu")
    opts.add_argument("--log-level=3")
    if HEADLESS:
        opts.add_argument("--headless=new")
    driver = webdriver.Chrome(options=opts)
    driver.maximize_window()
    return driver
