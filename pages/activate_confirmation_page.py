import allure

from asserts.comparison import Comparison
from data.compiling_url import Path
from locales.data_locales import upload_activate_confirmation_page_locales
from locators.activate_confirmation_page_locators import (
    ActivateConfirmationPageLocators,
)
from pages.base_page import BasePage

ACTIVATE_CONFIRMATION_LOCALES = (upload_activate_confirmation_page_locales())


class ActivateConfirmationPage(BasePage):
    locators = ActivateConfirmationPageLocators()

    @allure.step('Проверка страницы Activate')
    def check_activate_page(self, language, email):
        assertion = Comparison()
        self.checking_page_url('.*/activate/')
        self.element_is_visible(self.locators.ACTIVATE_CONFIRMATION_TITLE)
        self.element_is_visible(self.locators.ACTIVATE_CONFIRMATION_MALE_ICON)
        self.element_is_visible(self.locators.ACTIVATE_CONFIRMATION_TEXT)
        self.element_is_visible(self.locators.ACTIVATE_CONFIRMATION_BUTTON)

        title, description, button = self.get_text_activate_confirmation_page()
        data = ACTIVATE_CONFIRMATION_LOCALES['activate']['text'][language]

        assertion.equals(title, data['title'])
        assertion.equals(description, data['description']
                         .replace('user@email.ru', email))
        assertion.equals(button, data['button'])

    @allure.step('Проверка страницы Confirmation пользователь авторизован')
    def check_confirmation_page_user_authorized(self, language):
        assertion = Comparison()
        self.checking_page_url('.*/mailConfirmation/*')
        self.element_is_visible(self.locators.ACTIVATE_CONFIRMATION_TITLE)
        self.element_is_visible(self.locators.ACTIVATE_CONFIRMATION_MALE_ICON)
        self.element_is_visible(self.locators.ACTIVATE_CONFIRMATION_TEXT)
        self.element_is_visible(self.locators.ACTIVATE_CONFIRMATION_BUTTON)

        title, description, button = self.get_text_activate_confirmation_page()
        data = ACTIVATE_CONFIRMATION_LOCALES['confirmation']['text'][language]

        assertion.equals(title, data['title'])
        assertion.equals(description, data['description'])
        assertion.equals(button, data['button_ok'])

    @allure.step('Проверка страницы Confirmation пользователь не авторизован')
    def check_confirmation_page_user_not_authorized(self, language):
        assertion = Comparison()
        self.checking_page_url('.*/mailConfirmation/*')
        self.element_is_visible(self.locators.ACTIVATE_CONFIRMATION_TITLE)
        self.element_is_visible(self.locators.ACTIVATE_CONFIRMATION_MALE_ICON)
        self.element_is_visible(self.locators.ACTIVATE_CONFIRMATION_TEXT)
        self.element_is_visible(self.locators.ACTIVATE_CONFIRMATION_BUTTON)

        title, description, button = self.get_text_activate_confirmation_page()
        data = ACTIVATE_CONFIRMATION_LOCALES['confirmation']['text'][language]

        assertion.equals(title, data['title'])
        assertion.equals(description, data['description'])
        assertion.equals(button, data['button_sing_in'])

    @allure.step('Получение текстов страницы Activate и Confirmation')
    def get_text_activate_confirmation_page(self):
        title = self.get_text(self.locators.ACTIVATE_CONFIRMATION_TITLE)
        description = self.get_text(self.locators.ACTIVATE_CONFIRMATION_TEXT)
        button = self.get_text(self.locators.ACTIVATE_CONFIRMATION_BUTTON)

        return title, description, button

    @allure.step('Клик на кнопку ок')
    def click_button_ok(self, language):
        path = Path()
        self.click_element(self.locators.ACTIVATE_CONFIRMATION_BUTTON)
        self.checking_page_url(path.language_path(language))

    @allure.step('Клик на кнопку войти')
    def click_button_sing_in(self):
        self.click_element(self.locators.ACTIVATE_CONFIRMATION_BUTTON)
