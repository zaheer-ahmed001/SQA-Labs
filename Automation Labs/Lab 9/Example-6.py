from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/select-menu")

select = Select(driver.find_element(By.ID, "oldSelectMenu"))

select.select_by_visible_text("Green")
print("Selected by visible text:", select.first_selected_option.text)
time.sleep(1)

select.select_by_index(3)
print("Selected by index:", select.first_selected_option.text)
time.sleep(1)

select.select_by_value("6")
print("Selected by value:", select.first_selected_option.text)
time.sleep(1)

driver.quit()