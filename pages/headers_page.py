import allure

from asserts.comparison import Comparison
from data.compiling_url import Path
from data.data_test import get_text_user_avatar
from data.requests_api import get_notifications_unread_count_user
from locales.data_locales import upload_headers_locales
from locators.headers_locators import HeadersLocators, HeadersLocatorsMobile
from pages.base_page import BasePage

HEADERS_LOCALES = upload_headers_locales()


class HeadersDesktopPage(BasePage):
    locators = HeadersLocators()
    locators_mobile = HeadersLocatorsMobile()

    @allure.step('Клик на кнопку "Sign in"')
    def opening_modal_authorization(self):
        self.click_element(self.locators.HEADER_LOGIN_BUTTON)

    @allure.step('Хедер обучения не отображается')
    def education_header_is_not_displayed(self):
        self.element_is_not_visible(self.locators.HEADER_EDUCATION)

    @allure.step('Клик на кнопку "Sign up"')
    def opening_modal_register(self):
        self.click_element(self.locators.HEADER_REGISTER_BUTTON)

    @allure.step('Клик на колокольчик уведомлений')
    def opening_notification_list(self):
        self.click_element(self.locators.NOTIFICATION_BUTTON)

    @allure.step('Колокольчик уведомлений не отображается')
    def notification_icon_is_not_visible(self):
        self.element_is_not_visible(self.locators.NOTIFICATION_BUTTON)

    @allure.step('Колокольчик уведомлений отображается')
    def notification_icon_is_visible(self):
        self.element_is_visible(self.locators.NOTIFICATION_BUTTON)

    @allure.step('Проверка иконки новых уведомлений')
    def checking_new_notification_count_icon(self, api_context, login,
                                             password):
        unread_count = get_notifications_unread_count_user(api_context, login,
                                                           password)
        assertion = Comparison()
        if unread_count == 0:
            self.element_is_not_visible(self.locators.NEW_NOTIFICATION_ICON)
        else:
            self.element_is_visible(self.locators.NEW_NOTIFICATION_ICON)
            assertion.equals(
                self.get_text(self.locators.NEW_NOTIFICATION_COUNTER),
                str(unread_count))

    @allure.step('Баланс пользователя не отображается')
    def coins_users_balance_is_not_visible(self):
        self.element_is_not_visible(
            self.locators.HEADER_COIN_USERS_BALANCE_BUTTON)

    @allure.step('Баланс пользователя отображается')
    def coins_users_balance_is_visible(self):
        self.element_is_visible(self.locators.HEADER_COIN_USERS_BALANCE_BUTTON)

    @allure.step('Клик на кнопку "FAQ"')
    def opening_header_faq(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.click_element(self.locators.HEADER_FAQ_BUTTON)
        else:
            self.click_application_open_menu()
            self.click_element(self.locators_mobile.HEADER_FAQ_MOBILE_BUTTON)

    @allure.step('Проверка url страницы "FAQ"')
    def checking_faq_page_url(self, language):
        self.checking_page_url(Path.language_path(language, patch='/faq'))

    @allure.step('Десктоп. Логотип сайта в хедере отображается')
    def desktop_main_logo_visible(self):
        self.element_is_visible(self.locators.HEADER_MAIN_LOGO_BUTTON)

    @allure.step('Mobile. Логотип сайта в хедере отображается')
    def mobile_main_logo_visible(self):
        self.element_is_visible(
            self.locators_mobile.HEADER_MAIN_LOGO_MOBILE_ICON)

    @allure.step('Логотип сайта в хедере отображается')
    def main_logo_visible(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.desktop_main_logo_visible()
        else:
            self.mobile_main_logo_visible()

    @allure.step('Кнопка "Sign in" отображается')
    def sign_in_button_visible(self):
        self.element_is_visible(self.locators.HEADER_LOGIN_BUTTON)

    @allure.step('Кнопка "Sign in" не отображается')
    def sign_in_button_is_not_visible(self):
        self.element_is_not_visible(self.locators.HEADER_LOGIN_BUTTON)

    @allure.step('Кнопка "Sign up" отображается')
    def sign_up_button_visible(self):
        self.element_is_visible(self.locators.HEADER_REGISTER_BUTTON)

    @allure.step('Кнопка "Sign up" не отображается')
    def sign_up_button_is_not_visible(self):
        self.element_is_not_visible(self.locators.HEADER_REGISTER_BUTTON)

    @allure.step('Клик на логотип сайта в хедере')
    def click_main_logo_in_header(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.click_element(self.locators.HEADER_MAIN_LOGO_BUTTON)
        else:
            self.click_application_open_menu()
            self.click_element(
                self.locators_mobile.HEADER_MAIN_LOGO_MOBILE_ICON)

    @allure.step('Клик на вкладку "Прогнозы"')
    def opening_predictions_page(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.click_element(self.locators.PREDICTIONS_BUTTON)
        else:
            self.click_application_open_menu()
            self.click_element(self.locators_mobile.PREDICTIONS_MOBILE_BUTTON)

    @allure.step('Вкладка "Прогнозы" активна')
    def predictions_page_tab_active(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.element_is_visible(
                self.locators.PREDICTIONS_BUTTON_ACTIVE_TAB)
        else:
            self.click_application_open_menu()
            self.element_is_visible(
                self.locators_mobile.PREDICTIONS_MOBILE_BUTTON_ACTIVE_TAB)
            self.click_application_close_menu()

    @allure.step('Вкладка "Прогнозы" не активна')
    def predictions_page_tab_is_not_active(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.element_is_not_visible(
                self.locators.PREDICTIONS_BUTTON_ACTIVE_TAB)
        else:
            self.element_is_not_visible(
                self.locators_mobile.PREDICTIONS_MOBILE_BUTTON_ACTIVE_TAB)

    @allure.step('Проверка url страницы "Прогнозы"')
    def checking_predictions_page_url(self, language):
        self.checking_page_url(Path.language_path(language))

    @allure.step('Клик на вкладку "Рейтинг"')
    def opening_rankings_page(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.click_element(self.locators.RANKINGS_BUTTON)
        else:
            self.click_application_open_menu()
            self.click_element(self.locators_mobile.RANKINGS_MOBILE_BUTTON)

    @allure.step('Вкладка "Рейтинг" активна')
    def rankings_page_tab_active(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.element_is_visible(self.locators.RANKINGS_BUTTON_ACTIVE_TAB)
        else:
            self.click_application_open_menu()
            self.element_is_visible(
                self.locators_mobile.RANKINGS_MOBILE_BUTTON_ACTIVE_TAB)
            self.click_application_close_menu()

    @allure.step('Вкладка "Рейтинг" не активна')
    def rankings_page_tab_is_not_active(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.element_is_not_visible(
                self.locators.RANKINGS_BUTTON_ACTIVE_TAB)
        else:
            self.click_application_open_menu()
            self.element_is_not_visible(
                self.locators_mobile.RANKINGS_MOBILE_BUTTON_ACTIVE_TAB)
            self.click_application_close_menu()

    @allure.step('Проверка url страницы "Рейтинг"')
    def checking_rankings_page_url(self, language):
        self.checking_page_url(Path.language_path(language, patch='/rating'))

    @allure.step('Клик на вкладку "Победители"')
    def opening_winners_page(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.click_element(self.locators.WINNERS_BUTTON)
        else:
            self.click_application_open_menu()
            self.click_element(self.locators_mobile.WINNERS_MOBILE_BUTTON)

    @allure.step('Вкладка "Победители" активна')
    def winners_page_tab_active(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.element_is_visible(self.locators.WINNERS_BUTTON_ACTIVE_TAB)
        else:
            self.click_application_open_menu()
            self.element_is_visible(
                self.locators_mobile.WINNERS_MOBILE_BUTTON_ACTIVE_TAB)
            self.click_application_close_menu()

    @allure.step('Вкладка "Победители" не активна')
    def winners_page_tab_is_not_active(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.element_is_not_visible(
                self.locators.WINNERS_BUTTON_ACTIVE_TAB)
        else:
            self.click_application_open_menu()
            self.element_is_not_visible(
                self.locators_mobile.WINNERS_MOBILE_BUTTON_ACTIVE_TAB)
            self.click_application_close_menu()

    @allure.step('Проверка url страницы "Победители"')
    def checking_winners_page_url(self, language):
        self.checking_page_url(Path.language_path(language, patch='/winners'))

    @allure.step('Клик на вкладку "Призы"')
    def opening_prizes_page(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.click_element(self.locators.PRIZES_BUTTON)
        else:
            self.click_application_open_menu()
            self.click_element(self.locators_mobile.PRIZES_MOBILE_BUTTON)

    @allure.step('Вкладка "Призы" активна')
    def prizes_page_tab_active(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.element_is_visible(self.locators.PRIZES_BUTTON_ACTIVE_TAB)
        else:
            self.click_application_open_menu()
            self.element_is_visible(
                self.locators_mobile.PRIZES_MOBILE_BUTTON_ACTIVE_TAB)
            self.click_application_close_menu()

    @allure.step('Вкладка "Призы" не активна')
    def prizes_page_tab_is_not_active(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.element_is_not_visible(self.locators.PRIZES_BUTTON_ACTIVE_TAB)
        else:
            self.click_application_open_menu()
            self.element_is_not_visible(
                self.locators_mobile.PRIZES_MOBILE_BUTTON_ACTIVE_TAB)
            self.click_application_close_menu()

    @allure.step('Проверка url страницы "Призы"')
    def checking_prizes_page_url(self, language):
        self.checking_page_url(Path.language_path(language, patch='/prizes'))

    @allure.step('Нажать на меню профиля')
    def click_main_profile_menu(self):
        self.main_profile_menu_button_is_visible()
        self.click_element(self.locators.PROFILE_MENU)

    @allure.step('Кнопка меню профиля нажата')
    def main_profile_menu_active(self):
        self.element_is_visible(self.locators.PROFILE_MENU_ACTIVE)

    @allure.step('Кнопка меню профиля не нажата')
    def main_profile_menu_not_active(self):
        self.element_is_not_visible(self.locators.PROFILE_MENU_ACTIVE)

    @allure.step('Кнопка меню профиля отображается')
    def main_profile_menu_button_is_visible(self):
        self.element_is_visible(self.locators.PROFILE_MENU)

    @allure.step('Кнопка меню профиля не отображается')
    def main_profile_menu_button_is_not_visible(self):
        self.element_is_not_visible(self.locators.PROFILE_MENU)

    @allure.step('Меню профиля открыто')
    def main_profile_menu_open(self):
        self.element_is_visible(self.locators.PROFILE_MENU_OPEN)

    @allure.step('Меню профиля закрыто')
    def main_profile_menu_closed(self):
        self.element_is_not_visible(self.locators.PROFILE_MENU_OPEN)

    @allure.step('Клик на кнопку "Statistics" в меню профиля')
    def click_statistics_button(self):
        self.click_element(self.locators.STATISTICS_BUTTON)

    @allure.step('Проверка url страницы "Statistics"')
    def checking_statistics_page_url(self, language):
        self.checking_page_url(
            Path.language_path(language, patch='/profile/stats'))

    @allure.step('Клик на вкладку "Achievements" в меню профиля')
    def click_achievements_button(self):
        self.click_element(self.locators.ACHIEVEMENTS_BUTTON)

    @allure.step('Проверка url страницы "Achievements"')
    def checking_achievements_page_url(self, language):
        self.checking_page_url(
            Path.language_path(language, patch='/profile/achievements'))

    @allure.step('Клик на вкладку "History" в меню профиля')
    def click_history_button(self):
        self.click_element(self.locators.HISTORY_BUTTON)

    @allure.step('Проверка url страницы "History"')
    def checking_history_page_url(self, language):
        self.checking_page_url(
            Path.language_path(language, patch='/profile/history'))

    @allure.step('Клик на вкладку "My Prizes" в меню профиля')
    def click_my_prizes_button(self):
        self.click_element(self.locators.MY_PRIZES_BUTTON)

    @allure.step('Проверка url страницы "My Prizes"')
    def checking_my_prizes_page_url(self, language):
        self.checking_page_url(
            Path.language_path(language, patch='/profile/prizes'))

    @allure.step('Клик на вкладку "My details" в меню профиля')
    def click_my_details_button(self):
        self.click_element(self.locators.MY_DETAILS_BUTTON)

    @allure.step('Проверка url страницы "My details"')
    def checking_my_details_page_url(self, language):
        self.checking_page_url(
            Path.language_path(language, patch='/profile/personal'))

    @allure.step('Клик на кнопку "Log out" в меню профиля')
    def click_log_out_button(self):
        self.click_element(self.locators.LOG_OUT_BUTTON)

    @allure.step('Иконка кнопки "Log out" отображается')
    def icon_log_out_button_is_visible(self):
        self.element_is_visible(self.locators.LOG_OUT_ICON)

    def user_is_not_authorized(self):
        with allure.step('Проверка, кнопка входа в систему видна'):
            self.element_is_visible(self.locators.HEADER_LOGIN_BUTTON)
        with allure.step('Проверка, меню профиля скрыто'):
            self.element_is_not_visible(self.locators.PROFILE_MENU)

    def user_is_authorized(self):
        with allure.step('Проверка, меню профиля отображается'):
            self.element_is_visible(self.locators.PROFILE_MENU)
        with allure.step('Проверка, кнопка входа в систему скрыта'):
            self.element_is_not_visible(self.locators.HEADER_LOGIN_BUTTON)

    @allure.step('Клик на кнопку открыть меню "Бургер"')
    def click_application_open_menu(self):
        self.click_element(self.locators_mobile.APPLICATION_MENU_OPEN_BUTTON)

    @allure.step('Клик на кнопку закрыть "Бургер"')
    def click_application_close_menu(self):
        self.click_element(self.locators_mobile.APPLICATION_MENU_CLOSE_BUTTON)

    @allure.step('Мобильное меню открыто')
    def application_menu_open(self):
        self.element_is_visible(self.locators_mobile.APPLICATION_MOBILE_MENU)

    @allure.step('Мобильное меню закрыто')
    def application_menu_closed(self):
        self.element_is_not_visible(
            self.locators_mobile.APPLICATION_MOBILE_MENU)

    @allure.step('Получение баланса пользователя')
    def get_user_coins(self):
        user_coins = self.get_text(self.locators.HEADER_COIN_USERS_BALANCE)
        return user_coins

    @allure.step('Проверка баланса пользователя')
    def checking_user_balance(self, coins):
        assertion = Comparison()
        assertion.equals(self.get_user_coins(), coins)

    @allure.step('Нажатие на Баланс пользователя')
    def click_user_coins(self):
        self.click_element(self.locators.HEADER_COIN_USERS_BALANCE_BUTTON)

    @allure.step('Получение количества новых уведомлений пользователя')
    def get_user_number_of_notifications(self):
        number_of_notifications = self.get_text(
            self.locators.NEW_NOTIFICATION_COUNTER)
        return number_of_notifications

    @allure.step('Проверка количества новых уведомлений пользователя')
    def checking_user_number_of_notifications(self, number_of_notifications):
        assertion = Comparison()
        assertion.equals(self.get_user_number_of_notifications(),
                         number_of_notifications)

    @allure.step('Иконка профиля в меню профиля отображается')
    def user_avatar_profile_main_visible(self):
        self.element_is_visible(self.locators.USER_AVATAR_PROFILE_MENU)

    @allure.step('Иконка загрузки меню профиля')
    def user_avatar_loading_visible(self):
        self.element_is_visible(self.locators.PROFILE_MENU_LOADER)

    @allure.step('Иконка загрузки меню профиля не отображается')
    def user_avatar_loading_not_visible(self):
        self.element_is_not_visible(self.locators.PROFILE_MENU_LOADER)

    @allure.step('Получение nickname пользователя в меню профиля')
    def get_handle_user_profile_main(self):
        handle_user = self.get_text(self.locators.USER_NICKNAME_PROFILE_MENU)
        return handle_user

    @allure.step('Получение текста в меню профиля из аватара пользователя')
    def get_avatar_user_profile_main_text(self):
        avatar_user_text = self.get_text(
            self.locators.USER_AVATAR_PROFILE_MENU)
        return avatar_user_text

    @allure.step('Проверка отображения nickname пользователя в меню профиля')
    def checking_user_nickname_profile_main(self, user_nickname):
        assertion = Comparison()
        assertion.equals(self.get_handle_user_profile_main(), user_nickname)
        assertion.equals(self.get_avatar_user_profile_main_text(),
                         get_text_user_avatar(user_nickname))

    @allure.step('Получение текста из аватара пользователя')
    def get_avatar_user_text(self):
        avatar_user_text = self.get_text(self.locators.USER_AVATAR)
        return avatar_user_text

    @allure.step('Проверка отображения nickname пользователя')
    def checking_user_nickname(self, user_nickname):
        assertion = Comparison()
        assertion.equals(self.get_avatar_user_text(),
                         get_text_user_avatar(user_nickname))

    @allure.step('Получение перевода вкладки "Predictions"')
    def get_text_predictions_tab(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            predictions = self.get_text(self.locators.PREDICTIONS_BUTTON)
        else:
            self.click_application_open_menu()
            predictions = self.get_text(
                self.locators_mobile.PREDICTIONS_MOBILE_BUTTON)
            self.click_application_close_menu()
        return predictions

    @allure.step('Проверка перевода вкладки "Predictions"')
    def checking_translation_in_predictions_tab(self, language):
        assertion = Comparison()
        predictions = self.get_text_predictions_tab()
        data_headers = HEADERS_LOCALES["headers"][language]
        assertion.equals(predictions, data_headers["predictions_tab"])

    @allure.step('Получение перевода вкладки "Rankings"')
    def get_text_rankings_tab(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            rankings = self.get_text(self.locators.RANKINGS_BUTTON)
        else:
            self.click_application_open_menu()
            rankings = self.get_text(
                self.locators_mobile.RANKINGS_MOBILE_BUTTON)
            self.click_application_close_menu()
        return rankings

    @allure.step('Проверка перевода вкладки "Rankings"')
    def checking_translation_in_rankings_tab(self, language):
        assertion = Comparison()
        rankings = self.get_text_rankings_tab()
        data_headers = HEADERS_LOCALES["headers"][language]
        assertion.equals(rankings, data_headers["rankings_tab"])

    @allure.step('Получение перевода вкладки "Winners"')
    def get_text_winners_tab(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            winners = self.get_text(self.locators.WINNERS_BUTTON)
        else:
            self.click_application_open_menu()
            winners = self.get_text(self.locators_mobile.WINNERS_MOBILE_BUTTON)
            self.click_application_close_menu()
        return winners

    @allure.step('Проверка перевода вкладки "Winners"')
    def checking_translation_in_winners_tab(self, language):
        assertion = Comparison()
        winners = self.get_text_winners_tab()
        data_headers = HEADERS_LOCALES["headers"][language]
        assertion.equals(winners, data_headers["winners_tab"])

    @allure.step('Получение перевода вкладки "Prizes"')
    def get_text_prizes_tab(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            prizes = self.get_text(self.locators.PRIZES_BUTTON)
        else:
            self.click_application_open_menu()
            prizes = self.get_text(self.locators_mobile.PRIZES_MOBILE_BUTTON)
            self.click_application_close_menu()
        return prizes

    @allure.step('Проверка перевода вкладки "Prizes"')
    def checking_translation_in_prizes_tab(self, language):
        assertion = Comparison()
        prizes = self.get_text_prizes_tab()
        data_headers = HEADERS_LOCALES["headers"][language]
        assertion.equals(prizes, data_headers["prizes_tab"])

    @allure.step('Получение перевода кнопки "FAQ"')
    def get_text_faq_button(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            faq = self.get_text(self.locators.HEADER_FAQ_BUTTON)
        else:
            self.click_application_open_menu()
            faq = self.get_text(self.locators_mobile.HEADER_FAQ_MOBILE_BUTTON)
            self.click_application_close_menu()
        return faq

    @allure.step('Проверка перевода кнопки "FAQ"')
    def checking_translation_faq_button(self, language):
        assertion = Comparison()
        faq = self.get_text_faq_button()
        data_headers = HEADERS_LOCALES["headers"][language]
        assertion.equals(faq, data_headers["faq_button"])

    @allure.step('Получение перевода кнопки "Sign in"')
    def get_text_sign_in_button(self):
        sign_in = self.get_text(self.locators.HEADER_LOGIN_BUTTON)
        return sign_in

    @allure.step('Проверка перевода кнопки "Sign in"')
    def checking_translation_sign_in_button(self, language):
        assertion = Comparison()
        sign_in = self.get_text_sign_in_button()
        data_headers = HEADERS_LOCALES["headers"][language]
        assertion.equals(sign_in, data_headers["sign_in_button"])

    @allure.step('Получение перевода кнопки "Sign up"')
    def get_text_sign_up_button(self):
        sign_up = self.get_text(self.locators.HEADER_REGISTER_BUTTON)
        return sign_up

    @allure.step('Проверка перевода кнопки "Sign up"')
    def checking_translation_sign_up_button(self, language):
        assertion = Comparison()
        sign_up = self.get_text_sign_up_button()
        data_headers = HEADERS_LOCALES["headers"][language]
        assertion.equals(sign_up, data_headers["sign_up_button"])

    @allure.step('Получение перевода выбранного языка')
    def get_text_langs_menu_button(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            langs_menu = self.get_text(self.locators.LANGS_MENU_TEXT)
            self.planet_language_icon_visible()
        else:
            self.click_application_open_menu()
            langs_menu = self.get_text(
                self.locators_mobile.LANGS_MENU_MOBILE_TEXT)
            self.planet_language_icon_visible()
            self.click_application_close_menu()
        return langs_menu

    @allure.step('Проверка перевода меню выбора языка')
    def checking_translation_langs_menu_button(self, language):
        assertion = Comparison()
        langs_menu = self.get_text_langs_menu_button()
        data_headers_langs_menu = HEADERS_LOCALES["langs_menu"][language]
        assertion.equals(langs_menu,
                         data_headers_langs_menu["langs_menu_button"])

    @allure.step('Получение перевода кнопки "Statistics" в меню профиля')
    def get_text_statistics_button_in_profile_menu(self):
        statistics_button = self.get_text(self.locators.STATISTICS_BUTTON)
        return statistics_button

    @allure.step('Проверка перевода кнопки "Statistics" в меню профиля')
    def checking_translation_statistics_button_in_profile_menu(self, language):
        assertion = Comparison()
        statistics_button = self.get_text_statistics_button_in_profile_menu()
        data_profile_menu = HEADERS_LOCALES["profile_menu"][language]
        assertion.equals(statistics_button,
                         data_profile_menu["statistics_button"])

    @allure.step('Получение перевода кнопки "Achievements" в меню профиля')
    def get_text_achievements_button_in_profile_menu(self):
        achievements_button = self.get_text(self.locators.ACHIEVEMENTS_BUTTON)
        return achievements_button

    @allure.step('Проверка перевода кнопки "Achievements" в меню профиля')
    def checking_translation_achievements_button_in_profile_menu(self,
                                                                 language):
        assertion = Comparison()
        achievements_button = (self
                               .get_text_achievements_button_in_profile_menu())
        data_profile_menu = HEADERS_LOCALES["profile_menu"][language]
        assertion.equals(achievements_button,
                         data_profile_menu["achievements_button"])

    @allure.step('Получение перевода кнопки "History" в меню профиля')
    def get_text_history_button_in_profile_menu(self):
        history_button = self.get_text(self.locators.HISTORY_BUTTON)
        return history_button

    @allure.step('Проверка перевода кнопки "History" в меню профиля')
    def checking_translation_history_button_in_profile_menu(self, language):
        assertion = Comparison()
        history_button = self.get_text_history_button_in_profile_menu()
        data_profile_menu = HEADERS_LOCALES["profile_menu"][language]
        assertion.equals(history_button, data_profile_menu["history_button"])

    @allure.step('Получение перевода кнопки "Prizes" в меню профиля')
    def get_text_my_prizes_button_in_profile_menu(self):
        my_prizes_button = self.get_text(self.locators.MY_PRIZES_BUTTON)
        return my_prizes_button

    @allure.step('Проверка перевода кнопки "Prizes" в меню профиля')
    def checking_translation_my_prizes_button_in_profile_menu(self, language):
        assertion = Comparison()
        my_prizes_button = self.get_text_my_prizes_button_in_profile_menu()
        data_profile_menu = HEADERS_LOCALES["profile_menu"][language]
        assertion.equals(my_prizes_button,
                         data_profile_menu["my_prizes_button"])

    @allure.step('Получение перевода кнопки "My details" в меню профиля')
    def get_text_my_details_button_in_profile_menu(self):
        my_details_button = self.get_text(self.locators.MY_DETAILS_BUTTON)
        return my_details_button

    @allure.step('Проверка перевода кнопки "My details" в меню профиля')
    def checking_translation_my_details_button_in_profile_menu(self, language):
        assertion = Comparison()
        my_details_button = self.get_text_my_details_button_in_profile_menu()
        data_profile_menu = HEADERS_LOCALES["profile_menu"][language]
        assertion.equals(my_details_button,
                         data_profile_menu["my_details_button"])

    @allure.step('Получение перевода кнопки "Log out" в меню профиля')
    def get_text_log_out_button_in_profile_menu(self):
        my_details_button = self.get_text(self.locators.LOG_OUT_BUTTON)
        return my_details_button

    @allure.step('Проверка перевода кнопки "Log out" в меню профиля')
    def checking_translation_log_out_button_in_profile_menu(self, language):
        assertion = Comparison()
        log_out_button = self.get_text_log_out_button_in_profile_menu()
        data_profile_menu = HEADERS_LOCALES["profile_menu"][language]
        assertion.equals(log_out_button, data_profile_menu["log_out_button"])

    @allure.step('Получение перевода кнопки "EN" в меню выборе языка')
    def get_text_en_button_in_language_menu(self):
        language_en = self.get_text(self.locators.LANGUAGE_EN)
        return language_en

    @allure.step('Кнопка "EN" в меню выборе языка активна')
    def en_button_active_in_language_menu(self):
        self.element_is_visible(self.locators.LANGUAGE_EN_BUTTON_ACTIVE)

    @allure.step('Кнопка "EN" в меню выборе языка не активна')
    def en_button_not_active_in_language_menu(self):
        self.element_is_not_visible(self.locators.LANGUAGE_EN_BUTTON_ACTIVE)

    @allure.step('Проверка перевода кнопки "EN" в меню выборе языка')
    def checking_translation_en_button_in_language_menu(self, language):
        assertion = Comparison()
        language_en = self.get_text_en_button_in_language_menu()
        data_language_menu = HEADERS_LOCALES["langs_menu"][language]
        assertion.equals(language_en, data_language_menu["langs_en_tab"])

    @allure.step('Получение перевода кнопки "AR" в меню выборе языка')
    def get_text_ar_button_in_language_menu(self):
        language_ar = self.get_text(self.locators.LANGUAGE_AR)
        return language_ar

    @allure.step('Кнопка "AR" в меню выборе языка активна')
    def ar_button_active_in_language_menu(self):
        self.element_is_visible(self.locators.LANGUAGE_AR_BUTTON_ACTIVE)

    @allure.step('Кнопка "AR" в меню выборе языка не активна')
    def ar_button_not_active_in_language_menu(self):
        self.element_is_not_visible(self.locators.LANGUAGE_AR_BUTTON_ACTIVE)

    @allure.step('Проверка перевода кнопки "AR" в меню выборе языка')
    def checking_translation_ar_button_in_language_menu(self, language):
        assertion = Comparison()
        language_ar = self.get_text_ar_button_in_language_menu()
        data_language_menu = HEADERS_LOCALES["langs_menu"][language]
        assertion.equals(language_ar, data_language_menu["langs_ar_tab"])

    @allure.step('Клик на меню выбора языка')
    def click_button_language_menu(self):
        self.click_element(self.locators.LANGS_MENU_BUTTON)

    @allure.step('Иконка глобуса меню выбора языка отображается')
    def planet_language_icon_visible(self):
        self.element_is_visible(self.locators.LANGS_MENU_ICON)

    @allure.step('Проверка меню выбора языка')
    def checking_language_menu(self, language):
        width = self.get_viewport_size().get('width')
        if width < 1360:
            self.click_application_open_menu()
        self.click_button_language_menu()
        self.checking_translation_en_button_in_language_menu(language)
        self.checking_translation_ar_button_in_language_menu(language)
        if language == "en":
            self.en_button_active_in_language_menu()
            self.ar_button_not_active_in_language_menu()
        else:
            self.ar_button_active_in_language_menu()
            self.en_button_not_active_in_language_menu()
        if width < 1360:
            self.click_application_close_menu()
