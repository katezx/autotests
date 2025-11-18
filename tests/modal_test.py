import allure
import pytest
from data_tests import DEVICE_ALL, PAGES, USER_LANGUAGE

from pages.agreement_page import AgreementPage
from pages.modals_page import ModalCookie


@pytest.mark.parametrize("language", USER_LANGUAGE)
@pytest.mark.usefixtures("connect_facebook_request_blocking")
@allure.suite("KamKam Modal")
class TestModal:
    @pytest.mark.parametrize("pages", PAGES)
    @pytest.mark.parametrize("device_type", DEVICE_ALL)
    @allure.feature("Cookie. Пользователь не авторизован")
    class TestCookie:

        @allure.title("[2032] Модальное окно Cookie. Пользователь не "
                      "авторизован (language: {language}), "
                      "(device_type: {device_type}), (pages: {pages})")
        def test_cookie_modal(self, page, language, page_opening, pages):
            modals_pages = ModalCookie(page)

            modals_pages.checking_page_url('.*' + pages)
            modals_pages.checking_the_cookie_modal(language)
            modals_pages.refresh()
            modals_pages.checking_the_cookie_modal(language)
            modals_pages.click_on_accept_button_cookie_modal()
            modals_pages.cookie_modal_is_closed()
            modals_pages.refresh()
            modals_pages.cookie_modal_is_closed()

        @allure.title("[3713] Модальное окно Cookie. Закрытие модального окна."
                      " Пользователь не авторизован (language: {language}), "
                      "(device_type: {device_type}), (pages: {pages})")
        def test_cookie_modal_close(self, page, language, page_opening, pages):
            modals_pages = ModalCookie(page)

            modals_pages.checking_page_url('.*' + pages)
            modals_pages.checking_the_cookie_modal(language)
            modals_pages.closing_cookie_modal()
            modals_pages.cookie_modal_is_closed()
            modals_pages.refresh()
            modals_pages.cookie_modal_is_closed()

        @allure.title("[2033] Модальное окно Cookie. Переход на страница"
                      " Cookie. Пользователь не авторизован "
                      "(language: {language}), (device_type: {device_type}), "
                      "(pages: {pages})")
        def test_cookie_modal_transition_cookie_page(
                self, page, language, page_opening, pages):
            modals_pages = ModalCookie(page)
            cookie_pages = AgreementPage(page)

            modals_pages.checking_page_url('.*' + pages)
            modals_pages.checking_the_cookie_modal(language)
            modals_pages.click_the_button_to_learn_more()
            cookie_pages.check_cookie_policy_page(language)
            modals_pages.cookie_modal_is_closed()
            modals_pages.refresh()
            modals_pages.cookie_modal_is_closed()

        @allure.title("[3712] Модальное окно Cookie. Переход по гиперссылки. "
                      "Пользователь не авторизован "
                      "(language: {language}), (device_type: "
                      "{device_type}), (pages: {pages})")
        def test_cookie_modal_hyperlink_follow(
                self, page, language, page_opening, pages):
            modals_pages = ModalCookie(page)
            cookie_pages = AgreementPage(page)

            modals_pages.checking_page_url('.*' + pages)
            modals_pages.checking_the_cookie_modal(language)
            modals_pages.click_hyperlink_privacy_policy()
            cookie_pages.check_privacy_policy_page(language)
            modals_pages.cookie_modal_is_closed()
            modals_pages.refresh()
            modals_pages.cookie_modal_is_closed()
