from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from locators import ConstructorLocators, LoginPageLocators, MainPageLocators

class TestConstructor:

    def test_go_to_constructor_from_personal_account(self, driver, url, login_data):
        email = login_data[0]
        password = login_data[1]
        driver.get(f'{url}/login')

        driver.find_element(By.XPATH, LoginPageLocators.INPUT_EMAIL).send_keys(email)
        driver.find_element(By.CSS_SELECTOR, LoginPageLocators.INPUT_PASSWORD).send_keys(password)
        driver.find_element(By.XPATH, LoginPageLocators.BTN_LOGIN).click()

        driver.find_element(By.XPATH, MainPageLocators.BTN_PERSONAL_CABINET).click()        
        driver.find_element(By.XPATH, ConstructorLocators.BTN_CONSTRUCTOR).click()

        container_show = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, 
            ConstructorLocators.CONTAINER_CONSTRUCTOR)))
        assert container_show.is_displayed()

    def test_go_to_constructor_from_personal_account_click_logo(self, driver, url, login_data):
        email = login_data[0]
        password = login_data[1]
        driver.get(f'{url}/login')

        driver.find_element(By.XPATH, LoginPageLocators.INPUT_EMAIL).send_keys(email)
        driver.find_element(By.CSS_SELECTOR, LoginPageLocators.INPUT_PASSWORD).send_keys(password)
        driver.find_element(By.XPATH, LoginPageLocators.BTN_LOGIN).click()

        driver.find_element(By.XPATH, MainPageLocators.BTN_PERSONAL_CABINET).click()        
        driver.find_element(By.CSS_SELECTOR, ConstructorLocators.LOGO).click()

        container_show = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, 
            ConstructorLocators.CONTAINER_CONSTRUCTOR)))
        assert container_show.is_displayed()

    def test_go_to_section_sauces(self, driver, url):

        driver.get(url)

        driver.find_element(By.XPATH, ConstructorLocators.BTN_SAUCES).click()

        assert 'Соусы' in driver.find_element(By.XPATH, 
            ConstructorLocators.CURRENT_TABS).text

    def test_go_to_section_fillings(self, driver, url):
        driver.get(url)

        driver.find_element(By.XPATH, ConstructorLocators.BTN_FILLINGS).click()

        assert 'Начинки' in driver.find_element(By.XPATH, 
            ConstructorLocators.CURRENT_TABS).text

    def test_go_to_section_buns(self, driver, url):
        driver.get(url)

        driver.find_element(By.XPATH, ConstructorLocators.BTN_SAUCES).click()
        driver.find_element(By.XPATH, ConstructorLocators.BTN_BUNS).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(
            (By.XPATH, "//div[contains(@class, 'tab_tab_type_current__2BEPc')]/span[text()='Булки']")))
        
        assert 'Булки' in driver.find_element(By.XPATH, 
            ConstructorLocators.CURRENT_TABS).text