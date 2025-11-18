import allure

from config import get_user_config
from data.compiling_url import Path
from data.data_test import get_data_user
from pages.admin_page import AdminPage
from pages.base_page import BasePage
from pages.headers_page import HeadersDesktopPage
from pages.login_register_modal_page import LoginRegisterModal
from pages.profile_page import ProfilePage

DATA_USER = get_user_config()


@allure.step('Получение ссылки для подтверждения нового пользователя '
             'в админ панели')
def link_to_confirm_new_user(page_admin, email):

    admin_panel = AdminPage(page_admin)
    url = admin_panel.receiving_link_to_confirm_new_user_email(email)
    return url


@allure.step('Получение ссылки для восстановления пользователя в админ панели')
def link_restore_user(page_admin, email):
    admin_panel = AdminPage(page_admin)
    url = admin_panel.getting_link_restore_user(email)
    return url


@allure.step('Получение ссылки для восстановления пароля пользователя в '
             'админ панели')
def link_restore_password_user(page_admin, email):
    admin_panel = AdminPage(page_admin)
    url = admin_panel.getting_link_restore_password_user(email)
    return url


@allure.step('Проверка открыта главная страница')
def home_page_open(page, language):
    path = Path()
    url = path.language_path(language)
    base_page = BasePage(page)
    base_page.checking_page_url(url)


@allure.step('Переход на страницу My details')
def go_to_my_details_page(page, language, email, password, api_context):
    email, handle, first_name, last_name, birth_date, user_gender, coins = \
        get_data_user(api_context, email, password)
    path = Path()
    url = path.language_path(language, '/profile/personal/')

    page.goto(url)
    check_my_details_page(page, language, handle, first_name, last_name,
                          birth_date, email, user_gender)


@allure.step('Проверка страницы My details')
def check_my_details_page(page, language, handle, first_name, last_name,
                          birth_date, email, user_gender):

    profile = ProfilePage(page)
    my_details = profile.ProfilePersonalPage(page)

    profile.my_details_tab_active()
    profile.checking_general_elements_profile_page(language)

    profile.checking_user_nickname(handle)
    my_details.checking_personal_data(language)
    my_details.checking_handle_field_value(handle)
    my_details.checking_name_field_value(first_name)
    my_details.checking_surname_field_value(last_name)
    my_details.checking_date_of_birth_field_value(birth_date)
    my_details.checking_email(language)
    my_details.checking_user_email(email)
    my_details.checkbox_is_checked_gender(user_gender)
    my_details.checking_password(language)
    my_details.checking_sare(language)
    my_details.checking_telegram_personal_code(language)
    my_details.delete_profile_button_visible()
    my_details.log_out_button_visible()


@allure.step('Проверка модальное окно Регистрации')
def checking_register_modal(page, language):
    register_modal = LoginRegisterModal(page)
    register_modal.login_modal_open()
    register_modal.checking_active_register(language)
    register_modal.checking_the_register_modal(language)
    register_modal.checking_first_banner_register_login_modal(language)
    register_modal.checking_second_banner_register_login_modal(language)
    register_modal.checking_third_banner_register_login_modal(language)


@allure.step('Проверка модальное окно Авторизации')
def checking_login_modal(page, language):
    login_modal = LoginRegisterModal(page)
    login_modal.login_modal_open()
    login_modal.checking_active_log_in(language)
    login_modal.checking_the_login_modal(language)
    login_modal.checking_first_banner_register_login_modal(language)
    login_modal.checking_second_banner_register_login_modal(language)
    login_modal.checking_third_banner_register_login_modal(language)


@allure.step('Проверка Хедера, пользователь не авторизован')
def checking_header_user_not_authorized(page, language):
    headers = HeadersDesktopPage(page)

    headers.main_logo_visible()
    headers.checking_translation_sign_in_button(language)
    headers.checking_translation_sign_up_button(language)

    headers.checking_translation_in_predictions_tab(language)
    headers.checking_translation_in_rankings_tab(language)
    headers.checking_translation_in_winners_tab(language)
    headers.checking_translation_in_prizes_tab(language)
    headers.checking_translation_faq_button(language)
    headers.checking_translation_langs_menu_button(language)
    headers.checking_language_menu(language)
    headers.notification_icon_is_not_visible()
    headers.coins_users_balance_is_not_visible()

    headers.sign_in_button_visible()
    headers.sign_up_button_visible()
    headers.main_profile_menu_button_is_not_visible()


