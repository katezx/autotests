import allure
import pytest
from data_tests import (
    DEVICE_ALL,
    GENDER,
    INVALID_DATE_OF_BIRTH_MY_DATA,
    INVALID_HANDLE_MY_DATA,
    INVALID_NAME_MY_DATA,
    INVALID_OLD_PASSWORD,
    INVALID_PASSWORD,
    INVALID_SURNAME_MY_DATA,
    USER_LANGUAGE,
)

from config import get_host_config, get_user_config
from data.data_test import (
    create_user_birth_date,
    create_user_handle,
    create_user_name,
    create_user_password,
    generate_random_string,
    get_data_user,
    line_trimming,
)
from pages.headers_page import HeadersDesktopPage
from pages.login_register_modal_page import LoginRegisterModal
from pages.modals_page import (
    DeleteProfileModalWindow,
    EditPersonalInformationModalWindow,
    NewPasswordModalWindow,
    PasswordChangedModalWindow,
    PasswordRecoveryModalWindow,
    RemoteProfileModalWindow,
    ResetPasswordModalWindow,
    Toastify,
)
from pages.profile_page import ProfilePage
from tests.general_steps import (
    check_my_details_page,
    go_to_my_details_page,
    home_page_open,
    link_restore_password_user,
    link_restore_user,
)

DATA_USER = get_user_config()


