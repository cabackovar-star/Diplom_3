import urls
from pages.main_page import MainPage
from pages.feed_page import FeedPage


class TestStellarBurgers:

    # 1. Переход по клику на «Конструктор»
    def test_navigate_to_constructor(self, driver):
        feed_page = FeedPage(driver)
        feed_page.open_url(urls.FEED_URL)
        feed_page.click_constructor_button()
        
        main_page = MainPage(driver)
        assert main_page.is_constructor_header_visible()

    # 2. Переход по клику на раздел «Лента заказов»
    def test_navigate_to_feed(self, driver):
        main_page = MainPage(driver)
        main_page.open_url(urls.BASE_URL)
        main_page.click_feed_button()
        
        feed_page = FeedPage(driver)
        assert feed_page.is_feed_header_visible()

    # 3. Клик на ингредиент -> всплывающее окно
    def test_open_ingredient_modal(self, driver):
        main_page = MainPage(driver)
        main_page.open_url(urls.BASE_URL)
        main_page.click_first_ingredient()
        
        assert main_page.is_ingredient_modal_visible()

    # 4. Закрытие окна кликом по крестику
    def test_close_ingredient_modal(self, driver):
        main_page = MainPage(driver)
        main_page.open_url(urls.BASE_URL)
        main_page.click_first_ingredient()
        main_page.click_modal_close_button()
        
        assert main_page.check_ingredient_modal_invisible()

    # 5. При добавлении ингредиента счетчик увеличивается
    def test_ingredient_counter_increases(self, driver):
        main_page = MainPage(driver)
        main_page.open_url(urls.BASE_URL)
        
        main_page.drag_and_drop_bun_to_basket()
        counter_text = main_page.get_bun_counter_value()
        
        assert counter_text == "2"

    # 6. Счетчик «Выполнено за всё время» увеличивается
    def test_total_orders_counter_increases(self, driver, test_user):
        main_page = MainPage(driver)
        main_page.open_url(urls.BASE_URL)
        main_page.login(test_user['email'], test_user['password'])
        
        feed_page = FeedPage(driver)
        feed_page.open_url(urls.FEED_URL)
        old_counter = int(feed_page.get_total_orders_count())
        
        main_page.open_url(urls.BASE_URL)
        main_page.create_order_with_bun()
        
        feed_page.open_url(urls.FEED_URL)
        # Ждем, пока счетчик обновится
        feed_page.wait_for_total_orders_to_update(old_counter)
        
        new_counter = int(feed_page.get_total_orders_count())
        assert new_counter > old_counter

    # 7. Счетчик «Выполнено за сегодня» увеличивается
    def test_today_orders_counter_increases(self, driver, test_user):
        main_page = MainPage(driver)
        main_page.open_url(urls.BASE_URL)
        main_page.login(test_user['email'], test_user['password'])
        
        feed_page = FeedPage(driver)
        feed_page.open_url(urls.FEED_URL)
        old_counter = int(feed_page.get_today_orders_count())
        
        main_page.open_url(urls.BASE_URL)
        main_page.create_order_with_bun()
        
        feed_page.open_url(urls.FEED_URL)
        # Ждем, пока счетчик обновится
        feed_page.wait_for_today_orders_to_update(old_counter)
        
        new_counter = int(feed_page.get_today_orders_count())
        assert new_counter > old_counter

    # 8. Номер заказа появляется в разделе «В работе»
    def test_order_number_in_progress_section(self, driver, test_user):
        main_page = MainPage(driver)
        main_page.open_url(urls.BASE_URL)
        main_page.login(test_user['email'], test_user['password'])
        
        order_number = main_page.create_order_with_bun_and_get_number()
        
        feed_page = FeedPage(driver)
        feed_page.open_url(urls.FEED_URL)
        
        assert feed_page.is_order_in_progress_list(order_number)