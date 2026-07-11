
from selenium.webdriver.common.by import By

from locators import MainPageLocators, LoginPageLocators, RegisterPageLocators
import cfg

class TestLogin:
    url = cfg.url()
    login_data = cfg.login_data()

    def test_login_from_main_page(self, driver):
        email = self.login_data[0]
        password = self.login_data[1]
        driver.get(self.url)
        driver.find_element(By.XPATH, MainPageLocators.BTN_LOGIN_MAIN).click()

        driver.find_element(By.XPATH, LoginPageLocators.INPUT_EMAIL).send_keys(email)
        driver.find_element(By.CSS_SELECTOR, LoginPageLocators.INPUT_PASSWORD).send_keys(password)
        driver.find_element(By.XPATH, LoginPageLocators.BTN_LOGIN).click()

        assert "Оформить заказ" in driver.find_element(By.XPATH, MainPageLocators.BTN_PLACE_ORDER).text

    def test_login_via_personal_cabinet_button(self, driver):
        email = self.login_data[0]
        password = self.login_data[1]
        driver.get(self.url)
        driver.find_element(By.XPATH, MainPageLocators.BTN_PERSONAL_CABINET).click()

        driver.find_element(By.XPATH, LoginPageLocators.INPUT_EMAIL).send_keys(email)
        driver.find_element(By.CSS_SELECTOR, LoginPageLocators.INPUT_PASSWORD).send_keys(password)
        driver.find_element(By.XPATH, LoginPageLocators.BTN_LOGIN).click()

        assert "Оформить заказ" in driver.find_element(By.XPATH, MainPageLocators.BTN_PLACE_ORDER).text

    def test_login_via_button_registration_form(self, driver):
        email = self.login_data[0]
        password = self.login_data[1]
        driver.get(f"{self.url}/register")
        driver.find_element(By.XPATH, RegisterPageLocators.BTN_LOGIN).click()

        driver.find_element(By.XPATH, LoginPageLocators.INPUT_EMAIL).send_keys(email)
        driver.find_element(By.CSS_SELECTOR, LoginPageLocators.INPUT_PASSWORD).send_keys(password)
        driver.find_element(By.XPATH, LoginPageLocators.BTN_LOGIN).click()

        assert "Оформить заказ" in driver.find_element(By.XPATH, MainPageLocators.BTN_PLACE_ORDER).text

    def test_login_via_button_password_recovery_form(self, driver):
        email = self.login_data[0]
        password = self.login_data[1]
        driver.get(f"{self.url}/forgot-password")
        driver.find_element(By.XPATH, RegisterPageLocators.BTN_LOGIN).click()

        driver.find_element(By.XPATH, LoginPageLocators.INPUT_EMAIL).send_keys(email)
        driver.find_element(By.CSS_SELECTOR, LoginPageLocators.INPUT_PASSWORD).send_keys(password)
        driver.find_element(By.XPATH, LoginPageLocators.BTN_LOGIN).click()

        assert "Оформить заказ" in driver.find_element(By.XPATH, MainPageLocators.BTN_PLACE_ORDER).text    