import pytest
import requests
from selenium import webdriver

from data import Urls
from helpers import generate_user_data


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    if request.param == 'chrome':
        options = webdriver.ChromeOptions()
        options.add_argument('--window-size=1920,1080')
        web_driver = webdriver.Chrome(options=options)
    else:
        options = webdriver.FirefoxOptions()
        options.add_argument('--width=1920')
        options.add_argument('--height=1080')
        web_driver = webdriver.Firefox(options=options)

    yield web_driver

    web_driver.quit()


@pytest.fixture
def registered_user():
    user = generate_user_data()
    response = requests.post(Urls.REGISTER_API, json=user)
    assert response.status_code == 200, f'Не удалось создать пользователя: {response.text}'
    access_token = response.json().get('accessToken')

    yield user

    if access_token:
        requests.delete(Urls.USER_API, headers={'Authorization': access_token})