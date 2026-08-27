from pages.base_page import BasePage
from locators.feed_page_locators import FeedPageLocators
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

class FeedPage(BasePage):

    def click_constructor_button(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_LINK)

    def is_feed_header_visible(self):
        return self.is_element_visible((By.XPATH, ".//h1[text()='Лента заказов']"))

    def get_total_orders_count(self):
        return self.get_text(FeedPageLocators.TOTAL_ORDERS_COUNTER)

    def get_today_orders_count(self):
        return self.get_text(FeedPageLocators.TODAY_ORDERS_COUNTER)

    def is_order_in_progress_list(self, order_number):
        formatted_number = str(order_number).zfill(6)
        locator = (By.XPATH, f".//p[text()='В работе:']/following-sibling::ul//li[text()='{formatted_number}']")
        return self.is_element_visible(locator)

    # ==========================================
    # ЖЕЛЕЗОБЕТОННЫЕ ОЖИДАНИЯ ДЛЯ СЧЕТЧИКОВ
    # ==========================================
    def wait_for_total_orders_to_update(self, old_count):
        def check_counter(driver):
            try:
                
                text = driver.find_element(*FeedPageLocators.TOTAL_ORDERS_COUNTER).text
                return int(text) > old_count
            except:
                
                return False
                
        
        WebDriverWait(self.driver, 15).until(check_counter)

    def wait_for_today_orders_to_update(self, old_count):
        def check_counter(driver):
            try:
                text = driver.find_element(*FeedPageLocators.TODAY_ORDERS_COUNTER).text
                return int(text) > old_count
            except:
                return False
                
        WebDriverWait(self.driver, 15).until(check_counter)