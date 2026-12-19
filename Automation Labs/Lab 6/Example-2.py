from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = Options()
options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

service = Service(r"C:\drivers\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)

try:
    driver.get("https://www.google.com")

    # Locate the logo element. Verify the locator in DevTools
    # if the website changes its HTML.
    logo = driver.find_element(By.ID, "hplogo")
    logo.screenshot("google_logo.png")
    print("Element screenshot saved.")
finally:
    driver.quit()