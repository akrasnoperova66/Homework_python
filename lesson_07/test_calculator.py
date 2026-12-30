import pytest
from selenium import webdriver
from calculator_page import Calculator

@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
    yield driver
    driver.quit()

def test_newcalculator(driver):
    calculator = Calculator(driver)
    calculator.delay_send("45")
    calculator.click_button()

    result = calculator.result_field()
    assert result == "15"
    
        