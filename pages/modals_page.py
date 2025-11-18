import allure

from asserts.comparison import Comparison
from data.data_test import current_date
from locales.data_locales import upload_errors_locales, upload_modal_locales
from locators.modal_locators import (
    DeleteProfileModalWindowLocators,
    InformationModalWindowLocators,
    ModalLocatorsCookieLocators,
    PrizeSubmissionFormModalWindowLocators,
    RecoverPasswordModalWindowLocators,
    RemoteProfileModalWindowLocators,
    ResetPasswordModalWindowLocators,
    ToastifyLocators,
)
from pages.base_page import BasePage

MODAL_LOCALES = upload_modal_locales()
FIELD_ERRORS_LOCALES = upload_errors_locales()


class ModalCookie(BasePage):
    locators = ModalLocatorsCookieLocators()

    @allure.step('Проверка, модальное окно cookie открыто')
    def cookie_modal_open(self):
        self.element_is_visible(self.locators.COOKIE_MODAL)

    @allure.step('Проверка, модальное окно cookie закрыто')
    def cookie_modal_is_closed(self):
        self.element_is_not_visible(self.locators.COOKIE_MODAL)

    @allure.step('Получение текстов модального окна cookie')
    def cookie_modal(self):
        cookie_text = self.get_text(self.locators.TEXT_MODAL_COOKIE)
        button_continue = self.get_text(self.locators.BUTTON_CONTINUE)
        button_learn_more = self.get_text(self.locators.BUTTON_LEARN_MORE)
        return cookie_text, button_continue, button_learn_more

    @allure.step('Проверка модального окне cookie')
    def checking_the_cookie_modal(self, language):
        data_modal = MODAL_LOCALES["cookie_modal"]["text"][language]
        data_expected = data_modal['text'], data_modal['button_continue'], \
            data_modal['button_learn_more']
        assertion = Comparison()
        self.cookie_modal_open()
        self.element_is_visible(self.locators.TEXT_MODAL_COOKIE)
        self.element_is_visible(self.locators.BUTTON_LEARN_MORE)
        self.element_is_visible(self.locators.BUTTON_CONTINUE)
        self.element_is_visible(self.locators.BUTTON_CLOSE)
        data_actual = self.cookie_modal()
        assertion.equals_array(data_actual, data_expected)

    @allure.step('Клик на кнопку Принять')
    def click_on_accept_button_cookie_modal(self):
        self.click_element(self.locators.BUTTON_CONTINUE)

    @allure.step('Закрыть модальное окно cookie')
    def closing_cookie_modal(self):
        self.cookie_modal_open()
        self.click_on_accept_button_cookie_modal()
        self.cookie_modal_is_closed()

    @allure.step('Клик на кнопку Узнать большее')
    def click_the_button_to_learn_more(self):
        self.click_element(self.locators.BUTTON_LEARN_MORE)

    @allure.step('Клик на Privacy Policy гиперссылка')
    def click_hyperlink_privacy_policy(self):
        self.click_element(self.locators.HYPERLINK)

    @allure.step('Клик на кнопку "X"')
    def click_button_close_cookie_modal(self):
        self.click_element(self.locators.BUTTON_CLOSE)


class PasswordRecoveryModalWindow(BasePage):
    locators_recover_password_modals = RecoverPasswordModalWindowLocators()
    locators_information_modals = InformationModalWindowLocators()

    @allure.step('Модальное окно "Recover password" открыто')
    def recover_password_modal_window_open(self):
        self.element_is_visible(
            self.locators_recover_password_modals
            .RECOVER_PASSWORD_MODAL_WINDOW)

    @allure.step('Модальное окно "Recover password" закрыто')
    def recover_password_modal_window_closed(self):
        self.element_is_not_visible(
            self.locators_recover_password_modals
            .RECOVER_PASSWORD_MODAL_WINDOW)

    @allure.step('Проверка модального окна "Recover password"')
    def checking_recover_password_modal_window(self, language):
        assertion = Comparison()
        data = MODAL_LOCALES['recover_password_modal_window'][language]

        title = self.get_text(
            self.locators_recover_password_modals.RECOVER_PASSWORD_TITLE)
        placeholder_email = self.get_attribute(
            self.locators_recover_password_modals.EMAIL_INPUT,
            'placeholder')
        label_email = self.get_text(
            self.locators_recover_password_modals.EMAIL_LABEL)
        recover_button_text = self.get_text(
            self.locators_recover_password_modals.RECOVER_BUTTON)

        assertion.equals(title, data['title'])
        assertion.equals(placeholder_email, data['placeholder_email'])
        assertion.equals(label_email, data['label_email'])
        assertion.equals(recover_button_text, data['button'])

        self.element_is_visible(
            self.locators_recover_password_modals.CLOSING_BUTTON)

    @allure.step('Нажатие на кнопку "Recover" на модальном окне '
                 '"Recover password"')
    def click_recover_button(self):
        self.click_element(
            self.locators_recover_password_modals.RECOVER_BUTTON)

    @allure.step('Проверка кнопка "Recover" не активна, отображается Загрузка')
    def loading_recover_button(self):
        self.element_is_visible(
            self.locators_recover_password_modals.RECOVER_BUTTON_LOADING)

    @allure.step('Кнопка "Recover" не активна')
    def recover_button_to_be_disabled(self):
        self.element_to_be_disabled(
            self.locators_recover_password_modals.RECOVER_BUTTON)

    @allure.step('Кнопка "Recover" активна')
    def recover_button_not_to_be_disabled(self):
        self.element_not_to_be_disabled(
            self.locators_recover_password_modals.RECOVER_BUTTON)

    @allure.step('Закрытие модального окна "Recover password" через "X"')
    def close_recover_password_modal_window(self):
        self.click_element(
            self.locators_recover_password_modals.CLOSING_BUTTON)
        self.element_is_not_visible(
            self.locators_recover_password_modals
            .RECOVER_PASSWORD_MODAL_WINDOW)

    @allure.step('Заполняем поле Email')
    def email_entry(self, email):
        self.clear_email()
        self.element_fill(
            self.locators_recover_password_modals.EMAIL_INPUT, email)

    @allure.step('Поле Email не активно')
    def email_field_is_not_active(self):
        self.element_to_be_disabled(
            self.locators_recover_password_modals.EMAIL_INPUT)

    @allure.step('Стереть значение из поля Email')
    def clear_email(self):
        self.element_clear(self.locators_recover_password_modals.EMAIL_INPUT)

    @allure.step('Ошибка поля Email не отображается')
    def not_display_error_email_field(self):
        self.element_is_not_visible(
            self.locators_recover_password_modals.EMAIL_ERROR_ICON)
        self.element_is_not_visible(
            self.locators_recover_password_modals.EMAIL_ERROR)

    @allure.step('Отображение иконки провала поля Email')
    def displaying_error_icon_email_field(self):
        self.element_is_visible(
            self.locators_recover_password_modals.EMAIL_ERROR_ICON)

    @allure.step('Отображение ошибки поля Email')
    def display_error_field_email(self, language, type_error):
        error_field_email = FIELD_ERRORS_LOCALES["error_field_email"]
        self.displaying_error_icon_email_field()
        assertion = Comparison()
        field_errors_text = error_field_email[language][type_error]
        name_errors = self.get_text(
            self.locators_recover_password_modals.EMAIL_ERROR)
        assertion.equals(name_errors, field_errors_text)

    @allure.step('Модальное окно "Recover password success" открыто')
    def recover_password_success_modal_window_open(self):
        self.element_is_visible(self.locators_information_modals.MODAL_WINDOW)

    @allure.step('Проверка модального окна "Recover password success"')
    def checking_recover_password_success_modal_window(self, language):
        assertion = Comparison()
        data = MODAL_LOCALES['recover_password_success_modal_window'][language]

        title = self.get_text(self.locators_information_modals.TITLE)
        description = self.get_text(
            self.locators_information_modals.DESCRIPTION)

        assertion.equals(title, data['title'])
        assertion.equals(description, data['description'])

        self.element_is_visible(
            self.locators_information_modals.CLOSING_BUTTON)

    @allure.step('Закрытие модального окна "Recover password success" '
                 'через "X"')
    def close_recover_password_success_modal_window(self):
        self.click_element(self.locators_information_modals.CLOSING_BUTTON)
        self.element_is_not_visible(
            self.locators_information_modals.MODAL_WINDOW)


