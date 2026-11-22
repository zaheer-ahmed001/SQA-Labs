from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")

first_name = driver.find_element(By.ID, "firstName")
last_name = driver.find_element(By.ID, "lastName")
email = driver.find_element(By.ID, "userEmail")
mobile = driver.find_element(By.ID, "userNumber")
first_name.send_keys("Zaheer")
last_name.send_keys("Ahmed")
email.send_keys("zaheersmiu@gmail.com")
gender_label = driver.find_element(By.XPATH, '//label[@for="gender-radio-1"]')
driver.execute_script("arguments[0].click();", gender_label)
mobile.send_keys("03034222456")
print("First name:", first_name.get_attribute("value"))
print("Last name:", last_name.get_attribute("value"))
print("Email:", email.get_attribute("value"))
print("Gender Male selected:", driver.find_element(By.ID, "gender-radio-1").is_selected())
print("Mobile:", mobile.get_attribute("value"))

time.sleep(2)
driver.quit()