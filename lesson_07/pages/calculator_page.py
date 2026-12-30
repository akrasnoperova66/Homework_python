from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Calculator:

    delay = (By.CSS_SELECTOR, "#delay")
    button_seven = (By.XPATH, "//span[text()='7']")
    button_plus = (By.XPATH, "//span[text()='+']")
    button_eight = (By.XPATH, "//span[text()='8']")
    button_sum = (By.XPATH, "//span[text()='=']")
    result = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 45)

    def open_calc(self):
        self.driver.get(self.url)
        self.driver.maximize_window()

    def delay_send(self, delay_time):
        delay_field = self.driver.find_element(*self.delay)
        delay_field.clear()
        delay_field.send_keys(delay_time)

    def click_button(self):
        self.driver.find_element(*self.button_seven).click()
        self.driver.find_element(*self.button_plus).click()
        self.driver.find_element(*self.button_eight).clicl()
        self.driver.find_element(*self.button_sum).click()

    def result_field(self):
        result_number = self.wait.until(EC.text_to_be_present_in_element(self.result))
        return result_number.text



