from selenium.webdriver.common.by import By


class MainPageLocators:
    # ==========================================
    # ВЕРХНЕЕ МЕНЮ (ХЕДЕР)
    # ==========================================
    # Кнопка "Конструктор"
    CONSTRUCTOR_LINK = (By.XPATH, ".//p[text()='Конструктор']/parent::a")
    
    # Кнопка "Лента Заказов"
    FEED_LINK = (By.XPATH, ".//p[text()='Лента Заказов']/parent::a")
    
    # Кнопка "Личный Кабинет"
    PROFILE_LINK = (By.XPATH, ".//p[text()='Личный Кабинет']/parent::a")
    
    # Логотип Stellar Burgers по центру
    LOGO = (By.XPATH, ".//div[contains(@class, 'AppHeader_header__logo')]")


    # ==========================================
    # БЛОК ИНГРЕДИЕНТОВ (ЛЕВАЯ ЧАСТЬ)
    # ==========================================
    # Заголовок "Соберите бургер"
    CONSTRUCTOR_HEADER = (By.XPATH, ".//h1[text()='Соберите бургер']")
    
    # Вкладки (табы) переключения ингредиентов
    TAB_BUNS = (By.XPATH, ".//span[text()='Булки']/parent::div")
    TAB_SAUCES = (By.XPATH, ".//span[text()='Соусы']/parent::div")
    TAB_FILLINGS = (By.XPATH, ".//span[text()='Начинки']/parent::div")

    # Активная вкладка (чтобы проверять, что переключение сработало)
    TAB_ACTIVE = (By.XPATH, ".//div[contains(@class, 'tab_tab_type_current')]")

    # Конкретные ингредиенты для клика или Drag-and-Drop
    FIRST_BUN = (By.XPATH, ".//img[@alt='Флюоресцентная булка R2-D3']/parent::a")
    FIRST_FILLING = (By.XPATH, ".//img[@alt='Мясо бессмертных моллюсков Protostomia']/parent::a")
    
    # Счетчик добавленного ингредиента (цифра в правом верхнем углу карточки)
    INGREDIENT_COUNTER = (By.XPATH, ".//p[contains(@class, 'counter_counter__num')]")


    # ==========================================
    # БЛОК КОНСТРУКТОРА / КОРЗИНЫ (ПРАВАЯ ЧАСТЬ)
    # ==========================================
    # Зона, куда нужно перетаскивать ингредиенты (Drop zone)
    BASKET_DROP_ZONE = (By.XPATH, ".//section[contains(@class, 'BurgerConstructor_basket')]")
    
    # Кнопка "Оформить заказ"
    PLACE_ORDER_BUTTON = (By.XPATH, ".//button[text()='Оформить заказ']")


    # ==========================================
    # МОДАЛЬНЫЕ ОКНА (ПОПАПЫ)
    # ==========================================
    # Заголовок окна "Детали ингредиента"
    INGREDIENT_MODAL_HEADER = (By.XPATH, ".//h2[text()='Детали ингредиента']")
    
    # Текст "идентификатор заказа" (появляется после успешного оформления заказа)
    ORDER_SUCCESS_MODAL_TEXT = (By.XPATH, ".//p[text()='идентификатор заказа']")
    
    # Номер созданного заказа в модалке (цифры)
    ORDER_NUMBER = (By.XPATH, ".//h2[contains(@class, 'Modal_modal__title')]")
    
    # Кнопка крестика "Закрыть" для любого открытого модального окна
    MODAL_CLOSE_BUTTON = (By.XPATH, ".//section[contains(@class, 'Modal_modal_opened')]//button[contains(@class, 'Modal_modal__close')]")