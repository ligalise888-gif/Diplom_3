import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    @allure.step('Открыть страницу {url}')
    def open_page(self, url):
        self.driver.get(url)

    @allure.step('Дождаться появления элемента')
    def wait_for_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step('Дождаться, пока элемент станет кликабельным')
    def wait_for_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    @allure.step('Дождаться исчезновения элемента')
    def wait_for_invisibility(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    @allure.step('Кликнуть по элементу')
    def click_element(self, locator):
        self.wait_for_clickable(locator).click()

    @allure.step('Ввести текст в поле')
    def fill_field(self, locator, text):
        field = self.wait_for_element(locator)
        field.clear()
        field.send_keys(text)

    @allure.step('Получить текст элемента')
    def get_element_text(self, locator):
        return self.wait_for_element(locator).text

    @allure.step('Проверить, что элемент виден на странице')
    def is_element_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()

    @allure.step('Дождаться изменения текста элемента')
    def wait_for_text_change(self, locator, old_text):
        self.wait.until(lambda d: d.find_element(*locator).text != old_text)

    @allure.step('Перетащить элемент')
    def drag_and_drop(self, source, target):
        script = """
        function createEvent(typeOfEvent) {
            var event = document.createEvent("CustomEvent");
            event.initCustomEvent(typeOfEvent, true, true, null);
            event.dataTransfer = {
                data: {},
                setData: function (key, value) { this.data[key] = value; },
                getData: function (key) { return this.data[key]; }
            };
            return event;
        }
        function dispatchEvent(element, event, transfer) {
            if (transfer) { event.dataTransfer = transfer; }
            if (element.dispatchEvent) { element.dispatchEvent(event); }
            else if (element.fireEvent) { element.fireEvent("on" + event.type, event); }
        }
        var source = arguments[0];
        var target = arguments[1];
        var dragStart = createEvent('dragstart');
        dispatchEvent(source, dragStart);
        var drop = createEvent('drop');
        dispatchEvent(target, drop, dragStart.dataTransfer);
        var dragEnd = createEvent('dragend');
        dispatchEvent(source, dragEnd, dragStart.dataTransfer);
        """
        self.driver.execute_script(script, source, target)