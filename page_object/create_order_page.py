from selenium.webdriver.common.by import By
from page_object.base_page import BasePage

class CreateOrderPage(BasePage):
    CLIENT_INFO_HEADER = (By.XPATH, "//div[text()='Для кого самокат']")
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    METRO_OPTION = (By.XPATH, "//div[contains(@class, 'select-search__select')]//*[normalize-space()='{}']")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    
    RENT_INFO_HEADER = (By.XPATH, "//div[text()='Про аренду']")
    DELIVERY_DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    DEC_20_2026 = (By.XPATH, "//div[@role='button' and contains(@aria-label, '20-е декабря 2026')]")
    DEC_29_2026 = (By.XPATH, "//div[@role='button' and contains(@aria-label, '29-е декабря 2026')]")
    RENTAL_PERIOD_DROPDOWN = (By.CSS_SELECTOR, ".Dropdown-placeholder")
    RENTAL_OPTION_TWO_DAYS = (By.XPATH, "//div[@role='option' and normalize-space()='двое суток']")
    RENTAL_OPTION_FOUR_DAYS = (By.XPATH, "//div[@role='option' and normalize-space()='четверо суток']")
    COLOR_CHECKBOX_BLACK = (By.XPATH, "//label[normalize-space()='чёрный жемчуг']")
    COLOR_CHECKBOX_GRAY = (By.XPATH, "//label[normalize-space()='серая безысходность']")
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON_MIDDLE = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]//button[normalize-space()='Заказать']")
    
    ORDER_MODAL_HEADER = (By.CSS_SELECTOR, "div[class*='Order_ModalHeader']")
    YES_BUTTON = (By.XPATH, "//button[text()='Да']")
    ORDER_SUCCESS_MODAL = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader') and contains(normalize-space(.), 'Заказ оформлен')]")
    VIEW_STATUS_BUTTON = (By.XPATH, "//button[text()='Посмотреть статус']")
          
    def wait_for_client_info_header(self):
        self.wait_for_element_visible(self.CLIENT_INFO_HEADER)

    
    def fill_client_info (self, order_data):
        self.send_keys_to_element(self.NAME_INPUT, order_data["name"])
        self.send_keys_to_element(self.SURNAME_INPUT, order_data["surname"])
        self.send_keys_to_element(self.ADDRESS_INPUT, order_data["address"])

        self.click_element(self.METRO_INPUT)
        metro_option = (By.XPATH, self.METRO_OPTION[1].format(order_data["metro"]))
        self.click_element(metro_option)

        self.send_keys_to_element(self.PHONE_INPUT, order_data["phone"])
        self.click_element(self.NEXT_BUTTON)    

    def wait_for_rent_info_header(self):
        self.wait_for_element_visible(self.RENT_INFO_HEADER)
    
    def fill_rent_info(self, order_data):
        self.click_element(self.DELIVERY_DATE_INPUT)
        self.click_element(order_data["date_locator"])

        self.click_element(self.RENTAL_PERIOD_DROPDOWN)
        self.click_element(order_data["rental_period_locator"])

        self.click_element(order_data["color_locator"])

        self.send_keys_to_element(self.COMMENT_INPUT, order_data["comment"])
                
    def click_order_button(self):
        self.click_element(self.ORDER_BUTTON_MIDDLE)
        
    def wait_for_order_modal_header(self):
        self.wait_for_element_visible(self.ORDER_MODAL_HEADER)
    
    def confirm_order(self):
        self.click_element(self.YES_BUTTON)
        
    def check_order_created(self):
        return self.get_element_text(self.ORDER_SUCCESS_MODAL)

    def open_order_status(self):
        self.click_element(self.VIEW_STATUS_BUTTON)
