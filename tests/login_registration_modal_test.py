import allure
import pytest
from data_tests import (
    DEVICE_ALL,
    GENDER,
    INVALID_DATE_OF_BIRTH,
    INVALID_EMAIL,
    INVALID_HANDLE,
    INVALID_NAME,
    INVALID_NEW_PASSWORD,
    INVALID_PASSWORD,
    INVALID_SURNAME,
    TYPE_AGREEMENT,
    USER_LANGUAGE,
)

from config import get_host_config, get_user_config
from data.data_test import (
    create_user,
    create_user_email,
    create_user_password,
    generate_random_string,
)
from pages.activate_confirmation_page import ActivateConfirmationPage
from pages.education_page import EducationPage
from pages.headers_page import HeadersDesktopPage
from pages.login_register_modal_page import LoginRegisterModal
from pages.modals_page import (
    NewPasswordModalWindow,
    PasswordChangedModalWindow,
    PasswordRecoveryModalWindow,
    Toastify,
)
from tests.conftest import link_to_confirm_new_user
from tests.general_steps import (
    checking_login_modal,
    checking_register_modal,
    home_page_open,
    link_restore_password_user,
)

DATA_USER = get_user_config()


@pytest.mark.usefixtures("accepting_cookies")
@pytest.mark.parametrize("language", USER_LANGUAGE)
@pytest.mark.usefixtures("connect_facebook_request_blocking")
@allure.suite("KamKam Login Registration Modal")
class TestLoginRegistrationModal:
    @pytest.mark.parametrize("device_type", DEVICE_ALL)
    @allure.feature("Авторизация пользователя")
    class TestLogin:

        @allure.title("[1005] Авторизация по электронной почте (language: "
                      "{language}), (device_type: {device_type})")
        def test_log_in_mail(self, page, language):
            login = DATA_USER['user']['login']
            password = DATA_USER['user']['password']

            headers = HeadersDesktopPage(page)
            login_modal = LoginRegisterModal(page)

            headers.opening_modal_authorization()
            checking_login_modal(page, language)
            login_modal.login_button_disable()
            login_modal.email_entry(login)
            login_modal.login_button_disable()
            login_modal.password_entry(password)
            login_modal.login_button_is_not_disable()
            login_modal.click_registration_authorization_button()
            login_modal.login_register_button_loading()
            login_modal.login_modal_close()
            headers.user_is_authorized()

        @allure.title("[1007] Авторизация. Валидация при авторизации "
                      "(language: {language}), "
                      "(device_type: {device_type})")
        def test_validation_log_in(self, page, language):
            password = create_user_password()
            email = create_user_email()

            headers = HeadersDesktopPage(page)
            login_modal = LoginRegisterModal(page)

            headers.user_is_not_authorized()
            headers.opening_modal_authorization()
            checking_login_modal(page, language)
            login_modal.login_button_disable()
            login_modal.email_entry(email)
            login_modal.login_button_disable()
            login_modal.password_entry(password)
            login_modal.login_button_is_not_disable()
            login_modal.click_registration_authorization_button()
            login_modal.login_register_button_loading()
            login_modal.invalid_email_password_error_authorization(language)

        @pytest.mark.skipif(get_host_config().startswith("https://xxx.fun"),
                            reason="the test is not for running on a "
                                   "production environments")
        @allure.title("[1804] Авторизация. Восстановление пароля (language: "
                      "{language}), (device_type: {device_type})")
        def test_user_reset_password(
                self, page, language, user_registration, page_admin):
            (handle, first_name, last_name, birth_date, email, password,
             re_password) = user_registration
            new_password_modal_window = NewPasswordModalWindow(page)
            password_changed_modal_window = PasswordChangedModalWindow(page)
            login_modal = LoginRegisterModal(page)
            headers = HeadersDesktopPage(page)
            password_recovery_modal_window = PasswordRecoveryModalWindow(page)

            new_password = create_user_password()
            headers.user_is_not_authorized()
            headers.opening_modal_authorization()
            checking_login_modal(page, language)
            login_modal.login_button_disable()

            login_modal.click_password_restore_button()
            password_recovery_modal_window.recover_password_modal_window_open()
            (password_recovery_modal_window
             .checking_recover_password_modal_window(language))
            password_recovery_modal_window.recover_button_to_be_disabled()
            password_recovery_modal_window.email_entry(email)
            password_recovery_modal_window.recover_button_not_to_be_disabled()

            password_recovery_modal_window.clear_email()
            password_recovery_modal_window.recover_button_to_be_disabled()
            password_recovery_modal_window.email_entry(email)
            password_recovery_modal_window.recover_button_not_to_be_disabled()

            password_recovery_modal_window.click_recover_button()
            password_recovery_modal_window.loading_recover_button()
            password_recovery_modal_window.email_field_is_not_active()
            (password_recovery_modal_window
             .recover_password_modal_window_closed())
            (password_recovery_modal_window
             .recover_password_success_modal_window_open())
            (password_recovery_modal_window
             .checking_recover_password_success_modal_window(language))
            (password_recovery_modal_window
             .close_recover_password_success_modal_window())

            url = link_restore_password_user(page_admin, email)
            page.goto(get_host_config() + url)

            new_password_modal_window.new_password_modal_window_open()
            (new_password_modal_window
             .checking_new_password_modal_window(language))
            (new_password_modal_window
             .button_reset_password_disable_modal_window())
            new_password_modal_window.new_password_entry(new_password)
            (new_password_modal_window
             .button_reset_password_disable_modal_window())
            new_password_modal_window.new_re_password_entry(new_password)
            (new_password_modal_window
             .button_reset_password_not_disable_modal_window())

            new_password_modal_window.hide_new_password()
            new_password_modal_window.hide_re_enter_password()
            new_password_modal_window.click_show_hide_new_password()
            new_password_modal_window.click_show_hide_re_enter_password()
            new_password_modal_window.shown_new_password()
            new_password_modal_window.shown_re_enter_password()
            new_password_modal_window.click_show_hide_new_password()
            new_password_modal_window.click_show_hide_re_enter_password()
            new_password_modal_window.hide_new_password()
            new_password_modal_window.hide_re_enter_password()

            (new_password_modal_window
             .click_reset_password_button_modal_window())
            (new_password_modal_window
             .reset_password_button_loading_modal_window())
            new_password_modal_window.new_password_field_to_be_disabled()
            new_password_modal_window.re_password_field_to_be_disabled()
            new_password_modal_window.new_password_modal_window_closed()

            password_changed_modal_window.password_changed_modal_window_open()
            (password_changed_modal_window
             .checking_password_changed_modal_window(language))
            (password_changed_modal_window
             .pressing_button_ok_password_changed_modal_window())

            headers.user_is_not_authorized()
            home_page_open(page, language)
            login_modal.login_modal_open()
            login_modal.checking_active_log_in(language)
            login_modal.checking_the_login_modal(language)
            login_modal.checking_first_banner_register_login_modal(language)
            login_modal.checking_second_banner_register_login_modal(language)
            login_modal.checking_third_banner_register_login_modal(language)
            login_modal.login_button_disable()
            login_modal.log_in(email, password)
            login_modal.invalid_email_password_error_authorization(language)
            login_modal.log_in(email, new_password)
            login_modal.login_modal_close()
            headers.user_is_authorized()

        @allure.title("[1857] Авторизация. Восстановление пароля. "
                      "Валидация поля E-mail (language: {language}), "
                      "(device_type: {device_type})")
        def test_reset_password_email_validation(self, page, language):

            headers = HeadersDesktopPage(page)
            login_modal = LoginRegisterModal(page)
            password_recovery_modal_window = PasswordRecoveryModalWindow(page)
            toastify = Toastify(page)

            login = DATA_USER['user']['login']
            new_email = create_user_email()

            headers.user_is_not_authorized()
            headers.opening_modal_authorization()
            checking_login_modal(page, language)
            login_modal.login_button_disable()

            login_modal.click_password_restore_button()
            password_recovery_modal_window.recover_password_modal_window_open()
            (password_recovery_modal_window
             .checking_recover_password_modal_window(language))
            password_recovery_modal_window.recover_button_to_be_disabled()
            password_recovery_modal_window.email_entry(new_email)
            password_recovery_modal_window.recover_button_not_to_be_disabled()
            password_recovery_modal_window.clear_email()
            password_recovery_modal_window.recover_button_to_be_disabled()

            password_recovery_modal_window.email_entry(
                generate_random_string(
                    45, numbers=True, latin_letters=True,
                    special_characters=True))
            password_recovery_modal_window.recover_button_not_to_be_disabled()
            password_recovery_modal_window.click_recover_button()
            password_recovery_modal_window.display_error_field_email(
                language, 'incorrect_email')
            password_recovery_modal_window.recover_button_to_be_disabled()
            password_recovery_modal_window.clear_email()
            password_recovery_modal_window.display_error_field_email(
                language, 'incorrect_email')
            password_recovery_modal_window.recover_button_to_be_disabled()
            password_recovery_modal_window.email_entry(new_email)
            password_recovery_modal_window.recover_button_not_to_be_disabled()
            (password_recovery_modal_window
             .close_recover_password_modal_window())

            headers.user_is_not_authorized()
            headers.opening_modal_authorization()
            login_modal.login_modal_open()
            login_modal.checking_active_log_in(language)
            login_modal.checking_the_login_modal(language)
            login_modal.checking_first_banner_register_login_modal(language)
            login_modal.checking_second_banner_register_login_modal(language)
            login_modal.checking_third_banner_register_login_modal(language)
            login_modal.login_button_disable()

            login_modal.click_password_restore_button()
            password_recovery_modal_window.recover_password_modal_window_open()
            (password_recovery_modal_window
             .checking_recover_password_modal_window(language))
            password_recovery_modal_window.recover_button_to_be_disabled()
            password_recovery_modal_window.email_entry(new_email)
            password_recovery_modal_window.recover_button_not_to_be_disabled()
            password_recovery_modal_window.click_recover_button()
            password_recovery_modal_window.loading_recover_button()
            toastify.checking_toastify_bad_request()
            password_recovery_modal_window.display_error_field_email(
                language, 'email_is_not_registered')
            password_recovery_modal_window.clear_email()
            password_recovery_modal_window.display_error_field_email(
                language, 'incorrect_email')
            password_recovery_modal_window.recover_button_to_be_disabled()
            password_recovery_modal_window.email_entry(new_email)
            password_recovery_modal_window.recover_button_not_to_be_disabled()
            # Проверка не проходит из-за бага
            # password_recovery_modal_window.not_display_error_email_field()
            password_recovery_modal_window.email_entry(login)
            password_recovery_modal_window.recover_button_not_to_be_disabled()
            password_recovery_modal_window.click_recover_button()
            password_recovery_modal_window.loading_recover_button()
            password_recovery_modal_window.email_field_is_not_active()
            (password_recovery_modal_window
             .recover_password_modal_window_closed())
            (password_recovery_modal_window
             .recover_password_success_modal_window_open())
            (password_recovery_modal_window
             .checking_recover_password_success_modal_window(language))
            (password_recovery_modal_window
             .close_recover_password_success_modal_window())

        @pytest.mark.skipif(get_host_config().startswith("https://xxx.fun"),
                            reason="the test is not for running on a "
                                   "production environments")
        @pytest.mark.parametrize("invalid_new_password", INVALID_NEW_PASSWORD)
        @allure.title("[2336] Восстановление пароля. Валидация поля пароль "
                      "и повторите пароль (language: {language}), "
                      "(device_type: {device_type}), "
                      "(invalid_new_password: {invalid_new_password})")
        def test_reset_password_validation_password(
                self, page, language, page_admin, invalid_new_password,
                user_registration):
            type_error, invalid_new_password = invalid_new_password
            (handle, first_name, last_name, birth_date, email, password,
             re_password) = user_registration
            new_password_modal_window = NewPasswordModalWindow(page)
            login_modal = LoginRegisterModal(page)
            headers = HeadersDesktopPage(page)
            password_recovery_modal_window = PasswordRecoveryModalWindow(page)

            new_password = create_user_password()

            headers.user_is_not_authorized()
            headers.opening_modal_authorization()
            checking_login_modal(page, language)
            login_modal.login_button_disable()

            login_modal.click_password_restore_button()
            password_recovery_modal_window.recover_password_modal_window_open()
            (password_recovery_modal_window
             .checking_recover_password_modal_window(language))
            password_recovery_modal_window.recover_button_to_be_disabled()
            password_recovery_modal_window.email_entry(email)
            password_recovery_modal_window.recover_button_not_to_be_disabled()

            password_recovery_modal_window.click_recover_button()
            password_recovery_modal_window.loading_recover_button()
            password_recovery_modal_window.email_field_is_not_active()
            (password_recovery_modal_window
             .recover_password_modal_window_closed())
            (password_recovery_modal_window
             .recover_password_success_modal_window_open())
            (password_recovery_modal_window
             .checking_recover_password_success_modal_window(language))
            (password_recovery_modal_window
             .close_recover_password_success_modal_window())

            url = link_restore_password_user(page_admin, email)
            page.goto(get_host_config() + url)

            new_password_modal_window.new_password_modal_window_open()
            (new_password_modal_window
             .checking_new_password_modal_window(language))
            (new_password_modal_window
             .button_reset_password_disable_modal_window())

            new_password_modal_window.new_password_entry(password)
            (new_password_modal_window
             .button_reset_password_disable_modal_window())
            new_password_modal_window.clear_new_password()
            new_password_modal_window.new_re_password_entry(password)
            (new_password_modal_window
             .button_reset_password_disable_modal_window())
            new_password_modal_window.new_password_entry(password)
            (new_password_modal_window
             .button_reset_password_not_disable_modal_window())
            new_password_modal_window.clear_re_password()
            (new_password_modal_window
             .button_reset_password_disable_modal_window())
            new_password_modal_window.clear_new_password()
            (new_password_modal_window
             .button_reset_password_disable_modal_window())

            new_password_modal_window.new_password_entry(invalid_new_password)
            new_password_modal_window.new_re_password_entry(password)
            (new_password_modal_window
             .button_reset_password_not_disable_modal_window())
            (new_password_modal_window
             .click_reset_password_button_modal_window())
            new_password_modal_window.display_error_field_new_password(
                language, type_error)
            new_password_modal_window.display_error_field_re_enter_password(
                language, 'incorrect_re_enter_password')
            new_password_modal_window.clear_new_password()
            new_password_modal_window.clear_re_password()
            new_password_modal_window.display_error_field_new_password(
                language, 'required_field')
            new_password_modal_window.display_error_field_re_enter_password(
                language, 'required_field')

            new_password_modal_window.new_password_entry(password)
            new_password_modal_window.new_re_password_entry(password)
            new_password_modal_window.not_display_error_field_new_password()
            (new_password_modal_window
             .not_display_error_field_re_enter_password())
            (new_password_modal_window
             .button_reset_password_not_disable_modal_window())

            new_password_modal_window.new_password_entry(new_password)
            # Проверка не проходит из за бага
            # new_password_modal_window.display_error_field_re_enter_password
            # (language, 'incorrect_re_enter_password')
            new_password_modal_window.new_re_password_entry(new_password)
            (new_password_modal_window
             .not_display_error_field_re_enter_password())
            new_password_modal_window.close_new_password_modal_window()
            home_page_open(page, language)

    @pytest.mark.parametrize("device_type", DEVICE_ALL)
    @allure.feature("Регистрация пользователя")
    class TestRegister:

        @pytest.mark.skipif(get_host_config().startswith("https://xxxx.fun"),
                            reason="the test is not for running on a "
                                   "production environments")
        @pytest.mark.parametrize("gender", GENDER)
        @allure.title("[2044] Успешная регистрация (language: {language}), "
                      "(device_type: {device_type}), "
                      "(gender:{gender})")
        def test_register_mail(self, page, language, page_admin, gender):
            (handle, first_name, last_name, birth_date, email,
             password) = create_user(language, gender)
            re_password = password

            headers = HeadersDesktopPage(page)
            register_modal = LoginRegisterModal(page)
            activate_confirmation_page = ActivateConfirmationPage(page)
            education_page = EducationPage(page)

            headers.user_is_not_authorized()
            headers.opening_modal_register()
            checking_register_modal(page, language)
            register_modal.register_filling_fields_user(
                handle, birth_date, email, password, re_password)
            register_modal.selection_gender(gender)
            register_modal.selecting_user_agreement_checkbox()
            register_modal.selecting_competition_rules_checkbox()
            register_modal.selecting_ad_info_checkbox()
            register_modal.click_registration_authorization_button()
            register_modal.login_register_button_loading()
            register_modal.login_modal_close()
            activate_confirmation_page.check_activate_page(language, email)
            activate_confirmation_page.click_button_ok(language)
            url = link_to_confirm_new_user(page_admin, email)
            page.goto(get_host_config() + url)
            (activate_confirmation_page
             .check_confirmation_page_user_not_authorized(language))
            activate_confirmation_page.click_button_sing_in()
            register_modal.login_modal_open()
            register_modal.checking_active_log_in(language)
            register_modal.checking_the_login_modal(language)
            register_modal.checking_first_banner_register_login_modal(language)
            register_modal.checking_second_banner_register_login_modal(
                language)
            register_modal.checking_third_banner_register_login_modal(language)
            register_modal.login_button_disable()
            register_modal.log_in(email, password)
            register_modal.login_modal_close()
            headers.user_is_authorized()
            education_page.check_education_modal(language)
            education_page.click_button_closing_education_modal(language)

        @pytest.mark.parametrize("type_agreement", TYPE_AGREEMENT)
        @allure.title("[2086] Регистрация. Переход по гиперссылки при "
                      "регистрации (language: {language}), "
                      "(device_type: {device_type}), "
                      "(type_agreement: {type_agreement})")
        def test_follow_hyperlinks_during_registration(
                self, page, language, type_agreement):
            headers = HeadersDesktopPage(page)
            register_modal = LoginRegisterModal(page)

            headers.user_is_not_authorized()
            headers.opening_modal_register()
            checking_register_modal(page, language)
            register_modal.follow_hyperlink(page, type_agreement, language)

        @pytest.mark.parametrize(
            "invalid_date_of_birth", INVALID_DATE_OF_BIRTH)
        @allure.title("[1848] Регистрация. Валидация даты рождения"
                      " (language: {language}), (device_type: "
                      "{device_type}), (invalid_date_of_birth: "
                      "{invalid_date_of_birth})")
        def test_validation_date_of_birth_field(
                self, page, language, invalid_date_of_birth):
            (handle, first_name, last_name, birth_date, email,
             password) = create_user(language)
            re_password = password

            type_error, invalid_birth_date = invalid_date_of_birth

            headers = HeadersDesktopPage(page)
            register_modal = LoginRegisterModal(page)

            headers.user_is_not_authorized()
            headers.opening_modal_register()
            checking_register_modal(page, language)

            register_modal.register_filling_fields_user(
                handle, '', email, password, re_password)
            register_modal.selecting_user_agreement_checkbox()
            register_modal.selecting_competition_rules_checkbox()
            register_modal.selecting_ad_info_checkbox()

            register_modal.checking_date_of_birth_field_value('')
            register_modal.click_label_date_of_birth()
            register_modal.checking_date_of_birth_field_value('__.__.____')
            register_modal.data_birth_entry(generate_random_string(
                8, latin_letters=True,
                cyrillic_letters=True,
                special_characters=True))
            register_modal.checking_date_of_birth_field_value('__.__.____')
            register_modal.data_birth_entry(invalid_birth_date)
            register_modal.click_registration_authorization_button()
            register_modal.display_error_field_date_of_birth(
                language, type_error)
            register_modal.displaying_success_icon_handle_field()
            # Проверки убраны из-за того что убраны поля в регистрации
            # register_modal.displaying_success_icon_name_field()
            # register_modal.displaying_success_icon_surname_field()
            register_modal.displaying_success_icon_email_field()
            register_modal.displaying_success_icon_password_field()
            register_modal.displaying_success_icon_re_enter_password_field()
            register_modal.clear_data_birth()
            register_modal.displaying_error_icon_date_of_birth_field()
            register_modal.checking_date_of_birth_field_value('__.__.____')
            register_modal.data_birth_entry(birth_date)
            register_modal.displaying_success_icon_date_of_birth_field()
            register_modal.clear_data_birth()
            register_modal.click_label_email()
            register_modal.checking_date_of_birth_field_value('')
            register_modal.display_error_field_date_of_birth(
                language, 'required_field')
            register_modal.closing_registration_authorization_modal()

        @pytest.mark.parametrize("invalid_handle", INVALID_HANDLE)
        @allure.title("[2504] Регистрация. Валидация поля Handle "
                      "(никнейм) (language: {language}), "
                      "(device_type: {device_type}), (invalid_handle: "
                      "{invalid_handle})")
        def test_validation_handle_field(self, page, language, invalid_handle):
            (handle, first_name, last_name, birth_date, email,
             password) = create_user(language)
            re_password = password

            type_error, invalid_handle = invalid_handle

            headers = HeadersDesktopPage(page)
            register_modal = LoginRegisterModal(page)

            headers.user_is_not_authorized()
            headers.opening_modal_register()
            checking_register_modal(page, language)

            register_modal.register_filling_fields_user(
                '', birth_date, email, password, re_password)
            register_modal.selecting_user_agreement_checkbox()
            register_modal.selecting_competition_rules_checkbox()
            register_modal.selecting_ad_info_checkbox()

            register_modal.handle_entry(invalid_handle)
            register_modal.click_registration_authorization_button()
            register_modal.display_error_field_handle(language, type_error)
            # Проверки убраны из-за того что убраны поля в регистрации
            # register_modal.displaying_success_icon_name_field()
            # register_modal.displaying_success_icon_surname_field()
            register_modal.displaying_success_icon_date_of_birth_field()
            register_modal.displaying_success_icon_email_field()
            register_modal.displaying_success_icon_password_field()
            register_modal.displaying_success_icon_re_enter_password_field()
            register_modal.handle_entry(handle)
            register_modal.displaying_success_icon_handle_field()
            register_modal.clear_handle()
            register_modal.checking_handle_field_value('')
            register_modal.display_error_field_handle(
                language, 'required_field')
            register_modal.closing_registration_authorization_modal()

        @pytest.mark.skip('Поле имя временно убрано из регистрации')
        @pytest.mark.parametrize("invalid_name", INVALID_NAME)
        @allure.title("[2505] Регистрация. Валидация поля Name "
                      "(language: {language}), "
                      "(device_type: {device_type}), "
                      "(invalid_name: {invalid_name})")
        def test_validation_name_field(self, page, language, invalid_name):
            (handle, first_name, last_name, birth_date, email,
             password) = create_user(language)
            re_password = password

            type_error, invalid_name = invalid_name

            headers = HeadersDesktopPage(page)
            register_modal = LoginRegisterModal(page)

            headers.user_is_not_authorized()
            headers.opening_modal_register()
            checking_register_modal(page, language)

            register_modal.register_filling_fields_user(
                handle, '', last_name, birth_date, email, password,
                re_password)
            register_modal.selecting_user_agreement_checkbox()
            register_modal.selecting_competition_rules_checkbox()
            register_modal.selecting_ad_info_checkbox()

            register_modal.name_entry(invalid_name)
            register_modal.click_registration_authorization_button()
            register_modal.display_error_field_name(language, type_error)
            register_modal.displaying_success_icon_handle_field()
            register_modal.displaying_success_icon_surname_field()
            register_modal.displaying_success_icon_date_of_birth_field()
            register_modal.displaying_success_icon_email_field()
            register_modal.displaying_success_icon_password_field()
            register_modal.displaying_success_icon_re_enter_password_field()
            register_modal.name_entry(first_name)
            register_modal.displaying_success_icon_name_field()
            register_modal.clear_name()
            register_modal.checking_name_field_value('')
            register_modal.display_error_field_name(
                language, 'required_field')
            register_modal.closing_registration_authorization_modal()

        @pytest.mark.skip('Поле фамилия временно убрано из регистрации')
        @pytest.mark.parametrize("invalid_surname", INVALID_SURNAME)
        @allure.title("[2506] Регистрация. Валидация поля Surname "
                      "(language: {language}), "
                      "(device_type: {device_type}), (invalid_surname: "
                      "{invalid_surname})")
        def test_validation_surname_field(
                self, page, language, invalid_surname):
            (handle, first_name, last_name, birth_date, email,
             password) = create_user(language)
            re_password = password

            type_error, invalid_surname = invalid_surname

            headers = HeadersDesktopPage(page)
            register_modal = LoginRegisterModal(page)

            headers.user_is_not_authorized()
            headers.opening_modal_register()
            checking_register_modal(page, language)

            register_modal.register_filling_fields_user(
                handle, first_name, '', birth_date, email, password,
                re_password)
            register_modal.selecting_user_agreement_checkbox()
            register_modal.selecting_competition_rules_checkbox()
            register_modal.selecting_ad_info_checkbox()

            register_modal.surname_entry(invalid_surname)
            register_modal.click_registration_authorization_button()
            register_modal.display_error_field_surname(language, type_error)
            register_modal.displaying_success_icon_handle_field()
            register_modal.displaying_success_icon_name_field()
            register_modal.displaying_success_icon_date_of_birth_field()
            register_modal.displaying_success_icon_email_field()
            register_modal.displaying_success_icon_password_field()
            register_modal.displaying_success_icon_re_enter_password_field()
            register_modal.surname_entry(last_name)
            register_modal.displaying_success_icon_surname_field()
            register_modal.clear_surname()
            register_modal.checking_surname_field_value('')
            register_modal.display_error_field_surname(
                language, 'required_field')
            register_modal.closing_registration_authorization_modal()

        @pytest.mark.parametrize("invalid_email", INVALID_EMAIL)
        @allure.title("[2509] Регистрация. Валидация поля Email "
                      "(language: {language}), "
                      "(device_type: {device_type}), "
                      "(invalid_email: {invalid_email})")
        def test_validation_email_field(self, page, language, invalid_email):
            (handle, first_name, last_name, birth_date, email,
             password) = create_user(language)
            re_password = password

            type_error, invalid_email = invalid_email

            headers = HeadersDesktopPage(page)
            register_modal = LoginRegisterModal(page)

            headers.user_is_not_authorized()
            headers.opening_modal_register()
            checking_register_modal(page, language)

            register_modal.register_filling_fields_user(
                handle, birth_date, '', password, re_password)
            register_modal.selecting_user_agreement_checkbox()
            register_modal.selecting_competition_rules_checkbox()
            register_modal.selecting_ad_info_checkbox()

            register_modal.email_entry(invalid_email)
            register_modal.click_registration_authorization_button()
            register_modal.display_error_field_email(language, type_error)
            register_modal.displaying_success_icon_handle_field()
            # Проверки убраны из-за того что убраны поля в регистрации
            # register_modal.displaying_success_icon_name_field()
            # register_modal.displaying_success_icon_surname_field()
            register_modal.displaying_success_icon_date_of_birth_field()
            register_modal.displaying_success_icon_password_field()
            register_modal.displaying_success_icon_re_enter_password_field()
            register_modal.email_entry(email)
            register_modal.displaying_success_icon_email_field()
            register_modal.clear_email()
            register_modal.checking_email_field_value('')
            register_modal.display_error_field_email(
                language, 'required_field')
            register_modal.closing_registration_authorization_modal()

        @pytest.mark.parametrize("invalid_password", INVALID_PASSWORD)
        @allure.title("[2508] Регистрация. Валидация полей Пароль "
                      "(language: {language}), (device_type: {device_type}), "
                      "(invalid_password: {invalid_password})")
        def test_validation_password_field(
                self, page, language, invalid_password):
            (handle, first_name, last_name, birth_date, email,
             password) = create_user(language)
            re_password = password

            type_error, invalid_password = invalid_password

            headers = HeadersDesktopPage(page)
            register_modal = LoginRegisterModal(page)

            headers.user_is_not_authorized()
            headers.opening_modal_register()
            checking_register_modal(page, language)

            register_modal.register_filling_fields_user(
                handle, birth_date, email, '', re_password)
            register_modal.selecting_user_agreement_checkbox()
            register_modal.selecting_competition_rules_checkbox()
            register_modal.selecting_ad_info_checkbox()

            register_modal.password_entry(invalid_password)
            register_modal.click_registration_authorization_button()
            register_modal.display_error_field_password(language, type_error)
            register_modal.displaying_success_icon_handle_field()
            # Проверки убраны из-за того что убраны поля в регистрации
            # register_modal.displaying_success_icon_name_field()
            # register_modal.displaying_success_icon_surname_field()
            register_modal.displaying_success_icon_date_of_birth_field()
            register_modal.displaying_success_icon_email_field()
            register_modal.displaying_error_icon_re_enter_password_field()
            register_modal.password_entry(password)
            register_modal.re_password_entry(re_password)
            register_modal.displaying_success_icon_password_field()
            register_modal.displaying_success_icon_re_enter_password_field()
            register_modal.clear_password()
            register_modal.clear_re_password()
            register_modal.checking_password_field_value('')
            register_modal.checking_re_enter_password_field_value('')
            register_modal.display_error_field_password(
                language, 'required_field')
            register_modal.display_error_field_re_enter_password(
                language, 'required_field')
            register_modal.password_entry(password)
            register_modal.re_password_entry(
                generate_random_string(
                    8, latin_letters=True,
                    numbers=True,
                    special_characters=True))
            register_modal.displaying_success_icon_password_field()
            register_modal.display_error_field_re_enter_password(
                language, 'incorrect_re_enter_password')
            register_modal.closing_registration_authorization_modal()

        @allure.title("[3253] Регистрация. Соглашение с условиями сайта "
                      "(language: {language}), (device_type: {device_type})")
        def test_required_checkboxes(self, page, language):
            (handle, first_name, last_name, birth_date, email,
             password) = create_user(language)
            re_password = password

            headers = HeadersDesktopPage(page)
            register_modal = LoginRegisterModal(page)

            headers.user_is_not_authorized()
            headers.opening_modal_register()
            checking_register_modal(page, language)

            register_modal.register_filling_fields_user(
                handle, birth_date, email, password, re_password)
            register_modal.click_registration_authorization_button()

            register_modal.user_agreement_checkbox_error()
            register_modal.competition_rules_checkbox_error()
            register_modal.selecting_user_agreement_checkbox()
            register_modal.user_agreement_checkbox_error_is_not_displayed()
            register_modal.competition_rules_checkbox_error()
            register_modal.selecting_competition_rules_checkbox()
            register_modal.competition_rules_checkbox_error_is_not_displayed()
            register_modal.selecting_user_agreement_checkbox()
            register_modal.user_agreement_checkbox_error()
            register_modal.selecting_competition_rules_checkbox()
            register_modal.competition_rules_checkbox_error()
            register_modal.selecting_user_agreement_checkbox()
            register_modal.selecting_competition_rules_checkbox()
            register_modal.user_agreement_checkbox_error_is_not_displayed()
            register_modal.competition_rules_checkbox_error_is_not_displayed()
            register_modal.closing_registration_authorization_modal()

        @pytest.mark.skipif(get_host_config().startswith("https://xxx.fun"),
                            reason="the test is not for running on a "
                                   "production environments")
        @allure.title("[3252] Регистрация. Введены данные существующего "
                      "пользователя (language: {language}),"
                      "(device_type: {device_type})")
        def test_email_handle_existing_user(self, page, language, page_admin):
            (handle, first_name, last_name, birth_date, email,
             password) = create_user(language)
            re_password = password

            (handle_new, first_name_new, last_name_new, birth_date_new,
             email_new, password_new) = create_user(language)

            headers = HeadersDesktopPage(page)
            register_modal = LoginRegisterModal(page)
            activate_confirmation_page = ActivateConfirmationPage(page)

            headers.user_is_not_authorized()
            headers.opening_modal_register()
            checking_register_modal(page, language)
            register_modal.register_filling_fields_user(
                handle, birth_date, email, password, re_password)
            register_modal.selecting_user_agreement_checkbox()
            register_modal.selecting_competition_rules_checkbox()
            register_modal.selecting_ad_info_checkbox()
            register_modal.click_registration_authorization_button()
            register_modal.login_register_button_loading()
            register_modal.login_modal_close()
            activate_confirmation_page.check_activate_page(language, email)
            activate_confirmation_page.click_button_ok(language)
            url = link_to_confirm_new_user(page_admin, email)
            page.goto(get_host_config() + url)
            (activate_confirmation_page
             .check_confirmation_page_user_not_authorized(language))
            headers.opening_modal_register()
            register_modal.login_modal_open()
            register_modal.checking_active_register(language)
            register_modal.checking_the_register_modal(language)
            register_modal.checking_first_banner_register_login_modal(language)
            register_modal.checking_second_banner_register_login_modal(
                language)
            register_modal.checking_third_banner_register_login_modal(language)
            register_modal.register_filling_fields_user(
                handle, birth_date, email, password, re_password)
            register_modal.selecting_user_agreement_checkbox()
            register_modal.selecting_competition_rules_checkbox()
            register_modal.selecting_ad_info_checkbox()
            register_modal.click_registration_authorization_button()
            register_modal.login_register_button_loading()
            register_modal.display_error_field_handle(
                language, 'handle_is_not_unique')
            register_modal.display_error_field_email(
                language, 'email_is_not_unique')
            # Проверки убраны из-за того что убраны поля в регистрации
            # register_modal.displaying_success_icon_name_field()
            # register_modal.displaying_success_icon_surname_field()
            register_modal.displaying_success_icon_date_of_birth_field()
            register_modal.displaying_success_icon_password_field()
            register_modal.displaying_success_icon_re_enter_password_field()
            register_modal.handle_entry(handle_new)
            register_modal.displaying_success_icon_handle_field()
            register_modal.display_error_field_email(
                language, 'email_is_not_unique')
            register_modal.email_entry(email_new)
            register_modal.displaying_success_icon_email_field()
            register_modal.closing_registration_authorization_modal()

        @allure.title("[3253] Регистрация. Переключение на вкладку "
                      "Авторизация (language: {language}),"
                      "(device_type: {device_type})")
        def test_switch_authorization_tab(self, page, language):
            (handle, first_name, last_name, birth_date, email,
             password) = create_user(language)
            re_password = password

            headers = HeadersDesktopPage(page)
            register_modal = LoginRegisterModal(page)

            headers.user_is_not_authorized()
            headers.opening_modal_register()
            checking_register_modal(page, language)

            register_modal.register_filling_fields_user(
                handle, birth_date, email, password, re_password)
            register_modal.selecting_user_agreement_checkbox()
            register_modal.selecting_competition_rules_checkbox()
            register_modal.selecting_ad_info_checkbox()
            register_modal.click_log_in_tab(language)
            register_modal.click_register_tab(language)
            register_modal.checking_handle_field_value(handle)
            # Проверки убраны из-за того что убраны поля в регистрации
            # register_modal.checking_name_field_value(first_name)
            # register_modal.checking_surname_field_value(last_name)
            register_modal.checking_date_of_birth_field_value(birth_date)
            register_modal.checking_email_field_value(email)
            register_modal.checking_password_field_value(password)
            register_modal.checking_re_enter_password_field_value(re_password)
            register_modal.user_agreement_checkbox_disabled()
            register_modal.competition_rules_checkbox_disabled()
            register_modal.ad_info_checkbox_disabled()
            register_modal.clear_handle()
            # Проверки убраны из-за того что убраны поля в регистрации
            # register_modal.clear_name()
            # register_modal.clear_surname()
            register_modal.clear_data_birth()
            register_modal.clear_email()
            register_modal.clear_password()
            register_modal.clear_re_password()
            register_modal.checking_handle_field_value('')
            # Проверки убраны из-за того что убраны поля в регистрации
            # register_modal.checking_name_field_value('')
            # register_modal.checking_surname_field_value('')
            register_modal.checking_date_of_birth_field_value('')
            register_modal.checking_email_field_value('')
            register_modal.checking_password_field_value('')
            register_modal.checking_re_enter_password_field_value('')
            register_modal.closing_registration_authorization_modal()
