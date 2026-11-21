from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.w3schools.com/html/html_forms.asp")

inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')
print("Total text inputs found:", len(inputs))

for i in inputs:
    print("Input id:", i.get_attribute("id"))

driver.quit()