class DeleteProfileModalWindow(BasePage):
    locators_delete_modals = DeleteProfileModalWindowLocators()

    @allure.step('Модальное окно "Delete Profile" открыто')
    def delete_profile_modal_window_open(self):
        self.element_is_visible(
            self.locators_delete_modals.DELETE_PROFILE_MODAL_WINDOW)

    @allure.step('Модальное окно "Delete Profile" закрыто')
    def delete_profile_modal_window_close(self):
        self.element_is_not_visible(
            self.locators_delete_modals.DELETE_PROFILE_MODAL_WINDOW)

    @allure.step('Проверка модального окна "Delete Profile"')
    def checking_delete_profile_modal_window(self, language):
        assertion = Comparison()
        data = MODAL_LOCALES['delete_profile_modal_window'][language]

        title = self.get_text(self.locators_delete_modals.DELETE_PROFILE_TITLE)
        description = self.get_text(
            self.locators_delete_modals.DELETE_PROFILE_DESCRIPTION)
        placeholder_password = self.get_attribute(
            self.locators_delete_modals.PASSWORD_INPUT, 'placeholder')
        label_password = self.get_text(
            self.locators_delete_modals.PASSWORD_LABEL)
        delete_button_text = self.get_text(
            self.locators_delete_modals.DELETE_BUTTON)
        cancel_button_text = self.get_text(
            self.locators_delete_modals.CANCEL_BUTTON)
        restore_password_button_text = self.get_text(
            self.locators_delete_modals.RESTORE_PASSWORD_BUTTON)

        assertion.equals(title, data['title'])
        assertion.equals(description, data['description'])
        assertion.equals(placeholder_password, data['placeholder_password'])
        assertion.equals(label_password, data['label_password'])
        assertion.equals(delete_button_text, data['delete_button'])
        assertion.equals(cancel_button_text, data['cancel_button'])
        assertion.equals(
            restore_password_button_text, data['restore_password_button'])

        self.element_is_visible(self.locators_delete_modals.SHOW_PASSWORD_ICON)
        self.element_is_visible(self.locators_delete_modals.TRASH_ICON)
        self.element_is_visible(self.locators_delete_modals.CLOSING_BUTTON)

    @allure.step('Нажатие на кнопку "Delete" на модальном окне '
                 '"Delete Profile"')
    def click_button_delete_modal_window(self):
        self.click_element(self.locators_delete_modals.DELETE_BUTTON)

    @allure.step('Проверка кнопка "Delete" не активна, отображается Загрузка')
    def delete_button_loading_modal_window(self):
        self.element_is_visible(
            self.locators_delete_modals.DELETE_BUTTON_LOADING)

    @allure.step('Закрытие модального окна "Delete Profile" через "X"')
    def close_delete_profile_modal_window(self):
        self.click_element(self.locators_delete_modals.CLOSING_BUTTON)
        self.element_is_not_visible(
            self.locators_delete_modals.DELETE_PROFILE_MODAL_WINDOW)

    @allure.step('Закрытие модального окна "Delete Profile" через кнопку '
                 '"Cancel"')
    def cancel_delete_profile_modal_window(self):
        self.click_element(self.locators_delete_modals.CANCEL_BUTTON)
        self.element_is_not_visible(
            self.locators_delete_modals.DELETE_PROFILE_MODAL_WINDOW)

    @allure.step('Заполняем поле Password')
    def password_entry(self, password):
        self.clear_password()
        self.element_fill(self.locators_delete_modals.PASSWORD_INPUT, password)

    @allure.step('Стереть значение из поля Password')
    def clear_password(self):
        self.element_clear(self.locators_delete_modals.PASSWORD_INPUT)

    @allure.step('Отображение иконки провала поля Password')
    def displaying_error_icon_password_field(self):
        self.element_is_visible(
            self.locators_delete_modals.PASSWORD_ERROR_ICON)

    @allure.step('Иконка провала поля Password не отображается')
    def not_displaying_error_icon_password_field(self):
        self.element_is_not_visible(
            self.locators_delete_modals.PASSWORD_ERROR_ICON)

    @allure.step('Ошибка поля Password не отображается')
    def not_display_error_field_password(self):
        self.not_displaying_error_icon_password_field()
        self.element_is_not_visible(self.locators_delete_modals.PASSWORD_ERROR)

    @allure.step('Отображение ошибки поля Password')
    def display_error_field_password(self, language, type_error):
        error_field_delete_password = FIELD_ERRORS_LOCALES[(
            "error_field_delete_profile_password")]
        self.displaying_error_icon_password_field()
        assertion = Comparison()
        field_errors_text = error_field_delete_password[language][type_error]
        name_errors = self.get_text(self.locators_delete_modals.PASSWORD_ERROR)
        assertion.equals(name_errors, field_errors_text)

    @allure.step('Клик на иконку скрытия-отображения пароля, поле Password')
    def click_show_hide_password(self):
        self.click_element(self.locators_delete_modals.SHOW_PASSWORD_ICON)

    @allure.step('Отображение пароля, поле Password')
    def shown_password(self):
        self.element_is_visible(
            self.locators_delete_modals.SHOW_PASSWORD_INPUT)

    @allure.step('Пароль скрыт, поле Password')
    def hide_password(self):
        self.element_is_visible(
            self.locators_delete_modals.HIDE_PASSWORD_INPUT)

    @allure.step('Клик на кнопку "Forgot your password?"')
    def click_restore_password_button_delete_profile_modal_window(self):
        self.click_element(self.locators_delete_modals.RESTORE_PASSWORD_BUTTON)


class EditPersonalInformationModalWindow(BasePage):
    locators_information_modals = InformationModalWindowLocators()

    @allure.step('Модальное окно "Edit personal information" открыто')
    def successful_edit_personal_information_modal_window_open(self):
        self.element_is_visible(self.locators_information_modals.MODAL_WINDOW)

    @allure.step('Модальное окно "Edit personal information" закрыто')
    def successful_edit_personal_information_modal_window_closed(self):
        self.element_is_not_visible(
            self.locators_information_modals.MODAL_WINDOW)

    @allure.step('Проверка модального окна "Edit personal information"')
    def checking_edit_personal_information_modal_window(self, language):
        assertion = Comparison()
        data = MODAL_LOCALES[(
            'edit_personal_information_modal_window')][language]

        title = self.get_text(self.locators_information_modals.TITLE)
        description = self.get_text(
            self.locators_information_modals.DESCRIPTION)
        button_text = self.get_text(self.locators_information_modals.OK_BUTTON)

        assertion.equals(title, data['title'])
        assertion.equals(description, data['description'])
        assertion.equals(button_text, data['ok_button'])

        self.element_is_visible(
            self.locators_information_modals.CLOSING_BUTTON)
        self.element_is_visible(
            self.locators_information_modals.SUCCESSFUL_ICON)

    @allure.step('Нажатие на кнопку "Ok" на модальном окне "Edit personal '
                 'information"')
    def pressing_button_ok_edit_personal_information_modal_window(self):
        self.click_element(self.locators_information_modals.OK_BUTTON)
        self.element_is_not_visible(
            self.locators_information_modals.MODAL_WINDOW)

    @allure.step('Закрытие модального окна "Edit personal information" через '
                 '"X"')
    def close_edit_personal_information_modal_window(self):
        self.click_element(self.locators_information_modals.CLOSING_BUTTON)
        self.element_is_not_visible(
            self.locators_information_modals.MODAL_WINDOW)


