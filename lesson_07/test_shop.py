import pytest
from selenium import webdriver
from shop_page import LoginPage
from shop_page import MainPage
from shop_page import CartPage
from shop_page import CheckoutPage

@pytest.fixture()
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    yield driver
    driver.quit()

def test_shop(driver):
    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")

    main_page = MainPage(driver)
    main_page.add_to_cart()
    main_page.go_to_cart()

    cart_page = CartPage(driver)
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_form("Анна", "Красноперова", "617470")
    total = checkout_page.verify_total()
    assert "$58.29" in total 