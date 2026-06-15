from selenium import webdriver
from selenium.webdriver.common.by import By
from openpyxl import load_workbook
import pytest

wb = load_workbook("test_data.xlsx")
sheet = wb.active

test_data = []

for row in range(2, sheet.max_row + 1):
    username = sheet.cell(row, 1).value
    password = sheet.cell(row, 2).value
    test_data.append((username, password))


@pytest.mark.parametrize("username,password", test_data)
def test_login(username, password):

    driver = webdriver.Chrome()

    driver.get("https://the-internet.herokuapp.com/login")

    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)

    driver.find_element(By.CLASS_NAME, "radius").click()
    

    if username == "tomsmith" and password == "SuperSecretPassword!":
        assert "secure" in driver.current_url
    else:
        assert "secure" not in driver.current_url
    

    driver.quit()
    