
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import MainPageProfileLocators, AuthLoginLocators, LoginUserLocators
from data import email_exist_user_1, password_exist_user_1
from urls import URL_MAIN_PAGE_LOGIN

# Login пользователя
class TestLoginUser:
    def test_login_user(self, driver):
        # Нажать на кнопку «Вход и регистрация»
        driver.find_element(*AuthLoginLocators.LOGIN_REGISTER_BUTTON).click()
        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(LoginUserLocators.LOGIN_EMAIL_USER))
        # Заполнить поля «Email», «Пароль», «Повторите пароль» формы входа
        driver.find_element(*LoginUserLocators.LOGIN_EMAIL_USER).send_keys(email_exist_user_1)
        driver.find_element(*LoginUserLocators.LOGIN_PASSWORD_USER).send_keys(password_exist_user_1)
        # Нажать на кнопку «Войти»
        driver.find_element(*LoginUserLocators.LOGIN_BUTTON).click()
        # Произошёл переход на главную страницу, отображается аватар пользователя и имя User
        WebDriverWait(driver, 5).until(expected_conditions.url_to_be(URL_MAIN_PAGE_LOGIN))
        assert driver.current_url == URL_MAIN_PAGE_LOGIN

        user_avatar = WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(MainPageProfileLocators.AVATAR_USER))
        assert user_avatar.is_displayed()

        user_name = WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(MainPageProfileLocators.NAME_USER))
        assert user_name.is_displayed()