@allure.step('Проверка Хедера, пользователь авторизован')
def checking_header_user_authorized(page, language, username, user_coins):
    headers = HeadersDesktopPage(page)

    headers.main_logo_visible()
    headers.notification_icon_is_visible()
    headers.coins_users_balance_is_visible()
    headers.main_profile_menu_button_is_visible()

    headers.checking_translation_in_predictions_tab(language)
    headers.checking_translation_in_rankings_tab(language)
    headers.checking_translation_in_winners_tab(language)
    headers.checking_translation_in_prizes_tab(language)
    headers.checking_translation_faq_button(language)
    headers.checking_translation_langs_menu_button(language)
    headers.checking_language_menu(language)
    headers.checking_user_nickname(username)
    headers.checking_user_balance(str(user_coins))

    headers.sign_in_button_is_not_visible()
    headers.sign_up_button_is_not_visible()


@allure.step('Проверка меню профиля')
def checking_profile_menu(page, language, username):
    headers = HeadersDesktopPage(page)

    headers.click_main_profile_menu()
    headers.main_profile_menu_active()
    headers.main_profile_menu_open()
    headers.checking_user_nickname_profile_main(username)
    headers.checking_translation_statistics_button_in_profile_menu(language)
    headers.checking_translation_achievements_button_in_profile_menu(language)
    headers.checking_translation_history_button_in_profile_menu(language)
    headers.checking_translation_my_prizes_button_in_profile_menu(language)
    headers.checking_translation_my_details_button_in_profile_menu(language)
    headers.checking_translation_log_out_button_in_profile_menu(language)

    headers.icon_log_out_button_is_visible()

    headers.click_main_profile_menu()
    headers.main_profile_menu_not_active()
    headers.main_profile_menu_closed()


@allure.step('Проверка страница "Predictions" открыта')
def predictions_page_open(page, language):
    headers = HeadersDesktopPage(page)

    headers.predictions_page_tab_active()
    headers.checking_predictions_page_url(language)
    headers.rankings_page_tab_is_not_active()
    headers.winners_page_tab_is_not_active()
    headers.prizes_page_tab_is_not_active()


@allure.step('Проверка страница "Rankings" открыта')
def rankings_page_open(page, language):
    headers = HeadersDesktopPage(page)

    headers.predictions_page_tab_is_not_active()
    headers.checking_rankings_page_url(language)
    headers.rankings_page_tab_active()
    headers.winners_page_tab_is_not_active()
    headers.prizes_page_tab_is_not_active()


@allure.step('Проверка страница "Winners" открыта')
def winners_page_open(page, language):
    headers = HeadersDesktopPage(page)

    headers.predictions_page_tab_is_not_active()
    headers.rankings_page_tab_is_not_active()
    headers.winners_page_tab_active()
    headers.checking_winners_page_url(language)
    headers.prizes_page_tab_is_not_active()


@allure.step('Проверка страница "Prizes" открыта')
def prizes_page_open(page, language):
    headers = HeadersDesktopPage(page)

    headers.predictions_page_tab_is_not_active()
    headers.rankings_page_tab_is_not_active()
    headers.winners_page_tab_is_not_active()
    headers.prizes_page_tab_active()
    headers.checking_prizes_page_url(language)


@allure.step('Проверка страница "FAQ" открыта')
def faq_page_open(page, language):
    headers = HeadersDesktopPage(page)

    headers.predictions_page_tab_is_not_active()
    headers.rankings_page_tab_is_not_active()
    headers.winners_page_tab_is_not_active()
    headers.prizes_page_tab_is_not_active()
    headers.checking_faq_page_url(language)


@allure.step('Проверка страница "Statistics" открыта')
def statistics_page_open(page, language):
    headers = HeadersDesktopPage(page)
    profile = ProfilePage(page)

    headers.checking_statistics_page_url(language)

    profile.statistics_tab_active()
    profile.achievements_tab_not_active()
    profile.history_tab_not_active()
    profile.prizes_tab_not_active()
    profile.my_details_tab_not_active()

    headers.predictions_page_tab_is_not_active()
    headers.rankings_page_tab_is_not_active()
    headers.winners_page_tab_is_not_active()
    headers.prizes_page_tab_is_not_active()


@allure.step('Открытие страницы "Statistics"')
def open_page_statistics(page, language):
    headers = HeadersDesktopPage(page)

    headers.click_main_profile_menu()
    headers.main_profile_menu_active()
    headers.main_profile_menu_open()

    headers.click_statistics_button()

    statistics_page_open(page, language)

    headers.main_profile_menu_not_active()
    headers.main_profile_menu_closed()


