from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import time

options = Options()
options.add_argument("--start-maximized")

service = Service("C:/EdgeDriver/msedgedriver.exe")
driver = webdriver.Edge(service=service, options=options)

driver.get("https://testerbud.com/practice-different-ui-elements")

wait = WebDriverWait(driver, 10)

input_box = wait.until(EC.presence_of_element_located((By.ID, "textField")))
input_box.send_keys("Puwadon")

text_area = wait.until(EC.presence_of_element_located((By.ID, "textArea")))
text_area.send_keys("This is a test message from Puwadon.")

try:
    button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn.btn-primary")))
    button.click()
    button.click()
except Exception as e:
    print("Element not found or page unavailable:", e)

checkbox = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input.form-check-input")))
checkbox.click()

checkboxes = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "input.form-check-input")))
for cb in checkboxes:
    if not cb.is_selected():
        cb.click()

dropdown = wait.until(EC.presence_of_element_located((By.ID, "singleDropdown")))

select = Select(dropdown)
select.select_by_visible_text("USA")
select.select_by_value("India")
select.select_by_index(2)


time.sleep(5)  # keep browser open for 5 seconds
driver.quit()