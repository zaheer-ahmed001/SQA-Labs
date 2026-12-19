import unittest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        options = Options()
        options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
        service = Service(r"C:\drivers\chromedriver.exe")
        self.driver = webdriver.Chrome(service=service, options=options)

    def test_page_title(self):
        try:
            self.driver.get("https://www.google.com")
            assert "Google" in self.driver.title
        except AssertionError:
            self.driver.save_screenshot("failure_screenshot.png")
            raise

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()