class ResetPasswordModalWindow(BasePage):
    locators_password_modals = ResetPasswordModalWindowLocators()

    @allure.step('Модальное окно "Reset password" открыто')
    def reset_password_modal_window_open(self):
        self.element_is_visible(
            self.locators_password_modals.RESET_PASSWORD_MODAL_WINDOW)

    @allure.step('Модальное окно "Reset password" закрыто')
    def reset_password_modal_window_closed(self):
        self.element_is_not_visible(
            self.locators_password_modals.RESET_PASSWORD_MODAL_WINDOW)

    @allure.step('Проверка модального окна "Reset password"')
    def checking_reset_password_modal_window(self, language):
        assertion = Comparison()
        data = MODAL_LOCALES['reset_password_modal_window'][language]

        title = self.get_text(
            self.locators_password_modals.RESET_PASSWORD_TITLE)
        placeholder_old_password = self.get_attribute(
            self.locators_password_modals.OLD_PASSWORD_INPUT,
            'placeholder')
        placeholder_new_password = self.get_attribute(
            self.locators_password_modals.NEW_PASSWORD_INPUT,
            'placeholder')
        placeholder_new_re_password = self.get_attribute(
            self.locators_password_modals.RE_ENTER_NEW_PASSWORD_INPUT,
            'placeholder')
        label_old_password = self.get_text(
            self.locators_password_modals.OLD_PASSWORD_LABEL)
        label_new_password = self.get_text(
            self.locators_password_modals.NEW_PASSWORD_LABEL)
        label_new_re_password = self.get_text(
            self.locators_password_modals.RE_ENTER_NEW_PASSWORD_LABEL)
        reset_password_button_text = self.get_text(
            self.locators_password_modals.RESET_PASSWORD_BUTTON)

        assertion.equals(title, data['title'])
        assertion.equals(
            placeholder_old_password, data['old_password_placeholder'])
        assertion.equals(
            placeholder_new_password, data['new_password_placeholder'])
        assertion.equals(
            placeholder_new_re_password, data['re_enter_password_placeholder'])
        assertion.equals(label_old_password, data['old_password_label'])
        assertion.equals(label_new_password, data['new_password_label'])
        assertion.equals(
            label_new_re_password, data['re_enter_password_label'])
        assertion.equals(
            reset_password_button_text, data['reset_password_button'])

        self.element_is_visible(
            self.locators_password_modals.SHOW_OLD_PASSWORD_ICON)
        self.element_is_visible(
            self.locators_password_modals.SHOW_NEW_PASSWORD_ICON)
        self.element_is_visible(
            self.locators_password_modals.SHOW_RE_ENTER_NEW_PASSWORD_ICON)
        self.element_is_visible(self.locators_password_modals.CLOSING_BUTTON)

    @allure.step('Нажатие на кнопку "Reset password" на модальном окне '
                 '"Reset password"')
    def click_reset_password_button_modal_window(self):
        self.click_element(self.locators_password_modals.RESET_PASSWORD_BUTTON)

    @allure.step('Кнопка "Reset password" заблокирована')
    def button_reset_password_disable_modal_window(self):
        self.element_to_be_disabled(
            self.locators_password_modals.RESET_PASSWORD_BUTTON)

    @allure.step('Кнопка "Reset password" активна')
    def button_reset_password_not_disable_modal_window(self):
        self.element_not_to_be_disabled(
            self.locators_password_modals.RESET_PASSWORD_BUTTON)

    @allure.step('Проверка кнопка "Reset password" не активна, '
                 'отображается Загрузка')
    def reset_password_button_loading_modal_window(self):
        self.element_is_visible(
            self.locators_password_modals.RESET_PASSWORD_BUTTON_LOADING)

    @allure.step('Закрытие модального окна "Reset password" через "X"')
    def close_reset_password_modal_window(self):
        self.click_element(self.locators_password_modals.CLOSING_BUTTON)
        self.element_is_not_visible(
            self.locators_password_modals.RESET_PASSWORD_MODAL_WINDOW)

    @allure.step('Заполняем поле Old password')
    def old_password_entry(self, old_password):
        self.clear_old_password()
        self.element_fill(
            self.locators_password_modals.OLD_PASSWORD_INPUT, old_password)

    @allure.step('Заполняем поле New password')
    def new_password_entry(self, new_password):
        self.clear_new_password()
        self.element_fill(
            self.locators_password_modals.NEW_PASSWORD_INPUT, new_password)

    @allure.step('Заполняем поле New re_password')
    def new_re_password_entry(self, new_re_password):
        self.clear_new_re_password()
        self.element_fill(
            self.locators_password_modals.RE_ENTER_NEW_PASSWORD_INPUT,
            new_re_password)

    @allure.step('Стереть значение из поля Old password')
    def clear_old_password(self):
        self.element_clear(self.locators_password_modals.OLD_PASSWORD_INPUT)

    @allure.step('Стереть значение из поля New password')
    def clear_new_password(self):
        self.element_clear(self.locators_password_modals.NEW_PASSWORD_INPUT)

    @allure.step('Стереть значение из поля New re_password')
    def clear_new_re_password(self):
        self.element_clear(
            self.locators_password_modals.RE_ENTER_NEW_PASSWORD_INPUT)

    @allure.step('Получение значения поля Old password')
    def getting_field_value_old_password(self):
        return self.get_attribute(
            self.locators_password_modals.OLD_PASSWORD_INPUT, 'value')

    @allure.step('Нажатие на label Old password')
    def click_label_old_password(self):
        self.click_element(self.locators_password_modals.OLD_PASSWORD_LABEL)

    @allure.step('Проверка поле Old password имеет значение')
    def checking_old_password_field_value(self, expected_value):
        assertion = Comparison()
        assertion.equals(
            self.getting_field_value_old_password(), expected_value)

    @allure.step('Получение значения поля New password')
    def getting_field_value_new_password(self):
        return self.get_attribute(
            self.locators_password_modals.NEW_PASSWORD_INPUT, 'value')

    @allure.step('Нажатие на label New password')
    def click_label_new_password(self):
        self.click_element(self.locators_password_modals.NEW_PASSWORD_LABEL)

    @allure.step('Проверка поле New password имеет значение')
    def checking_new_password_field_value(self, expected_value):
        assertion = Comparison()
        assertion.equals(
            self.getting_field_value_new_password(), expected_value)

    @allure.step('Получение значения поля New re-enter password')
    def getting_field_value_new_re_enter_password(self):
        return self.get_attribute(
            self.locators_password_modals.RE_ENTER_NEW_PASSWORD_INPUT,
            'value')

    @allure.step('Нажатие на label New re-enter password')
    def click_label_new_re_enter_password(self):
        self.click_element(
            self.locators_password_modals.RE_ENTER_PASSWORD_LABEL)

    @allure.step('Проверка поле New re-enter password имеет значение')
    def checking_new_re_enter_password_field_value(self, expected_value):
        assertion = Comparison()
        assertion.equals(
            self.getting_field_value_new_re_enter_password(), expected_value)

    @allure.step('Отображение иконки провала поля Old password')
    def displaying_error_icon_old_password_field(self):
        self.element_is_visible(
            self.locators_password_modals.OLD_PASSWORD_ERROR_ICON)

    @allure.step('Иконка провала поля Old password не отображается')
    def not_displaying_error_icon_old_password_field(self):
        self.element_is_not_visible(
            self.locators_password_modals.OLD_PASSWORD_ERROR_ICON)

    @allure.step('Отображение ошибки поля Old password')
    def display_error_field_old_password(self, language, type_error):
        self.displaying_error_icon_old_password_field()
        assertion = Comparison()
        field_errors_text = FIELD_ERRORS_LOCALES[(
            "error_field_old_password")][language][type_error]
        name_errors = self.get_text(
            self.locators_password_modals.OLD_PASSWORD_ERROR)
        assertion.equals(name_errors, field_errors_text)

    @allure.step('Ошибка поля Old password не отображается')
    def not_display_error_field_old_password(self):
        self.not_displaying_error_icon_old_password_field()
        self.element_is_not_visible(
            self.locators_password_modals.OLD_PASSWORD_ERROR)

    @allure.step('Отображение иконки провала поля New password')
    def displaying_error_icon_new_password_field(self):
        self.element_is_visible(
            self.locators_password_modals.NEW_PASSWORD_ERROR_ICON)

    @allure.step('Иконка провала поля New password не отображается')
    def not_displaying_error_icon_new_password_field(self):
        self.element_is_not_visible(
            self.locators_password_modals.NEW_PASSWORD_ERROR_ICON)

    @allure.step('Отображение ошибки поля New password')
    def display_error_field_new_password(self, language, type_error):
        self.displaying_error_icon_new_password_field()
        assertion = Comparison()
        field_errors_text = FIELD_ERRORS_LOCALES[(
            "error_field_password")][language][type_error]
        name_errors = self.get_text(
            self.locators_password_modals.NEW_PASSWORD_ERROR)
        assertion.equals(name_errors, field_errors_text)

    @allure.step('Ошибка поля New password не отображается')
    def not_display_error_field_new_password(self):
        self.not_displaying_error_icon_new_password_field()
        self.element_is_not_visible(
            self.locators_password_modals.NEW_PASSWORD_ERROR)

    @allure.step('Отображение иконки провала поля New re enter password')
    def displaying_error_icon_new_re_enter_password_field(self):
        self.element_is_visible(
            self.locators_password_modals.RE_ENTER_NEW_PASSWORD_ERROR)

    @allure.step('Иконка провала поля New re enter password не отображается')
    def not_displaying_error_icon_new_re_enter_password_field(self):
        self.element_is_not_visible(
            self.locators_password_modals.RE_ENTER_NEW_PASSWORD_ERROR)

    @allure.step('Отображение ошибки поля New re enter password')
    def display_error_field_new_re_enter_password(self, language, type_error):
        self.displaying_error_icon_new_re_enter_password_field()
        assertion = Comparison()
        field_errors_text = FIELD_ERRORS_LOCALES[(
            "error_field_re_enter_password")][language][type_error]
        name_errors = self.get_text(
            self.locators_password_modals.RE_ENTER_NEW_PASSWORD_ERROR)
        assertion.equals(name_errors, field_errors_text)

    @allure.step('Ошибка поля New re enter password не отображается')
    def not_display_error_field_new_re_enter_password(self):
        self.not_displaying_error_icon_new_re_enter_password_field()
        self.element_is_not_visible(
            self.locators_password_modals.RE_ENTER_NEW_PASSWORD_ERROR)

    @allure.step('Клик на иконку скрытия-отображения пароля, поле '
                 'Old password')
    def click_show_hide_old_password(self):
        self.click_element(
            self.locators_password_modals.SHOW_OLD_PASSWORD_ICON)

    @allure.step('Клик на иконку скрытия-отображения пароля, '
                 'поле New password')
    def click_show_hide_new_password(self):
        self.click_element(
            self.locators_password_modals.SHOW_NEW_PASSWORD_ICON)

    @allure.step('Клик на иконку скрытия-отображения пароля, поле '
                 'New re enter password')
    def click_show_hide_new_re_enter_password(self):
        self.click_element(
            self.locators_password_modals.SHOW_RE_ENTER_NEW_PASSWORD_ICON)

    @allure.step('Отображение пароля, поле Old password')
    def shown_old_password(self):
        self.element_is_visible(
            self.locators_password_modals.SHOW_OLD_PASSWORD_INPUT)

    @allure.step('Отображение пароля, поле New password')
    def shown_new_password(self):
        self.element_is_visible(
            self.locators_password_modals.SHOW_NEW_PASSWORD_INPUT)

    @allure.step('Отображение пароля, поле New re enter password')
    def shown_new_re_enter_password(self):
        self.element_is_visible(
            self.locators_password_modals.SHOW_RE_ENTER_NEW_PASSWORD_INPUT)

    @allure.step('Пароль скрыт, поле Old password')
    def hide_old_password(self):
        self.element_is_visible(
            self.locators_password_modals.HIDE_OLD_PASSWORD_INPUT)

    @allure.step('Пароль скрыт, поле New password')
    def hide_new_password(self):
        self.element_is_visible(
            self.locators_password_modals.HIDE_NEW_PASSWORD_INPUT)

    @allure.step('Пароль скрыт, поле New re enter password')
    def hide_new_re_enter_password(self):
        self.element_is_visible(
            self.locators_password_modals.HIDE_RE_ENTER_NEW_PASSWORD_INPUT)


