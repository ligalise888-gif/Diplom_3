import allure

from pages.main_page import MainPage


class TestMainPage:

    @allure.title('Переход по клику на «Конструктор»')
    def test_click_constructor_opens_constructor_section(self, driver):
        page = MainPage(driver)
        page.open_main_page()
        page.click_order_feed()
        page.click_constructor()

        assert page.is_constructor_displayed()

    @allure.title('Переход по клику на раздел «Лента заказов»')
    def test_click_order_feed_opens_order_feed_section(self, driver):
        page = MainPage(driver)
        page.open_main_page()
        page.click_order_feed()

        assert page.wait_for_url_contains('/feed')

    @allure.title('Появление всплывающего окна с деталями ингредиента')
    def test_click_ingredient_opens_details_modal(self, driver):
        page = MainPage(driver)
        page.open_main_page()
        page.click_first_ingredient()

        assert page.is_ingredient_modal_displayed()

    @allure.title('Закрытие всплывающего окна кликом по крестику')
    def test_close_modal_by_cross_button(self, driver):
        page = MainPage(driver)
        page.open_main_page()
        page.click_first_ingredient()
        page.close_ingredient_modal()

        assert page.is_ingredient_modal_closed()

    @allure.title('Увеличение счётчика при добавлении ингредиента в заказ')
    def test_counter_increases_after_adding_ingredient(self, driver):
        page = MainPage(driver)
        page.open_main_page()
        counter_before = page.get_first_ingredient_counter()
        page.drag_first_ingredient_to_constructor()

        assert page.get_first_ingredient_counter() != counter_before