import re

import allure
import pytest
from data_tests import DEVICE_ALL, PRIZE_NUMBER_FOR_PURCHASE, USER_LANGUAGE

from config import get_host_config
from data.data_test import create_data_user, generate_random_string
from data.query_processing import response_purchase_prize, response_timer_stub
from pages.admin_page import AdminPage
from pages.agreement_page import AgreementPage
from pages.education_page import EducationPage
from pages.headers_page import HeadersDesktopPage
from pages.login_register_modal_page import LoginRegisterModal
from pages.modals_page import (
    CongratulationsYourWinModalWindow,
    InsufficientCoinsModalWindow,
)
from pages.prizes_page import PrizesPage


@pytest.mark.usefixtures("accepting_cookies")
@pytest.mark.parametrize("language", USER_LANGUAGE)
@pytest.mark.usefixtures("connect_facebook_request_blocking")
@allure.suite("KamKam Prizes Page")
class TestPrizesPage:
    @pytest.mark.parametrize("device_type", DEVICE_ALL)
    @allure.feature("Prizes. Пользователь не авторизован")
    class TestUserIsNotAuthorized:
        @allure.title("[3166, 3174] Страница Призы. Пользователь не "
                      "авторизован (language: {language}), "
                      "(device_type: {device_type})")
        def test_prizes_page_not_authorized(self, page, language, api_context):
            prizes = PrizesPage(page)
            headers = HeadersDesktopPage(page)
            register_login_modal = LoginRegisterModal(page)
            education_page = EducationPage(page)
            agreement_page = AgreementPage(page)

            headers.opening_prizes_page()
            prizes.timer_translation_comparison(language)
            prizes.header_banner_visible()
            prizes.coins_for_places_translation_comparison(language)
            prizes.checking_coins_for_places(language, api_context)
            prizes.checking_list_prizes_purchases(language, api_context)
            prizes.learn_details_not_authorized_translation_comparison(
                language)

            prizes.follow_hyperlink_register_learn_details()
            register_login_modal.login_modal_open()
            register_login_modal.checking_active_register(language)
            register_login_modal.checking_the_register_modal(language)
            register_login_modal.checking_first_banner_register_login_modal(
                language)
            register_login_modal.checking_second_banner_register_login_modal(
                language)
            register_login_modal.checking_third_banner_register_login_modal(
                language)
            register_login_modal.closing_registration_authorization_modal()

            prizes.follow_hyperlink_login_learn_details()
            register_login_modal.login_modal_open()
            register_login_modal.checking_active_log_in(language)
            register_login_modal.checking_the_login_modal(language)
            register_login_modal.checking_first_banner_register_login_modal(
                language)
            register_login_modal.checking_second_banner_register_login_modal(
                language)
            register_login_modal.checking_third_banner_register_login_modal(
                language)
            register_login_modal.closing_registration_authorization_modal()

            prizes.pressing_button_make_prediction_learn_details()

            headers.opening_prizes_page()
            prizes.pressing_button_view_tutorial_learn_details()
            education_page.click_button_closing_education_modal(language)

            headers.opening_prizes_page()
            prizes.pressing_button_conditions_learn_details()
            agreement_page.check_contest_rules_page(language)

        @allure.title("[3170, 3177] Страница Призы. Покупка приза. "
                      "Пользователь не авторизован (language: {language}), "
                      "(device_type: {device_type})")
        def test_purchase_of_prize_not_authorized(
                self, page, language, api_context):
            prizes = PrizesPage(page)
            headers = HeadersDesktopPage(page)
            register_login_modal = LoginRegisterModal(page)

            headers.opening_prizes_page()
            prizes.timer_translation_comparison(language)
            prizes.header_banner_visible()
            prizes.coins_for_places_translation_comparison(language)
            prizes.checking_coins_for_places(language, api_context)
            prizes.checking_list_prizes_purchases(language, api_context)
            prizes.learn_details_not_authorized_translation_comparison(
                language)

            prizes.purchasing_prize(7)
            register_login_modal.login_modal_open()
            register_login_modal.checking_active_log_in(language)
            register_login_modal.checking_the_login_modal(language)
            register_login_modal.checking_first_banner_register_login_modal(
                language)
            register_login_modal.checking_second_banner_register_login_modal(
                language)
            register_login_modal.checking_third_banner_register_login_modal(
                language)
            register_login_modal.closing_registration_authorization_modal()

        @allure.title("[2041] Призы. Таймер. Истек таймер. Пользователь не "
                      "авторизован (language: {language}), "
                      "(device_type: {device_type})")
        def test_prizes_page_timer_expired_not_authorized(
                self, page, language, api_context):
            prizes = PrizesPage(page)
            headers = HeadersDesktopPage(page)
            page.route(re.compile(
                '/api/v1/periods/xxx/'), response_timer_stub)

            headers.opening_prizes_page()
            prizes.checking_timer_stub(language)
            prizes.header_banner_visible()
            prizes.coins_for_places_translation_comparison(language)
            prizes.checking_coins_for_places(language, api_context)
            prizes.checking_list_prizes_purchases(language, api_context)
            prizes.learn_details_not_authorized_translation_comparison(
                language)

    @pytest.mark.parametrize("device_type", DEVICE_ALL)
    @allure.feature("Prizes. Пользователь авторизован")
    class TestUserIsAuthorized:

        @pytest.mark.skipif(get_host_config().startswith("https://xxxx"),
                            reason="the test is not for running on a "
                                   "production environments")
        @allure.title("[3169, 3176] Страница Призы. Покупка приза. У "
                      "пользователя недостаточно монет "
                      "(language: {language}), (device_type: {device_type})")
        def test_purchase_of_prize_no_coins(
                self, page, language, user_registration_subsequent_login,
                page_admin, api_context):

            (handle, first_name, last_name, birth_date, email, password,
             re_password) = user_registration_subsequent_login

            admin_panel = AdminPage(page_admin)
            prizes = PrizesPage(page)
            headers = HeadersDesktopPage(page)
            insufficient_coins_modal_window = InsufficientCoinsModalWindow(
                page)

            admin_panel.change_users_coins(email, '0')

            headers.opening_prizes_page()
            prizes.timer_translation_comparison(language)
            prizes.header_banner_visible()
            prizes.coins_for_places_translation_comparison(language)
            prizes.checking_coins_for_places(language, api_context)
            prizes.checking_list_prizes_purchases(language, api_context)
            prizes.learn_details_translation_comparison(language)
            prizes.purchasing_prize(7)
            (insufficient_coins_modal_window
             .insufficient_coins_modal_window_open())
            (insufficient_coins_modal_window
             .checking_insufficient_coins_modal_window(language))
            (insufficient_coins_modal_window
             .pressing_button_ok_insufficient_coins_modal_window())

            prizes.purchasing_prize(1)
            (insufficient_coins_modal_window
             .insufficient_coins_modal_window_open())
            (insufficient_coins_modal_window
             .checking_insufficient_coins_modal_window(language))
            (insufficient_coins_modal_window
             .close_insufficient_coins_modal_window())

        @allure.title("[1785, 3171] Страница Призы. Пользователь авторизован"
                      " (language: {language}), "
                      "(device_type: {device_type})")
        def test_prizes_page_authorized(
                self, page, language, api_context, authorization_user):
            prizes = PrizesPage(page)
            headers = HeadersDesktopPage(page)
            agreement_page = AgreementPage(page)

            headers.opening_prizes_page()
            prizes.timer_translation_comparison(language)
            prizes.header_banner_visible()
            prizes.coins_for_places_translation_comparison(language)
            prizes.checking_coins_for_places(language, api_context)
            prizes.checking_list_prizes_purchases(language, api_context)
            prizes.learn_details_translation_comparison(language)
            prizes.pressing_button_make_prediction_learn_details()
            headers.opening_prizes_page()
            prizes.pressing_button_rating_learn_details()
            headers.opening_prizes_page()
            prizes.pressing_button_conditions_learn_details()
            agreement_page.check_contest_rules_page(language)

        @pytest.mark.skipif(get_host_config().startswith("https://xxx"),
                            reason="the test is not for running on a "
                                   "production environments")
        @pytest.mark.parametrize(
            "prize_number_for_purchase", PRIZE_NUMBER_FOR_PURCHASE)
        @allure.title("[3168, 3175] Страница Призы. Покупка приза. "
                      "(language: {language}), (device_type: "
                      "{device_type}), "
                      "(prize_number: {prize_number_for_purchase})")
        def test_purchase_of_prize(
                self, page, language, user_registration_subsequent_login,
                page_admin, api_context, prize_number_for_purchase):
            (handle, first_name, last_name, birth_date, email, password,
             re_password) = user_registration_subsequent_login
            identifier, phone_number, address, review = create_data_user(
                language)
            full_name = first_name + ' ' + last_name

            admin_panel = AdminPage(page_admin)
            prizes = PrizesPage(page)
            headers = HeadersDesktopPage(page)
            congratulations_your_win = CongratulationsYourWinModalWindow(page)
            starting_coins = 100000
            admin_panel.change_users_coins(email, str(starting_coins))

            page.route(
                re.compile('/buy-with-form/'), response_purchase_prize)

            headers.opening_prizes_page()
            prizes.timer_translation_comparison(language)
            prizes.header_banner_visible()
            prizes.coins_for_places_translation_comparison(language)
            prizes.checking_coins_for_places(language, api_context)
            prizes.checking_list_prizes_purchases(language, api_context)
            prizes.learn_details_translation_comparison(language)
            prizes.purchasing_prize(prize_number_for_purchase)
            prizes.displaying_loader_button_get_prize(
                prize_number_for_purchase)
            congratulations_your_win.prize_submission_form_modal_window_open()
            (congratulations_your_win
             .checking_prize_submission_form_modal_window(language))
            congratulations_your_win.close_prize_submission_form_modal_window()

            prizes.purchasing_prize(prize_number_for_purchase)
            prizes.displaying_loader_button_get_prize(
                prize_number_for_purchase)
            congratulations_your_win.prize_submission_form_modal_window_open()
            (congratulations_your_win
             .checking_prize_submission_form_modal_window(language))
            (congratulations_your_win
             .filling_prize_submission_form_modal_window(
                full_name, identifier, address, phone_number, review))
            (congratulations_your_win
             .pressing_button_send_prize_submission_form_modal_window())
            (congratulations_your_win
             .send_button_loading_prize_submission_form_modal_window())
            (congratulations_your_win
             .prize_submission_form_modal_window_is_not_visible())
            (congratulations_your_win
             .successful_form_submission_modal_window_open())
            (congratulations_your_win
             .checking_successful_form_submission_modal_window(language))
            (congratulations_your_win
             .pressing_button_ok_successful_form_submission_modal_window())
            user_coins = starting_coins - prizes.get_price_prizes(
                api_context, prize_number_for_purchase)
            headers.checking_user_balance(str(user_coins))
            admin_panel.change_users_coins(email, '100')

        @pytest.mark.skipif(get_host_config().startswith("https://xxx"),
                            reason="the test is not for running on a "
                                   "production environments")
        @allure.title("[3428] Страница призы. Форма для заполнения "
                      "заявки на приз. (language: {language}), "
                      "(device_type: {device_type}), (prize_number: "
                      "{prize_number_for_purchase})")
        def test_checking_prize_submission_form_modal_window(
                self, page, language, user_registration_subsequent_login,
                page_admin, api_context):
            (handle, first_name, last_name, birth_date, email, password,
             re_password) = user_registration_subsequent_login

            admin_panel = AdminPage(page_admin)
            prizes = PrizesPage(page)
            headers = HeadersDesktopPage(page)
            congratulations_your_win = CongratulationsYourWinModalWindow(page)
            starting_coins = 100000
            admin_panel.change_users_coins(email, str(starting_coins))

            headers.opening_prizes_page()
            prizes.timer_translation_comparison(language)
            prizes.header_banner_visible()
            prizes.coins_for_places_translation_comparison(language)
            prizes.checking_coins_for_places(language, api_context)
            prizes.checking_list_prizes_purchases(language, api_context)
            prizes.learn_details_translation_comparison(language)
            prizes.purchasing_prize(7)
            prizes.displaying_loader_button_get_prize(7)
            congratulations_your_win.prize_submission_form_modal_window_open()

            congratulations_your_win.clear_input_email()
            (congratulations_your_win
             .pressing_button_send_prize_submission_form_modal_window())
            congratulations_your_win.display_error_fields_are_empty(language)
            (congratulations_your_win
             .send_button_disabled_prize_submission_form_modal_window())
            (congratulations_your_win
             .fill_input_email(generate_random_string(
                45, numbers=True, latin_letters=True,
                special_characters=True)))
            (congratulations_your_win
             .display_error_field_email_invalid(language))
            (congratulations_your_win
             .send_button_disabled_prize_submission_form_modal_window())

            admin_panel.change_users_coins(email, '100')

        @allure.title("[2041] Призы. Таймер. Истек таймер. Пользователь "
                      "авторизован (language: {language}), "
                      "(device_type: {device_type})")
        def test_prizes_page_timer_expired_authorized(
                self, page, language, api_context, authorization_user):
            prizes = PrizesPage(page)
            headers = HeadersDesktopPage(page)
            page.route(
                re.compile('/api/v1/periods/xxx/'), response_timer_stub)

            headers.opening_prizes_page()
            prizes.checking_timer_stub(language)
            prizes.header_banner_visible()
            prizes.coins_for_places_translation_comparison(language)
            prizes.checking_coins_for_places(language, api_context)
            prizes.checking_list_prizes_purchases(language, api_context)
            prizes.learn_details_translation_comparison(language)
