import allure

from asserts.comparison import Comparison
from data.compiling_url import Path
from locales.data_locales import upload_education_page_locales
from locators.education_page_locators import EducationPageLocators
from pages.base_page import BasePage

EDUCATION_PAGE_LOCALES = upload_education_page_locales()


class EducationPage(BasePage):
    locators = EducationPageLocators()

    @allure.step('Проверка модального окна Education')
    def check_education_modal(self, language):
        assertion = Comparison()
        self.checking_page_url('.*/education/')
        self.element_is_visible(self.locators.EDUCATION_MODAL)
        self.element_is_visible(self.locators.EDUCATION_MODAL_ICON)
        self.element_is_visible(self.locators.CLOSING_EDUCATION_MODAL_BUTTON)

        title = self.get_text(self.locators.EDUCATION_MODAL_TITLE)
        text = self.get_text(self.locators.EDUCATION_MODAL_TEXT)
        button_text = self.get_text(self.locators.GET_STARTED_BUTTON_TEXT)

        data_modal = EDUCATION_PAGE_LOCALES["education_modal"][language]

        assertion.equals(title, data_modal['title'])
        assertion.equals(text, data_modal['text'])
        assertion.equals(button_text, data_modal['button_text'])

    @allure.step('Клик на кнопку "X"')
    def click_button_closing_education_modal(self, language):
        path = Path()
        self.click_element(self.locators.CLOSING_EDUCATION_MODAL_BUTTON)
        self.checking_page_url(path.language_path(language))
        self.education_modal_close()

    @allure.step('Модального окно Education закрыто')
    def education_modal_close(self):
        self.element_is_not_visible(self.locators.EDUCATION_MODAL)
