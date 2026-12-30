import pytest
from selenium import webdriver
from pppages.calculator_page import Calculator

@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
    yield driver
    driver.quit()

def test_calculator(driver):
    calculator = Calculator(driver)
    calculator.open_calc()
    calculator.delay_send("45")
    calculator.click_button()

    assert calculator.result_field() == "15"
    
        