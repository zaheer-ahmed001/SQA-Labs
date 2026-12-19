from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = Options()
options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

service = Service(r"C:\drivers\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)

try:
    # Apply a 10-second implicit wait globally.
    driver.implicitly_wait(10)

    driver.get("https://demoqa.com/dynamic-properties")

    # This button becomes available after a delay.
    btn = driver.find_element(By.ID, "enableAfter")
    print("Button text:", btn.text)
finally:
    driver.quit()