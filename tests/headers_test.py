import allure
import pytest

from config import get_user_config
from data.data_test import get_data_user
from pages.headers_page import HeadersDesktopPage
from pages.login_register_modal_page import LoginRegisterModal
from tests.data_tests import DEVICE_ALL, USER_LANGUAGE
from tests.general_steps import (
    checking_header_user_authorized,
    checking_header_user_not_authorized,
    checking_login_modal,
    checking_profile_menu,
    checking_register_modal,
    click_user_balance_button_in_header,
    faq_page_open,
    open_page_achievements,
    open_page_history,
    open_page_my_details,
    open_page_my_prizes,
    open_page_statistics,
    predictions_page_open,
    prizes_page_open,
    rankings_page_open,
    winners_page_open,
)

DATA_USER = get_user_config()


@pytest.mark.usefixtures("accepting_cookies")
@pytest.mark.parametrize("language", USER_LANGUAGE)
@pytest.mark.usefixtures("connect_facebook_request_blocking")
@allure.suite("KamKam Login Registration Modal")
class TestHeader:
    @pytest.mark.parametrize("device_type", DEVICE_ALL)
    @allure.feature("Header. Пользователь не авторизован")
    class TestUserIsNotAuthorized:

        @allure.title("[2111, 2113] Хедер. Пользователь не авторизован "
                      "(language: {language}), (device_type: {device_type})")
        def test_header_user_not_authorized(self, page, language):
            headers = HeadersDesktopPage(page)
            login_register_modal = LoginRegisterModal(page)

            checking_header_user_not_authorized(page, language)
            predictions_page_open(page, language)

            headers.opening_rankings_page()
            rankings_page_open(page, language)

            headers.click_main_logo_in_header()
            predictions_page_open(page, language)

            headers.opening_winners_page()
            winners_page_open(page, language)

            headers.click_main_logo_in_header()
            predictions_page_open(page, language)

            headers.opening_prizes_page()
            prizes_page_open(page, language)

            headers.click_main_logo_in_header()
            predictions_page_open(page, language)

            headers.opening_header_faq()
            faq_page_open(page, language)

            headers.click_main_logo_in_header()
            predictions_page_open(page, language)

            headers.opening_modal_authorization()
            checking_login_modal(page, language)
            login_register_modal.closing_registration_authorization_modal()

            headers.opening_modal_register()
            checking_register_modal(page, language)
            login_register_modal.closing_registration_authorization_modal()

    @pytest.mark.parametrize("device_type", DEVICE_ALL)
    @allure.feature("Header. Пользователь авторизован")
    class TestUserIsAuthorized:

        @allure.title("[2112, 2114] Хедер. Пользователь авторизован "
                      "(language: {language}), (device_type: {device_type})")
        def test_header_user_authorized(
                self, page, language, authorization_user, api_context):
            login = DATA_USER['user']['login']
            password = DATA_USER['user']['password']

            (email, username, first_name, last_name, date_of_birth,
             user_gender, coins) = get_data_user(api_context, login, password)

            headers = HeadersDesktopPage(page)

            checking_header_user_authorized(page, language, username, coins)
            headers.checking_new_notification_count_icon(
                api_context, login, password)
            checking_profile_menu(page, language, username)
            predictions_page_open(page, language)

            headers.opening_rankings_page()
            rankings_page_open(page, language)

            headers.opening_predictions_page()
            predictions_page_open(page, language)

            headers.opening_rankings_page()
            rankings_page_open(page, language)

            headers.click_main_logo_in_header()
            predictions_page_open(page, language)

            headers.opening_winners_page()
            winners_page_open(page, language)

            headers.click_main_logo_in_header()
            predictions_page_open(page, language)

            headers.opening_prizes_page()
            prizes_page_open(page, language)

            headers.click_main_logo_in_header()
            predictions_page_open(page, language)

            headers.opening_header_faq()
            faq_page_open(page, language)

            headers.click_main_logo_in_header()
            predictions_page_open(page, language)

            open_page_statistics(page, language)
            headers.click_main_logo_in_header()
            predictions_page_open(page, language)

            open_page_achievements(page, language)
            headers.click_main_logo_in_header()
            predictions_page_open(page, language)

            open_page_history(page, language)
            headers.click_main_logo_in_header()
            predictions_page_open(page, language)

            open_page_my_prizes(page, language)
            headers.click_main_logo_in_header()
            predictions_page_open(page, language)

            open_page_my_details(page, language)
            headers.click_main_logo_in_header()
            predictions_page_open(page, language)

            click_user_balance_button_in_header(page, language)
            headers.click_main_logo_in_header()
            predictions_page_open(page, language)
