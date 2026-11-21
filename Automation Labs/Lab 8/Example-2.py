from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://the-internet.herokuapp.com/login")

elem = driver.find_element(By.XPATH, '//input[@name="username"]')
print("Relative XPath with attribute:", elem.get_attribute("name"))

link = driver.find_element(By.XPATH, '//a[text()="Elemental Selenium"]')
print("XPath with text():", link.text)

link2 = driver.find_element(By.XPATH, '//a[contains(text(),"Elemental")]')
print("XPath with contains():", link2.text)

child = driver.find_element(By.XPATH, '//div[@class="example"]/h2')
print("XPath parent-child:", child.text)

driver.quit()