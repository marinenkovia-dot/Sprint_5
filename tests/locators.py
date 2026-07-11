class MainPageLocators:
    BTN_LOGIN_MAIN = "//button[text()='Войти в аккаунт']"                           # Кнопка Войти в аккаунт
    BTN_PERSONAL_CABINET = "//p[text()='Личный Кабинет']"                           # Кнопка Личный кабинет
    BTN_PLACE_ORDER = "//button[text()='Оформить заказ']"                           # Кнопка Оформить заказ

class LoginPageLocators:
    INPUT_EMAIL = "//label[text()='Email']/parent::div//input"                      # Поле Email
    INPUT_PASSWORD = "input[name='Пароль']"                                         # Поле Пароль
    BTN_LOGIN = "//button[text()='Войти']"                                          # Кнопка входа
    LINK_REGISTER_FROM_LOGIN = "a[href='/register']"                                # Ссылка Зарегистрироваться из формы входа

class RegisterPageLocators:
    INPUT_NAME = "input[name='name']"                                               # Поле Имя
    INPUT_EMAIL = "//label[text()='Email']/parent::div//input"                      # Поле Email
    INPUT_PASSWORD = "input[name='Пароль']"                                         # Поле Пароль
    BTN_REGISTER = "//button[text()='Зарегистрироваться']"                          # Кнопка регистрации
    ERROR_PASSWORD = "//p[text()='Некорректный пароль']"                            # Сообщение об ошибке пароля
    BTN_LOGIN = "//a[text()='Войти']"                                               # Кнопка Войти

class PersonalCabinetLocators:
    BTN_LOGOUT = "//button[text()='Выход']"                                         # Кнопка «Выйти»

class ConstructorLocators:
    CURRENT_TABS = "//div[contains(@class, 'tab_tab_type_current__2BEPc')]/span"                        # Текущая вкладка
    CURRENT_TABS_BUNS = "//div[contains(@class, 'tab_tab_type_current__2BEPc')]/span[text()='Булки']"   # Текущая вкладка Булки
    BTN_SAUCES = "//span[text()= 'Соусы']"                                                              # Вкладка соусы 
    BTN_FILLINGS =  "//span[text()= 'Начинки']"                                                         # Вкладка Начинки
    BTN_BUNS = "//span[text()= 'Булки']"                                                                # Вкладка Булки
    BTN_CONSTRUCTOR = "//p[text()='Конструктор']"                                                       # Кнопка Конструктор из ЛК
    CONTAINER_CONSTRUCTOR = "[class*='ingredients__menuContainer']"                                     # Контейнер конструктора
    LOGO = "div.AppHeader_header__logo__2D0X2 > a"                                                      # Логотип
    
