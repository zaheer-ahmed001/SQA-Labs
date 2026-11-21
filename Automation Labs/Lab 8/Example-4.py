from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://the-internet.herokuapp.com/login")

by_id = driver.find_element(By.ID, "username")
print("Username field found using ID")
by_name = driver.find_element(By.NAME, "username")
print("Username field found using NAME")
by_css = driver.find_element(By.CSS_SELECTOR, "input#username")
print("Username field found using CSS Selector")
by_xpath = driver.find_element(By.XPATH, '//input[@id="username"]')
print("Username field found using XPath")

driver.quit()