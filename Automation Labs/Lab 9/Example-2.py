from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")

checkbox = driver.find_element(By.ID, "hobbies-checkbox-1")
print("Checkbox before click:", checkbox.is_selected())
label = driver.find_element(By.XPATH, '//label[@for="hobbies-checkbox-1"]')
driver.execute_script("arguments[0].click();", label)
print("Checkbox after click:", checkbox.is_selected())

radio = driver.find_element(By.ID, "gender-radio-1")
print("Radio before click:", radio.is_selected())
radio_label = driver.find_element(By.XPATH, '//label[@for="gender-radio-1"]')
driver.execute_script("arguments[0].click();", radio_label)
print("Radio after click:", radio.is_selected())

time.sleep(2)
driver.quit()