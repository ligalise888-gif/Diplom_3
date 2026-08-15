import allure
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    @allure.step('Открыть страницу {url}')
    def open_page(self, url):
        self.driver.get(url)

    @allure.step('Получить текущий адрес страницы')
    def get_current_url(self):
        return self.driver.current_url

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
        element = self.wait_for_clickable(locator)
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script('arguments[0].click();', element)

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

    @allure.step('Дождаться, пока адрес страницы будет содержать {part}')
    def wait_for_url_contains(self, part):
        return self.wait.until(EC.url_contains(part))

    @allure.step('Перетащить элемент')
    def drag_and_drop(self, source, target):
        script = """
        var source = arguments[0];
        var target = arguments[1];
        var dataTransfer = new DataTransfer();
        source.dispatchEvent(new DragEvent('dragstart', {bubbles: true, cancelable: true, dataTransfer: dataTransfer}));
        target.dispatchEvent(new DragEvent('dragenter', {bubbles: true, cancelable: true, dataTransfer: dataTransfer}));
        target.dispatchEvent(new DragEvent('dragover', {bubbles: true, cancelable: true, dataTransfer: dataTransfer}));
        target.dispatchEvent(new DragEvent('drop', {bubbles: true, cancelable: true, dataTransfer: dataTransfer}));
        source.dispatchEvent(new DragEvent('dragend', {bubbles: true, cancelable: true, dataTransfer: dataTransfer}));
        """
        self.driver.execute_script(script, source, target)

        actions = ActionChains(self.driver)
        actions.scroll_to_element(source)
        actions.move_to_element(source)
        actions.click_and_hold()
        actions.pause(1)
        actions.move_to_element(target)
        actions.pause(1)
        actions.move_by_offset(0, 30)
        actions.pause(1)
        actions.release()
        actions.perform()