@pytest.mark.parametrize("device_type", DEVICE_ALL)
@pytest.mark.usefixtures("accepting_cookies")
@pytest.mark.parametrize("language", USER_LANGUAGE)
@pytest.mark.usefixtures("connect_facebook_request_blocking")
@allure.suite("KamKam Profile Page")
class TestProfilePage:

    @allure.feature("My Details. Пользователь авторизован")
    class TestMyDetailsPage:
        @allure.title("[1390] Профиль. Мои данные (language: {language}), "
                      "(device_type: {device_type})")
        def test_profile_my_details_page(
                self, page, language, authorization_user, api_context):
            email = DATA_USER['user']['login']
            password = DATA_USER['user']['password']
            profile = ProfilePage(page)
            my_details = profile.ProfilePersonalPage(page)

            go_to_my_details_page(page, language, email, password, api_context)

            my_details.click_edit_button()
            my_details.checking_edit_personal_data(language)

        @pytest.mark.skipif(get_host_config().startswith("https://zzz.fun"),
                            reason="the test is not for running on a "
                                   "production environments")
        @allure.title("[1396] Профиль. Мои данные. Пароль. Смена пароля "
                      "(language: {language}), (device_type: {device_type})")
        def test_reset_password(
                self, page, language, user_registration_subsequent_login,
                api_context):
            (handle, first_name, last_name, birth_date, email, password,
             re_password) = user_registration_subsequent_login
            profile = ProfilePage(page)
            my_details = profile.ProfilePersonalPage(page)
            headers = HeadersDesktopPage(page)
            login_modal = LoginRegisterModal(page)
            reset_password_modal_window = ResetPasswordModalWindow(page)
            password_changed_modal_window = PasswordChangedModalWindow(page)

            new_password = create_user_password()

            go_to_my_details_page(page, language, email, password, api_context)

            my_details.click_reset_password_button()
            reset_password_modal_window.reset_password_modal_window_open()
            reset_password_modal_window.checking_reset_password_modal_window(
                language)
            reset_password_modal_window.old_password_entry(password)
            reset_password_modal_window.new_password_entry(new_password)
            reset_password_modal_window.new_re_password_entry(new_password)
            (reset_password_modal_window
             .click_reset_password_button_modal_window())
            (reset_password_modal_window
             .reset_password_button_loading_modal_window())
            reset_password_modal_window.reset_password_modal_window_closed()
            password_changed_modal_window.password_changed_modal_window_open()
            (password_changed_modal_window
             .checking_password_changed_modal_window(language))
            (password_changed_modal_window
             .pressing_button_ok_password_changed_modal_window())

            my_details.checking_password(language)
            my_details.click_reset_password_button()
            reset_password_modal_window.reset_password_modal_window_open()
            (reset_password_modal_window
             .checking_reset_password_modal_window(language))
            reset_password_modal_window.old_password_entry(new_password)
            reset_password_modal_window.new_password_entry(new_password)
            reset_password_modal_window.new_re_password_entry(new_password)
            (reset_password_modal_window
             .click_reset_password_button_modal_window())
            (reset_password_modal_window
             .reset_password_button_loading_modal_window())
            reset_password_modal_window.reset_password_modal_window_closed()
            password_changed_modal_window.password_changed_modal_window_open()
            (password_changed_modal_window
             .checking_password_changed_modal_window(language))
            password_changed_modal_window.close_password_changed_modal_window()

            my_details.click_log_out_button()
            my_details.log_out_button_is_not_displayed()
            headers.user_is_not_authorized()
            headers.opening_modal_authorization()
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

        @pytest.mark.parametrize("gender", GENDER)
        @allure.title("[1800] Профиль. Мои данные. Изменение персональных "
                      "данных (language: {language}), "
                      "(device_type: {device_type}), (gender:{gender})")
        def test_change_personal_data(
                self, page, language, authorization_user, api_context, gender):
            login = DATA_USER['user']['login']
            password = DATA_USER['user']['password']
            profile = ProfilePage(page)
            my_details = profile.ProfilePersonalPage(page)
            headers = HeadersDesktopPage(page)
            edit_personal_information = EditPersonalInformationModalWindow(
                page)

            (email, username, first_name, last_name, date_of_birth,
             user_gender, coins) = get_data_user(api_context, login, password)

            new_username = create_user_handle(language)
            new_first_name, new_last_name = create_user_name(language, gender)
            new_date_of_birth = create_user_birth_date()

            headers.click_main_profile_menu()
            headers.main_profile_menu_open()
            headers.checking_user_nickname_profile_main(username)
            headers.checking_user_nickname(username)
            headers.click_my_details_button()

            check_my_details_page(
                page, language, username, first_name, last_name,
                date_of_birth, email, user_gender)
            my_details.click_edit_button()
            my_details.checking_edit_personal_data(language)

            my_details.handle_entry(new_username)
            my_details.name_entry(new_first_name)
            my_details.surname_entry(new_last_name)
            my_details.data_birth_entry(new_date_of_birth)
            my_details.selection_gender(gender)

            my_details.checking_handle_field_value(new_username)
            my_details.checking_name_field_value(new_first_name)
            my_details.checking_surname_field_value(new_last_name)
            my_details.checking_date_of_birth_field_value(new_date_of_birth)

            my_details.displaying_success_icon_handle_field()
            my_details.displaying_success_icon_name_field()
            my_details.displaying_success_icon_surname_field()
            my_details.displaying_success_icon_date_of_birth_field()

            my_details.click_save_button()
            my_details.save_button_loading_personal_data()
            my_details.personal_data_inputs_disable()
            (edit_personal_information
             .successful_edit_personal_information_modal_window_open())
            (edit_personal_information
             .checking_edit_personal_information_modal_window(language))
            (edit_personal_information
             .pressing_button_ok_edit_personal_information_modal_window())

            my_details.checking_personal_data(language)
            my_details.checking_handle_field_value(new_username)
            my_details.checking_name_field_value(new_first_name)
            my_details.checking_surname_field_value(new_last_name)
            my_details.checking_date_of_birth_field_value(new_date_of_birth)
            my_details.checkbox_is_checked_gender(gender)
            profile.checking_user_nickname(new_username)
            headers.checking_user_nickname(new_username)
            headers.click_main_profile_menu()
            headers.main_profile_menu_open()
            headers.checking_user_nickname_profile_main(new_username)

            headers.click_main_profile_menu()
            headers.main_profile_menu_closed()
            my_details.click_edit_button()
            my_details.checking_edit_personal_data(language)
            my_details.click_save_button()
            my_details.save_button_loading_personal_data()
            my_details.cancel_button_disabled()
            (edit_personal_information
             .successful_edit_personal_information_modal_window_open())
            (edit_personal_information
             .checking_edit_personal_information_modal_window(language))
            (edit_personal_information
             .close_edit_personal_information_modal_window())

        @pytest.mark.parametrize("gender", GENDER)
        @allure.title("[2515] Профиль. Мои данные. Проверка работоспособности"
                      " кнопки СANCEL (language: {language}), "
                      "(device_type: {device_type}), (gender:{gender})")
        def test_cancel_changes_personal_data(
                self, page, language, authorization_user, api_context, gender):
            login = DATA_USER['user']['login']
            password = DATA_USER['user']['password']
            profile = ProfilePage(page)
            my_details = profile.ProfilePersonalPage(page)
            headers = HeadersDesktopPage(page)
            edit_personal_information = EditPersonalInformationModalWindow(
                page)

            (email, username, first_name, last_name, date_of_birth,
             user_gender, coins) = get_data_user(api_context, login, password)

            new_username = create_user_handle(language)
            new_first_name, new_last_name = create_user_name(language, gender)
            new_date_of_birth = create_user_birth_date()

            headers.click_main_profile_menu()
            headers.main_profile_menu_open()
            headers.checking_user_nickname_profile_main(username)
            headers.checking_user_nickname(username)
            headers.click_my_details_button()

            check_my_details_page(
                page, language, username, first_name, last_name,
                date_of_birth, email, user_gender)
            my_details.click_edit_button()
            my_details.checking_edit_personal_data(language)

            my_details.handle_entry(new_username)
            my_details.name_entry(new_first_name)
            my_details.surname_entry(new_last_name)
            my_details.data_birth_entry(new_date_of_birth)
            my_details.selection_gender(gender)

            my_details.checking_handle_field_value(new_username)
            my_details.checking_name_field_value(new_first_name)
            my_details.checking_surname_field_value(new_last_name)
            my_details.checking_date_of_birth_field_value(new_date_of_birth)

            my_details.displaying_success_icon_handle_field()
            my_details.displaying_success_icon_name_field()
            my_details.displaying_success_icon_surname_field()
            my_details.displaying_success_icon_date_of_birth_field()

            my_details.click_cancel_button()
            my_details.checking_personal_data(language)
            (edit_personal_information
             .successful_edit_personal_information_modal_window_closed())

            my_details.checking_handle_field_value(username)
            my_details.checking_name_field_value(first_name)
            my_details.checking_surname_field_value(last_name)
            my_details.checking_date_of_birth_field_value(date_of_birth)
            my_details.checkbox_is_checked_gender(user_gender)

            profile.checking_user_nickname(username)
            headers.checking_user_nickname(username)
            headers.click_main_profile_menu()
            headers.main_profile_menu_open()
            headers.checking_user_nickname_profile_main(username)

        @pytest.mark.parametrize("invalid_password", INVALID_PASSWORD)
        @allure.title("[1888] Профиль. Мои данные. Пароль. Смена пароля. "
                      "Ошибки input (language: {language}), "
                      "(device_type: {device_type}), (invalid_password: "
                      "{invalid_password})")
        def test_reset_password_input_errors(
                self, page, language, authorization_user, api_context,
                invalid_password):
            login = DATA_USER['user']['login']
            password = DATA_USER['user']['password']
            type_error, invalid_password = invalid_password

            profile = ProfilePage(page)
            my_details = profile.ProfilePersonalPage(page)
            headers = HeadersDesktopPage(page)
            reset_password_modal_window = ResetPasswordModalWindow(page)

            (email, username, first_name, last_name, date_of_birth,
             user_gender, coins) = get_data_user(api_context, login, password)
            new_password = create_user_password()
            headers.click_main_profile_menu()
            headers.main_profile_menu_open()
            headers.click_my_details_button()
            check_my_details_page(
                page, language, username, first_name, last_name,
                date_of_birth, email, user_gender)

            my_details.click_reset_password_button()
            reset_password_modal_window.reset_password_modal_window_open()
            reset_password_modal_window.checking_reset_password_modal_window(
                language)

            reset_password_modal_window.new_password_entry(invalid_password)
            (reset_password_modal_window
             .click_reset_password_button_modal_window())
            reset_password_modal_window.display_error_field_old_password(
                language, 'required_field')
            (reset_password_modal_window
             .display_error_field_new_re_enter_password(language,
                                                        'required_field'))
            reset_password_modal_window.display_error_field_new_password(
                language, type_error)

            reset_password_modal_window.old_password_entry(new_password)
            reset_password_modal_window.new_password_entry(new_password)
            reset_password_modal_window.new_re_password_entry(new_password)
            reset_password_modal_window.not_display_error_field_old_password()
            reset_password_modal_window.not_display_error_field_new_password()
            (reset_password_modal_window
             .not_display_error_field_new_re_enter_password())

            reset_password_modal_window.clear_old_password()
            reset_password_modal_window.clear_new_password()
            reset_password_modal_window.clear_new_re_password()

            reset_password_modal_window.display_error_field_old_password(
                language, 'required_field')
            (reset_password_modal_window
             .display_error_field_new_re_enter_password(
                language, 'required_field'))
            reset_password_modal_window.display_error_field_new_password(
                language, 'required_field')

            reset_password_modal_window.old_password_entry(new_password)
            reset_password_modal_window.new_password_entry(new_password)
            reset_password_modal_window.new_re_password_entry(
                generate_random_string(
                    8,
                    latin_letters=True,
                    numbers=True,
                    special_characters=True))
            (reset_password_modal_window
             .display_error_field_new_re_enter_password(
                language, 'incorrect_re_enter_password'))
            reset_password_modal_window.not_display_error_field_old_password()
            reset_password_modal_window.not_display_error_field_new_password()
            reset_password_modal_window.new_re_password_entry(new_password)
            (reset_password_modal_window
             .not_display_error_field_new_re_enter_password())

            (reset_password_modal_window
             .click_reset_password_button_modal_window())
            (reset_password_modal_window
             .reset_password_button_loading_modal_window())
            reset_password_modal_window.display_error_field_old_password(
                language, 'incorrect_password')

        @allure.title("[2320] Профиль. Мои данные. Пароль. Смена пароля. "
                      "Просмотр пароля (language: {language}), "
                      "(device_type: {device_type})")
        def test_reset_password_view_password(
                self, page, language, authorization_user, api_context):
            login = DATA_USER['user']['login']
            password = DATA_USER['user']['password']

            profile = ProfilePage(page)
            my_details = profile.ProfilePersonalPage(page)
            headers = HeadersDesktopPage(page)
            reset_password_modal_window = ResetPasswordModalWindow(page)

            (email, username, first_name, last_name, date_of_birth,
             user_gender, coins) = get_data_user(api_context, login, password)
            new_password = create_user_password()
            headers.click_main_profile_menu()
            headers.main_profile_menu_open()
            headers.click_my_details_button()
            check_my_details_page(
                page, language, username, first_name, last_name,
                date_of_birth, email, user_gender)

            my_details.click_reset_password_button()
            reset_password_modal_window.reset_password_modal_window_open()
            reset_password_modal_window.checking_reset_password_modal_window(
                language)

            reset_password_modal_window.old_password_entry(new_password)
            reset_password_modal_window.new_password_entry(new_password)
            reset_password_modal_window.new_re_password_entry(new_password)

            reset_password_modal_window.hide_old_password()
            reset_password_modal_window.hide_new_password()
            reset_password_modal_window.hide_new_re_enter_password()

            reset_password_modal_window.click_show_hide_old_password()
            reset_password_modal_window.click_show_hide_new_password()
            reset_password_modal_window.click_show_hide_new_re_enter_password()

            reset_password_modal_window.shown_old_password()
            reset_password_modal_window.shown_new_password()
            reset_password_modal_window.shown_new_re_enter_password()

            reset_password_modal_window.click_show_hide_old_password()
            reset_password_modal_window.click_show_hide_new_password()
            reset_password_modal_window.click_show_hide_new_re_enter_password()

            reset_password_modal_window.hide_old_password()
            reset_password_modal_window.hide_new_password()
            reset_password_modal_window.hide_new_re_enter_password()

        @pytest.mark.parametrize("invalid_handle", INVALID_HANDLE_MY_DATA)
        @allure.title("[2511] Профиль. Мои данные. Изменение персональных "
                      "данных. Проверка поля Handle "
                      "(language: {language}), (device_type: {device_type}), "
                      "(invalid_handle: {invalid_handle})")
        def test_checking_handle_field_personal_data(
                self, page, language, authorization_user, api_context,
                invalid_handle):
            login = DATA_USER['user']['login']
            password = DATA_USER['user']['password']
            type_error, invalid_handle = invalid_handle

            profile = ProfilePage(page)
            my_details = profile.ProfilePersonalPage(page)
            headers = HeadersDesktopPage(page)
            edit_personal_information = EditPersonalInformationModalWindow(
                page)

            (email, username, first_name, last_name, date_of_birth,
             user_gender, coins) = get_data_user(api_context, login, password)

            headers.click_main_profile_menu()
            headers.main_profile_menu_open()
            headers.checking_user_nickname_profile_main(username)
            headers.checking_user_nickname(username)
            headers.click_my_details_button()

            new_username = create_user_handle(language)
            handle_long_length = generate_random_string(
                21, latin_letters=True, numbers=True)

            check_my_details_page(
                page, language, username, first_name, last_name,
                date_of_birth, email, user_gender)
            my_details.click_edit_button()
            my_details.checking_edit_personal_data(language)

            my_details.clear_handle()
            my_details.checking_handle_field_value('')
            my_details.displaying_error_icon_handle_field()
            my_details.displaying_success_icon_name_field()
            my_details.displaying_success_icon_surname_field()
            my_details.displaying_success_icon_date_of_birth_field()
            my_details.save_button_to_be_disabled()

            my_details.handle_entry(new_username)
            my_details.checking_handle_field_value(new_username)
            my_details.displaying_success_icon_handle_field()
            my_details.save_button_not_to_be_disabled()

            my_details.handle_entry(invalid_handle)
            my_details.checking_handle_field_value(invalid_handle)
            my_details.click_save_button()

            my_details.display_error_field_handle(language, type_error)
            my_details.displaying_success_icon_name_field()
            my_details.displaying_success_icon_surname_field()
            my_details.displaying_success_icon_date_of_birth_field()

            my_details.handle_entry(handle_long_length)
            my_details.checking_handle_field_value(line_trimming(
                handle_long_length, 20))

            my_details.displaying_success_icon_handle_field()
            my_details.displaying_success_icon_name_field()
            my_details.displaying_success_icon_surname_field()
            my_details.displaying_success_icon_date_of_birth_field()

            my_details.click_cancel_button()
            my_details.checking_personal_data(language)
            (edit_personal_information
             .successful_edit_personal_information_modal_window_closed())

            profile.checking_user_nickname(username)
            my_details.checking_handle_field_value(username)
            my_details.checking_name_field_value(first_name)
            my_details.checking_surname_field_value(last_name)
            my_details.checking_date_of_birth_field_value(date_of_birth)
            my_details.checkbox_is_checked_gender(user_gender)

        @pytest.mark.parametrize("invalid_name", INVALID_NAME_MY_DATA)
        @allure.title("[2512] Профиль. Мои данные. Изменение персональных "
                      "данных. Проверка поля Name "
                      "(language: {language}), (device_type: {device_type}), "
                      "(invalid_name: {invalid_name})")
        def test_checking_name_field_personal_data(
                self, page, language, authorization_user, api_context,
                invalid_name):
            login = DATA_USER['user']['login']
            password = DATA_USER['user']['password']
            type_error, invalid_name = invalid_name

            profile = ProfilePage(page)
            my_details = profile.ProfilePersonalPage(page)
            headers = HeadersDesktopPage(page)
            edit_personal_information = EditPersonalInformationModalWindow(
                page)

            (email, username, first_name, last_name, date_of_birth,
             user_gender, coins) = get_data_user(api_context, login, password)

            headers.click_main_profile_menu()
            headers.main_profile_menu_open()
            headers.checking_user_nickname_profile_main(username)
            headers.checking_user_nickname(username)
            headers.click_my_details_button()

            new_first_name, new_last_name = create_user_name(language)
            first_name_long_length = generate_random_string(
                31, latin_letters=True, numbers=True)

            check_my_details_page(
                page, language, username, first_name, last_name,
                date_of_birth, email, user_gender)
            my_details.click_edit_button()
            my_details.checking_edit_personal_data(language)

            my_details.clear_name()
            my_details.checking_name_field_value('')
            # Проверка убрана поле не обязательное
            # my_details.displaying_error_icon_name_field()
            my_details.displaying_success_icon_name_field()
            my_details.displaying_success_icon_handle_field()
            my_details.displaying_success_icon_surname_field()
            my_details.displaying_success_icon_date_of_birth_field()
            # my_details.save_button_to_be_disabled()
            my_details.save_button_not_to_be_disabled()

            my_details.name_entry(new_first_name)
            my_details.checking_name_field_value(new_first_name)
            my_details.displaying_success_icon_name_field()
            my_details.save_button_not_to_be_disabled()

            my_details.name_entry(invalid_name)
            my_details.checking_name_field_value(invalid_name)
            my_details.click_save_button()

            my_details.display_error_field_name(language, type_error)
            my_details.displaying_success_icon_handle_field()
            my_details.displaying_success_icon_surname_field()
            my_details.displaying_success_icon_date_of_birth_field()

            my_details.name_entry(first_name_long_length)
            my_details.checking_name_field_value(line_trimming(
                first_name_long_length, 30))

            my_details.displaying_success_icon_handle_field()
            my_details.displaying_success_icon_name_field()
            my_details.displaying_success_icon_surname_field()
            my_details.displaying_success_icon_date_of_birth_field()

            my_details.click_cancel_button()
            my_details.checking_personal_data(language)
            (edit_personal_information
             .successful_edit_personal_information_modal_window_closed())

            profile.checking_user_nickname(username)
            my_details.checking_handle_field_value(username)
            my_details.checking_name_field_value(first_name)
            my_details.checking_surname_field_value(last_name)
            my_details.checking_date_of_birth_field_value(date_of_birth)
            my_details.checkbox_is_checked_gender(user_gender)

        @pytest.mark.parametrize("invalid_surname", INVALID_SURNAME_MY_DATA)
        @allure.title("[2513] Профиль. Мои данные. Изменение персональных "
                      "данных. Проверка поля Surname "
                      "(language: {language}), (device_type: {device_type}),"
                      " (invalid_surname: {invalid_surname})")
        def test_checking_surname_field_personal_data(
                self, page, language, authorization_user, api_context,
                invalid_surname):
            login = DATA_USER['user']['login']
            password = DATA_USER['user']['password']
            type_error, invalid_surname = invalid_surname

            profile = ProfilePage(page)
            my_details = profile.ProfilePersonalPage(page)
            headers = HeadersDesktopPage(page)
            edit_personal_information = EditPersonalInformationModalWindow(
                page)

            (email, username, first_name, last_name, date_of_birth,
             user_gender, coins) = get_data_user(api_context, login, password)

            headers.click_main_profile_menu()
            headers.main_profile_menu_open()
            headers.checking_user_nickname_profile_main(username)
            headers.checking_user_nickname(username)
            headers.click_my_details_button()

            new_first_name, new_last_name = create_user_name(language)
            last_name_long_length = generate_random_string(
                46, latin_letters=True, numbers=True)

            check_my_details_page(
                page, language, username, first_name, last_name,
                date_of_birth, email, user_gender)
            my_details.click_edit_button()
            my_details.checking_edit_personal_data(language)

            my_details.clear_surname()
            my_details.checking_surname_field_value('')
            # Проверка убрана поле не обязательное
            # my_details.displaying_error_icon_surname_field()
            my_details.displaying_success_icon_surname_field()
            my_details.displaying_success_icon_handle_field()
            my_details.displaying_success_icon_name_field()
            my_details.displaying_success_icon_date_of_birth_field()
            # my_details.save_button_to_be_disabled()
            my_details.save_button_not_to_be_disabled()

            my_details.surname_entry(new_last_name)
            my_details.checking_surname_field_value(new_last_name)
            my_details.displaying_success_icon_surname_field()
            my_details.save_button_not_to_be_disabled()

            my_details.surname_entry(invalid_surname)
            my_details.checking_surname_field_value(invalid_surname)
            my_details.click_save_button()

            my_details.display_error_field_surname(language, type_error)
            my_details.displaying_success_icon_handle_field()
            my_details.displaying_success_icon_name_field()
            my_details.displaying_success_icon_date_of_birth_field()

            my_details.surname_entry(last_name_long_length)
            my_details.checking_surname_field_value(
                line_trimming(last_name_long_length, 45))

            my_details.displaying_success_icon_handle_field()
            my_details.displaying_success_icon_name_field()
            my_details.displaying_success_icon_surname_field()
            my_details.displaying_success_icon_date_of_birth_field()

            my_details.click_cancel_button()
            my_details.checking_personal_data(language)
            (edit_personal_information
             .successful_edit_personal_information_modal_window_closed())

            profile.checking_user_nickname(username)
            my_details.checking_handle_field_value(username)
            my_details.checking_name_field_value(first_name)
            my_details.checking_surname_field_value(last_name)
            my_details.checking_date_of_birth_field_value(date_of_birth)
            my_details.checkbox_is_checked_gender(user_gender)

        @allure.title("[2514] Профиль. Мои данные. Изменение персональных "
                      "данных. Проверка радиокнопки Gender "
                      "(language: {language}), (device_type: {device_type})")
        def test_checking_gender_field_personal_data(
                self, page, language, authorization_user, api_context):
            login = DATA_USER['user']['login']
            password = DATA_USER['user']['password']

            profile = ProfilePage(page)
            my_details = profile.ProfilePersonalPage(page)
            headers = HeadersDesktopPage(page)
            edit_personal_information = EditPersonalInformationModalWindow(
                page)

            (email, username, first_name, last_name, date_of_birth,
             user_gender, coins) = get_data_user(api_context, login, password)

            headers.click_main_profile_menu()
            headers.main_profile_menu_open()
            headers.checking_user_nickname_profile_main(username)
            headers.checking_user_nickname(username)
            headers.click_my_details_button()
            check_my_details_page(
                page, language, username, first_name, last_name,
                date_of_birth, email, user_gender)
            my_details.click_edit_button()
            my_details.checking_edit_personal_data(language)

            my_details.selection_male_gender()
            my_details.male_gender_to_be_checked()
            my_details.female_gender_not_to_be_checked()
            my_details.other_gender_not_to_be_checked()
            my_details.save_button_not_to_be_disabled()

            my_details.selection_male_gender()
            my_details.male_gender_to_be_checked()
            my_details.female_gender_not_to_be_checked()
            my_details.other_gender_not_to_be_checked()
            my_details.save_button_not_to_be_disabled()

            my_details.selection_female_gender()
            my_details.female_gender_to_be_checked()
            my_details.male_gender_not_to_be_checked()
            my_details.other_gender_not_to_be_checked()
            my_details.save_button_not_to_be_disabled()

            my_details.selection_female_gender()
            my_details.female_gender_to_be_checked()
            my_details.male_gender_not_to_be_checked()
            my_details.other_gender_not_to_be_checked()
            my_details.save_button_not_to_be_disabled()

            my_details.selection_other_gender()
            my_details.other_gender_to_be_checked()
            my_details.male_gender_not_to_be_checked()
            my_details.female_gender_not_to_be_checked()
            my_details.save_button_not_to_be_disabled()

            my_details.selection_other_gender()
            my_details.other_gender_to_be_checked()
            my_details.male_gender_not_to_be_checked()
            my_details.female_gender_not_to_be_checked()
            my_details.save_button_not_to_be_disabled()

            my_details.click_cancel_button()
            my_details.checking_personal_data(language)
            (edit_personal_information
             .successful_edit_personal_information_modal_window_closed())

            profile.checking_user_nickname(username)
            my_details.checking_handle_field_value(username)
            my_details.checking_name_field_value(first_name)
            my_details.checking_surname_field_value(last_name)
            my_details.checking_date_of_birth_field_value(date_of_birth)
            my_details.checkbox_is_checked_gender(user_gender)

        @pytest.mark.parametrize(
            "invalid_date_of_birth", INVALID_DATE_OF_BIRTH_MY_DATA)
        @allure.title("[4867] Профиль. Мои данные. Изменение персональных "
                      "данных. Проверка поля Date of birth "
                      "(language: {language}), (device_type: {device_type}), "
                      "(invalid_date_of_birth: {invalid_date_of_birth})")
        def test_checking_data_birth_field_personal_data(
                self, page, language, authorization_user, api_context,
                invalid_date_of_birth):
            login = DATA_USER['user']['login']
            password = DATA_USER['user']['password']
            type_error, invalid_date_of_birth = invalid_date_of_birth

            new_date_of_birth = create_user_birth_date()
            date_of_birth_long_length = generate_random_string(
                9, numbers=True)

            profile = ProfilePage(page)
            my_details = profile.ProfilePersonalPage(page)
            headers = HeadersDesktopPage(page)
            edit_personal_information = EditPersonalInformationModalWindow(
                page)

            (email, username, first_name, last_name, date_of_birth,
             user_gender, coins) = get_data_user(api_context, login, password)

            headers.click_main_profile_menu()
            headers.main_profile_menu_open()
            headers.checking_user_nickname_profile_main(username)
            headers.checking_user_nickname(username)
            headers.click_my_details_button()
            check_my_details_page(
                page, language, username, first_name, last_name,
                date_of_birth, email, user_gender)
            my_details.click_edit_button()
            my_details.checking_edit_personal_data(language)

            my_details.clear_data_birth()
            my_details.checking_date_of_birth_field_value('__.__.____')
            my_details.display_error_not_field_in_date_of_birth(language)
            my_details.displaying_success_icon_handle_field()
            my_details.displaying_success_icon_name_field()
            my_details.displaying_success_icon_surname_field()
            my_details.save_button_to_be_disabled()
            my_details.click_label_handle()
            my_details.checking_date_of_birth_field_value('')

            my_details.data_birth_entry(generate_random_string(
                8, latin_letters=True,
                cyrillic_letters=True,
                special_characters=True))
            my_details.checking_date_of_birth_field_value('__.__.____')
            my_details.display_error_not_field_in_date_of_birth(language)
            my_details.displaying_success_icon_handle_field()
            my_details.displaying_success_icon_name_field()
            my_details.displaying_success_icon_surname_field()
            my_details.save_button_to_be_disabled()

            my_details.data_birth_entry(new_date_of_birth)
            my_details.checking_date_of_birth_field_value(new_date_of_birth)
            my_details.displaying_success_icon_date_of_birth_field()
            my_details.displaying_success_icon_handle_field()
            my_details.displaying_success_icon_name_field()
            my_details.displaying_success_icon_surname_field()
            my_details.save_button_not_to_be_disabled()

            my_details.data_birth_entry(invalid_date_of_birth)
            my_details.click_save_button()
            my_details.display_error_field_date_of_birth(language, type_error)
            my_details.displaying_success_icon_handle_field()
            my_details.displaying_success_icon_name_field()
            my_details.displaying_success_icon_surname_field()

            my_details.data_birth_entry(date_of_birth_long_length)
            (my_details
             .checking_date_of_birth_field_numerical_value(
                line_trimming(date_of_birth_long_length, 8)))

            my_details.displaying_success_icon_handle_field()
            my_details.displaying_success_icon_name_field()
            my_details.displaying_success_icon_surname_field()
            my_details.displaying_success_icon_date_of_birth_field()

            my_details.click_cancel_button()
            my_details.checking_personal_data(language)
            (edit_personal_information
             .successful_edit_personal_information_modal_window_closed())

            profile.checking_user_nickname(username)
            my_details.checking_handle_field_value(username)
            my_details.checking_name_field_value(first_name)
            my_details.checking_surname_field_value(last_name)
            my_details.checking_date_of_birth_field_value(date_of_birth)
            my_details.checkbox_is_checked_gender(user_gender)

        @allure.title("[3567] Профиль. Мои данные. Share (language: "
                      "{language}), (device_type: {device_type})")
        def test_share(self, page, language, authorization_user, api_context):
            login = DATA_USER['user']['login']
            password = DATA_USER['user']['password']

            profile = ProfilePage(page)
            my_details = profile.ProfilePersonalPage(page)
            headers = HeadersDesktopPage(page)
            toastify = Toastify(page)
            (email, username, first_name, last_name, date_of_birth,
             user_gender, coins) = get_data_user(api_context, login, password)

            headers.click_main_profile_menu()
            headers.main_profile_menu_open()
            headers.checking_user_nickname_profile_main(username)
            headers.checking_user_nickname(username)
            headers.click_my_details_button()
            check_my_details_page(
                page, language, username, first_name, last_name,
                date_of_birth, email, user_gender)

            my_details.click_share_link_button()
            toastify.checking_toastify_share_link(language)

        @allure.title("[3722] Профиль. Мои данные. Привязать аккаунт к TG "
                      "боту (language: {language}), "
                      "(device_type: {device_type})")
        def test_telegram_personal_code(
                self, page, language, authorization_user, api_context):
            login = DATA_USER['user']['login']
            password = DATA_USER['user']['password']

            profile = ProfilePage(page)
            my_details = profile.ProfilePersonalPage(page)
            headers = HeadersDesktopPage(page)
            toastify = Toastify(page)
            (email, username, first_name, last_name, date_of_birth,
             user_gender, coins) = get_data_user(api_context, login, password)

            headers.click_main_profile_menu()
            headers.main_profile_menu_open()
            headers.checking_user_nickname_profile_main(username)
            headers.checking_user_nickname(username)
            headers.click_my_details_button()
            check_my_details_page(
                page, language, username, first_name, last_name,
                date_of_birth, email, user_gender)

            my_details.checking_telegram_personal_code_information_window(
                language)
            my_details.generate_code_button_not_pressed()

            my_details.click_generate_code_button()
            my_details.generate_code_button_loading_telegram_personal_code()
            my_details.generate_code_button_active()

            my_details.click_generate_code_button()
            toastify.checking_toastify_personal_code_copied(language)
            my_details.generate_code_button_copy_success()

            my_details.refresh()

            profile.checking_user_nickname(username)
            my_details.checking_personal_data(language)
            my_details.checking_handle_field_value(username)
            my_details.checking_name_field_value(first_name)
            my_details.checking_surname_field_value(last_name)
            my_details.checking_date_of_birth_field_value(date_of_birth)
            my_details.checkbox_is_checked_gender(user_gender)
            my_details.checking_email(language)
            my_details.checking_user_email(email)
            my_details.checking_password(language)
            my_details.checking_sare(language)
            my_details.checking_telegram_personal_code(language)
            my_details.delete_profile_button_visible()
            my_details.log_out_button_visible()

            my_details.checking_telegram_personal_code_information_window(
                language)
            my_details.generate_code_button_not_pressed()

        @pytest.mark.skipif(get_host_config().startswith("https://xxx.fun"),
                            reason="the test is not for running on a "
                                   "production environments")
        @allure.title("[1391] Профиль. Мои данные. Удаление пользователя "
                      "(language: {language}), "
                      "(device_type: {device_type})")
        def test_delete_profile(
                self, page, language, user_registration_subsequent_login,
                api_context):
            (handle, first_name, last_name, birth_date, email, password,
             re_password) = user_registration_subsequent_login
            profile = ProfilePage(page)
            my_details = profile.ProfilePersonalPage(page)
            headers = HeadersDesktopPage(page)
            login_modal = LoginRegisterModal(page)
            delete_profile_modal_windows = DeleteProfileModalWindow(page)
            remote_profile_modals = RemoteProfileModalWindow(page)

            go_to_my_details_page(page, language, email, password, api_context)

            my_details.click_delete_profile_button()
            delete_profile_modal_windows.delete_profile_modal_window_open()
            (delete_profile_modal_windows
             .checking_delete_profile_modal_window(language))
            delete_profile_modal_windows.close_delete_profile_modal_window()

            my_details.click_delete_profile_button()
            delete_profile_modal_windows.delete_profile_modal_window_open()
            (delete_profile_modal_windows
             .checking_delete_profile_modal_window(language))
            delete_profile_modal_windows.cancel_delete_profile_modal_window()

            my_details.click_delete_profile_button()
            delete_profile_modal_windows.delete_profile_modal_window_open()
            (delete_profile_modal_windows
             .checking_delete_profile_modal_window(language))

            delete_profile_modal_windows.password_entry(password)

            delete_profile_modal_windows.hide_password()
            delete_profile_modal_windows.click_show_hide_password()
            delete_profile_modal_windows.shown_password()
            delete_profile_modal_windows.click_show_hide_password()
            delete_profile_modal_windows.hide_password()

            delete_profile_modal_windows.click_button_delete_modal_window()
            delete_profile_modal_windows.delete_button_loading_modal_window()

            delete_profile_modal_windows.delete_profile_modal_window_close()
            my_details.log_out_button_is_not_displayed()
            headers.user_is_not_authorized()

            headers.opening_modal_authorization()
            login_modal.login_modal_open()
            login_modal.checking_the_login_modal(language)
            login_modal.login_button_disable()
            login_modal.log_in(email, password)
            login_modal.login_modal_close()

            remote_profile_modals.remote_profile_modal_window_open()
            (remote_profile_modals
             .checking_remote_profile_modal_window(language))
            remote_profile_modals.close_remote_profile_modal_window()

            headers.opening_modal_authorization()
            login_modal.login_modal_open()
            login_modal.checking_the_login_modal(language)
            login_modal.login_button_disable()
            login_modal.log_in(email, password)
            login_modal.login_modal_close()

            remote_profile_modals.remote_profile_modal_window_open()
            (remote_profile_modals
             .checking_remote_profile_modal_window(language))
            (remote_profile_modals
             .click_button_restore_my_profile_modal_window())
            (remote_profile_modals
             .restore_my_profile_button_loading_modal_window())
            remote_profile_modals.close_remote_profile_modal_window()
            remote_profile_modals.restore_profile_modal_window_open()
            remote_profile_modals.checking_restore_profile_modal_window(
                language)
            (remote_profile_modals
             .pressing_button_sign_in_restore_profile_modal_window())

            login_modal.login_modal_open()
            login_modal.checking_the_login_modal(language)
            login_modal.login_button_disable()
            login_modal.log_in(email, password)
            login_modal.login_modal_close()
            headers.user_is_authorized()

        @pytest.mark.parametrize("invalid_old_password", INVALID_OLD_PASSWORD)
        @allure.title("[1890] Профиль. Мои данные. Удаление пользователя. "
                      "Неверный пароль (language: {language}), "
                      "(device_type: {device_type}), (invalid_old_password: "
                      "{invalid_old_password})")
        def test_delete_profile_invalid_password(
                self, page, language, authorization_user, api_context,
                invalid_old_password):
            login = DATA_USER['user']['login']
            password = DATA_USER['user']['password']

            type_error, invalid_old_password = invalid_old_password

            profile = ProfilePage(page)
            (email, username, first_name, last_name, date_of_birth,
             user_gender, coins) = get_data_user(api_context, login, password)
            my_details = profile.ProfilePersonalPage(page)
            headers = HeadersDesktopPage(page)
            delete_profile_modal_windows = DeleteProfileModalWindow(page)

            headers.click_main_profile_menu()
            headers.main_profile_menu_open()
            headers.click_my_details_button()
            check_my_details_page(
                page, language, username, first_name, last_name,
                date_of_birth, email, user_gender)

            my_details.click_delete_profile_button()
            delete_profile_modal_windows.delete_profile_modal_window_open()
            delete_profile_modal_windows.checking_delete_profile_modal_window(
                language)
            delete_profile_modal_windows.password_entry(invalid_old_password)
            delete_profile_modal_windows.click_button_delete_modal_window()

            delete_profile_modal_windows.display_error_field_password(
                language, type_error)
            delete_profile_modal_windows.password_entry(password)
            # есть баг, после исправления бага добавить проверку
            # delete_profile_modal_windows.not_display_error_field_password()
            delete_profile_modal_windows.cancel_delete_profile_modal_window()

        @pytest.mark.skipif(get_host_config().startswith("https://xxx.fun"),
                            reason="the test is not for running on a "
                                   "production environments")
        @allure.title("[2056] Профиль. Мои данные. Удаление пользователя. "
                      "Восстановление из письма удаленного "
                      "пользователя (language: {language}), "
                      "(device_type: {device_type})")
        def test_recovering_from_email_delete_profile(
                self, page, language, user_registration_subsequent_login,
                page_admin, api_context):
            (handle, first_name, last_name, birth_date, email, password,
             re_password) = user_registration_subsequent_login
            profile = ProfilePage(page)
            my_details = profile.ProfilePersonalPage(page)
            headers = HeadersDesktopPage(page)
            login_modal = LoginRegisterModal(page)
            delete_profile_modal_windows = DeleteProfileModalWindow(page)
            remote_profile_modals = RemoteProfileModalWindow(page)

            go_to_my_details_page(page, language, email, password, api_context)

            my_details.click_delete_profile_button()
            delete_profile_modal_windows.delete_profile_modal_window_open()
            delete_profile_modal_windows.checking_delete_profile_modal_window(
                language)

            delete_profile_modal_windows.password_entry(password)
            delete_profile_modal_windows.click_button_delete_modal_window()
            delete_profile_modal_windows.delete_button_loading_modal_window()

            delete_profile_modal_windows.delete_profile_modal_window_close()
            my_details.log_out_button_is_not_displayed()
            headers.user_is_not_authorized()
            home_page_open(page, language)
            url = link_restore_user(page_admin, email)
            page.goto(get_host_config() + url)

            remote_profile_modals.restore_profile_modal_window_open()
            remote_profile_modals.checking_restore_profile_modal_window(
                language, handle)
            (remote_profile_modals
             .pressing_button_sign_in_restore_profile_modal_window())
            login_modal.login_modal_open()
            login_modal.checking_the_login_modal(language)
            login_modal.login_button_disable()
            login_modal.log_in(email, password)
            login_modal.login_modal_close()
            headers.user_is_authorized()

        @pytest.mark.skipif(get_host_config().startswith("https://xxx.fun"),
                            reason="the test is not for running on a "
                                   "production environments")
        @allure.title("[4922] Профиль. Мои данные. Удаление пользователя."
                      " Восстановление пароля "
                      "(language: {language}), (device_type: {device_type})")
        def test_delete_user_reset_password(
                self, page, language, user_registration_subsequent_login,
                page_admin, api_context):
            (handle, first_name, last_name, birth_date, email, password,
             re_password) = user_registration_subsequent_login
            profile = ProfilePage(page)
            my_details = profile.ProfilePersonalPage(page)
            new_password_modal_window = NewPasswordModalWindow(page)
            password_changed_modal_window = PasswordChangedModalWindow(page)
            login_modal = LoginRegisterModal(page)
            headers = HeadersDesktopPage(page)
            password_recovery_modal_window = PasswordRecoveryModalWindow(page)
            delete_profile_modal_windows = DeleteProfileModalWindow(page)

            new_password = create_user_password()

            go_to_my_details_page(page, language, email, password, api_context)

            my_details.click_delete_profile_button()
            delete_profile_modal_windows.delete_profile_modal_window_open()
            delete_profile_modal_windows.checking_delete_profile_modal_window(
                language)
            (delete_profile_modal_windows
             .click_restore_password_button_delete_profile_modal_window())
            delete_profile_modal_windows.delete_profile_modal_window_close()
            password_recovery_modal_window.recover_password_modal_window_open()
            (password_recovery_modal_window
             .checking_recover_password_modal_window(language))
            password_recovery_modal_window.recover_button_to_be_disabled()
            (password_recovery_modal_window
             .close_recover_password_modal_window())

            my_details.click_delete_profile_button()
            delete_profile_modal_windows.delete_profile_modal_window_open()
            (delete_profile_modal_windows
             .checking_delete_profile_modal_window(language))
            (delete_profile_modal_windows
             .click_restore_password_button_delete_profile_modal_window())
            delete_profile_modal_windows.delete_profile_modal_window_close()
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
            new_password_modal_window.checking_new_password_modal_window(
                language)
            (new_password_modal_window
             .button_reset_password_disable_modal_window())
            new_password_modal_window.new_password_entry(new_password)
            (new_password_modal_window
             .button_reset_password_disable_modal_window())
            new_password_modal_window.new_re_password_entry(new_password)
            (new_password_modal_window
             .button_reset_password_not_disable_modal_window())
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