class PasswordChangedModalWindow(BasePage):
    locators_information_modals = InformationModalWindowLocators()

    @allure.step('Модальное окно "PASSWORD CHANGED" открыто')
    def password_changed_modal_window_open(self):
        self.element_is_visible(self.locators_information_modals.MODAL_WINDOW)

    @allure.step('Проверка модального окна "PASSWORD CHANGED"')
    def checking_password_changed_modal_window(self, language):
        assertion = Comparison()
        data = MODAL_LOCALES['password_changed_modal_window'][language]

        title = self.get_text(self.locators_information_modals.TITLE)
        description = self.get_text(
            self.locators_information_modals.DESCRIPTION)
        button_text = self.get_text(self.locators_information_modals.OK_BUTTON)

        assertion.equals(title, data['title'])
        assertion.equals(description, data['description'])
        assertion.equals(button_text, data['ok_button'])

        self.element_is_visible(
            self.locators_information_modals.CLOSING_BUTTON)
        self.element_is_visible(
            self.locators_information_modals.SUCCESSFUL_ICON)

    @allure.step('Нажатие на кнопку "Ok" на модальном окне "PASSWORD CHANGED"')
    def pressing_button_ok_password_changed_modal_window(self):
        self.click_element(self.locators_information_modals.OK_BUTTON)
        self.element_is_not_visible(
            self.locators_information_modals.MODAL_WINDOW)

    @allure.step('Закрытие модального окна "PASSWORD CHANGED" через "X"')
    def close_password_changed_modal_window(self):
        self.click_element(self.locators_information_modals.CLOSING_BUTTON)
        self.element_is_not_visible(
            self.locators_information_modals.MODAL_WINDOW)


