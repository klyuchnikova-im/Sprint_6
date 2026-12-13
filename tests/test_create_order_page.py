import allure
import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from constants import MAIN_PAGE_URL, YANDEX_URL, CREATE_ORDER_URL
from page_object.main_page import MainPage
from page_object.create_order_page import CreateOrderPage
from page_object.order_status_page import OrderStatusPage


ORDER_DATA = [
    {
        "name": "Иван",
        "surname": "Иванов",
        "address": "Москва, улица Ленина, 10",
        "metro": "Сокольники",
        "phone": "89990001122",
        "date_locator": CreateOrderPage.DEC_20_2026,
        "rental_period_locator": CreateOrderPage.RENTAL_OPTION_TWO_DAYS,
        "color_locator": CreateOrderPage.COLOR_CHECKBOX_BLACK,
        "comment": "Позвонить перед доставкой"
    },
    {
        "name": "Анна",
        "surname": "Петрова",
        "address": "Москва, улица Мира, 15",
        "metro": "Красносельская",
        "phone": "89990003344",
        "date_locator": CreateOrderPage.DEC_29_2026,
        "rental_period_locator": CreateOrderPage.RENTAL_OPTION_FOUR_DAYS,
        "color_locator": CreateOrderPage.COLOR_CHECKBOX_GRAY,
        "comment": "Доставить после обеда"
    }
]


class TestCreateOrder:

    @allure.title("Проверка перехода к оформлению заказа через верхнюю кнопку «Заказать»")
    def test_header_order_button(self, driver):
        main_page = MainPage(driver)

        main_page.open(MAIN_PAGE_URL)
        main_page.accept_cookies()

        with allure.step("Нажать верхнюю кнопку «Заказать»"):
            main_page.click_order_button(MainPage.ORDER_BUTTON_HEADER)

        with allure.step("Проверить URL страницы создания заказа"):
            assert driver.current_url == CREATE_ORDER_URL

    @allure.title("Проверка перехода к оформлению заказа через центральную кнопку «Заказать»")
    def test_main_order_button(self, driver):
        main_page = MainPage(driver)

        main_page.open(MAIN_PAGE_URL)
        main_page.accept_cookies()

        with allure.step("Нажать центральную кнопку «Заказать»"):
            main_page.click_order_button(MainPage.ORDER_BUTTON_MAIN)

        with allure.step("Проверить URL страницы создания заказа"):
            assert driver.current_url == CREATE_ORDER_URL

    @pytest.mark.parametrize("order_data", ORDER_DATA)
    @allure.title("Проверка оформления заказа самоката")
    def test_create_order(self, driver, order_data):
        main_page = MainPage(driver)
        order_page = CreateOrderPage(driver)
        order_status_page = OrderStatusPage(driver)

        main_page.open(MAIN_PAGE_URL)
        main_page.accept_cookies()

        with allure.step("Нажать кнопку «Заказать»"):
            main_page.click_order_button(MainPage.ORDER_BUTTON_HEADER)
            
        with allure.step("Дождаться появления заголовка «Для кого самокат»"):
            order_page.wait_for_client_info_header()    

        with allure.step("Заполнить информацию о заказчике"):
            order_page.fill_client_info(order_data)

        with allure.step("Дождаться открытия раздела «Про аренду»"):
            order_page.wait_for_rent_info_header()

        with allure.step("Заполнить информацию об аренде"):
            order_page.fill_rent_info(order_data)

        with allure.step("Нажать кнопку «Заказать»"):
            order_page.click_order_button()

        with allure.step("Дождаться окна подтверждения"):
            order_page.wait_for_order_modal_header()

        with allure.step("Подтвердить оформление заказа"):
            order_page.confirm_order()

        with allure.step("Проверить сообщение об успешном оформлении"):
            success_text = order_page.check_order_created()
            assert "Заказ оформлен" in success_text

        with allure.step("Перейти на страницу статуса заказа"):
            order_page.open_order_status()

        with allure.step("Проверить отображение статуса заказа"):
            assert order_status_page.get_order_status().text == "Самокат на складе"

        with allure.step("Проверить номер телефона в заказе"):
            assert order_status_page.get_phone_value() == order_data["phone"]

        with allure.step("Проверить переход по логотипу Яндекса"):
            old_windows = driver.window_handles
            order_status_page.click_yandex_logo()

            WebDriverWait(driver, 15).until(
                EC.new_window_is_opened(old_windows)
            )

            driver.switch_to.window(driver.window_handles[-1])

            WebDriverWait(driver, 15).until(
                EC.url_contains(YANDEX_URL)
            )
            assert YANDEX_URL in driver.current_url

        with allure.step("Проверить переход по логотипу Самоката"):
            driver.switch_to.window(old_windows[0])
            order_status_page.click_samokat_logo()

            WebDriverWait(driver, 10).until(
                EC.url_to_be(MAIN_PAGE_URL)
            )
            assert driver.current_url == MAIN_PAGE_URL