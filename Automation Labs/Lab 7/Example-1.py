from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")
print("Title:", driver.title)
time.sleep(2)

driver.get("https://www.wikipedia.org")
print("Title:", driver.title)
time.sleep(2)

driver.back()
print("After Back:", driver.title)
time.sleep(2)

driver.forward()
print("After Forward:", driver.title)
time.sleep(2)

driver.refresh()
print("After Refresh:", driver.title)
time.sleep(2)

driver.quit()