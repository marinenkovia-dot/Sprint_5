
from generators import generate_email, generate_password
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By

from locators import RegisterPageLocators
import cfg
class TestRegistration:
    url = cfg.url()

    def test_successful_registration(self, driver):
        email = generate_email("ivan", "marinenkov", "50")
        password = generate_password(8)
        name = "Ivan"

        driver.get(f'{self.url}/register')

        driver.find_element(By.CSS_SELECTOR, RegisterPageLocators.INPUT_NAME).send_keys(name)
        driver.find_element(By.XPATH, RegisterPageLocators.INPUT_EMAIL).send_keys(email)
        driver.find_element(By.CSS_SELECTOR, RegisterPageLocators.INPUT_PASSWORD).send_keys(password)
        driver.find_element(By.XPATH, RegisterPageLocators.BTN_REGISTER).click()
        
        WebDriverWait(driver, 5).until(lambda d: d.current_url == f'{self.url}/login')
        
        assert "login" in driver.current_url

    def test_invalid_password_shows_error(self, driver):
        email = generate_email("ivan", "marinenkov", "50")
        password = "12345"
        name = "Ivan"

        driver.get(f'{self.url}/register')

        driver.find_element(By.CSS_SELECTOR, RegisterPageLocators.INPUT_NAME).send_keys(name)
        driver.find_element(By.XPATH, RegisterPageLocators.INPUT_EMAIL).send_keys(email)
        driver.find_element(By.CSS_SELECTOR, RegisterPageLocators.INPUT_PASSWORD).send_keys(password)
        driver.find_element(By.XPATH, RegisterPageLocators.BTN_REGISTER).click()


        error_element = driver.find_element(By.XPATH, RegisterPageLocators.ERROR_PASSWORD)
        assert error_element.is_displayed()