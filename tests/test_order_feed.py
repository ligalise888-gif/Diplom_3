import allure

from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage


class TestOrderFeed:

    @allure.title('Увеличение счётчика «Выполнено за все время» после создания заказа')
    def test_total_counter_increases_after_new_order(self, driver, registered_user):
        login_page = LoginPage(driver)
        login_page.login(registered_user['email'], registered_user['password'])

        feed_page = OrderFeedPage(driver)
        feed_page.open_order_feed_page()
        counter_before = feed_page.get_total_counter()

        main_page = MainPage(driver)
        main_page.click_constructor()
        main_page.drag_first_ingredient_to_constructor()
        main_page.click_place_order()
        main_page.get_order_number()
        main_page.close_order_modal()

        feed_page.open_order_feed_page()
        counter_after = feed_page.wait_for_total_counter_increase(counter_before)

        assert counter_after > counter_before

    @allure.title('Увеличение счётчика «Выполнено за сегодня» после создания заказа')
    def test_today_counter_increases_after_new_order(self, driver, registered_user):
        login_page = LoginPage(driver)
        login_page.login(registered_user['email'], registered_user['password'])

        feed_page = OrderFeedPage(driver)
        feed_page.open_order_feed_page()
        counter_before = feed_page.get_today_counter()

        main_page = MainPage(driver)
        main_page.click_constructor()
        main_page.drag_first_ingredient_to_constructor()
        main_page.click_place_order()
        main_page.get_order_number()
        main_page.close_order_modal()

        feed_page.open_order_feed_page()
        counter_after = feed_page.wait_for_today_counter_increase(counter_before)

        assert counter_after > counter_before

    @allure.title('Появление номера нового заказа в разделе «В работе»')
    def test_new_order_appears_in_progress_section(self, driver, registered_user):
        login_page = LoginPage(driver)
        login_page.login(registered_user['email'], registered_user['password'])

        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.drag_first_ingredient_to_constructor()
        main_page.click_place_order()
        order_number = main_page.get_order_number()
        main_page.close_order_modal()

        feed_page = OrderFeedPage(driver)
        feed_page.open_order_feed_page()

        assert feed_page.is_order_in_progress(order_number)