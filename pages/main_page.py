from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):
    
    # --- НАВИГАЦИЯ ---
    def click_feed_button(self):
        self.click_element(MainPageLocators.FEED_LINK)

    def click_profile_button(self):
        self.click_element(MainPageLocators.PROFILE_LINK)

    def is_constructor_header_visible(self):
        return self.is_element_visible(MainPageLocators.CONSTRUCTOR_HEADER)

    # --- ИНГРЕДИЕНТЫ И МОДАЛКИ ---
    def click_first_ingredient(self):
        self.click_element(MainPageLocators.FIRST_BUN)

    def is_ingredient_modal_visible(self):
        return self.is_element_visible(MainPageLocators.INGREDIENT_MODAL_HEADER)

    def click_modal_close_button(self):
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)

    # --- КОНСТРУКТОР И ЗАКАЗ ---
    def drag_and_drop_bun_to_basket(self):
        self.drag_and_drop(MainPageLocators.FIRST_BUN, MainPageLocators.BASKET_DROP_ZONE)

    def get_bun_counter_value(self):
        return self.get_text(MainPageLocators.INGREDIENT_COUNTER)

    def click_place_order_button(self):
        self.click_element(MainPageLocators.PLACE_ORDER_BUTTON)

    def create_order_with_bun(self):
        self.drag_and_drop_bun_to_basket()
        self.click_place_order_button()
        self.wait_element(MainPageLocators.ORDER_SUCCESS_MODAL_TEXT)
        # Добавлено: ждем, пока пропадет заглушка "9999" и появится реальный номер от сервера
        self.wait_text_to_change(MainPageLocators.ORDER_NUMBER, "9999")
        self.click_modal_close_button()

    def create_order_with_bun_and_get_number(self):
        self.drag_and_drop_bun_to_basket()
        self.click_place_order_button()
        self.wait_element(MainPageLocators.ORDER_SUCCESS_MODAL_TEXT)
        # Добавлено: ждем реальный номер
        self.wait_text_to_change(MainPageLocators.ORDER_NUMBER, "9999")
        
        # Получаем реальный номер заказа
        order_num = self.get_text(MainPageLocators.ORDER_NUMBER)
        self.click_modal_close_button()
        return order_num

    # --- АВТОРИЗАЦИЯ ---
    def login(self, email, password):

        from selenium.webdriver.common.by import By
        self.click_profile_button()
        self.wait_element((By.NAME, "name")).send_keys(email) 
        self.wait_element((By.NAME, "Пароль")).send_keys(password)
        self.click_element((By.XPATH, ".//button[text()='Войти']"))
        self.wait_element(MainPageLocators.PLACE_ORDER_BUTTON) 


    def check_ingredient_modal_invisible(self):
        return self.wait_element_invisible(MainPageLocators.INGREDIENT_MODAL_HEADER)    