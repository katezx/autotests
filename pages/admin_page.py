import allure

from asserts.comparison import Comparison
from data.data_test import converting_text_to_json
from locators.admin_page_locators import AdminPageLocators
from pages.base_page import BasePage


class AdminPage(BasePage):
    locators = AdminPageLocators()

    @allure.step('Вход в административную панель')
    def login_to_the_admin_panel(self, email, password):
        self.login_admin_entry(email)
        self.password_admin_entry(password)
        self.click_login_button()

    @allure.step('Заполняем поле Адрес электронной почты:')
    def login_admin_entry(self, email):
        self.element_fill(self.locators.USERNAME_ADMIN_INPUTS, email)

    @allure.step('Заполняем поле password')
    def password_admin_entry(self, password):
        self.element_fill(self.locators.PASSWORD_ADMIN_INPUTS, password)

    @allure.step('Клик на кнопку Войти')
    def click_login_button(self):
        self.click_element(self.locators.LOGIN_ADMIN_BUTTON)

    @allure.step('Нажать на раздел Outbox')
    def click_outbox_button(self):
        self.click_element(self.locators.SECTION_OUTBOX_BUTTON)

    @allure.step('Нажать на раздел User')
    def click_user_button(self):
        self.click_element(self.locators.SECTION_USERS_BUTTON)

    @allure.step('Выбор в фильтре письма из категории Activation')
    def click_activation_filter_button(self):
        self.click_element(self.locators.ACTIVATION_OUTBOX_FILTER_BUTTON)

    @allure.step('Выбор в фильтре письма из категории User deleted')
    def click_user_deleted_filter_button(self):
        self.click_element(self.locators.USER_DELETED_OUTBOX_FILTER_BUTTON)

    @allure.step('Выбор в фильтре письма из категории Password reset')
    def click_password_reset_filter_button(self):
        self.click_element(self.locators.PASSWORD_RESET_OUTBOX_FILTER_BUTTON)

    @allure.step('Заполнить поле поиска')
    def search_field_entry(self, text):
        self.element_fill(self.locators.SEARCHBAR_ADMIN_INPUTS, text)

    @allure.step('Нажать на кнопку найти')
    def click_search_button(self):
        self.click_element(self.locators.SEARCH_ADMIN_BUTTON)

    @allure.step('Клик на ID первой записи из таблицы')
    def click_first_table_record_id(self):
        self.click_element(self.locators.FIRST_ENTRY_IN_THE_TABLE_COLUMN_ID)

    @allure.step(
        'Получение ссылки для подтверждения почты нового пользователя')
    def receiving_link_to_confirm_new_user_email(self, email):
        self.click_outbox_button()
        self.click_activation_filter_button()
        self.search_field_entry(email)
        self.click_search_button()
        self.click_first_table_record_id()
        context = self.get_text(self.locators.CONTEXT_OUTBOX)
        context_json = converting_text_to_json(context)
        return context_json['url']

    @allure.step('Получение ссылки для восстановления пользователя')
    def getting_link_restore_user(self, email):
        self.click_outbox_button()
        self.click_user_deleted_filter_button()
        self.search_field_entry(email)
        self.click_search_button()
        self.click_first_table_record_id()
        context = self.get_text(self.locators.CONTEXT_OUTBOX)
        context_json = converting_text_to_json(context)
        return context_json['url']

    @allure.step('Изменить монеты у пользователя')
    def change_users_coins(self, email, coins):
        assertion = Comparison()

        self.click_user_button()
        self.search_field_entry(email)
        self.click_search_button()
        self.click_first_table_record_id()

        assertion.equals(self.get_attribute(
            self.locators.EMAIL_USER_INPUTS, 'value'), email)

        self.element_fill(self.locators.COINS_USER_INPUTS, coins)
        self.select_options(self.locators.COUNTRY_USER_INPUTS, 'AF')
        self.click_element(self.locators.SAVE_BUTTON)
        self.element_is_not_visible(self.locators.COINS_USER_INPUTS)

    @allure.step('Получение ссылки для восстановления пароля пользователя')
    def getting_link_restore_password_user(self, email):
        self.click_outbox_button()
        self.click_password_reset_filter_button()
        self.search_field_entry(email)
        self.click_search_button()
        self.click_first_table_record_id()
        context = self.get_text(self.locators.CONTEXT_OUTBOX)
        context_json = converting_text_to_json(context)
        return context_json['url']
