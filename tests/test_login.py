
from selenium.webdriver.common.by import By

from locators import MainPageLocators, LoginPageLocators, RegisterPageLocators

class TestLogin:

    def test_login_from_main_page(self, driver, url, login_data):
        email = login_data[0]
        password = login_data[1]
        driver.get(url)
        driver.find_element(By.XPATH, MainPageLocators.BTN_LOGIN_MAIN).click()

        driver.find_element(By.XPATH, LoginPageLocators.INPUT_EMAIL).send_keys(email)
        driver.find_element(By.CSS_SELECTOR, LoginPageLocators.INPUT_PASSWORD).send_keys(password)
        driver.find_element(By.XPATH, LoginPageLocators.BTN_LOGIN).click()

        assert "Оформить заказ" in driver.find_element(By.XPATH, MainPageLocators.BTN_PLACE_ORDER).text

    def test_login_via_personal_cabinet_button(self, driver, url, login_data):
        email = login_data[0]
        password = login_data[1]
        driver.get(url)
        driver.find_element(By.XPATH, MainPageLocators.BTN_PERSONAL_CABINET).click()

        driver.find_element(By.XPATH, LoginPageLocators.INPUT_EMAIL).send_keys(email)
        driver.find_element(By.CSS_SELECTOR, LoginPageLocators.INPUT_PASSWORD).send_keys(password)
        driver.find_element(By.XPATH, LoginPageLocators.BTN_LOGIN).click()

        assert "Оформить заказ" in driver.find_element(By.XPATH, MainPageLocators.BTN_PLACE_ORDER).text

    def test_login_via_button_registration_form(self, driver, url, login_data):
        email = login_data[0]
        password = login_data[1]
        driver.get(f"{url}/register")
        driver.find_element(By.XPATH, RegisterPageLocators.BTN_LOGIN).click()

        driver.find_element(By.XPATH, LoginPageLocators.INPUT_EMAIL).send_keys(email)
        driver.find_element(By.CSS_SELECTOR, LoginPageLocators.INPUT_PASSWORD).send_keys(password)
        driver.find_element(By.XPATH, LoginPageLocators.BTN_LOGIN).click()

        assert "Оформить заказ" in driver.find_element(By.XPATH, MainPageLocators.BTN_PLACE_ORDER).text

    def test_login_via_button_password_recovery_form(self, driver, url, login_data):
        email = login_data[0]
        password = login_data[1]
        driver.get(f"{url}/forgot-password")
        driver.find_element(By.XPATH, RegisterPageLocators.BTN_LOGIN).click()

        driver.find_element(By.XPATH, LoginPageLocators.INPUT_EMAIL).send_keys(email)
        driver.find_element(By.CSS_SELECTOR, LoginPageLocators.INPUT_PASSWORD).send_keys(password)
        driver.find_element(By.XPATH, LoginPageLocators.BTN_LOGIN).click()

        assert "Оформить заказ" in driver.find_element(By.XPATH, MainPageLocators.BTN_PLACE_ORDER).text    