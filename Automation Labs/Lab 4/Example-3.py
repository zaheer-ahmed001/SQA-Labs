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

    driver.find_element(By.ID, "promtButton").click()
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    prompt = driver.switch_to.alert
    print("Prompt message:", prompt.text)

    prompt.send_keys("Hassan Raza")
    prompt.accept()

    result = driver.find_element(By.ID, "promptResult")
    print("Prompt response:", result.text)
finally:
    driver.quit()