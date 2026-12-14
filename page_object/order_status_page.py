from selenium.webdriver.common.by import By
from page_object.base_page import BasePage

class OrderStatusPage(BasePage):
    ORDER_STATUS = (By.XPATH, "//div[normalize-space()='Самокат на складе']")
    PHONE_VALUE = (By.XPATH, "//div[contains(@class, 'Track_Title') and normalize-space()='Телефон']/following-sibling::div[1]")
    SAMOKAT_LOGO_LINK = (By.XPATH, "//a[.//img[@alt='Scooter']]")
    YANDEX_LOGO_LINK = (By.XPATH, "//a[.//img[@alt='Yandex']]")
    
    def get_order_status(self):
        return self.wait_for_element_visible(self.ORDER_STATUS)

    def get_phone_value(self):
        return self.get_element_text(self.PHONE_VALUE)
        
    def click_samokat_logo(self):
        self.click_element(self.SAMOKAT_LOGO_LINK)
        
    def click_yandex_logo(self):
        self.click_element(self.YANDEX_LOGO_LINK)
