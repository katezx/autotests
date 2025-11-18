import allure

from asserts.comparison import Comparison
from locales.data_locales import upload_agreement_page_locales
from locators.agreement_page_locators import AgreementPageLocators
from pages.base_page import BasePage

AGREEMENT_PAGE_LOCALES = upload_agreement_page_locales()


class AgreementPage(BasePage):
    locators = AgreementPageLocators()

    @allure.step('Проверка страницы Privacy Policy')
    def check_privacy_policy_page(self, language):
        privacy_policy = AGREEMENT_PAGE_LOCALES["privacy_policy"]
        assertion = Comparison()
        self.checking_page_url('.*/privacy-policy/')
        self.element_is_visible(self.locators.AGREEMENT_TITLE)
        self.element_is_visible(self.locators.AGREEMENT_DOCUMENT)
        assertion.equals(
            self.get_text(
                self.locators.AGREEMENT_TITLE),
            privacy_policy["agreement_title"][language])

    @allure.step('Проверка страницы Cookie Policy')
    def check_cookie_policy_page(self, language):
        cookie_policy = AGREEMENT_PAGE_LOCALES["cookie_policy"]
        assertion = Comparison()
        self.checking_page_url('.*/cookie-policy/')
        self.element_is_visible(self.locators.AGREEMENT_TITLE)
        self.element_is_visible(self.locators.AGREEMENT_DOCUMENT)
        assertion.equals(
            self.get_text(
                self.locators.AGREEMENT_TITLE),
            cookie_policy["agreement_title"][language])

    @allure.step('Проверка страницы User agreement')
    def check_user_agreement_page(self, language):
        user_agreement = AGREEMENT_PAGE_LOCALES["user_agreement"]
        assertion = Comparison()
        self.checking_page_url('.*/user-agreement/')
        self.element_is_visible(self.locators.AGREEMENT_TITLE)
        self.element_is_visible(self.locators.AGREEMENT_DOCUMENT)
        assertion.equals(
            self.get_text(
                self.locators.AGREEMENT_TITLE),
            user_agreement["agreement_title"][language])

    @allure.step('Проверка страницы Contest terms and conditions')
    def check_contest_rules_page(self, language):
        contest_rules = AGREEMENT_PAGE_LOCALES["contest_rules"]
        assertion = Comparison()
        self.checking_page_url('.*/contest-rules/')
        self.element_is_visible(self.locators.AGREEMENT_TITLE)
        self.element_is_visible(self.locators.AGREEMENT_DOCUMENT)
        assertion.equals(
            self.get_text(
                self.locators.AGREEMENT_TITLE),
            contest_rules["agreement_title"][language])
