
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import (AuthLoginLocators,
                      MainPageProfileLocators,
                      LoginUserLocators,
                      CreateAdLocators,
                      CreateAdFormLocators,
                      MyListingsLocators
                      )
from data import (email_exist_user_2,
                  password_exist_user_2,
                  name_product_1,
                  description_product_1,
                  price_product_1
                  )
from urls import URL_PROFILE, URL_MAIN_PAGE

# Создание объявления авторизованным пользователем
class TestCreateAdExistUser:
    def test_create_ad_existing_user(self, driver):
        # Нажать на кнопку «Вход и регистрация»
        driver.find_element(*AuthLoginLocators.LOGIN_REGISTER_BUTTON).click()
        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(LoginUserLocators.LOGIN_EMAIL_USER))
        # Заполнить поля «Email», «Пароль», «Повторите пароль» формы входа
        driver.find_element(*LoginUserLocators.LOGIN_EMAIL_USER).send_keys(email_exist_user_2)
        driver.find_element(*LoginUserLocators.LOGIN_PASSWORD_USER).send_keys(password_exist_user_2)
        # Нажать на кнопку «Войти»
        driver.find_element(*LoginUserLocators.LOGIN_BUTTON).click()
        # Дождаться появления аватара пользователя на главной странице
        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(MainPageProfileLocators.AVATAR_USER))
        # Дождаться отображения кнопки «Разместить объявление»
        create_ad_button = WebDriverWait(driver, 5).until(
            expected_conditions.element_to_be_clickable(CreateAdLocators.CREATE_AD_BUTTON))
        # Нажать на кнопку «Разместить объявление»
        driver.execute_script("arguments[0].click();", create_ad_button)
        # Дождаться появления поля «Название» на странице размещения объявления
        WebDriverWait(driver, 10).until(
                expected_conditions.visibility_of_element_located(CreateAdFormLocators.NAME_INPUT))
        # Заполнить поля «Название», «Описание товара», «Стоимость»
        driver.find_element(*CreateAdFormLocators.NAME_INPUT).send_keys(name_product_1)
        driver.find_element(*CreateAdFormLocators.DESCRIPTION_INPUT).send_keys(description_product_1)
        driver.find_element(*CreateAdFormLocators.PRICE_INPUT).send_keys(price_product_1)
        # Нажать на Dropdown «Категория» товара
        dropdown_category = driver.find_element(*CreateAdFormLocators.DROPDOWN_CATEGORY_INPUT)
        driver.execute_script("arguments[0].click();", dropdown_category)
        # Дождаться появления категории товара и нажать на нее - "Книги"
        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(CreateAdFormLocators.DROPDOWN_CATEGORY_BOOK)).click()
        # Нажать на Dropdown «Город»
        dropdown_city = driver.find_element(*CreateAdFormLocators.DROPDOWN_CITY_INPUT)
        driver.execute_script("arguments[0].click();", dropdown_city)
        # Дождаться появления списка городов и нажать на него - "Санкт-Петербург"
        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(CreateAdFormLocators.DROPDOWN_CITY_SPB)).click()
        # Выбрать RadioButton «Состояние товара» - Б/у
        radiobutton_used = driver.find_element(*CreateAdFormLocators.RADIOBUTTON_USED)
        driver.execute_script("arguments[0].click();", radiobutton_used)
        # Нажать на кнопку «Опубликовать»
        driver.find_element(*CreateAdFormLocators.PUBLISH_BUTTON).click()
        # Переход на главную страницу
        WebDriverWait(driver, 5).until(expected_conditions.url_to_be(URL_MAIN_PAGE))
        # Нажать на кнопку профиля пользователя на главной странице
        driver.find_element(*MainPageProfileLocators.AVATAR_BUTTON).click()
        # Переход на страницу профиля пользователя
        WebDriverWait(driver, 5).until(expected_conditions.url_to_be(URL_PROFILE))
        # Проскролить до блока «Мои объявления»
        listing_block = driver.find_element(*MyListingsLocators.MY_LISTING_BLOCK)
        driver.execute_script("arguments[0].scrollIntoView();", listing_block)
        # В блоке «Мои объявления» отображается созданное объявление - последнее
        my_last_listing = WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(MyListingsLocators.MY_LISTING_PUBLISH))
        assert my_last_listing.is_displayed()


