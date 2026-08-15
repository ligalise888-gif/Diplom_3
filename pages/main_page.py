import allure

from data import Urls
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Открыть главную страницу')
    def open_main_page(self):
        self.open_page(Urls.BASE_URL)

    @allure.step('Нажать на раздел «Конструктор»')
    def click_constructor(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_LINK)

    @allure.step('Нажать на раздел «Лента заказов»')
    def click_order_feed(self):
        self.click_element(MainPageLocators.ORDER_FEED_LINK)

    @allure.step('Нажать на «Личный кабинет»')
    def click_personal_account(self):
        self.click_element(MainPageLocators.PERSONAL_ACCOUNT_LINK)

    @allure.step('Проверить, что открыт конструктор бургера')
    def is_constructor_displayed(self):
        return self.is_element_visible(MainPageLocators.CONSTRUCTOR_HEADER)

    @allure.step('Нажать на первый ингредиент')
    def click_first_ingredient(self):
        self.click_element(MainPageLocators.FIRST_INGREDIENT)

    @allure.step('Проверить, что открылось окно с деталями ингредиента')
    def is_ingredient_modal_displayed(self):
        return self.is_element_visible(MainPageLocators.INGREDIENT_MODAL)

    @allure.step('Закрыть окно с деталями ингредиента')
    def close_ingredient_modal(self):
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)
        self.wait_for_invisibility(MainPageLocators.OPENED_MODAL)

    @allure.step('Проверить, что окно с деталями ингредиента закрыто')
    def is_ingredient_modal_closed(self):
        return self.wait_for_invisibility(MainPageLocators.OPENED_MODAL)

    @allure.step('Получить значение счётчика первого ингредиента')
    def get_first_ingredient_counter(self):
        return self.get_element_text(MainPageLocators.FIRST_INGREDIENT_COUNTER)

    @allure.step('Перетащить первый ингредиент в конструктор')
    def drag_first_ingredient_to_constructor(self):
        ingredient = self.wait_for_element(MainPageLocators.FIRST_INGREDIENT)
        target = self.wait_for_element(MainPageLocators.BURGER_CONSTRUCTOR_AREA)
        self.drag_and_drop(ingredient, target)

    @allure.step('Нажать кнопку «Оформить заказ»')
    def click_place_order(self):
        self.click_element(MainPageLocators.PLACE_ORDER_BUTTON)

    @allure.step('Получить номер оформленного заказа')
    def get_order_number(self):
        self.wait.until(lambda d: d.find_element(*MainPageLocators.ORDER_NUMBER).text != '9999')
        return self.get_element_text(MainPageLocators.ORDER_NUMBER)

    @allure.step('Закрыть окно с номером заказа')
    def close_order_modal(self):
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)
        self.wait_for_invisibility(MainPageLocators.OPENED_MODAL)