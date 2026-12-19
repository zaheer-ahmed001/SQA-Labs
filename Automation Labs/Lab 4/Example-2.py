from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = Options()
options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

service = Service(r"C:\drivers\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)

try:
    driver.get("https://demoqa.com/alerts")

    driver.find_element(By.ID, "confirmButton").click()
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    confirm = driver.switch_to.alert
    print("Confirm text:", confirm.text)

    confirm.dismiss()  # Click Cancel

    result = driver.find_element(By.ID, "confirmResult")
    print("Page result:", result.text)
finally:
    driver.quit()