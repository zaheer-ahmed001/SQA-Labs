from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.jenkins.io")
print("Site 1 Title:", driver.title)
print("Site 1 URL:", driver.current_url)
time.sleep(2)
driver.get("https://flask.palletsprojects.com")
print("Site 2 Title:", driver.title)
print("Site 2 URL:", driver.current_url)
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