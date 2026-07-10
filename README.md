# Sprint_5 — автотесты для Stellar Burgers (Selenium)
## Выбор браузера (Chrome, Firefox)
- Отредактировань переменную browser в файле conftest.py
## Изменить базовый URL или данные для входа
- Отредактировать переменную base_url в файле conftest.py
- Отредактировать переменные email, password в файле conftest.py

## Тесты
- Регистрация (test_registration.py)
    -Успешная регистрация (test_successful_registration)
    -Регистрация с ошибкой пароля, менее 6 символов (test_invalid_password_shows_error)
- Вход разными способами (test_login.py)
    -Вход по кнопке Войти в аккаунт на главной (test_login_from_main_page)
    -Вход через кнопку Личный кабинет (test_login_via_personal_cabinet_button)
    -Вход через кнопку в форме регистрации (test_login_via_button_registration_form)
    -Вход через кнопку в форме восстановления пароля (test_login_via_button_password_recovery_form)
- Личный кабинет (test_personal_cabinet.py)
    -Переход по клику в личный кабинет (test_click_to_go_personal_cabinet)
    -Выход из аккаунта (test_logout)
-  Тест конструктора (test_constructor.py)
    -Переход из Личного кабинета по клику на «Конструктор» (test_go_to_constructor_from_personal_account)
    -Переход из Личного кабинета по клику на логотип Stellar Burgers (test_go_to_constructor_from_personal_account_click_logo)
    -Проверка вкладок конструктора 
        -Булки (test_go_to_section_buns)
        -Соусы (test_go_to_section_sauces)
        -Начинки (test_go_to_section_fillings)

## Установка зависимостей
```bash
pip install -r requirements.txt