@allure.step('Проверка страница "Achievements" открыта')
def achievements_page_open(page, language):
    headers = HeadersDesktopPage(page)
    profile = ProfilePage(page)

    headers.checking_achievements_page_url(language)

    profile.achievements_tab_active()
    profile.statistics_tab_not_active()
    profile.history_tab_not_active()
    profile.prizes_tab_not_active()
    profile.my_details_tab_not_active()

    headers.predictions_page_tab_is_not_active()
    headers.rankings_page_tab_is_not_active()
    headers.winners_page_tab_is_not_active()
    headers.prizes_page_tab_is_not_active()


@allure.step('Открытие страницы "Achievements"')
def open_page_achievements(page, language):
    headers = HeadersDesktopPage(page)

    headers.click_main_profile_menu()
    headers.main_profile_menu_active()
    headers.main_profile_menu_open()

    headers.click_achievements_button()

    achievements_page_open(page, language)

    headers.main_profile_menu_not_active()
    headers.main_profile_menu_closed()


@allure.step('Проверка страница "History" открыта')
def history_page_open(page, language):
    headers = HeadersDesktopPage(page)
    profile = ProfilePage(page)

    headers.checking_history_page_url(language)

    profile.history_tab_active()
    profile.statistics_tab_not_active()
    profile.achievements_tab_not_active()
    profile.prizes_tab_not_active()
    profile.my_details_tab_not_active()

    headers.predictions_page_tab_is_not_active()
    headers.rankings_page_tab_is_not_active()
    headers.winners_page_tab_is_not_active()
    headers.prizes_page_tab_is_not_active()


@allure.step('Открытие страницы "History"')
def open_page_history(page, language):
    headers = HeadersDesktopPage(page)

    headers.click_main_profile_menu()
    headers.main_profile_menu_active()
    headers.main_profile_menu_open()

    headers.click_history_button()

    history_page_open(page, language)

    headers.main_profile_menu_not_active()
    headers.main_profile_menu_closed()


@allure.step('Проверка страница "My Prizes" открыта')
def my_prizes_page_open(page, language):
    headers = HeadersDesktopPage(page)
    profile = ProfilePage(page)

    headers.checking_my_prizes_page_url(language)

    profile.prizes_tab_active()
    profile.statistics_tab_not_active()
    profile.achievements_tab_not_active()
    profile.history_tab_not_active()
    profile.my_details_tab_not_active()

    headers.predictions_page_tab_is_not_active()
    headers.rankings_page_tab_is_not_active()
    headers.winners_page_tab_is_not_active()
    headers.prizes_page_tab_is_not_active()


@allure.step('Открытие страницы "My Prizes"')
def open_page_my_prizes(page, language):
    headers = HeadersDesktopPage(page)

    headers.click_main_profile_menu()
    headers.main_profile_menu_active()
    headers.main_profile_menu_open()

    headers.click_my_prizes_button()

    my_prizes_page_open(page, language)

    headers.main_profile_menu_not_active()
    headers.main_profile_menu_closed()


@allure.step('Проверка страница "My details" открыта')
def my_details_page_open(page, language):
    headers = HeadersDesktopPage(page)
    profile = ProfilePage(page)

    headers.checking_my_details_page_url(language)

    profile.my_details_tab_active()
    profile.statistics_tab_not_active()
    profile.achievements_tab_not_active()
    profile.history_tab_not_active()
    profile.prizes_tab_not_active()

    headers.predictions_page_tab_is_not_active()
    headers.rankings_page_tab_is_not_active()
    headers.winners_page_tab_is_not_active()
    headers.prizes_page_tab_is_not_active()


@allure.step('Открытие страницы "My details"')
def open_page_my_details(page, language):
    headers = HeadersDesktopPage(page)

    headers.click_main_profile_menu()
    headers.main_profile_menu_active()
    headers.main_profile_menu_open()

    headers.click_my_details_button()

    my_details_page_open(page, language)
    headers.main_profile_menu_not_active()
    headers.main_profile_menu_closed()


@allure.step('Нажатие на кнопку баланс пользователя в хедере. '
             'Открытие страницы "My Prizes"')
def click_user_balance_button_in_header(page, language):
    headers = HeadersDesktopPage(page)

    headers.click_user_coins()

    my_prizes_page_open(page, language)
