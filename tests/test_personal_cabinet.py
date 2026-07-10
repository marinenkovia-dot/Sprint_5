
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By

from locators import PersonalCabinetLocators, LoginPageLocators, MainPageLocators

class TestPersonalCabinet:

    def test_click_to_go_personal_cabinet(self, driver, url, login_data):
        email = login_data[0]
        password = login_data[1]
        driver.get(f'{url}/login')

        driver.find_element(By.XPATH, LoginPageLocators.INPUT_EMAIL).send_keys(email)
        driver.find_element(By.CSS_SELECTOR, LoginPageLocators.INPUT_PASSWORD).send_keys(password)
        driver.find_element(By.XPATH, LoginPageLocators.BTN_LOGIN).click()

        driver.find_element(By.XPATH, MainPageLocators.BTN_PERSONAL_CABINET).click()
        
        assert 'Выход' == driver.find_element(By.XPATH, PersonalCabinetLocators.BTN_LOGOUT).text

    def test_logout(self, driver, url, login_data):
        email = login_data[0]
        password = login_data[1]
        driver.get(f'{url}/login')

        driver.find_element(By.XPATH, LoginPageLocators.INPUT_EMAIL).send_keys(email)
        driver.find_element(By.CSS_SELECTOR, LoginPageLocators.INPUT_PASSWORD).send_keys(password)
        driver.find_element(By.XPATH, LoginPageLocators.BTN_LOGIN).click()

        driver.find_element(By.XPATH, MainPageLocators.BTN_PERSONAL_CABINET).click()

        driver.find_element(By.XPATH, PersonalCabinetLocators.BTN_LOGOUT).click()

        WebDriverWait(driver, 5).until(lambda d: d.current_url == f'{url}/login')
        assert "login" in driver.current_url