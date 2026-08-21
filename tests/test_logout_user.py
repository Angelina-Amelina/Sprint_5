
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import MainPageProfileLocators, AuthLoginLocators, LoginUserLocators
from data import email_exist_user_1, password_exist_user_1
from urls import URL_MAIN_PAGE_LOGIN, URL_MAIN_PAGE

# Logout пользователя
class TestLogoutUser:
    def test_logout_user(self, driver):
        # Нажать кнопку «Вход и регистрация»
        driver.find_element(*AuthLoginLocators.LOGIN_REGISTER_BUTTON).click()
        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(LoginUserLocators.LOGIN_EMAIL_USER))
        # Заполнить поля «Email», «Пароль», «Повторите пароль» формы входа
        driver.find_element(*LoginUserLocators.LOGIN_EMAIL_USER).send_keys(email_exist_user_1)
        driver.find_element(*LoginUserLocators.LOGIN_PASSWORD_USER).send_keys(password_exist_user_1)
        # Нажать на кнопку «Войти»
        driver.find_element(*LoginUserLocators.LOGIN_BUTTON).click()
        # Переход на главную страницу
        WebDriverWait(driver, 5).until(expected_conditions.url_to_be(URL_MAIN_PAGE_LOGIN))
        # Нажать на кнопку аватара пользователя
        WebDriverWait(driver, 5).until(
            expected_conditions.element_to_be_clickable(MainPageProfileLocators.AVATAR_USER)).click()
        # Нажать на кнопку «Выйти»
        WebDriverWait(driver, 5).until(
            expected_conditions.element_to_be_clickable(MainPageProfileLocators.LOGOUT_BUTTON)).click()
        # Меняется url главной страницы
        WebDriverWait(driver, 5).until(expected_conditions.url_to_be(URL_MAIN_PAGE))
        # Отображается кнопка «Вход и регистрация», аватар пользователя и имя User не отображается
        login_button = WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(AuthLoginLocators.LOGIN_REGISTER_BUTTON))
        assert login_button.is_displayed()

        user_avatar = WebDriverWait(driver, 5).until(
            expected_conditions.invisibility_of_element_located(MainPageProfileLocators.AVATAR_USER))
        assert user_avatar is True

        user_name = WebDriverWait(driver, 5).until(
            expected_conditions.invisibility_of_element_located(MainPageProfileLocators.NAME_USER))
        assert user_name is True


