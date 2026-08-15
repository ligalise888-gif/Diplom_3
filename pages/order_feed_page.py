import allure

from data import Urls
from locators.order_feed_locators import OrderFeedLocators
from pages.base_page import BasePage


class OrderFeedPage(BasePage):

    @allure.step('Открыть страницу «Лента заказов»')
    def open_order_feed_page(self):
        self.open_page(Urls.ORDER_FEED_PAGE)

    @allure.step('Получить значение счётчика «Выполнено за всё время»')
    def get_total_counter(self):
        return self.get_element_text(OrderFeedLocators.TOTAL_COUNTER)

    @allure.step('Получить значение счётчика «Выполнено за сегодня»')
    def get_today_counter(self):
        return self.get_element_text(OrderFeedLocators.TODAY_COUNTER)

    @allure.step('Дождаться изменения счётчика «Выполнено за всё время»')
    def wait_for_total_counter_change(self, old_value):
        self.wait_for_text_change(OrderFeedLocators.TOTAL_COUNTER, old_value)

    @allure.step('Дождаться изменения счётчика «Выполнено за сегодня»')
    def wait_for_today_counter_change(self, old_value):
        self.wait_for_text_change(OrderFeedLocators.TODAY_COUNTER, old_value)

    @allure.step('Получить список номеров заказов в разделе «В работе»')
    def get_orders_in_progress(self):
        elements = self.driver.find_elements(*OrderFeedLocators.ORDER_IN_PROGRESS)
        return [element.text for element in elements]

    @allure.step('Проверить, что номер заказа появился в разделе «В работе»')
    def is_order_in_progress(self, order_number):
        return self.wait.until(
            lambda d: any(order_number in text for text in self.get_orders_in_progress())
        )