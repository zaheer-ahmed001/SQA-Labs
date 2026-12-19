import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

options = Options()
options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

service = Service(r"C:\drivers\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)

try:
    driver.get("https://www.wikipedia.org")
    driver.maximize_window()
    time.sleep(2)

    # Save the current browser screenshot to a PNG file.
    driver.save_screenshot("wikipedia_screenshot.png")
    print("Screenshot saved.")

    # Alternative screenshot representations:
    screenshot_b64 = driver.get_screenshot_as_base64()
    screenshot_bytes = driver.get_screenshot_as_png()
    print("Base64 characters:", len(screenshot_b64))
    print("PNG bytes:", len(screenshot_bytes))
finally:
    driver.quit()