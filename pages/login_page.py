import allure

from data import Urls
from locators.login_page_locators import LoginPageLocators
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):

    @allure.step('Открыть страницу входа')
    def open_login_page(self):
        self.open_page(Urls.LOGIN_PAGE)

    @allure.step('Ввести email')
    def fill_email(self, email):
        self.fill_field(LoginPageLocators.EMAIL_FIELD, email)

    @allure.step('Ввести пароль')
    def fill_password(self, password):
        self.fill_field(LoginPageLocators.PASSWORD_FIELD, password)

    @allure.step('Нажать кнопку «Войти»')
    def click_login_button(self):
        self.click_element(LoginPageLocators.LOGIN_BUTTON)

    @allure.step('Войти в систему')
    def login(self, email, password):
        self.open_login_page()
        self.fill_email(email)
        self.fill_password(password)
        self.click_login_button()
        self.wait_for_element(MainPageLocators.PLACE_ORDER_BUTTON)