class RemoteProfileModalWindow(BasePage):
    remote_profile_modals_locators = RemoteProfileModalWindowLocators()
    locators_information_modals = InformationModalWindowLocators()

    @allure.step('Модальное окно "Remote Profile" открыто')
    def remote_profile_modal_window_open(self):
        self.element_is_visible(
            self.remote_profile_modals_locators.REMOTE_PROFILE_MODAL_WINDOW)

    @allure.step('Модальное окно "Remote Profile" закрыто')
    def remote_profile_modal_window_close(self):
        self.element_is_not_visible(
            self.remote_profile_modals_locators.REMOTE_PROFILE_MODAL_WINDOW)

    @allure.step('Проверка модального окна "Remote Profile"')
    def checking_remote_profile_modal_window(self, language):
        assertion = Comparison()
        data = MODAL_LOCALES['remote_profile_modal_window'][language]

        title = self.get_text(
            self.remote_profile_modals_locators.REMOTE_PROFILE_TITLE)
        description = self.get_text(
            self.remote_profile_modals_locators.REMOTE_PROFILE_DESCRIPTION)
        text = self.get_text(
            self.remote_profile_modals_locators.REMOTE_PROFILE_TEXT)
        days = self.get_text(
            self.remote_profile_modals_locators.DAYS_UNTIL_DELETION)
        button_text = self.get_text(
            self.remote_profile_modals_locators.RESTORE_MY_PROFILE_BUTTON)

        expected_text = (data['text_before_date'] + ' ' + current_date()
                         + '. ' + data['text_after_date'])

        assertion.equals(title, data['title'])
        assertion.equals(description, data['description'])
        assertion.equals(text, expected_text)
        assertion.equals(
            days, data['days_before_deletion'] + ' ' + data['days'])
        assertion.equals(button_text, data['restore_button'])

        self.element_is_visible(self.remote_profile_modals_locators.TRASH_ICON)
        self.element_is_visible(
            self.remote_profile_modals_locators.CLOSING_BUTTON)

    @allure.step('Нажатие на кнопку "Restore my profile"')
    def click_button_restore_my_profile_modal_window(self):
        self.click_element(
            self.remote_profile_modals_locators.RESTORE_MY_PROFILE_BUTTON)

    @allure.step('Проверка кнопка "Restore my profile" не активна, '
                 'отображается Загрузка')
    def restore_my_profile_button_loading_modal_window(self):
        self.element_is_visible(
            self.remote_profile_modals_locators
            .RESTORE_MY_PROFILE_BUTTON_LOADING)

    @allure.step('Закрытие модального окна "Remote Profile" через "X"')
    def close_remote_profile_modal_window(self):
        self.click_element(self.remote_profile_modals_locators.CLOSING_BUTTON)
        self.remote_profile_modal_window_close()

    @allure.step('Модальное окно "Restore profile" открыто')
    def restore_profile_modal_window_open(self):
        self.element_is_visible(self.locators_information_modals.MODAL_WINDOW)

    @allure.step('Модальное окно "Restore profile" закрыто')
    def restore_profile_modal_window_close(self):
        self.element_is_not_visible(
            self.locators_information_modals.MODAL_WINDOW)

    @allure.step('Проверка модального окна "Restore profile"')
    def checking_restore_profile_modal_window(self, language, nickname=''):
        assertion = Comparison()
        data = MODAL_LOCALES['restored_profile_modal_window'][language]

        title = self.get_text(self.locators_information_modals.TITLE)
        description = self.get_text(
            self.locators_information_modals.DESCRIPTION)
        button_text = self.get_text(self.locators_information_modals.OK_BUTTON)

        assertion.equals(title, data['title'])
        assertion.equals(
            description,
            data['description'].replace('user_nickname', nickname))
        assertion.equals(button_text, data['button'])

        self.element_is_visible(
            self.locators_information_modals.CLOSING_BUTTON)
        self.element_is_visible(
            self.locators_information_modals.SUCCESSFUL_ICON)

    @allure.step('Нажатие на кнопку "Sign in" на модальном окне '
                 '"Restore profile"')
    def pressing_button_sign_in_restore_profile_modal_window(self):
        self.click_element(self.locators_information_modals.OK_BUTTON)
        self.element_is_not_visible(
            self.locators_information_modals.MODAL_WINDOW)

    @allure.step('Закрытие модального окна "Restore profile" через "X"')
    def close_restore_profile_modal_window(self):
        self.click_element(self.locators_information_modals.CLOSING_BUTTON)
        self.element_is_not_visible(
            self.locators_information_modals.MODAL_WINDOW)


