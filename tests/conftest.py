import allure
import pytest

from config import get_admin_host_config, get_host_config, get_user_config
from data.compiling_url import Path
from data.data_test import create_user
from data.query_processing import rout_abort
from pages.activate_confirmation_page import ActivateConfirmationPage
from pages.admin_page import AdminPage
from pages.base_page import BasePage
from pages.education_page import EducationPage
from pages.headers_page import HeadersDesktopPage
from pages.login_register_modal_page import LoginRegisterModal
from pages.modals_page import ModalCookie
from tests.general_steps import link_to_confirm_new_user

DATA_USER = get_user_config()


@pytest.fixture(scope='function')
@allure.title('Авторизация под пользователем')
def authorization_user(page, language, accepting_cookies):
    login = DATA_USER['user']['login']
    password = DATA_USER['user']['password']

    headers = HeadersDesktopPage(page)
    login_modal = LoginRegisterModal(page)

    headers.user_is_not_authorized()
    headers.opening_modal_authorization()
    login_modal.login_modal_open()
    login_modal.checking_the_login_modal(language)
    login_modal.login_button_disable()
    login_modal.log_in(login, password)
    login_modal.login_modal_close()
    headers.user_is_authorized()


@pytest.fixture(scope='function')
@allure.title('Регистрация пользователя')
def user_registration(page, language, accepting_cookies, page_admin):
    (handle, first_name, last_name, birth_date, email,
     password) = create_user(language)
    re_password = password

    headers = HeadersDesktopPage(page)
    register_modal = LoginRegisterModal(page)
    activate_confirmation_page = ActivateConfirmationPage(page)

    headers.user_is_not_authorized()
    headers.opening_modal_register()
    register_modal.login_modal_open()
    register_modal.checking_active_register(language)
    register_modal.checking_the_register_modal(language)
    register_modal.checking_first_banner_register_login_modal(language)
    register_modal.checking_second_banner_register_login_modal(language)
    register_modal.checking_third_banner_register_login_modal(language)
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
    activate_confirmation_page.check_confirmation_page_user_not_authorized(
        language)

    return (handle, first_name, last_name, birth_date, email, password,
            re_password)


@pytest.fixture(scope='function')
@allure.title('Регистрация пользователя с последующим входом в систему')
def user_registration_subsequent_login(
        page, language, accepting_cookies, page_admin, user_registration):
    (handle, first_name, last_name, birth_date, email, password,
     re_password) = user_registration

    headers = HeadersDesktopPage(page)
    register_modal = LoginRegisterModal(page)
    activate_confirmation_page = ActivateConfirmationPage(page)
    education_page = EducationPage(page)

    activate_confirmation_page.click_button_sing_in()
    register_modal.login_modal_open()
    register_modal.checking_active_log_in(language)
    register_modal.checking_the_login_modal(language)
    register_modal.checking_first_banner_register_login_modal(language)
    register_modal.checking_second_banner_register_login_modal(language)
    register_modal.checking_third_banner_register_login_modal(language)
    register_modal.login_button_disable()
    register_modal.log_in(email, password)
    register_modal.login_modal_close()
    headers.user_is_authorized()
    education_page.check_education_modal(language)
    education_page.click_button_closing_education_modal(language)

    return (handle, first_name, last_name, birth_date, email, password,
            re_password)


@pytest.fixture(scope='function')
@allure.title('Открытие страницы')
def page_opening(page, language, connect_facebook_request_blocking, pages):
    path = Path()
    url = path.language_path(language, pages)
    base_page = BasePage(page, url)
    base_page.open()


@pytest.fixture(scope='function')
@allure.title('Открытие главной страницы')
def main_page_opening(page, language, connect_facebook_request_blocking):
    path = Path()
    url = path.language_path(language)
    base_page = BasePage(page, url)
    base_page.open()


@pytest.fixture(scope='function')
@allure.title('Принятие cookies')
def accepting_cookies(page, main_page_opening):
    modals_pages = ModalCookie(page)
    modals_pages.closing_cookie_modal()


@pytest.fixture(scope='function')
def connect_facebook_request_blocking(page):
    page.route('https://connect.facebook.net/en_US/fbevents.js', rout_abort)
    page.route('https://static.jubnaadserve.com/api/conversion/*', rout_abort)
    page.route('https://www.facebook.com/*', rout_abort)


@pytest.fixture(autouse=True, scope='session')
@allure.title('Авторизация в админ панели')
def authorization_admin_panel(page_admin):
    base_page = BasePage(page_admin, get_admin_host_config())
    base_page.open()
    login = DATA_USER['admin']['login']
    password = DATA_USER['admin']['password']

    admin_panel = AdminPage(page_admin)
    admin_panel.login_to_the_admin_panel(login, password)
