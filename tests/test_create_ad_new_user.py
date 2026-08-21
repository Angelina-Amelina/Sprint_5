
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import CreateAdLocators

# Создание объявления неавторизованным пользователем
class TestCreateAd:
    def test_create_ad_new_user(self, driver):
        # Дождаться отображения кнопки «Разместить объявление»
        create_ad_button = WebDriverWait(driver, 5).until(
            expected_conditions.element_to_be_clickable(CreateAdLocators.CREATE_AD_BUTTON))
        # Нажать на кнопку «Разместить объявление»
        driver.execute_script("arguments[0].click();", create_ad_button)
        # Отображается модальное окно с заголовком «Чтобы разместить объявление, авторизуйтесь»
        modal_form_ad = WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(CreateAdLocators.MODAL_TITLE_AD))
        assert modal_form_ad.is_displayed()