class NewPasswordModalWindow(BasePage):
    locators_password_modals = ResetPasswordModalWindowLocators()

    @allure.step('Модальное окно "New password" открыто')
    def new_password_modal_window_open(self):
        self.element_is_visible(
            self.locators_password_modals.RESET_PASSWORD_MODAL_WINDOW)

    @allure.step('Модальное окно "New password" закрыто')
    def new_password_modal_window_closed(self):
        self.element_is_not_visible(
            self.locators_password_modals.RESET_PASSWORD_MODAL_WINDOW)

    @allure.step('Проверка модального окна "New password"')
    def checking_new_password_modal_window(self, language):
        assertion = Comparison()
        data = MODAL_LOCALES['reset_password_modal_window'][language]

        title = self.get_text(
            self.locators_password_modals.RESET_PASSWORD_TITLE)
        placeholder_new_password = self.get_attribute(
            self.locators_password_modals.NEW_PASSWORD_INPUT,
            'placeholder')
        placeholder_re_password = self.get_attribute(
            self.locators_password_modals.RE_ENTER_PASSWORD_INPUT,
            'placeholder')
        label_new_password = self.get_text(
            self.locators_password_modals.NEW_PASSWORD_LABEL)
        label_re_password = self.get_text(
            self.locators_password_modals.RE_ENTER_PASSWORD_LABEL)
        reset_password_button_text = self.get_text(
            self.locators_password_modals.RESET_PASSWORD_BUTTON)

        assertion.equals(title, data['title_new_password'])
        assertion.equals(
            placeholder_new_password, data['new_password_placeholder'])
        assertion.equals(
            placeholder_re_password, data['re_enter_password_placeholder'])
        assertion.equals(label_new_password, data['new_password_label'])
        assertion.equals(label_re_password, data['re_enter_password_label'])
        assertion.equals(
            reset_password_button_text, data['reset_password_button'])

        self.element_is_visible(
            self.locators_password_modals.SHOW_NEW_PASSWORD_ICON)
        self.element_is_visible(
            self.locators_password_modals.SHOW_RE_ENTER_PASSWORD_ICON)
        self.element_is_visible(self.locators_password_modals.CLOSING_BUTTON)

    @allure.step('Нажатие на кнопку "Reset password" на модальном окне '
                 '"New password"')
    def click_reset_password_button_modal_window(self):
        self.click_element(self.locators_password_modals.RESET_PASSWORD_BUTTON)

    @allure.step('Кнопка "Reset password" заблокирована')
    def button_reset_password_disable_modal_window(self):
        self.element_to_be_disabled(
            self.locators_password_modals.RESET_PASSWORD_BUTTON)

    @allure.step('Кнопка "Reset password" активна')
    def button_reset_password_not_disable_modal_window(self):
        self.element_not_to_be_disabled(
            self.locators_password_modals.RESET_PASSWORD_BUTTON)

    @allure.step('Проверка кнопка "Reset password" не активна, отображается '
                 'Загрузка')
    def reset_password_button_loading_modal_window(self):
        self.element_is_visible(
            self.locators_password_modals.RESET_PASSWORD_BUTTON_LOADING)

    @allure.step('Закрытие модального окна "New password" через "X"')
    def close_new_password_modal_window(self):
        self.click_element(self.locators_password_modals.CLOSING_BUTTON)
        self.element_is_not_visible(
            self.locators_password_modals.RESET_PASSWORD_MODAL_WINDOW)

    @allure.step('Заполняем поле New password')
    def new_password_entry(self, new_password):
        self.clear_new_password()
        self.element_fill(
            self.locators_password_modals.NEW_PASSWORD_INPUT, new_password)

    @allure.step('Заполняем поле Re_password')
    def new_re_password_entry(self, new_re_password):
        self.clear_re_password()
        self.element_fill(
            self.locators_password_modals.RE_ENTER_PASSWORD_INPUT,
            new_re_password)

    @allure.step('Стереть значение из поля New password')
    def clear_new_password(self):
        self.element_clear(self.locators_password_modals.NEW_PASSWORD_INPUT)

    @allure.step('Стереть значение из поля Re_password')
    def clear_re_password(self):
        self.element_clear(
            self.locators_password_modals.RE_ENTER_PASSWORD_INPUT)

    @allure.step('Поле New password не активно')
    def new_password_field_to_be_disabled(self):
        self.element_to_be_disabled(
            self.locators_password_modals.NEW_PASSWORD_INPUT)

    @allure.step('Поле Re_password не активно')
    def re_password_field_to_be_disabled(self):
        self.element_to_be_disabled(
            self.locators_password_modals.RE_ENTER_PASSWORD_INPUT)

    @allure.step('Получение значения поля New password')
    def getting_field_value_new_password(self):
        return self.get_attribute(
            self.locators_password_modals.NEW_PASSWORD_INPUT, 'value')

    @allure.step('Нажатие на label New password')
    def click_label_new_password(self):
        self.click_element(self.locators_password_modals.NEW_PASSWORD_LABEL)

    @allure.step('Проверка поле New password имеет значение')
    def checking_new_password_field_value(self, expected_value):
        assertion = Comparison()
        assertion.equals(
            self.getting_field_value_new_password(), expected_value)

    @allure.step('Получение значения поля Re-enter password')
    def getting_field_value_re_enter_password(self):
        return self.get_attribute(
            self.locators_password_modals.RE_ENTER_PASSWORD_INPUT,
            'value')

    @allure.step('Нажатие на label Re-enter password')
    def click_label_re_enter_password(self):
        self.click_element(
            self.locators_password_modals.RE_ENTER_PASSWORD_LABEL)

    @allure.step('Проверка поле Re-enter password имеет значение')
    def checking_re_enter_password_field_value(self, expected_value):
        assertion = Comparison()
        assertion.equals(
            self.getting_field_value_re_enter_password(), expected_value)

    @allure.step('Отображение иконки провала поля New password')
    def displaying_error_icon_new_password_field(self):
        self.element_is_visible(
            self.locators_password_modals.PASSWORD_ERROR_ICON)

    @allure.step('Иконка провала поля New password не отображается')
    def not_displaying_error_icon_new_password_field(self):
        self.element_is_not_visible(
            self.locators_password_modals.PASSWORD_ERROR_ICON)

    @allure.step('Отображение ошибки поля New password')
    def display_error_field_new_password(self, language, type_error):
        self.displaying_error_icon_new_password_field()
        assertion = Comparison()
        field_errors_text = FIELD_ERRORS_LOCALES[(
            "error_field_password")][language][type_error]
        name_errors = self.get_text(
            self.locators_password_modals.NEW_PASSWORD_ERROR)
        assertion.equals(name_errors, field_errors_text)

    @allure.step('Ошибка поля New password не отображается')
    def not_display_error_field_new_password(self):
        self.not_displaying_error_icon_new_password_field()
        self.element_is_not_visible(
            self.locators_password_modals.NEW_PASSWORD_ERROR)

    @allure.step('Отображение иконки провала поля Re enter password')
    def displaying_error_icon_re_enter_password_field(self):
        self.element_is_visible(
            self.locators_password_modals.RE_ENTER_PASSWORD_ERROR)

    @allure.step('Иконка провала поля Re enter password не отображается')
    def not_displaying_error_icon_re_enter_password_field(self):
        self.element_is_not_visible(
            self.locators_password_modals.RE_ENTER_PASSWORD_ERROR)

    @allure.step('Отображение ошибки поля Re enter password')
    def display_error_field_re_enter_password(self, language, type_error):
        self.displaying_error_icon_re_enter_password_field()
        assertion = Comparison()
        field_errors_text = FIELD_ERRORS_LOCALES[(
            "error_field_re_enter_password")][language][type_error]
        name_errors = self.get_text(
            self.locators_password_modals.RE_ENTER_PASSWORD_ERROR)
        assertion.equals(name_errors, field_errors_text)

    @allure.step('Ошибка поля Re enter password не отображается')
    def not_display_error_field_re_enter_password(self):
        self.not_displaying_error_icon_re_enter_password_field()
        self.element_is_not_visible(
            self.locators_password_modals.RE_ENTER_PASSWORD_ERROR)

    @allure.step('Клик на иконку скрытия-отображения пароля, '
                 'поле New password')
    def click_show_hide_new_password(self):
        self.click_element(
            self.locators_password_modals.SHOW_NEW_PASSWORD_ICON)

    @allure.step('Клик на иконку скрытия-отображения пароля, поле '
                 'Re enter password')
    def click_show_hide_re_enter_password(self):
        self.click_element(
            self.locators_password_modals.SHOW_RE_ENTER_PASSWORD_ICON)

    @allure.step('Отображение пароля, поле New password')
    def shown_new_password(self):
        self.element_is_visible(
            self.locators_password_modals.SHOW_NEW_PASSWORD_INPUT)

    @allure.step('Отображение пароля, поле Re enter password')
    def shown_re_enter_password(self):
        self.element_is_visible(
            self.locators_password_modals.SHOW_RE_ENTER_PASSWORD_INPUT)

    @allure.step('Пароль скрыт, поле New password')
    def hide_new_password(self):
        self.element_is_visible(
            self.locators_password_modals.HIDE_NEW_PASSWORD_INPUT)

    @allure.step('Пароль скрыт, поле Re enter password')
    def hide_re_enter_password(self):
        self.element_is_visible(
            self.locators_password_modals.HIDE_RE_ENTER_PASSWORD_INPUT)


class InsufficientCoinsModalWindow(BasePage):
    locators_information_modals = InformationModalWindowLocators()

    @allure.step('Модальное окно "Insufficient Coins" открыто')
    def insufficient_coins_modal_window_open(self):
        self.element_is_visible(self.locators_information_modals.MODAL_WINDOW)

    @allure.step('Проверка модального окна "Insufficient Coins"')
    def checking_insufficient_coins_modal_window(self, language):
        assertion = Comparison()
        data = MODAL_LOCALES['insufficient_coins_modal_window'][language]

        title = self.get_text(self.locators_information_modals.TITLE)
        description = self.get_text(
            self.locators_information_modals.DESCRIPTION)
        button_text = self.get_text(self.locators_information_modals.OK_BUTTON)

        assertion.equals(title, data['title'])
        assertion.equals(description, data['description'])
        assertion.equals(button_text, data['ok_button'])

        self.element_is_visible(
            self.locators_information_modals.CLOSING_BUTTON)
        self.element_is_visible(
            self.locators_information_modals.EXCLAMATION_POINT_ICON)

    @allure.step('Нажатие на кнопку "Ok" на модальном окне '
                 '"Insufficient Coins"')
    def pressing_button_ok_insufficient_coins_modal_window(self):
        self.click_element(self.locators_information_modals.OK_BUTTON)
        self.element_is_not_visible(
            self.locators_information_modals.MODAL_WINDOW)

    @allure.step('Закрытие модального окна "Insufficient Coins" через "X"')
    def close_insufficient_coins_modal_window(self):
        self.click_element(self.locators_information_modals.CLOSING_BUTTON)
        self.element_is_not_visible(
            self.locators_information_modals.MODAL_WINDOW)


