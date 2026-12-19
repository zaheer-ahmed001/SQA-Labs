import os
import time
import unittest
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Absolute output folder (next to this script), so files are easy to find.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE_DIR, "screenshots")
os.makedirs(OUT_DIR, exist_ok=True)


def make_driver():
    options = Options()
    options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    service = Service(r"C:\drivers\chromedriver.exe")
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    return driver


def wait_for_page(driver):
    WebDriverWait(driver, 15).until(
        lambda d: d.execute_script("return document.readyState") == "complete"
    )
    time.sleep(1)


# ---------- Task 1: Screenshots of 3 different websites ----------
def task1_three_sites():
    sites = {
        "wikipedia": "https://www.wikipedia.org",
        "python": "https://www.python.org",
        "demoqa": "https://demoqa.com",
    }
    driver = make_driver()
    try:
        for name, url in sites.items():
            driver.get(url)
            wait_for_page(driver)
            path = os.path.join(OUT_DIR, f"{name}.png")
            driver.save_screenshot(path)
            print("Task 1: saved", path)
    finally:
        driver.quit()


# ---------- Task 2: Screenshot of only the header section ----------
def task2_header_only():
    driver = make_driver()
    try:
        driver.get("https://www.python.org")
        wait_for_page(driver)
        header = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((By.TAG_NAME, "header"))
        )
        path = os.path.join(OUT_DIR, "python_header.png")
        header.screenshot(path)
        print("Task 2: saved", path)
    finally:
        driver.quit()


# ---------- Task 3: Timestamped screenshot on every test failure ----------
class ScreenshotOnFailureTest(unittest.TestCase):

    def setUp(self):
        self.driver = make_driver()

    def tearDown(self):
        result = self._outcome.result
        failed = any(test is self for test, _ in result.failures + result.errors)
        if failed:
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = os.path.join(OUT_DIR, f"FAIL_{self._testMethodName}_{stamp}.png")
            self.driver.save_screenshot(path)
            print("\nTask 3: failure screenshot saved ->", path)
        self.driver.quit()

    def test_title_passes(self):
        self.driver.get("https://www.google.com")
        self.assertIn("Google", self.driver.title)

    def test_title_fails_on_purpose(self):
        # This one fails on purpose to prove the screenshot is taken.
        # Delete this test after you have shown it to your teacher.
        self.driver.get("https://www.google.com")
        self.assertIn("Facebook", self.driver.title)


if __name__ == "__main__":
    task1_three_sites()
    task2_header_only()
    unittest.main(verbosity=2)