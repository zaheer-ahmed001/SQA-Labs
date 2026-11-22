from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")

male = driver.find_element(By.ID, "gender-radio-1")
female = driver.find_element(By.ID, "gender-radio-2")
other = driver.find_element(By.ID, "gender-radio-3")

driver.execute_script("arguments[0].click();", driver.find_element(By.XPATH, '//label[@for="gender-radio-1"]'))
print("Male:", male.is_selected(), "Female:", female.is_selected(), "Other:", other.is_selected())

driver.execute_script("arguments[0].click();", driver.find_element(By.XPATH, '//label[@for="gender-radio-2"]'))
print("Male:", male.is_selected(), "Female:", female.is_selected(), "Other:", other.is_selected())

time.sleep(2)
driver.quit()