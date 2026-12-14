from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, url):
        self.driver.get(url)

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def click_element(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()
        
    def get_element_text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def send_keys_to_element(self, locator, value):
        self.find_element(locator).send_keys(value)
        
    def wait_for_element_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def get_current_url(self):
        return self.driver.current_url

    def get_window_handles(self):
        return self.driver.window_handles

    def switch_to_window(self, window_handle):
        self.driver.switch_to.window(window_handle)

    def wait_for_new_window(self, old_windows):
        self.wait.until(EC.new_window_is_opened(old_windows))

    def wait_for_url_contains(self, url):
        self.wait.until(EC.url_contains(url))

    def wait_for_url_to_be(self, url):
        self.wait.until(EC.url_to_be(url))
        
    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)