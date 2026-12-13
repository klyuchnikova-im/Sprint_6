import allure
import pytest

from constants import MAIN_PAGE_URL
from page_object.main_page import MainPage


class TestQuestions:
    @pytest.mark.parametrize(
        "question_locator, answer_locator, expected_answer",
        MainPage.QUESTIONS
    )
    @allure.title("Проверка ответа на вопрос в разделе «Вопросы о важном»")
    def test_questions_answers(self, driver, question_locator, answer_locator, expected_answer):
        main_page = MainPage(driver)
        main_page.open(MAIN_PAGE_URL)
        main_page.accept_cookies()

        with allure.step("Нажать на вопрос"):
            main_page.click_question(question_locator)

        with allure.step("Проверить текст ответа"):
            answer = main_page.get_answer(answer_locator)
            assert answer == expected_answer
