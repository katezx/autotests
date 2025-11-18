import allure

from locators.faq_page_locators import FAQPageLocators
from pages.base_page import BasePage


class Faq(BasePage):
    locators = FAQPageLocators()

    def general1(self):
        with allure.step('Получение текстов модального окна авторизации'):
            with allure.step('Getting placeholder text, email field'):
                general1_text = self.get_text(
                    self.locators.General.GENERAL_1_TITLE)
        return general1_text
