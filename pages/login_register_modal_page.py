import allure

from asserts.comparison import Comparison
from locales.data_locales import upload_errors_locales, upload_modal_locales
from locators.login_register_modal_locators import LoginRegisterModalLocators
from pages.agreement_page import AgreementPage
from pages.base_page import BasePage

MODAL_LOCALES = upload_modal_locales()
FIELD_ERRORS_LOCALES = upload_errors_locales()


class LoginRegisterModal(BasePage):
    locators = LoginRegisterModalLocators()

    @allure.step('Модальное окно авторизации регистрации открыто')
    def login_modal_open(self):
        self.element_is_visible(self.locators.LOGIN_REGISTER_MODAL)

    @allure.step('Модальное окно авторизации регистрации закрыто')
    def login_modal_close(self):
        self.element_is_not_visible(self.locators.LOGIN_REGISTER_MODAL)

    @allure.step('Проверка текстов на модальном окне регистрация')
    def checking_the_register_modal(self, language):
        assertion = Comparison()

        self.element_is_visible(self.locators.LOGIN_GOOGLE_BUTTON)
        placeholder_handle = self.get_attribute(
            self.locators.HANDLE_INPUTS, 'placeholder')
        # Проверки убраны из за того что убраны поля в регистрации
        # placeholder_name = self.get_attribute(
        # self.locators.NAME_INPUTS, 'placeholder')
        # placeholder_surname = self.get_attribute(
        # self.locators.SURNAME_INPUTS, 'placeholder')
        placeholder_data_of_birth = self.get_attribute(
            self.locators.DATA_OF_BIRTH_INPUTS, 'placeholder')
        placeholder_email = self.get_attribute(
            self.locators.EMAIL_INPUTS, 'placeholder')
        placeholder_password = self.get_attribute(
            self.locators.PASSWORD_INPUTS, 'placeholder')
        placeholder_re_password = self.get_attribute(
            self.locators.RE_ENTER_PASSWORD_INPUTS, 'placeholder')
        label_handle = self.get_text(self.locators.HANDLE_LABEL)
        # Проверки убраны из за того что убраны поля в регистрации
        # label_name = self.get_text(self.locators.NAME_LABEL)
        # label_surname = self.get_text(self.locators.SURNAME_LABEL)
        label_data_of_birth = self.get_text(self.locators.DATA_OF_BIRTH_LABEL)
        label_email = self.get_text(self.locators.EMAIL_LABEL)
        label_password = self.get_text(self.locators.PASSWORD_LABEL)
        label_re_password = self.get_text(
            self.locators.RE_ENTER_PASSWORD_LABEL)
        register_button_text = self.get_text(
            self.locators.LOGIN_REGISTER_BUTTON)
        label_gender = self.get_text(self.locators.GENDER_LABEL)
        male_radio_input = self.get_text(self.locators.MALE_RADIO_INPUTS)
        female_radio_input = self.get_text(self.locators.FEMALE_RADIO_INPUTS)
        other_radio_input = self.get_text(self.locators.OTHER_RADIO_INPUTS)
        user_agreement_checkbox = self.get_text(
            self.locators.USER_AGREEMENT_TEXT)
        competition_rules_checkbox = self.get_text(
            self.locators.COMPETITION_RULES_TEXT)
        ad_info_checkbox = self.get_text(self.locators.AD_INFO_TEXT)
        title_log_in = self.get_text(self.locators.LOGIN_TAB)
        title_register = self.get_text(self.locators.REGISTRATION_TAB)

        data_modal = MODAL_LOCALES["login_modal"]["text"][language]

        assertion.equals(placeholder_email, data_modal['placeholder_email'])
        assertion.equals(
            placeholder_password, data_modal['placeholder_password'])
        assertion.equals(label_email, data_modal['label_email'])
        assertion.equals(label_password, data_modal['label_password'])
        assertion.equals(
            register_button_text, data_modal['register_button_text'])
        assertion.equals(placeholder_handle, data_modal['placeholder_handle'])
        # Проверки убраны из за того что убраны поля в регистрации
        # assertion.equals(placeholder_name, data_modal['placeholder_name'])
        # assertion.equals(
        # placeholder_surname, data_modal['placeholder_surname'])
        assertion.equals(
            placeholder_data_of_birth, data_modal['placeholder_data_of_birth'])
        assertion.equals(
            placeholder_re_password, data_modal['placeholder_re_password'])
        assertion.equals(label_handle, data_modal['label_handle'])
        # Проверки убраны из за того что убраны поля в регистрации
        # assertion.equals(label_name, data_modal['label_name'])
        # assertion.equals(label_surname, data_modal['label_surname'])
        assertion.equals(
            label_data_of_birth, data_modal['label_data_of_birth'])
        assertion.equals(label_re_password, data_modal['label_re_password'])
        assertion.equals(label_gender, data_modal['label_gender'])
        assertion.equals(male_radio_input, data_modal['male_radio_input'])
        assertion.equals(female_radio_input, data_modal['female_radio_input'])
        assertion.equals(other_radio_input, data_modal['other_radio_input'])
        assertion.equals(
            user_agreement_checkbox, data_modal['user_agreement_checkbox'])
        assertion.equals(
            competition_rules_checkbox,
            data_modal['competition_rules_checkbox'])
        assertion.equals(ad_info_checkbox, data_modal['ad_info_checkbox'])
        assertion.equals(title_log_in, data_modal['title_log_in'])
        assertion.equals(title_register, data_modal['title_register'])

    @allure.step('Получение текстов первого баннера модального окна '
                 'авторизации регистрации')
    def get_text_first_banner_register_login_modal(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            title = self.get_text(
                self.locators.FIRST_BANNER_LOGIN_REGISTER_MODAL_TITLE_TEXT)
            text = self.get_text(
                self.locators.FIRST_BANNER_LOGIN_REGISTER_MODAL_TEXT)
        else:
            title = self.get_text(
                self.locators.
                FIRST_BANNER_LOGIN_REGISTER_MODAL_TITLE_TEXT_MOBILE)
            text = self.get_text(
                self.locators.FIRST_BANNER_LOGIN_REGISTER_MODAL_TEXT_MOBILE)

        return title, text

    @allure.step('Получение текстов второго баннера модального окна '
                 'авторизации регистрации')
    def get_text_second_banner_register_login_modal(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            title = self.get_text(
                self.locators.SECOND_BANNER_LOGIN_REGISTER_MODAL_TITLE_TEXT)
            text = self.get_text(
                self.locators.SECOND_BANNER_LOGIN_REGISTER_MODAL_TEXT)
        else:
            title = self.get_text(
                self.locators
                .SECOND_BANNER_LOGIN_REGISTER_MODAL_TITLE_TEXT_MOBILE)
            text = self.get_text(
                self.locators.SECOND_BANNER_LOGIN_REGISTER_MODAL_TEXT_MOBILE)

        return title, text

    @allure.step('Получение текстов третьего баннера модального окна '
                 'авторизации регистрации')
    def get_text_third_banner_register_login_modal(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            title = self.get_text(
                self.locators.THIRD_BANNER_LOGIN_REGISTER_MODAL_TITLE_TEXT)
            text = self.get_text(
                self.locators.THIRD_BANNER_LOGIN_REGISTER_MODAL_TEXT)
        else:
            title = self.get_text(
                self.locators
                .THIRD_BANNER_LOGIN_REGISTER_MODAL_TITLE_TEXT_MOBILE)
            text = self.get_text(
                self.locators.THIRD_BANNER_LOGIN_REGISTER_MODAL_TEXT_MOBILE)

        return title, text

    @allure.step('Проверка текстов на модальном окне авторизации')
    def checking_the_login_modal(self, language):
        assertion = Comparison()

        self.element_is_visible(self.locators.LOGIN_GOOGLE_BUTTON)
        placeholder_email = self.get_attribute(
            self.locators.EMAIL_INPUTS, 'placeholder')
        placeholder_password = self.get_attribute(
            self.locators.PASSWORD_INPUTS, 'placeholder')
        label_email = self.get_text(self.locators.EMAIL_LABEL)
        label_password = self.get_text(self.locators.PASSWORD_LABEL)
        login_button_text = self.get_text(self.locators.LOGIN_REGISTER_BUTTON)
        password_restore_button_text = self.get_text(
            self.locators.PASSWORD_RESTORE_BUTTON)

        data_modal = MODAL_LOCALES["login_modal"]["text"][language]
        assertion.equals(placeholder_email, data_modal['placeholder_email'])
        assertion.equals(
            placeholder_password, data_modal['placeholder_password'])
        assertion.equals(label_email, data_modal['label_email'])
        assertion.equals(label_password, data_modal['label_password'])
        assertion.equals(login_button_text, data_modal['login_button_text'])
        assertion.equals(
            password_restore_button_text,
            data_modal['password_restore_button_text'])

    @allure.step('Проверка первого баннера на модальном окне авторизации '
                 'регистрации')
    def checking_first_banner_register_login_modal(self, language):
        banner_register_login = MODAL_LOCALES["banner_register_login_modal"]
        assertion = Comparison()
        self.first_banner_register_login_modal()
        title, text = self.get_text_first_banner_register_login_modal()
        data_modal = banner_register_login["first_banner"][language]
        assertion.equals(title, data_modal['title'])
        assertion.equals(text, data_modal['text'])

    @allure.step('Проверка второго баннера на модальном окне авторизации '
                 'регистрации')
    def checking_second_banner_register_login_modal(self, language):
        banner_register_login = MODAL_LOCALES["banner_register_login_modal"]
        assertion = Comparison()
        self.second_banner_register_login_modal()
        title, text = self.get_text_second_banner_register_login_modal()
        data_modal = banner_register_login["second_banner"][language]
        assertion.equals(title, data_modal['title'])
        assertion.equals(text, data_modal['text'])

    @allure.step('Проверка третьего баннера на модальном окне авторизации '
                 'регистрации')
    def checking_third_banner_register_login_modal(self, language):
        banner_register_login = MODAL_LOCALES["banner_register_login_modal"]
        assertion = Comparison()
        self.third_banner_register_login_modal()
        title, text = self.get_text_third_banner_register_login_modal()
        data_modal = banner_register_login["third_banner"][language]
        assertion.equals(title, data_modal['title'])
        assertion.equals(text, data_modal['text'])

    @allure.step('Проверка первый баннер видимый')
    def first_banner_register_login_modal(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.element_is_visible(
                self.locators.FIRST_BANNER_LOGIN_REGISTER_MODAL)
        else:
            self.element_is_visible(
                self.locators.FIRST_BANNER_LOGIN_REGISTER_MODAL_MOBILE)

    @allure.step('Проверка второй баннер видимый')
    def second_banner_register_login_modal(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.element_is_visible(
                self.locators.SECOND_BANNER_LOGIN_REGISTER_MODAL)
        else:
            self.element_is_visible(
                self.locators.SECOND_BANNER_LOGIN_REGISTER_MODAL_MOBILE)

    @allure.step('Проверка третий баннер видимый')
    def third_banner_register_login_modal(self):
        width = self.get_viewport_size().get('width')
        if width > 1359:
            self.element_is_visible(
                self.locators.THIRD_BANNER_LOGIN_REGISTER_MODAL)
        else:
            self.element_is_visible(
                self.locators.THIRD_BANNER_LOGIN_REGISTER_MODAL_MOBILE)

    @allure.step('Заполняем поле handle')
    def handle_entry(self, handle):
        self.clear_handle()
        self.element_fill(self.locators.HANDLE_INPUTS, handle)

    @allure.step('Заполняем поле name')
    def name_entry(self, name):
        self.clear_name()
        self.element_fill(self.locators.NAME_INPUTS, name)

    @allure.step('Заполняем поле surname')
    def surname_entry(self, surname):
        self.clear_surname()
        self.element_fill(self.locators.SURNAME_INPUTS, surname)

    @allure.step('Заполняем поле data_birth')
    def data_birth_entry(self, data_birth):
        self.clear_data_birth()
        self.element_fill(self.locators.DATA_OF_BIRTH_INPUTS, data_birth)

    @allure.step('Заполняем поле email')
    def email_entry(self, email):
        self.clear_email()
        self.element_fill(self.locators.EMAIL_INPUTS, email)

    @allure.step('Заполняем поле password')
    def password_entry(self, password):
        self.clear_password()
        self.element_fill(self.locators.PASSWORD_INPUTS, password)

    @allure.step('Заполняем поле re_password')
    def re_password_entry(self, re_password):
        self.clear_re_password()
        self.element_fill(self.locators.RE_ENTER_PASSWORD_INPUTS, re_password)

    @allure.step('Стереть значение из поля handle')
    def clear_handle(self):
        self.element_clear(self.locators.HANDLE_INPUTS)

    @allure.step('Стереть значение из поля name')
    def clear_name(self):
        self.element_clear(self.locators.NAME_INPUTS)

    @allure.step('Стереть значение из поля surname')
    def clear_surname(self):
        self.element_clear(self.locators.SURNAME_INPUTS)

    @allure.step('Стереть значение из поля data_birth')
    def clear_data_birth(self):
        self.element_clear(self.locators.DATA_OF_BIRTH_INPUTS)

    @allure.step('Стереть значение из поля password')
    def clear_password(self):
        self.element_clear(self.locators.PASSWORD_INPUTS)

    @allure.step('Стереть значение из поля re_password')
    def clear_re_password(self):
        self.element_clear(self.locators.RE_ENTER_PASSWORD_INPUTS)

    @allure.step('Стереть значение из поля email')
    def clear_email(self):
        self.element_clear(self.locators.EMAIL_INPUTS)

    @allure.step('Клик на кнопку Войти/Зарегистрироваться')
    def click_registration_authorization_button(self):
        self.click_element(self.locators.LOGIN_REGISTER_BUTTON)

    @allure.step('Клик на кнопку Password restore')
    def click_password_restore_button(self):
        self.click_element(self.locators.PASSWORD_RESTORE_BUTTON)

    @allure.step('Успешная авторизация')
    def log_in(self, login, password):
        self.email_entry(login)
        self.password_entry(password)
        self.click_registration_authorization_button()

    @allure.step('Проверка кнопка "Войти" не активна')
    def login_button_disable(self):
        self.element_is_visible(self.locators.LOGIN_BUTTON_DISABLED)

    @allure.step('Проверка кнопка "Войти" активна')
    def login_button_is_not_disable(self):
        self.element_is_not_visible(self.locators.LOGIN_BUTTON_DISABLED)

    @allure.step('Проверка кнопка "Войти/Зарегистрироваться" не активна, '
                 'отображается Загрузка')
    def login_register_button_loading(self):
        self.element_is_visible(self.locators.LOGIN_REGISTER_BUTTON_LOADING)

    @allure.step('Регистрация, заполнение полей')
    def register_filling_fields_user(
            self, handle, data_birth, email, password, re_password):
        self.handle_entry(handle)
        # Проверки убраны из-за того что убраны поля в регистрации
        # self.name_entry(name)
        # self.surname_entry(surname)
        self.data_birth_entry(data_birth)
        self.email_entry(email)
        self.password_entry(password)
        self.re_password_entry(re_password)

    @allure.step('Клик на чекбокс пользовательское соглашение')
    def selecting_user_agreement_checkbox(self):
        self.click_element(self.locators.USER_AGREEMENT_CHECKBOX)

    @allure.step('Чекбокс пользовательское соглашение выбран')
    def user_agreement_checkbox_enabled(self):
        self.element_is_visible(self.locators.USER_AGREEMENT_CHECKBOX_ENABLED)

    @allure.step('Чекбокс пользовательское соглашение не выбран')
    def user_agreement_checkbox_disabled(self):
        self.element_is_not_visible(
            self.locators.USER_AGREEMENT_CHECKBOX_ENABLED)

    @allure.step('Ошибка, чекбокс пользовательского соглашения не выбран')
    def user_agreement_checkbox_error(self):
        self.element_is_visible(self.locators.USER_AGREEMENT_CHECKBOX_ERROR)

    @allure.step('Ошибка чекбокс пользовательского соглашения не выбран не '
                 'отображается')
    def user_agreement_checkbox_error_is_not_displayed(self):
        self.element_is_not_visible(
            self.locators.USER_AGREEMENT_CHECKBOX_ERROR)

    @allure.step('Клик на чекбокс правила соревнований')
    def selecting_competition_rules_checkbox(self):
        self.click_element(self.locators.COMPETITION_RULES_CHECKBOX)

    @allure.step('Чекбокс  правила соревнований выбран')
    def competition_rules_checkbox_enabled(self):
        self.element_is_visible(
            self.locators.COMPETITION_RULES_CHECKBOX_ENABLED)

    @allure.step('Чекбокс  правила соревнований не выбран')
    def competition_rules_checkbox_disabled(self):
        self.element_is_not_visible(
            self.locators.COMPETITION_RULES_CHECKBOX_ENABLED)

    @allure.step('Ошибка, чекбокс правила соревнований не выбран')
    def competition_rules_checkbox_error(self):
        self.element_is_visible(self.locators.COMPETITION_RULES_CHECKBOX_ERROR)

    @allure.step('Ошибка чекбокс правила соревнований не выбран '
                 'не отображается')
    def competition_rules_checkbox_error_is_not_displayed(self):
        self.element_is_not_visible(
            self.locators.COMPETITION_RULES_CHECKBOX_ERROR)

    @allure.step('Клик на чекбокс соглашение на отправку сообщений')
    def selecting_ad_info_checkbox(self):
        self.click_element(self.locators.AD_INFO_CHECKBOX)

    @allure.step('Чекбокс соглашение на отправку сообщений выбран')
    def ad_info_checkbox_enabled(self):
        self.element_is_visible(self.locators.AD_INFO_CHECKBOX_ENABLED)

    @allure.step('Чекбокс соглашение на отправку сообщений не выбран')
    def ad_info_checkbox_disabled(self):
        self.element_is_not_visible(self.locators.AD_INFO_CHECKBOX_ENABLED)

    @allure.step('Выбор пола')
    def selection_gender(self, gender):
        if gender == 'female':
            self.selection_female_gender()
        elif gender == 'other':
            self.selection_other_gender()
        else:
            self.selection_male_gender()

    @allure.step('Выбор female пола')
    def selection_female_gender(self):
        self.click_element(self.locators.FEMALE_RADIO_INPUTS)

    @allure.step('Выбор other пола')
    def selection_other_gender(self):
        self.click_element(self.locators.OTHER_RADIO_INPUTS)

    @allure.step('Выбор male пола')
    def selection_male_gender(self):
        self.click_element(self.locators.MALE_RADIO_INPUTS)

    @allure.step('Вкладка Авторизации активна')
    def checking_active_log_in(self, language):
        assertion = Comparison()
        title_log_in = self.get_text(self.locators.ACTIVE_TAB)
        title_register = self.get_text(self.locators.REGISTRATION_TAB)

        data_modal = MODAL_LOCALES["login_modal"]["text"][language]
        assertion.equals(title_log_in, data_modal['title_log_in'])
        assertion.equals(title_register, data_modal['title_register'])

    @allure.step('Вкладка Регистрация активна')
    def checking_active_register(self, language):
        assertion = Comparison()
        title_register = self.get_text(self.locators.ACTIVE_TAB)
        title_log_in = self.get_text(self.locators.LOGIN_TAB)

        data_modal = MODAL_LOCALES["login_modal"]["text"][language]
        assertion.equals(title_log_in, data_modal['title_log_in'])
        assertion.equals(title_register, data_modal['title_register'])

    @allure.step('Переход по User agreement гиперссылка')
    def follow_hyperlink_user_agreement(self):
        self.click_element(self.locators.USER_AGREEMENT_HYPERLINK)

    @allure.step('Клик на вкладку Log in')
    def click_log_in_tab(self, language):
        self.click_element(self.locators.LOGIN_TAB)
        self.checking_active_log_in(language)

    @allure.step('Клик на вкладку Register')
    def click_register_tab(self, language):
        self.click_element(self.locators.REGISTRATION_TAB)
        self.checking_active_register(language)

    @allure.step('Переход по Privacy Policy гиперссылка')
    def follow_hyperlink_privacy_policy(self):
        self.click_element(self.locators.PRIVACY_POLICY_HYPERLINK)

    @allure.step('Переход по Contest rules гиперссылка')
    def follow_hyperlink_contest_rules(self):
        self.click_element(self.locators.CONTENT_RULES_HYPERLINK)

    @allure.step('Переход по гиперссылки')
    def follow_hyperlink(self, page, type_agreement, language):
        if type_agreement == 'user agreement':
            with page.expect_popup() as new_page_info:
                self.follow_hyperlink_user_agreement()
            page1 = new_page_info.value
            agreement_page = AgreementPage(page1)
            agreement_page.check_user_agreement_page(language)
            page1.close()
        elif type_agreement == 'privacy policy':
            with page.expect_popup() as new_page_info:
                self.follow_hyperlink_privacy_policy()
            page1 = new_page_info.value
            agreement_page = AgreementPage(page1)
            agreement_page.check_privacy_policy_page(language)
            page1.close()
        else:
            with page.expect_popup() as new_page_info:
                self.follow_hyperlink_contest_rules()
            page1 = new_page_info.value
            agreement_page = AgreementPage(page1)
            agreement_page.check_contest_rules_page(language)
            page1.close()

    @allure.step('Отображение иконки успеха поля Handle')
    def displaying_success_icon_handle_field(self):
        self.element_is_not_visible(self.locators.HANDLE_ERROR_ICON)
        self.element_is_visible(self.locators.HANDLE_SUCCESS_ICON)

    @allure.step('Отображение иконки провала поля Handle')
    def displaying_error_icon_handle_field(self):
        self.element_is_not_visible(self.locators.HANDLE_SUCCESS_ICON)
        self.element_is_visible(self.locators.HANDLE_ERROR_ICON)
        self.element_is_visible(self.locators.HANDLE_ERRORS)

    @allure.step('Отображение иконки успеха поля Name')
    def displaying_success_icon_name_field(self):
        self.element_is_not_visible(self.locators.NAME_ERROR_ICON)
        self.element_is_visible(self.locators.NAME_SUCCESS_ICON)

    @allure.step('Отображение иконки провала поля Name')
    def displaying_error_icon_name_field(self):
        self.element_is_not_visible(self.locators.NAME_SUCCESS_ICON)
        self.element_is_visible(self.locators.NAME_ERROR_ICON)
        self.element_is_visible(self.locators.NAME_ERRORS)

    @allure.step('Отображение иконки успеха поля Surname')
    def displaying_success_icon_surname_field(self):
        self.element_is_not_visible(self.locators.SURNAME_ERROR_ICON)
        self.element_is_visible(self.locators.SURNAME_SUCCESS_ICON)

    @allure.step('Отображение иконки провала поля Surname')
    def displaying_error_icon_surname_field(self):
        self.element_is_not_visible(self.locators.SURNAME_SUCCESS_ICON)
        self.element_is_visible(self.locators.SURNAME_ERROR_ICON)
        self.element_is_visible(self.locators.SURNAME_ERRORS)

    @allure.step('Отображение иконки успеха поля Date of birth')
    def displaying_success_icon_date_of_birth_field(self):
        self.element_is_not_visible(self.locators.DATA_OF_BIRTH_ERROR_ICON)
        self.element_is_visible(self.locators.DATA_OF_BIRTH_SUCCESS_ICON)

    @allure.step('Отображение иконки провала поля Date of birth')
    def displaying_error_icon_date_of_birth_field(self):
        self.element_is_not_visible(self.locators.DATA_OF_BIRTH_SUCCESS_ICON)
        self.element_is_visible(self.locators.DATA_OF_BIRTH_ERROR_ICON)
        self.element_is_visible(self.locators.DATA_OF_BIRTH_ERRORS)

    @allure.step('Отображение иконки успеха поля Email')
    def displaying_success_icon_email_field(self):
        self.element_is_not_visible(self.locators.EMAIL_ERROR_ICON)
        self.element_is_visible(self.locators.EMAIL_SUCCESS_ICON)

    @allure.step('Отображение иконки провала поля Email')
    def displaying_error_icon_email_field(self):
        self.element_is_not_visible(self.locators.EMAIL_SUCCESS_ICON)
        self.element_is_visible(self.locators.EMAIL_ERROR_ICON)
        self.element_is_visible(self.locators.EMAIL_ERRORS)

    @allure.step('Отображение иконки успеха поля Password')
    def displaying_success_icon_password_field(self):
        self.element_is_not_visible(self.locators.PASSWORD_ERROR_ICON)
        self.element_is_visible(self.locators.PASSWORD_SUCCESS_ICON)

    @allure.step('Отображение иконки провала поля Password')
    def displaying_error_icon_password_field(self):
        self.element_is_not_visible(self.locators.PASSWORD_SUCCESS_ICON)
        self.element_is_visible(self.locators.PASSWORD_ERROR_ICON)
        self.element_is_visible(self.locators.PASSWORD_ERRORS)

    @allure.step('Отображение иконки успеха поля Re-enter password')
    def displaying_success_icon_re_enter_password_field(self):
        self.element_is_not_visible(self.locators.RE_ENTER_PASSWORD_ERROR_ICON)
        self.element_is_visible(self.locators.RE_ENTER_PASSWORD_SUCCESS_ICON)

    @allure.step('Отображение иконки провала поля Re-enter password')
    def displaying_error_icon_re_enter_password_field(self):
        self.element_is_not_visible(
            self.locators.RE_ENTER_PASSWORD_SUCCESS_ICON)
        self.element_is_visible(self.locators.RE_ENTER_PASSWORD_ERROR_ICON)
        self.element_is_visible(self.locators.RE_ENTER_PASSWORD_ERRORS)

    @allure.step('Отображение ошибки поля Handle')
    def display_error_field_handle(self, language, type_error):
        error_field_handle = FIELD_ERRORS_LOCALES["error_field_handle"]
        self.displaying_error_icon_handle_field()
        assertion = Comparison()
        field_errors_text = error_field_handle[language][type_error]
        handle_errors = self.get_text(self.locators.HANDLE_ERRORS)
        assertion.equals(handle_errors, field_errors_text)

    @allure.step('Отображение ошибки поля Name')
    def display_error_field_name(self, language, type_error):
        error_field_name = FIELD_ERRORS_LOCALES["error_field_name"]
        self.displaying_error_icon_name_field()
        assertion = Comparison()
        field_errors_text = error_field_name[language][type_error]
        name_errors = self.get_text(self.locators.NAME_ERRORS)
        assertion.equals(name_errors, field_errors_text)

    @allure.step('Отображение ошибки поля Surname')
    def display_error_field_surname(self, language, type_error):
        error_field_surname = FIELD_ERRORS_LOCALES["error_field_surname"]
        self.displaying_error_icon_surname_field()
        assertion = Comparison()
        field_errors_text = error_field_surname[language][type_error]
        surname_errors = self.get_text(self.locators.SURNAME_ERRORS)
        assertion.equals(surname_errors, field_errors_text)

    @allure.step('Отображение ошибки поля Date of birth')
    def display_error_field_date_of_birth(self, language, type_error):
        error_date_of_birth = FIELD_ERRORS_LOCALES["error_field_date_of_birth"]
        self.displaying_error_icon_date_of_birth_field()
        assertion = Comparison()
        field_errors_text = error_date_of_birth[language][type_error]
        date_of_birth_errors = self.get_text(
            self.locators.DATA_OF_BIRTH_ERRORS)
        assertion.equals(date_of_birth_errors, field_errors_text)

    @allure.step('Отображение ошибки поля Email')
    def display_error_field_email(self, language, type_error):
        error_field_email = FIELD_ERRORS_LOCALES["error_field_email"]
        self.displaying_error_icon_email_field()
        assertion = Comparison()
        field_errors_text = error_field_email[language][type_error]
        email_errors = self.get_text(self.locators.EMAIL_ERRORS)
        assertion.equals(email_errors, field_errors_text)

    @allure.step('Отображение ошибки поля Password')
    def display_error_field_password(self, language, type_error):
        error_field_password = FIELD_ERRORS_LOCALES["error_field_password"]
        self.displaying_error_icon_password_field()
        assertion = Comparison()
        field_errors_text = error_field_password[language][type_error]
        password_errors = self.get_text(self.locators.PASSWORD_ERRORS)
        assertion.equals(password_errors, field_errors_text)

    @allure.step('Отображение ошибки поля Re-enter password')
    def display_error_field_re_enter_password(self, language, type_error):
        error_re_enter_password = FIELD_ERRORS_LOCALES[("error_field"
                                                       "_re_enter_password")]
        self.displaying_error_icon_re_enter_password_field()
        assertion = Comparison()
        field_errors_text = error_re_enter_password[language][type_error]
        re_enter_password_errors = self.get_text(
            self.locators.RE_ENTER_PASSWORD_ERRORS)
        assertion.equals(re_enter_password_errors, field_errors_text)

    @allure.step('Получение значения поля Handle')
    def getting_field_value_handle(self):
        return self.get_attribute(self.locators.HANDLE_INPUTS, 'value')

    @allure.step('Нажатие на label Handle')
    def click_label_handle(self):
        self.click_element(self.locators.HANDLE_LABEL)

    @allure.step('Проверка поле Handle имеет значение')
    def checking_handle_field_value(self, expected_value):
        assertion = Comparison()
        assertion.equals(self.getting_field_value_handle(), expected_value)

    @allure.step('Получение значения поля Name')
    def getting_field_value_name(self):
        return self.get_attribute(self.locators.NAME_INPUTS, 'value')

    @allure.step('Нажатие на label Name')
    def click_label_name(self):
        self.click_element(self.locators.NAME_LABEL)

    @allure.step('Проверка поле Name имеет значение')
    def checking_name_field_value(self, expected_value):
        assertion = Comparison()
        assertion.equals(self.getting_field_value_name(), expected_value)

    @allure.step('Получение значения поля Surname')
    def getting_field_value_surname(self):
        return self.get_attribute(
            self.locators.SURNAME_INPUTS, 'value')

    @allure.step('Нажатие на label Surname')
    def click_label_surname(self):
        self.click_element(self.locators.SURNAME_LABEL)

    @allure.step('Проверка поле Surname имеет значение')
    def checking_surname_field_value(self, expected_value):
        assertion = Comparison()
        assertion.equals(self.getting_field_value_surname(), expected_value)

    @allure.step('Получение значения поля Date of birth')
    def getting_field_value_date_of_birth(self):
        return self.get_attribute(
            self.locators.DATA_OF_BIRTH_INPUTS, 'value')

    @allure.step('Нажатие на label Date of birth')
    def click_label_date_of_birth(self):
        self.click_element(self.locators.DATA_OF_BIRTH_LABEL)

    @allure.step('Проверка поле Date of birth имеет значение')
    def checking_date_of_birth_field_value(self, expected_value):
        assertion = Comparison()
        assertion.equals(
            self.getting_field_value_date_of_birth(), expected_value)

    @allure.step('Получение значения поля Email')
    def getting_field_value_email(self):
        return self.get_attribute(self.locators.EMAIL_INPUTS, 'value')

    @allure.step('Нажатие на label Email')
    def click_label_email(self):
        self.click_element(self.locators.EMAIL_LABEL)

    @allure.step('Проверка поле Email имеет значение')
    def checking_email_field_value(self, expected_value):
        assertion = Comparison()
        assertion.equals(self.getting_field_value_email(), expected_value)

    @allure.step('Получение значения поля Password')
    def getting_field_value_password(self):
        return self.get_attribute(
            self.locators.PASSWORD_INPUTS, 'value')

    @allure.step('Нажатие на label Password')
    def click_label_password(self):
        self.click_element(self.locators.PASSWORD_LABEL)

    @allure.step('Проверка поле Password имеет значение')
    def checking_password_field_value(self, expected_value):
        assertion = Comparison()
        assertion.equals(self.getting_field_value_password(), expected_value)

    @allure.step('Получение значения поля Re-enter password')
    def getting_field_value_re_enter_password(self):
        return self.get_attribute(
            self.locators.RE_ENTER_PASSWORD_INPUTS, 'value')

    @allure.step('Нажатие на label Re-enter password')
    def click_label_re_enter_password(self):
        self.click_element(self.locators.RE_ENTER_PASSWORD_LABEL)

    @allure.step('Проверка поле Re-enter password имеет значение')
    def checking_re_enter_password_field_value(self, expected_value):
        assertion = Comparison()
        assertion.equals(
            self.getting_field_value_re_enter_password(), expected_value)

    @allure.step('Закрытие модального окна Регистрации и Авторизации')
    def closing_registration_authorization_modal(self):
        self.login_modal_open()
        self.click_element(self.locators.CLOSING_BUTTON)
        self.login_modal_close()

    @allure.step('Ошибка неверной почты или пароля при Авторизации')
    def invalid_email_password_error_authorization(self, language):
        error_log_in = FIELD_ERRORS_LOCALES["error_log_in"]
        assertion = Comparison()
        self.displayed_invalid_email_password_error()
        errors_text = error_log_in[language]["incorrect_login_password"]
        error = self.get_text(self.locators.LOGIN_ERRORS)
        assertion.equals(error, errors_text)

    @allure.step('Отображение ошибка неверной почты или пароля')
    def displayed_invalid_email_password_error(self):
        self.element_is_visible(self.locators.LOGIN_ERRORS)