class CongratulationsYourWinModalWindow(BasePage):
    locators_information_modals = InformationModalWindowLocators()
    locators_prize_modals = PrizeSubmissionFormModalWindowLocators()

    @allure.step('Модальное окно "Congratulations on your win!" открыто')
    def prize_submission_form_modal_window_open(self):
        self.element_is_visible(
            self.locators_prize_modals.PRIZE_SUBMISSION_FORM_MODAL_WINDOW)

    @allure.step('Проверка модального окна "Congratulations on your win!"')
    def checking_prize_submission_form_modal_window(self, language):
        assertion = Comparison()
        data = MODAL_LOCALES['prize_submission_form_modal_window'][language]

        title = self.get_text(
            self.locators_prize_modals.PRIZE_SUBMISSION_FROM_TITLE)
        description = self.get_text(
            self.locators_prize_modals.PRIZE_SUBMISSION_FROM_DESCRIPTION)
        name_surname_label = self.get_text(
            self.locators_prize_modals.NAME_SURNAME_LABEL)
        name_surname_placeholder = self.get_attribute(
            self.locators_prize_modals.NAME_SURNAME,
            'placeholder')
        id_number_label = self.get_text(
            self.locators_prize_modals.ID_NUMBER_LABEL)
        id_number_placeholder = self.get_attribute(
            self.locators_prize_modals.ID_NUMBER,
            'placeholder')
        recipient_address_label = self.get_text(
            self.locators_prize_modals.RECIPIENT_ADDRESS_LABEL)
        recipient_address_placeholder = self.get_attribute(
            self.locators_prize_modals.RECIPIENT_ADDRESS,
            'placeholder')
        phone_number_label = self.get_text(
            self.locators_prize_modals.PHONE_NUMBER_LABEL)
        phone_number_placeholder = self.get_attribute(
            self.locators_prize_modals.PHONE_NUMBER, 'placeholder')
        email_label = self.get_text(self.locators_prize_modals.EMAIL_LABEL)
        email_placeholder = self.get_attribute(
            self.locators_prize_modals.EMAIL, 'placeholder')
        review_label = self.get_text(self.locators_prize_modals.REVIEW_LABEL)
        review_placeholder = self.get_attribute(
            self.locators_prize_modals.REVIEW, 'placeholder')
        button_text = self.get_text(self.locators_prize_modals.SEND_BUTTON)

        assertion.equals(title, data['title'])
        assertion.equals(description, data['description'])
        assertion.equals(name_surname_label, data['name_surname_label'])
        assertion.equals(
            name_surname_placeholder, data['name_surname_placeholder'])
        assertion.equals(id_number_label, data['id_number_label'])
        assertion.equals(id_number_placeholder, data['id_number_placeholder'])
        assertion.equals(
            recipient_address_label, data['recipient_address_label'])
        assertion.equals(
            recipient_address_placeholder,
            data['recipient_address_placeholder'])
        assertion.equals(phone_number_label, data['phone_number_label'])
        assertion.equals(
            phone_number_placeholder, data['phone_number_placeholder'])
        assertion.equals(email_label, data['email_label'])
        assertion.equals(email_placeholder, data['email_placeholder'])
        assertion.equals(review_label, data['review_label'])
        assertion.equals(review_placeholder, data['review_placeholder'])
        assertion.equals(button_text, data['send_button'])

    @allure.step('Заполнение данными модального окна "Congratulations '
                 'on your win!"')
    def filling_prize_submission_form_modal_window(
            self, name_surname, id_number, recipient_address, phone_number,
            review):
        self.fill_input_name_surname(name_surname)
        self.fill_input_id_number(id_number)
        self.fill_input_recipient_address(recipient_address)
        self.fill_input_phone_number(phone_number)
        self.fill_input_review(review)

    @allure.step('Заполнение данных в поле "Name Surname"')
    def fill_input_name_surname(self, name_surname):
        self.clear_input_name_surname()
        self.element_fill(
            self.locators_prize_modals.NAME_SURNAME, name_surname)

    @allure.step('Очистка поля "Name Surname"')
    def clear_input_name_surname(self):
        self.element_clear(self.locators_prize_modals.NAME_SURNAME)

    @allure.step('Заполнение данных в поле "Id Number"')
    def fill_input_id_number(self, id_number):
        self.clear_input_id_number()
        self.element_fill(self.locators_prize_modals.ID_NUMBER, id_number)

    @allure.step('Очистка поля "Id Number"')
    def clear_input_id_number(self):
        self.element_clear(self.locators_prize_modals.ID_NUMBER)

    @allure.step('Заполнение данных в поле "Recipient Address"')
    def fill_input_recipient_address(self, recipient_address):
        self.clear_input_recipient_address()
        self.element_fill(
            self.locators_prize_modals.RECIPIENT_ADDRESS, recipient_address)

    @allure.step('Очистка поля "Recipient Address"')
    def clear_input_recipient_address(self):
        self.element_clear(self.locators_prize_modals.RECIPIENT_ADDRESS)

    @allure.step('Заполнение данных в поле "Phone Number"')
    def fill_input_phone_number(self, phone_number):
        self.clear_input_phone_number()
        self.element_fill(
            self.locators_prize_modals.PHONE_NUMBER, phone_number)

    @allure.step('Очистка поля "Phone Number"')
    def clear_input_phone_number(self):
        self.element_clear(self.locators_prize_modals.PHONE_NUMBER)

    @allure.step('Заполнение данных в поле "Email"')
    def fill_input_email(self, email):
        self.clear_input_email()
        self.element_fill(self.locators_prize_modals.EMAIL, email)

    @allure.step('Получение данных из поля "Email"')
    def get_data_input_email(self):
        data_input_email = self.get_attribute(
            self.locators_prize_modals.EMAIL, 'text')
        return data_input_email

    @allure.step('Проверка поле "Email" имеет значение')
    def checking_email_field_value(self, expected_value):
        assertion = Comparison()
        assertion.equals(self.get_data_input_email(), expected_value)

    @allure.step('Очистка поля "Email"')
    def clear_input_email(self):
        self.element_clear(self.locators_prize_modals.EMAIL)

    @allure.step('Заполнение данных в поле "Review"')
    def fill_input_review(self, review):
        self.clear_input_review()
        self.element_fill(self.locators_prize_modals.REVIEW, review)

    @allure.step('Очистка поля "Review"')
    def clear_input_review(self):
        self.element_clear(self.locators_prize_modals.REVIEW)

    @allure.step('Отображение ошибки поля Email, поле обязательно '
                 'для заполнения')
    def display_error_field_email_required(self, language):
        self.displaying_error_icon_email_field()
        assertion = Comparison()
        data = MODAL_LOCALES['prize_submission_form_modal_window'][language]
        email_errors = self.get_text(self.locators_prize_modals.EMAIL_ERROR)
        assertion.equals(email_errors, data['required_errors'])

    @allure.step('Отображение ошибки поля Email, не соответствует маске '
                 '"****@***.**"')
    def display_error_field_email_invalid(self, language):
        self.displaying_error_icon_email_field()
        assertion = Comparison()
        data = MODAL_LOCALES['prize_submission_form_modal_window'][language]
        email_errors = self.get_text(self.locators_prize_modals.EMAIL_ERROR)
        assertion.equals(email_errors, data['email_errors'])

    @allure.step('Отображение иконки ошибки поля Email')
    def displaying_error_icon_email_field(self):
        self.element_is_visible(self.locators_prize_modals.EMAIL_ERROR_ICON)

    @allure.step('Отображение ошибки поля Name Surname, поле обязательно '
                 'для заполнения')
    def display_error_field_name_surname_required(self, language):
        self.displaying_error_icon_name_surname_field()
        assertion = Comparison()
        data = MODAL_LOCALES['prize_submission_form_modal_window'][language]
        email_errors = self.get_text(
            self.locators_prize_modals.NAME_SURNAME_ERROR)
        assertion.equals(email_errors, data['required_errors'])

    @allure.step('Отображение иконки ошибки поля Name Surname')
    def displaying_error_icon_name_surname_field(self):
        self.element_is_visible(
            self.locators_prize_modals.NAME_SURNAME_ERROR_ICON)

    @allure.step('Отображение ошибки поля Id Number, поле обязательно '
                 'для заполнения')
    def display_error_field_id_number_required(self, language):
        self.displaying_error_icon_id_number_field()
        assertion = Comparison()
        data = MODAL_LOCALES['prize_submission_form_modal_window'][language]
        email_errors = self.get_text(
            self.locators_prize_modals.ID_NUMBER_ERROR)
        assertion.equals(email_errors, data['required_errors'])

    @allure.step('Отображение иконки ошибки поля Id Number')
    def displaying_error_icon_id_number_field(self):
        self.element_is_visible(
            self.locators_prize_modals.ID_NUMBER_ERROR_ICON)

    @allure.step('Отображение ошибки поля Recipient Address, поле обязательно '
                 'для заполнения')
    def display_error_field_recipient_address_required(self, language):
        self.displaying_error_icon_recipient_address_field()
        assertion = Comparison()
        data = MODAL_LOCALES['prize_submission_form_modal_window'][language]
        email_errors = self.get_text(
            self.locators_prize_modals.RECIPIENT_ADDRESS_ERROR)
        assertion.equals(email_errors, data['required_errors'])

    @allure.step('Отображение иконки ошибки поля Recipient Address')
    def displaying_error_icon_recipient_address_field(self):
        self.element_is_visible(
            self.locators_prize_modals.RECIPIENT_ADDRESS_ERROR_ICON)

    @allure.step('Отображение ошибки поля Phone Number, поле обязательно '
                 'для заполнения')
    def display_error_field_phone_number_required(self, language):
        self.displaying_error_icon_phone_number_field()
        assertion = Comparison()
        data = MODAL_LOCALES['prize_submission_form_modal_window'][language]
        email_errors = self.get_text(
            self.locators_prize_modals.PHONE_NUMBER_ERROR)
        assertion.equals(email_errors, data['required_errors'])

    @allure.step('Отображение иконки ошибки поля Phone Number')
    def displaying_error_icon_phone_number_field(self):
        self.element_is_visible(
            self.locators_prize_modals.PHONE_NUMBER_ERROR_ICON)

    @allure.step('Отображение ошибки поля Review, поле обязательно '
                 'для заполнения')
    def display_error_field_review_required(self, language):
        self.displaying_error_icon_review_field()
        assertion = Comparison()
        data = MODAL_LOCALES['prize_submission_form_modal_window'][language]
        email_errors = self.get_text(self.locators_prize_modals.REVIEW_ERROR)
        assertion.equals(email_errors, data['required_errors'])

    @allure.step('Отображение иконки ошибки поля Review')
    def displaying_error_icon_review_field(self):
        self.element_is_visible(self.locators_prize_modals.REVIEW_ERROR_ICON)

    @allure.step('Проверка ошибок, поля не заполнены')
    def display_error_fields_are_empty(self, language):
        self.display_error_field_email_required(language)
        self.display_error_field_name_surname_required(language)
        self.display_error_field_id_number_required(language)
        self.display_error_field_recipient_address_required(language)
        self.display_error_field_phone_number_required(language)
        self.display_error_field_review_required(language)

    @allure.step('Закрытие модального окна "Congratulations on your win!" '
                 'через "X"')
    def close_prize_submission_form_modal_window(self):
        self.click_element(self.locators_prize_modals.CLOSING_BUTTON)
        self.prize_submission_form_modal_window_is_not_visible()

    @allure.step('Модальное окно "Congratulations on your win!"'
                 ' не отображается')
    def prize_submission_form_modal_window_is_not_visible(self):
        self.element_is_not_visible(
            self.locators_prize_modals.PRIZE_SUBMISSION_FORM_MODAL_WINDOW)

    @allure.step('Нажатие на кнопку "Send" в форме "Congratulations '
                 'on your win!"')
    def pressing_button_send_prize_submission_form_modal_window(self):
        self.click_element(self.locators_prize_modals.SEND_BUTTON)

    @allure.step('Проверка кнопка "Send" не активна, отображается Загрузка')
    def send_button_loading_prize_submission_form_modal_window(self):
        self.element_is_visible(self.locators_prize_modals.SEND_BUTTON_LOADING)

    @allure.step('Проверка кнопка "Send" заблокирована')
    def send_button_disabled_prize_submission_form_modal_window(self):
        self.element_is_visible(
            self.locators_prize_modals.SEND_BUTTON_DISABLED)

    @allure.step('Модальное окно "CONGRATULATIONS" открыто')
    def successful_form_submission_modal_window_open(self):
        self.element_is_visible(self.locators_information_modals.MODAL_WINDOW)

    @allure.step('Проверка модального окна "CONGRATULATIONS"')
    def checking_successful_form_submission_modal_window(self, language):
        assertion = Comparison()
        data = MODAL_LOCALES[(
            'successful_form_submission_modal_window')][language]

        title = self.get_text(self.locators_information_modals.TITLE)
        description = self.get_text(
            self.locators_information_modals.DESCRIPTION)
        button_text = self.get_text(
            self.locators_information_modals.OK_BUTTON)

        assertion.equals(title, data['title'])
        assertion.equals(description, data['description'])
        assertion.equals(button_text, data['ok_button'])

        self.element_is_visible(
            self.locators_information_modals.CLOSING_BUTTON)
        self.element_is_visible(
            self.locators_information_modals.SUCCESSFUL_ICON)

    @allure.step('Нажатие на кнопку "Ok" на модальном окне "CONGRATULATIONS"')
    def pressing_button_ok_successful_form_submission_modal_window(self):
        self.click_element(self.locators_information_modals.OK_BUTTON)
        self.element_is_not_visible(
            self.locators_information_modals.MODAL_WINDOW)

    @allure.step('Закрытие модального окна "CONGRATULATIONS" через "X"')
    def close_successful_form_submission_modal_window(self):
        self.click_element(self.locators_information_modals.CLOSING_BUTTON)
        self.element_is_not_visible(
            self.locators_information_modals.MODAL_WINDOW)


