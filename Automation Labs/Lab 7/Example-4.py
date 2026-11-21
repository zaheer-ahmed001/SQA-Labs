from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.python.org")
time.sleep(2)
driver.get("https://www.wikipedia.org")
time.sleep(2)
driver.get("https://www.github.com")
time.sleep(2)

driver.back()
time.sleep(2)
driver.back()
time.sleep(2)
print("Title after Back x2:", driver.title)

driver.forward()
time.sleep(2)
print("Title after Forward:", driver.title)

driver.quit()