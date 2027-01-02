from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    user_name = (By.ID, "user-name")
    user_password = (By.ID, "password")
    login_button = (By.ID, "login-button")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def login(self, username, userpassword):
        name = self.wait.until(EC.presence_of_element_located(self.user_name))
        name.send_keys(username)
        self.driver.find_element(*self.user_password).send_keys(userpassword)
        login = self.wait.until(EC.element_to_be_clickable(self.login_button))
        login.click()

class MainPage:

    first_item = (By.ID, "add-to-cart-sauce-labs-backpack")
    second_item = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
    fird_item = (By.ID, "add-to-cart-sauce-labs-onesie")
    cart = (By.CLASS_NAME, 'shopping_cart_link')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        
    def add_to_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.first_item)).click()
        self.driver.find_element(*self.second_item).click()
        self.driver.find_element(*self.fird_item).click()

    def go_to_cart(self):
        self.driver.find_element(*self.cart).click()

class CartPage:

    checkout_button = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.checkout_button)).click()

class CheckoutPage:

    first_name = (By.ID, "first-name")
    last_name = (By.ID, "last-name")
    code = (By.ID, "postal-code")
    continue_button = (By.ID, "continue")
    total = (By.CLASS_NAME, "summary_total_label")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def fill_form(self, firstname, lastname, postalcode):
        name = self.wait.until(EC.presence_of_element_located(self.first_name))
        name.send_keys(firstname)
        self.driver.find_element(*self.last_name).send_keys(lastname)
        self.driver.find_element(*self.code).send_keys(postalcode)
        self.wait.until(EC.element_to_be_clickable(self.continue_button)).click()

    def verify_total(self):
        total_element = self.driver.find_element(*self.total).text
        return total_element



