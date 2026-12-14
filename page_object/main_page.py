from selenium.webdriver.common.by import By
from page_object.base_page import BasePage

class MainPage(BasePage):
    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")
    QUESTIONS_SECTION = (By.CLASS_NAME, "Home_SubHeader__zwi_E")

    ORDER_BUTTON_HEADER = (By.XPATH, "(//button[normalize-space()='Заказать'])[1]")
    ORDER_BUTTON_MAIN = (By.XPATH, "(//button[normalize-space()='Заказать'])[2]")
    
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
              
    def accept_cookies(self):
        self.click_element(self.COOKIE_BUTTON)
        
    def click_question(self, question_locator):
        self.scroll_to_element(question_locator)
        self.click_element(question_locator)    
    
    def get_answer(self, answer_locator):
        return self.get_element_text(answer_locator)
        
    def click_order_button(self, button_locator):
        self.scroll_to_element(button_locator)
        self.click_element(button_locator)
