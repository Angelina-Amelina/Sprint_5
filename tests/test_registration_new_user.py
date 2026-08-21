
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import AuthLoginLocators, RegistrationAccountLocators, MainPageProfileLocators
from urls import URL_MAIN_PAGE_REGISTRATION
from helpers import random_email, random_password


# Регистрация пользователя
class TestRegistrationUser:
    def test_registration_new_user (self, driver):
        # Нажать кнопку «Вход и регистрация»
        driver.find_element(*AuthLoginLocators.LOGIN_REGISTER_BUTTON).click()
        WebDriverWait(driver, 5).until(
            expected_conditions.element_to_be_clickable(RegistrationAccountLocators.NOT_ACCOUNT_BUTTON))
        # Нажать кнопку «Нет аккаунта»
        driver.find_element(*RegistrationAccountLocators.NOT_ACCOUNT_BUTTON).click()
        # Дождаться, когда появится поле ввода «Email»
        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(RegistrationAccountLocators.EMAIL_INPUT))
        # Сохранить данные в переменные
        user_email = random_email()
        user_password = random_password()
        # Заполнить поля «Email», «Пароль», «Повторите пароль» формы регистрации
        driver.find_element(*RegistrationAccountLocators.EMAIL_INPUT).send_keys(user_email)
        driver.find_element(*RegistrationAccountLocators.PASSWORD_INPUT).send_keys(user_password)
        driver.find_element(*RegistrationAccountLocators.CONFIRM_PASSWORD).send_keys(user_password)
        # Нажать на кнопку «Создать аккаунт»
        driver.find_element(*RegistrationAccountLocators.CREATE_ACCOUNT_BUTTON).click()
        # Произошёл переход на главную страницу, отображается аватар пользователя и имя User
        WebDriverWait(driver, 5).until(expected_conditions.url_to_be(URL_MAIN_PAGE_REGISTRATION))
        assert driver.current_url == URL_MAIN_PAGE_REGISTRATION

        user_avatar = WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(MainPageProfileLocators.AVATAR_USER))
        assert user_avatar.is_displayed()

        user_name = WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(MainPageProfileLocators.NAME_USER))
        assert user_name.is_displayed()



