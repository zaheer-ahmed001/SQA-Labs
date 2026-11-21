from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://kubernetes.io")
time.sleep(2)
title_before = driver.title
print("Title before refresh:", title_before)
driver.refresh()
time.sleep(2)
title_after = driver.title
print("Title after refresh:", title_after)

if title_before == title_after:
    print("The title remained the same before and after refresh.")
else:
    print("The title changed after refresh.")

driver.quit()