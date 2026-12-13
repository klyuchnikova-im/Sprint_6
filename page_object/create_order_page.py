from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class CreateOrderPage:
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
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
          
    def wait_for_client_info_header(self):
        self.wait.until(EC.visibility_of_element_located(self.CLIENT_INFO_HEADER))
    
    def set_value(self, locator, value):
        field = self.driver.find_element(*locator)
        field.send_keys(value)
    
    def fill_client_info (self, order_data):
        self.set_value(self.NAME_INPUT, order_data["name"])
        self.set_value(self.SURNAME_INPUT, order_data["surname"])
        self.set_value(self.ADDRESS_INPUT, order_data["address"])

        self.driver.find_element(*self.METRO_INPUT).click()
        metro_option = (By.XPATH, self.METRO_OPTION[1].format(order_data["metro"]))
        self.wait.until(EC.element_to_be_clickable(metro_option)).click()

        self.set_value(self.PHONE_INPUT, order_data["phone"])
        self.wait.until(EC.element_to_be_clickable(self.NEXT_BUTTON)).click()    

    def wait_for_rent_info_header(self):
        self.wait.until(EC.visibility_of_element_located(self.RENT_INFO_HEADER))
    
    def fill_rent_info(self, order_data):
        self.wait.until(EC.element_to_be_clickable(self.DELIVERY_DATE_INPUT)).click()
        self.wait.until(EC.element_to_be_clickable(order_data["date_locator"])).click()
        
        self.wait.until(EC.element_to_be_clickable(self.RENTAL_PERIOD_DROPDOWN)).click()
        self.wait.until(EC.element_to_be_clickable(order_data["rental_period_locator"])).click()

        self.wait.until(EC.element_to_be_clickable(order_data["color_locator"])).click()

        self.set_value(self.COMMENT_INPUT, order_data["comment"])
                
    def click_order_button(self):
        self.wait.until(EC.element_to_be_clickable(self.ORDER_BUTTON_MIDDLE)).click()
        
    def wait_for_order_modal_header(self):
        self.wait.until(EC.visibility_of_element_located(self.ORDER_MODAL_HEADER))
    
    def confirm_order(self):
        self.wait.until(EC.element_to_be_clickable(self.YES_BUTTON)).click()
        
    def check_order_created(self):
        return self.wait.until(EC.visibility_of_element_located(self.ORDER_SUCCESS_MODAL)).text

    def open_order_status(self):
        self.wait.until(EC.element_to_be_clickable(self.VIEW_STATUS_BUTTON)).click()