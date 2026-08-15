from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_LINK = (By.XPATH, "//p[text()='Лента Заказов']")
    PERSONAL_ACCOUNT_LINK = (By.XPATH, "//a[@href='/account']")

    CONSTRUCTOR_HEADER = (By.XPATH, "//h1[text()='Соберите бургер']")

    BUNS_TAB = (By.XPATH, "//span[text()='Булки']")
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']")
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']")

    FIRST_INGREDIENT = (By.XPATH, "(//a[contains(@href, '/ingredient/')])[1]")
    FIRST_INGREDIENT_COUNTER = (By.XPATH, "(//a[contains(@href, '/ingredient/')])[1]//p[contains(@class, 'counter_counter__num')]")

    OPENED_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]")
    INGREDIENT_MODAL = (By.XPATH, "//h2[text()='Детали ингредиента']")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")

    BURGER_CONSTRUCTOR_AREA = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor')]")
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_NUMBER = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title')]")