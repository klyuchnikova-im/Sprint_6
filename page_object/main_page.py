from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class MainPage:
    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")
    QUESTIONS_SECTION = (By.CLASS_NAME, "Home_SubHeader__zwi_E")

    ORDER_BUTTON_HEADER = (By.CLASS_NAME, "Button_Button__ra12g")
    ORDER_BUTTON_MAIN = (By.CSS_SELECTOR, ".Button_Button__ra12g.Button_UltraBig__UU3Lp")
    
    QUESTIONS = [
        (
            (By.XPATH, "//div[contains(@class, 'accordion__button') and normalize-space()='Сколько это стоит? И как оплатить?']"),
            (By.XPATH, "//p[normalize-space()='Сутки — 400 рублей. Оплата курьеру — наличными или картой.']"),
            "Сутки — 400 рублей. Оплата курьеру — наличными или картой."
        ),
        (
            (By.XPATH, "//div[contains(@class, 'accordion__button') and normalize-space()='Хочу сразу несколько самокатов! Так можно?']"),
            (By.XPATH, "//p[normalize-space()='Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.']"),
            "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим."
        ),
        (
            (By.XPATH, "//div[contains(@class, 'accordion__button') and normalize-space()='Как рассчитывается время аренды?']"),
            (By.XPATH, "//p[normalize-space()='Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.']"),
            "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30."
        ),
        (
            (By.XPATH, "//div[contains(@class, 'accordion__button') and normalize-space()='Можно ли заказать самокат прямо на сегодня?']"),
            (By.XPATH, "//p[normalize-space()='Только начиная с завтрашнего дня. Но скоро станем расторопнее.']"),
            "Только начиная с завтрашнего дня. Но скоро станем расторопнее."
        ),
        (
            (By.XPATH, "//div[contains(@class, 'accordion__button') and normalize-space()='Можно ли продлить заказ или вернуть самокат раньше?']"),
            (By.XPATH, "//p[normalize-space()='Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.']"),
            "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010."
        ),
        (
            (By.XPATH, "//div[contains(@class, 'accordion__button') and normalize-space()='Вы привозите зарядку вместе с самокатом?']"),
            (By.XPATH, "//p[normalize-space()='Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.']"),
            "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится."
        ),
        (
            (By.XPATH, "//div[contains(@class, 'accordion__button') and normalize-space()='Можно ли отменить заказ?']"),
            (By.XPATH, "//p[normalize-space()='Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.']"),
            "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои."
        ),
        (
            (By.ID, "accordion__heading-7"),
            (By.XPATH, "//p[normalize-space()='Да, обязательно. Всем самокатов! И Москве, и Московской области.']"),
            "Да, обязательно. Всем самокатов! И Москве, и Московской области."
        ),
    ]
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
          
    def open(self, url):
        self.driver.get(url)
        
    def accept_cookies(self):
        self.wait.until(EC.element_to_be_clickable(self.COOKIE_BUTTON)).click() 
        
    def click_question(self, question_locator):
        question = self.driver.find_element(*question_locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", question)
        self.wait.until(EC.element_to_be_clickable(question_locator)).click()     
    
    def get_answer(self, answer_locator):
        return self.wait.until(EC.visibility_of_element_located(answer_locator)).text
        
    def click_order_button(self, button_locator):
        order_button = self.driver.find_element(*button_locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", order_button)
        self.wait.until(EC.element_to_be_clickable(button_locator)).click()
