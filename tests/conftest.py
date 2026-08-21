
import pytest
from selenium import webdriver
from urls import URL_MAIN_PAGE

@pytest.fixture(scope='function')
def driver():
    browser = webdriver.Chrome()
    browser.get(URL_MAIN_PAGE)
    yield browser
    browser.quit()