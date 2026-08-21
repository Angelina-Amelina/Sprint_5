
import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import AuthLoginLocators, RegistrationAccountLocators, ErrorFieldProfileLocators
from data import email_invalid
from helpers import random_password


# Регистрация пользователя c email не по маске *******@*******.***
class TestRegistrationUserEmail:
    @pytest.mark.parametrize('email', email_invalid)
    def test_registration_new_user_not_masks_email(self, driver, email):
        # Нажать кнопку «Вход и регистрация»
        driver.find_element(*AuthLoginLocators.LOGIN_REGISTER_BUTTON).click()
        WebDriverWait(driver, 5).until(
            expected_conditions.element_to_be_clickable(RegistrationAccountLocators.NOT_ACCOUNT_BUTTON))
        # Нажать кнопку «Нет аккаунта»
        driver.find_element(*RegistrationAccountLocators.NOT_ACCOUNT_BUTTON).click()
        # Подождать, когда будет виден элемент поля «Email»
        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(RegistrationAccountLocators.EMAIL_INPUT))
        # Сохранить данные в переменную
        user_password = random_password()
        # Заполнить поля «Email», «Пароль», «Повторите пароль» формы регистрации
        driver.find_element(*RegistrationAccountLocators.EMAIL_INPUT).send_keys(email_invalid)
        driver.find_element(*RegistrationAccountLocators.PASSWORD_INPUT).send_keys(user_password)
        driver.find_element(*RegistrationAccountLocators.CONFIRM_PASSWORD).send_keys(user_password)
        # Нажать на кнопку «Создать аккаунт»
        driver.find_element(*RegistrationAccountLocators.CREATE_ACCOUNT_BUTTON).click()
        # Поля «Email», «Пароль», «Повторите пароль» выделены красным, под полем Email отображается сообщение «Ошибка»
        email_field = WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(ErrorFieldProfileLocators.EMAIL_RED_FIELD))
        assert email_field.is_displayed()

        password_field = WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(ErrorFieldProfileLocators.PASSWORD_RED_FIELD))
        assert password_field.is_displayed()

        confirm_password_field = WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(ErrorFieldProfileLocators.CONFIRM_PASSWORD_RED_FIELD))
        assert confirm_password_field.is_displayed()

        error_email_message = WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(ErrorFieldProfileLocators.ERROR_EMAIL_FIELD))
        assert error_email_message.is_displayed()
