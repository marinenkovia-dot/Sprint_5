import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

browser = 'Chrome'
base_url = 'https://stellarburgers.education-services.ru'
email, password = 'ivan_marinenkov_50_666@yandex.ru', '123qwer'

@pytest.fixture
def driver():
    if browser == 'Chrome':
        options = ChromeOptions()
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        driver = webdriver.Chrome(options=options)
        driver.implicitly_wait(5)
        yield driver
        driver.quit()

    if browser == 'Firefox':
        options = FirefoxOptions()
        driver = webdriver.Firefox(options=options)
        driver.implicitly_wait(5)
        yield driver
        driver.quit()

@pytest.fixture
def url():
    return base_url

@pytest.fixture
def login_data():
    return email, password