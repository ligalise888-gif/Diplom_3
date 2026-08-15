import allure

from locators.main_page_locators import MainPageLocators
from locators.order_feed_locators import OrderFeedLocators
from pages.base_page import BasePage


class OrderFeedPage(BasePage):

    @allure.step('Перейти в раздел «Лента заказов»')
    def open_order_feed_page(self):
        self.click_element(MainPageLocators.ORDER_FEED_LINK)
        self.wait_for_feed_loaded()

    @allure.step('Дождаться загрузки ленты заказов')
    def wait_for_feed_loaded(self):
        self.is_element_visible(OrderFeedLocators.ORDER_FEED_HEADER)
        self.is_element_visible(OrderFeedLocators.TOTAL_COUNTER)

    @allure.step('Получить значение счётчика «Выполнено за все время»')
    def get_total_counter(self):
        return int(self.get_element_text(OrderFeedLocators.TOTAL_COUNTER))

    @allure.step('Получить значение счётчика «Выполнено за сегодня»')
    def get_today_counter(self):
        return int(self.get_element_text(OrderFeedLocators.TODAY_COUNTER))

    @allure.step('Дождаться увеличения счётчика «Выполнено за все время»')
    def wait_for_total_counter_increase(self, old_value):
        self.wait.until(lambda d: self.get_total_counter() > old_value)
        return self.get_total_counter()

    @allure.step('Дождаться увеличения счётчика «Выполнено за сегодня»')
    def wait_for_today_counter_increase(self, old_value):
        self.wait.until(lambda d: self.get_today_counter() > old_value)
        return self.get_today_counter()

    @allure.step('Получить список номеров заказов в разделе «В работе»')
    def get_orders_in_progress(self):
        elements = self.driver.find_elements(*OrderFeedLocators.ORDER_IN_PROGRESS)
        return [self.normalize_order_number(element.text) for element in elements]

    @allure.step('Проверить, что номер заказа появился в разделе «В работе»')
    def is_order_in_progress(self, order_number):
        return self.wait.until(
            lambda d: self.normalize_order_number(order_number) in self.get_orders_in_progress()
        )

    @staticmethod
    def normalize_order_number(number):
        return str(number).replace('#', '').strip().lstrip('0')