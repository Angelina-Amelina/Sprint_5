import random
import pytest
from selenium import webdriver
from urls import URL_MAIN_PAGE

@pytest.fixture(scope='function')
def driver():
    browser = webdriver.Chrome()
    browser.get(URL_MAIN_PAGE)
    yield browser
    browser.quit()
@pytest.fixture(scope='function')
def email():
    num = random.randint(100, 999)
    return f'test{num}@mail.ru'

@pytest.fixture(scope='function')
def password():
    num = random.randint(100, 999)
    return f'TEst{num}#_!'