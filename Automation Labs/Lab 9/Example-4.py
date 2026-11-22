from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")

checkbox = driver.find_element(By.ID, "hobbies-checkbox-2")
label = driver.find_element(By.XPATH, '//label[@for="hobbies-checkbox-2"]')

initial = checkbox.is_selected()
print("Initial state:", initial)

driver.execute_script("arguments[0].click();", label)
print("After first click:", checkbox.is_selected())

driver.execute_script("arguments[0].click();", label)
after_second = checkbox.is_selected()
print("After second click:", after_second)

print("Returned to original state:", initial == after_second)

time.sleep(2)
driver.quit()