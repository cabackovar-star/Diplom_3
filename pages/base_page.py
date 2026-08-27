from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def open_url(self, url):
        self.driver.get(url)

    def wait_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
    
    def wait_element_invisible(self, locator, timeout=10):
        # Ждем, пока элемент полностью пропадет со страницы
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )
        
    def wait_element_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def click_element(self, locator):
        element = self.wait_element_clickable(locator)
        self.driver.execute_script("arguments[0].click();", element)

    def get_text(self, locator):
        return self.wait_element(locator).text

    def is_element_visible(self, locator):
        try:
            self.wait_element(locator, timeout=5)
            return True
        except:
            return False

    def drag_and_drop(self, source_locator, target_locator):
        source = self.wait_element(source_locator)
        target = self.wait_element(target_locator)
        
        
        js_script = """
        var source = arguments[0];
        var target = arguments[1];
        var dataTransfer = new DataTransfer();
        var dragStartEvent = new DragEvent('dragstart', {bubbles: true, cancelable: true, dataTransfer: dataTransfer});
        source.dispatchEvent(dragStartEvent);
        var dropEvent = new DragEvent('drop', {bubbles: true, cancelable: true, dataTransfer: dataTransfer});
        target.dispatchEvent(dropEvent);
        var dragEndEvent = new DragEvent('dragend', {bubbles: true, cancelable: true, dataTransfer: dataTransfer});
        source.dispatchEvent(dragEndEvent);
        """
        self.driver.execute_script(js_script, source, target)

    def wait_text_to_change(self, locator, text, timeout=15):
        # Ждем, пока в элементе перестанет отображаться указанный текст (например, дефолтные "9999")
        WebDriverWait(self.driver, timeout).until_not(
            EC.text_to_be_present_in_element(locator, text)
        )   