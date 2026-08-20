
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import AuthLoginLocators, RegistrationAccountLocators, ErrorFieldProfileLocators
from data import email_exist_user_1, password_exist_user_1, confirm_exist_user_1

# Регистрация уже существующего пользователя
class TestRegistrationExistUser:
    def test_registration_existing_user(self, driver):
        # Нажать кнопку «Вход и регистрация»
        driver.find_element(*AuthLoginLocators.LOGIN_REGISTER_BUTTON).click()
        WebDriverWait(driver, 10).until(
            expected_conditions.element_to_be_clickable(RegistrationAccountLocators.NOT_ACCOUNT_BUTTON))
        # Нажать кнопку «Нет аккаунта»
        driver.find_element(*RegistrationAccountLocators.NOT_ACCOUNT_BUTTON).click()
        # Дождаться, когда появится поле ввода «Email»
        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(RegistrationAccountLocators.EMAIL_INPUT))
        # Заполнить поля «Email», «Пароль», «Повторите пароль» формы регистрации
        driver.find_element(*RegistrationAccountLocators.EMAIL_INPUT).send_keys(email_exist_user_1)
        driver.find_element(*RegistrationAccountLocators.PASSWORD_INPUT).send_keys(password_exist_user_1)
        driver.find_element(*RegistrationAccountLocators.CONFIRM_PASSWORD).send_keys(confirm_exist_user_1)
        # Нажать на кнопку «Создать аккаунт»
        driver.find_element(*RegistrationAccountLocators.CREATE_ACCOUNT_BUTTON).click()
        # Поля «Email», «Пароль», «Повторите пароль» выделены красным, под полем Email отображается сообщение «Ошибка»
        email_field = WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(ErrorFieldProfileLocators.EMAIL_RED_FIELD))
        assert email_field.is_displayed()

        password_field = WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(ErrorFieldProfileLocators.PASSWORD_RED_FIELD))
        assert password_field.is_displayed()

        confirm_password_field = WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(ErrorFieldProfileLocators.CONFIRM_PASSWORD_RED_FIELD))
        assert confirm_password_field.is_displayed()

        error_email_message = WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(ErrorFieldProfileLocators.ERROR_EMAIL_FIELD))
        assert error_email_message.is_displayed()

