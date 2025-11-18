import allure

from asserts.comparison import Comparison
from locales.data_locales import upload_predictions_page_locales
from locators.predictions_page_locators import PredictionsPageLocators
from pages.base_page import BasePage

PREDICTIONS_PAGE_LOCALES = upload_predictions_page_locales()


class PredictionsPage(BasePage):
    locators = PredictionsPageLocators()

    @allure.step('Блок мой результат видимый')
    def block_my_result_visible(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.element_is_visible(
                self.locators.MyResults.MY_RESULTS_CONTAINER_DESKTOP)
        else:
            self.element_is_visible(
                self.locators.MyResults.MY_RESULTS_CONTAINER_MOBILE)

    @allure.step('Клик на кнопку "Вся статистика"')
    def click_all_statistics(self):
        self.click_element(self.locators.MyResults.ALL_STATISTICS_BUTTON)

    @allure.step('Получение текстов блока Мой результат')
    def block_my_result(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            block_my_result_title = self.get_text(
                self.locators.MyResults.MY_RESULTS_TITLE_DESKTOP)
        else:
            block_my_result_title = self.get_text(
                self.locators.MyResults.MY_RESULTS_TITLE_MOBILE)
        current_series_title = self.get_text(
            self.locators.MyResults.MY_RESULTS_CURRENT_SERIES_TITLE)
        total_for_the_period_title = self.get_text(
            self.locators.MyResults.MY_RESULTS_TOTAL_FOR_THE_PERIOD_TITLE)
        button_all_statistics_text = self.get_text(
            self.locators.MyResults.ALL_STATISTICS_BUTTON_TEXT)

        return (block_my_result_title, current_series_title,
                total_for_the_period_title, button_all_statistics_text)

    @allure.step('Проверка блока Мой результат')
    def checking_the_block_my_result(self, language):
        assertion = Comparison()
        (block_my_result_title, current_series_title,
         total_for_the_period_title, button_all_statistics_text) = \
            self.block_my_result()
        data_my_results = PREDICTIONS_PAGE_LOCALES[(
            "my_results")]["text"][language]
        assertion.equals(block_my_result_title, data_my_results['title'])
        assertion.equals(
            current_series_title, data_my_results['current_series_title'])
        assertion.equals(
            total_for_the_period_title,
            data_my_results['total_for_the_period_title'])
        assertion.equals(
            button_all_statistics_text,
            data_my_results['all_statistics_button_text'])

    @allure.step('Получение текстов блока Текущая серия')
    def block_my_result_current_series(self):
        current_series_text = self.get_text(
            self.locators.MyResults.RESULTS_CURRENT_SERIES_BLOCK)
        return current_series_text

    @allure.step('Получение текстов блока Всего за период')
    def block_my_result_total_for_the_period(self):
        total_for_the_period_text = self.get_text(
            self.locators.MyResults.RESULTS_TOTAL_FOR_THE_PERIOD_BLOCK)
        return total_for_the_period_text

    @allure.step('Проверка блока Мой результат пользователь не авторизован')
    def checking_the_block_my_result_user_is_not_authorized(self, language):
        assertion = Comparison()
        current_series_text = self.block_my_result_current_series()
        total_for_the_period_tex = self.block_my_result_total_for_the_period()
        self.checking_the_block_my_result(language)
        data_my_results = PREDICTIONS_PAGE_LOCALES[(
            "my_results")]["text"][language]['user_is_not_authorized']
        assertion.equals(
            total_for_the_period_tex,
            data_my_results['total_for_the_period_text'])
        assertion.equals(
            current_series_text, data_my_results['current_series_text'])
