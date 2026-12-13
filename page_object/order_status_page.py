from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class OrderStatusPage:
    ORDER_STATUS = (By.XPATH, "//div[normalize-space()='Самокат на складе']")
    PHONE_VALUE = (By.XPATH, "//div[contains(@class, 'Track_Title') and normalize-space()='Телефон']/following-sibling::div[1]")
    SAMOKAT_LOGO_LINK = (By.XPATH, "//a[.//img[@alt='Scooter']]")
    YANDEX_LOGO_LINK = (By.XPATH, "//a[.//img[@alt='Yandex']]")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
          
    def open(self, url):
        self.driver.get(url)
    
    def get_order_status(self):
        return self.wait.until(EC.visibility_of_element_located(self.ORDER_STATUS))

    def get_phone_value(self):
        return self.wait.until(EC.visibility_of_element_located(self.PHONE_VALUE)).text
        
    def click_samokat_logo(self):
        self.wait.until(EC.element_to_be_clickable(self.SAMOKAT_LOGO_LINK)).click()

    def click_yandex_logo(self):
        self.wait.until(EC.element_to_be_clickable(self.YANDEX_LOGO_LINK)).click()