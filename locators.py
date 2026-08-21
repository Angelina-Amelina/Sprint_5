from selenium.webdriver.common.by import By

class AuthLoginLocators:
    # Кнопка "Вход и регистрация"
    LOGIN_REGISTER_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")

class RegistrationAccountLocators:
    # Кнопка "Нет аккаунта" при создании аккаунта
    NOT_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']")
    # Поле ввода email при создании аккаунта
    EMAIL_INPUT = (By.XPATH, "//input[@placeholder='Введите Email']")
    # Поле ввода пароля при создании аккаунта
    PASSWORD_INPUT = (By.XPATH, "//input[@placeholder='Пароль']")
    # Поле ввода подтверждения пароля при создании аккаунта
    CONFIRM_PASSWORD = (By.XPATH, "//input[@placeholder='Повторите пароль']")
    # Кнопка "Создать аккаунт"
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Создать аккаунт']")

class MainPageProfileLocators:
    # Иконка аватара пользователя на главной странице
    AVATAR_USER = (By.CSS_SELECTOR, "svg.svgSmall")
    # Кнопка аватара пользователя для перехода в профиль
    AVATAR_BUTTON = (By.XPATH, '//button[contains(@class, "circleSmall")]')
    # Имя пользователя на главной странице
    NAME_USER = (By.CSS_SELECTOR, "h3.profileText.name")
    # Кнопка "Выйти"
    LOGOUT_BUTTON = (By.XPATH, '//button[contains(text(), "Выйти")]')

class ErrorFieldProfileLocators:
    # Поле ввода email красное
    EMAIL_RED_FIELD = (By.XPATH, '//div[contains(@class, "inputError")]//input[@name="email"]')
    # Поле ввода пароля красное
    PASSWORD_RED_FIELD = (By.XPATH, '//div[contains(@class, "inputError")]//input[@name="password"]')
    # Поле ввода подтверждения пароля красное
    CONFIRM_PASSWORD_RED_FIELD = (By.XPATH, '//div[contains(@class, "inputError")]//input[@name="submitPassword"]')
    # Ошибка под полем email
    ERROR_EMAIL_FIELD = (By.XPATH, "//span[contains(@class, 'input_span__') and text()='Ошибка']")

class LoginUserLocators:
    # Поле ввода email в форме входа
    LOGIN_EMAIL_USER = (By.XPATH, '//form//div[contains(@class, "popUp_inputColumn__")]//input[@name="email"]')
    # Поле ввода пароля в форме входа
    LOGIN_PASSWORD_USER = (By.XPATH, '//form//div[contains(@class, "popUp_inputColumn__")]//input[@name="password"]')
    # Кнопка "Войти" в форме входа
    LOGIN_BUTTON = (By.XPATH, '//button[text()="Войти"]')

class CreateAdLocators:
    CREATE_AD_BUTTON = (By.XPATH,"//button[text()='Разместить объявление']")
    MODAL_TITLE_AD = (By.XPATH, '//h1[contains(text(), "Чтобы разместить объявление, авторизуйтесь")]')

class CreateAdFormLocators:
    # Поле ввода названия товара
    NAME_INPUT = (By.XPATH, '//input[@placeholder="Название"]')
    # Поле ввода описания товара
    DESCRIPTION_INPUT = (By.XPATH, '//textarea[@placeholder="Описание товара"]')
    # Поле ввода стоимости товара
    PRICE_INPUT = (By.XPATH, '//input[@placeholder="Стоимость"]')

    # Дропдаун выбора товаров
    DROPDOWN_CATEGORY_INPUT = (By.XPATH, '//input[@name="category"]/following-sibling::button')
    # Выбор категори товара из дропдауна
    DROPDOWN_CATEGORY_BOOK = (By.XPATH, "//button[contains(@class, 'dropDownMenu_btn')]//span[text()='Книги']")

    # Дропдаун выбора города
    DROPDOWN_CITY_INPUT = (By.XPATH, '//input[@name="city"]/following-sibling::button')
    # Выбор города из дропдауна
    DROPDOWN_CITY_SPB = (By.XPATH, "//button[contains(@class, 'dropDownMenu_btn')]//span[contains(text(), 'Санкт-Петербург')]")

    # Выбор состояния товара - 'Новый', 'Б/у'
    RADIOBUTTON_NEW = (By.XPATH, '//input[@name="condition" and @value="Новый"]')
    RADIOBUTTON_USED = (By.XPATH, '//input[@name="condition" and @value="Б/У"]')

    # Кнопка "Опубликовать"
    PUBLISH_BUTTON = (By.XPATH, '//button[text()="Опубликовать"]')

class MyListingsLocators:
    # Раздел "Мои объявления"
    MY_LISTING_BLOCK = (By.XPATH, '//h1[text() = "Мои объявления"]')
    # Опубликованное объявление (находит последнее загруженное) - отображается в самом конце в разделе "Мои объявления"
    MY_LISTING_PUBLISH = (By.XPATH, "(//div[contains(@class, 'card')])[last()]//h2")
    # Опубликованное объявление (находит самое первое загруженное) - отображается в самом начале в разделе "Мои объявления"
    MY_LISTING_PUBLISH_FIRST = (By.XPATH, "(//div[contains(@class, 'card')])[1]//h2")