class Toastify(BasePage):
    locators_toastify = ToastifyLocators()

    @allure.step('Проверка Toastify "Bad request :("')
    def checking_toastify_bad_request(self):
        assertion = Comparison()

        toastify_share_link = self.get_text(
            self.locators_toastify.TOASTIFY_MESSAGE)

        data = MODAL_LOCALES["toastify_errors"]
        assertion.equals(toastify_share_link, data['toastify_bad_request'])

        self.element_is_visible(self.locators_toastify.TOASTIFY)
        self.element_is_visible(self.locators_toastify.TOASTIFY_ICON_ERROR)
        self.element_is_visible(
            self.locators_toastify.TOASTIFY_PROGRESS_BAR_ERROR)
        self.element_is_visible(self.locators_toastify.TOASTIFY_CLOSE)

    @allure.step('Проверка Toastify "Share link"')
    def checking_toastify_share_link(self, language):
        assertion = Comparison()

        toastify_share_link = self.get_text(
            self.locators_toastify.TOASTIFY_MESSAGE)

        data = MODAL_LOCALES["toastify_success"][language]
        assertion.equals(toastify_share_link, data['toastify_share_link'])

        self.element_is_visible(self.locators_toastify.TOASTIFY)
        self.element_is_visible(self.locators_toastify.TOASTIFY_ICON_SUCCESS)
        self.element_is_visible(
            self.locators_toastify.TOASTIFY_PROGRESS_BAR_SUCCESS)
        self.element_is_visible(self.locators_toastify.TOASTIFY_CLOSE)

    @allure.step('Проверка Toastify "Personal code copied"')
    def checking_toastify_personal_code_copied(self, language):
        assertion = Comparison()

        toastify_share_link = self.get_text(
            self.locators_toastify.TOASTIFY_MESSAGE)

        data = MODAL_LOCALES["toastify_success"][language]
        assertion.equals(
            toastify_share_link, data['toastify_personal_code_copied'])

        self.element_is_visible(self.locators_toastify.TOASTIFY)
        self.element_is_visible(self.locators_toastify.TOASTIFY_ICON_SUCCESS)
        self.element_is_visible(
            self.locators_toastify.TOASTIFY_PROGRESS_BAR_SUCCESS)
        self.element_is_visible(self.locators_toastify.TOASTIFY_CLOSE)
