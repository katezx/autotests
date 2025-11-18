import allure

from asserts.comparison import Comparison
from data.data_test import get_text_user_avatar
from locales.data_locales import upload_errors_locales, upload_profile_locales
from locators.profile_page_locators import ProfilePageLocators
from pages.base_page import BasePage

PROFILE_PAGE_LOCALES = upload_profile_locales()
FIELD_ERRORS_LOCALES = upload_errors_locales()


class ProfilePage(BasePage):
    locators = ProfilePageLocators()

    @allure.step('Иконка профиля отображается')
    def user_avatar_visible(self):
        self.element_is_visible(self.locators.USER_AVATAR)

    @allure.step('Получение nickname пользователя')
    def get_handle_user(self):
        handle_user = self.get_text(self.locators.USER_NICKNAME)
        return handle_user

    @allure.step('Получение текста из аватара пользователя')
    def get_avatar_user_text(self):
        avatar_user_text = self.get_text(self.locators.USER_AVATAR)
        return avatar_user_text

    @allure.step('Вкладка "Statistics" активна')
    def statistics_tab_active(self):
        self.element_is_visible(self.locators.STATISTICS_TAB_BUTTON_ACTIVE)

    @allure.step('Вкладка "Achievements" активна')
    def achievements_tab_active(self):
        self.element_is_visible(self.locators.ACHIEVEMENTS_TAB_BUTTON_ACTIVE)

    @allure.step('Вкладка "History" активна')
    def history_tab_active(self):
        self.element_is_visible(self.locators.HISTORY_TAB_BUTTON_ACTIVE)

    @allure.step('Вкладка "Prizes" активна')
    def prizes_tab_active(self):
        self.element_is_visible(self.locators.PRIZES_TAB_BUTTON_ACTIVE)

    @allure.step('Вкладка "My details" активна')
    def my_details_tab_active(self):
        self.element_is_visible(self.locators.MY_DETAILS_TAB_BUTTON_ACTIVE)

    @allure.step('Вкладка "Statistics" не активна')
    def statistics_tab_not_active(self):
        self.element_is_not_visible(self.locators.STATISTICS_TAB_BUTTON_ACTIVE)

    @allure.step('Вкладка "Achievements" не активна')
    def achievements_tab_not_active(self):
        self.element_is_not_visible(
            self.locators.ACHIEVEMENTS_TAB_BUTTON_ACTIVE)

    @allure.step('Вкладка "History" не активна')
    def history_tab_not_active(self):
        self.element_is_not_visible(self.locators.HISTORY_TAB_BUTTON_ACTIVE)

    @allure.step('Вкладка "Prizes" не активна')
    def prizes_tab_not_active(self):
        self.element_is_not_visible(self.locators.PRIZES_TAB_BUTTON_ACTIVE)

    @allure.step('Вкладка "My details" не активна')
    def my_details_tab_not_active(self):
        self.element_is_not_visible(self.locators.MY_DETAILS_TAB_BUTTON_ACTIVE)

    @allure.step('Получение перевода вкладки "Statistics"')
    def get_translation_statistics_tab(self):
        statistics_text = self.get_text(self.locators.STATISTICS_TAB_BUTTON)
        return statistics_text

    @allure.step('Получение перевода вкладки "Achievements"')
    def get_translation_achievements_tab(self):
        achievements_text = self.get_text(
            self.locators.ACHIEVEMENTS_TAB_BUTTON)
        return achievements_text

    @allure.step('Получение перевода вкладки "History"')
    def get_translation_history_tab(self):
        history_text = self.get_text(self.locators.HISTORY_TAB_BUTTON)
        return history_text

    @allure.step('Получение перевода вкладки "Prizes"')
    def get_translation_prizes_tab(self):
        prizes_text = self.get_text(self.locators.PRIZES_TAB_BUTTON)
        return prizes_text

    @allure.step('Получение перевода вкладки "My details"')
    def get_translation_my_details_tab(self):
        my_details_text = self.get_text(self.locators.MY_DETAILS_TAB_BUTTON)
        return my_details_text

    @allure.step('Проверка общих элементов страницы "Profile"')
    def checking_general_elements_profile_page(self, language):
        assertion = Comparison()

        data = PROFILE_PAGE_LOCALES["profile"][language]

        assertion.equals(
            self.get_translation_statistics_tab(),
            data['statistics_button_tab'])
        assertion.equals(
            self.get_translation_achievements_tab(),
            data['achievements_button_tab'])
        assertion.equals(
            self.get_translation_history_tab(), data['history_button_tab'])
        assertion.equals(
            self.get_translation_prizes_tab(), data['prizes_button_tab'])
        assertion.equals(
            self.get_translation_my_details_tab(),
            data['my_details_button_tab'])
        self.user_avatar_visible()

    @allure.step('Проверка отображения nickname пользователя')
    def checking_user_nickname(self, user_nickname):
        assertion = Comparison()
        assertion.equals(self.get_handle_user(), user_nickname)
        assertion.equals(
            self.get_avatar_user_text(), get_text_user_avatar(user_nickname))

    class ProfilePersonalPage(BasePage):
        locators = ProfilePageLocators()
        locators_my_details = locators.ProfilePersonalPageLocators

        @allure.step('Получение значения поля Handle')
        def getting_field_value_handle(self):
            return self.get_attribute(
                self.locators_my_details.PersonalData.HANDLE_INPUT,
                'value')

        @allure.step('Нажатие на label Handle')
        def click_label_handle(self):
            self.click_element(
                self.locators_my_details.PersonalData.HANDLE_LABEL)

        @allure.step('Проверка поле Handle имеет значение')
        def checking_handle_field_value(self, expected_value):
            assertion = Comparison()
            assertion.equals(self.getting_field_value_handle(), expected_value)

        @allure.step('Получение значения поля Name')
        def getting_field_value_name(self):
            return self.get_attribute(
                self.locators_my_details.PersonalData.NAME_INPUT,
                'value')

        @allure.step('Нажатие на label Name')
        def click_label_name(self):
            self.click_element(
                self.locators_my_details.PersonalData.NAME_LABEL)

        @allure.step('Проверка поле Name имеет значение')
        def checking_name_field_value(self, expected_value):
            assertion = Comparison()
            assertion.equals(self.getting_field_value_name(), expected_value)

        @allure.step('Получение значения поля Surname')
        def getting_field_value_surname(self):
            return self.get_attribute(
                self.locators_my_details.PersonalData.SURNAME_INPUT,
                'value')

        @allure.step('Нажатие на label Surname')
        def click_label_surname(self):
            self.click_element(
                self.locators_my_details.PersonalData.SURNAME_LABEL)

        @allure.step('Проверка поле Surname имеет значение')
        def checking_surname_field_value(self, expected_value):
            assertion = Comparison()
            assertion.equals(
                self.getting_field_value_surname(), expected_value)

        @allure.step('Получение значения поля Date of birth')
        def getting_field_value_date_of_birth(self):
            return self.get_attribute(
                self.locators_my_details.PersonalData.DATA_OF_BIRTH_INPUT,
                'value')

        @allure.step('Нажатие на label Date of birth')
        def click_label_date_of_birth(self):
            self.click_element(
                self.locators_my_details.PersonalData.DATA_OF_BIRTH_LABEL)

        @allure.step('Проверка поле Date of birth имеет значение')
        def checking_date_of_birth_field_value(self, expected_value):
            assertion = Comparison()
            assertion.equals(
                self.getting_field_value_date_of_birth(), expected_value)

        @allure.step('Проверка поле Date of birth имеет числовое значение')
        def checking_date_of_birth_field_numerical_value(self, expected_value):
            assertion = Comparison()
            assertion.equals(
                self.getting_field_value_date_of_birth().replace('.', ''),
                expected_value)

        @allure.step('Стереть значение из поля handle')
        def clear_handle(self):
            self.click_label_handle()
            self.element_clear(
                self.locators_my_details.PersonalData.HANDLE_INPUT)

        @allure.step('Стереть значение из поля name')
        def clear_name(self):
            self.click_label_name()
            self.element_clear(
                self.locators_my_details.PersonalData.NAME_INPUT)

        @allure.step('Стереть значение из поля surname')
        def clear_surname(self):
            self.click_label_surname()
            self.element_clear(
                self.locators_my_details.PersonalData.SURNAME_INPUT)

        @allure.step('Стереть значение из поля data_birth')
        def clear_data_birth(self):
            self.click_label_date_of_birth()
            self.element_clear(
                self.locators_my_details.PersonalData.DATA_OF_BIRTH_INPUT)

        @allure.step('Заполняем поле handle')
        def handle_entry(self, handle):
            self.clear_handle()
            self.element_fill(
                self.locators_my_details.PersonalData.HANDLE_INPUT, handle)

        @allure.step('Заполняем поле name')
        def name_entry(self, name):
            self.clear_name()
            self.element_fill(
                self.locators_my_details.PersonalData.NAME_INPUT, name)

        @allure.step('Заполняем поле surname')
        def surname_entry(self, surname):
            self.clear_surname()
            self.element_fill(
                self.locators_my_details.PersonalData.SURNAME_INPUT, surname)

        @allure.step('Заполняем поле data_birth')
        def data_birth_entry(self, data_birth):
            self.clear_data_birth()
            self.element_fill(
                self.locators_my_details.PersonalData.DATA_OF_BIRTH_INPUT,
                data_birth)

        @allure.step('Выбор пола')
        def selection_gender(self, gender):
            if gender == 'female':
                self.selection_female_gender()
            elif gender == 'other':
                self.selection_other_gender()
            else:
                self.selection_male_gender()
            self.checkbox_is_checked_gender(gender)

        @allure.step('Проверка выбранного чекбокса поля gender')
        def checkbox_is_checked_gender(self, gender):
            if gender == 'female' or gender == 'F':
                self.female_gender_to_be_checked()
                self.male_gender_not_to_be_checked()
                self.other_gender_not_to_be_checked()
            elif gender == 'other' or gender == 'O':
                self.female_gender_not_to_be_checked()
                self.male_gender_not_to_be_checked()
                self.other_gender_to_be_checked()
            else:
                self.female_gender_not_to_be_checked()
                self.male_gender_to_be_checked()
                self.other_gender_not_to_be_checked()

        @allure.step('Выбор female пола')
        def selection_female_gender(self):
            self.click_element(
                self.locators_my_details.PersonalData.FEMALE_RADIO_BUTTON)

        @allure.step('Выбор other пола')
        def selection_other_gender(self):
            self.click_element(
                self.locators_my_details.PersonalData.OTHER_RADIO_BUTTON)

        @allure.step('Выбор male пола')
        def selection_male_gender(self):
            self.click_element(
                self.locators_my_details.PersonalData.MALE_RADIO_BUTTON)

        @allure.step('Чекбокс female отмечен')
        def female_gender_to_be_checked(self):
            self.element_to_be_checked(
                self.locators_my_details.PersonalData.FEMALE_RADIO_BUTTON)

        @allure.step('Чекбокс other отмечен')
        def other_gender_to_be_checked(self):
            self.element_to_be_checked(
                self.locators_my_details.PersonalData.OTHER_RADIO_BUTTON)

        @allure.step('Чекбокс male отмечен')
        def male_gender_to_be_checked(self):
            self.element_to_be_checked(
                self.locators_my_details.PersonalData.MALE_RADIO_BUTTON)

        @allure.step('Чекбокс female не отмечен')
        def female_gender_not_to_be_checked(self):
            self.element_not_to_be_checked(
                self.locators_my_details.PersonalData.FEMALE_RADIO_BUTTON)

        @allure.step('Чекбокс other не отмечен')
        def other_gender_not_to_be_checked(self):
            self.element_not_to_be_checked(
                self.locators_my_details.PersonalData.OTHER_RADIO_BUTTON)

        @allure.step('Чекбокс male не отмечен')
        def male_gender_not_to_be_checked(self):
            self.element_not_to_be_checked(
                self.locators_my_details.PersonalData.MALE_RADIO_BUTTON)

        @allure.step('Поля блока "Personal data", недоступны для '
                     'редактирования')
        def personal_data_inputs_disable(self):
            self.element_to_be_disabled(
                self.locators_my_details.PersonalData.HANDLE_INPUT)
            self.element_to_be_disabled(
                self.locators_my_details.PersonalData.NAME_INPUT)
            self.element_to_be_disabled(
                self.locators_my_details.PersonalData.SURNAME_INPUT)
            self.element_to_be_disabled(
                self.locators_my_details.PersonalData.DATA_OF_BIRTH_INPUT)
            self.element_to_be_disabled(
                self.locators_my_details.PersonalData.MALE_RADIO_BUTTON_INPUT)
            self.element_to_be_disabled(
                self.locators_my_details.PersonalData
                .FEMALE_RADIO_BUTTON_INPUT)
            self.element_to_be_disabled(
                self.locators_my_details.PersonalData.OTHER_RADIO_BUTTON_INPUT)

        @allure.step('Поля блока "Personal data", доступны для редактирования')
        def personal_data_inputs_not_disable(self):
            self.element_not_to_be_disabled(
                self.locators_my_details.PersonalData.HANDLE_INPUT)
            self.element_not_to_be_disabled(
                self.locators_my_details.PersonalData.NAME_INPUT)
            self.element_not_to_be_disabled(
                self.locators_my_details.PersonalData.SURNAME_INPUT)
            self.element_not_to_be_disabled(
                self.locators_my_details.PersonalData.DATA_OF_BIRTH_INPUT)
            self.element_not_to_be_disabled(
                self.locators_my_details.PersonalData.MALE_RADIO_BUTTON_INPUT)
            self.element_not_to_be_disabled(
                self.locators_my_details.PersonalData
                .FEMALE_RADIO_BUTTON_INPUT)
            self.element_not_to_be_disabled(
                self.locators_my_details.PersonalData.OTHER_RADIO_BUTTON_INPUT)

        @allure.step('Клик на кнопку "Edit" на блоке "Personal data"')
        def click_edit_button(self):
            self.click_element(
                self.locators_my_details.PersonalData.EDIT_BUTTON)

        @allure.step('Клик на кнопку "Save" на блоке "Edit personal info"')
        def click_save_button(self):
            self.click_element(
                self.locators_my_details.PersonalData.SAVE_BUTTON)

        @allure.step('Клик на кнопку "Cancel" на блоке "Edit personal info"')
        def click_cancel_button(self):
            self.click_element(
                self.locators_my_details.PersonalData.CANCEL_BUTTON)

        @allure.step('Проверка переводов полей, блок "Personal data"')
        def checking_fields_personal_data(self, language):
            assertion = Comparison()

            placeholder_handle = self.get_attribute(
                self.locators_my_details.PersonalData.HANDLE_INPUT,
                'placeholder')
            placeholder_name = self.get_attribute(
                self.locators_my_details.PersonalData.NAME_INPUT,
                'placeholder')
            placeholder_surname = self.get_attribute(
                self.locators_my_details.PersonalData.SURNAME_INPUT,
                'placeholder')
            placeholder_data_of_birth = self.get_attribute(
                self.locators_my_details.PersonalData.DATA_OF_BIRTH_INPUT,
                'placeholder')

            label_handle = self.get_text(
                self.locators_my_details.PersonalData.HANDLE_LABEL)
            label_name = self.get_text(
                self.locators_my_details.PersonalData.NAME_LABEL)
            label_surname = self.get_text(
                self.locators_my_details.PersonalData.SURNAME_LABEL)
            label_data_of_birth = self.get_text(
                self.locators_my_details.PersonalData.DATA_OF_BIRTH_LABEL)

            label_gender = self.get_text(
                self.locators_my_details.PersonalData.GENDER_LABEL)
            male_radio_input = self.get_text(
                self.locators_my_details.PersonalData.MALE_RADIO_BUTTON)
            female_radio_input = self.get_text(
                self.locators_my_details.PersonalData.FEMALE_RADIO_BUTTON)
            other_radio_input = self.get_text(
                self.locators_my_details.PersonalData.OTHER_RADIO_BUTTON)

            data = PROFILE_PAGE_LOCALES["personal_data"][language]

            assertion.equals(placeholder_handle, data['placeholder_handle'])
            assertion.equals(placeholder_name, data['placeholder_name'])
            assertion.equals(placeholder_surname, data['placeholder_surname'])
            assertion.equals(
                placeholder_data_of_birth, data['placeholder_data_of_birth'])
            assertion.equals(label_handle, data['label_handle'])
            assertion.equals(label_name, data['label_name'])
            assertion.equals(label_surname, data['label_surname'])
            assertion.equals(label_data_of_birth, data['label_data_of_birth'])
            assertion.equals(label_gender, data['label_gender'])
            assertion.equals(male_radio_input, data['male_radio_input'])
            assertion.equals(female_radio_input, data['female_radio_input'])
            assertion.equals(other_radio_input, data['other_radio_input'])

        @allure.step('Проверка блока "Personal data"')
        def checking_personal_data(self, language):
            assertion = Comparison()

            title = self.get_text(
                self.locators_my_details.PersonalData.PERSONAL_DATA_TITLE)
            edit_button_text = self.get_text(
                self.locators_my_details.PersonalData.EDIT_BUTTON_TEXT)

            data = PROFILE_PAGE_LOCALES["personal_data"][language]

            assertion.equals(title, data['title'])
            assertion.equals(edit_button_text, data['edit_button_text'])
            self.personal_data_inputs_disable()
            self.checking_fields_personal_data(language)
            self.element_is_visible(
                self.locators_my_details.PersonalData.EDIT_BUTTON_ICON)

        @allure.step('Проверка блока "Personal data" в статусе редактирования')
        def checking_edit_personal_data(self, language):
            assertion = Comparison()

            edit_title = self.get_text(
                self.locators_my_details.PersonalData.PERSONAL_DATA_TITLE)
            save_button_text = self.get_text(
                self.locators_my_details.PersonalData.SAVE_BUTTON_TEXT)
            cancel_button_text = self.get_text(
                self.locators_my_details.PersonalData.CANCEL_BUTTON)

            data = PROFILE_PAGE_LOCALES["personal_data"][language]

            assertion.equals(edit_title, data['edit_title'])
            assertion.equals(save_button_text, data['save_button_text'])
            assertion.equals(cancel_button_text, data['cancel_button_text'])
            self.personal_data_inputs_not_disable()
            self.checking_fields_personal_data(language)
            self.element_is_visible(
                self.locators_my_details.PersonalData.SAVE_BUTTON_ICON)

        @allure.step('Проверка кнопка "Save" не активна, отображается'
                     ' Загрузка')
        def save_button_loading_personal_data(self):
            self.element_is_visible(
                self.locators_my_details.PersonalData.SAVE_BUTTON_LOADING)

        @allure.step('Проверка кнопка "Save" не активна')
        def save_button_to_be_disabled(self):
            self.element_to_be_disabled(
                self.locators_my_details.PersonalData.SAVE_BUTTON)

        @allure.step('Проверка кнопка "Save" активна')
        def save_button_not_to_be_disabled(self):
            self.element_not_to_be_disabled(
                self.locators_my_details.PersonalData.SAVE_BUTTON)

        @allure.step('Кнопка "Cancel" не активна')
        def cancel_button_disabled(self):
            self.element_to_be_disabled(
                self.locators_my_details.PersonalData.CANCEL_BUTTON)

        @allure.step('Отображение иконки успеха поля Handle')
        def displaying_success_icon_handle_field(self):
            self.element_is_not_visible(
                self.locators_my_details.PersonalData.HANDLE_ERROR_ICON)
            self.element_is_visible(
                self.locators_my_details.PersonalData.HANDLE_SUCCESS_ICON)

        @allure.step('Отображение иконки провала поля Handle')
        def displaying_error_icon_handle_field(self):
            self.element_is_not_visible(
                self.locators_my_details.PersonalData.HANDLE_SUCCESS_ICON)
            self.element_is_visible(
                self.locators_my_details.PersonalData.HANDLE_ERROR_ICON)

        @allure.step('Отображение иконки успеха поля Name')
        def displaying_success_icon_name_field(self):
            self.element_is_not_visible(
                self.locators_my_details.PersonalData.NAME_ERROR_ICON)
            self.element_is_visible(
                self.locators_my_details.PersonalData.NAME_SUCCESS_ICON)

        @allure.step('Отображение иконки провала поля Name')
        def displaying_error_icon_name_field(self):
            self.element_is_not_visible(
                self.locators_my_details.PersonalData.NAME_SUCCESS_ICON)
            self.element_is_visible(
                self.locators_my_details.PersonalData.NAME_ERROR_ICON)

        @allure.step('Отображение иконки успеха поля Surname')
        def displaying_success_icon_surname_field(self):
            self.element_is_not_visible(
                self.locators_my_details.PersonalData.SURNAME_ERROR_ICON)
            self.element_is_visible(
                self.locators_my_details.PersonalData.SURNAME_SUCCESS_ICON)

        @allure.step('Отображение иконки провала поля Surname')
        def displaying_error_icon_surname_field(self):
            self.element_is_not_visible(
                self.locators_my_details.PersonalData.SURNAME_SUCCESS_ICON)
            self.element_is_visible(
                self.locators_my_details.PersonalData.SURNAME_ERROR_ICON)

        @allure.step('Отображение иконки успеха поля Date of birth')
        def displaying_success_icon_date_of_birth_field(self):
            self.element_is_not_visible(
                self.locators_my_details.PersonalData.DATA_OF_BIRTH_ERROR_ICON)
            self.element_is_visible(
                self.locators_my_details
                .PersonalData.DATA_OF_BIRTH_SUCCESS_ICON)

        @allure.step('Отображение иконки провала поля Date of birth')
        def displaying_error_icon_date_of_birth_field(self):
            self.element_is_not_visible(
                self.locators_my_details
                .PersonalData.DATA_OF_BIRTH_SUCCESS_ICON)
            self.element_is_visible(
                self.locators_my_details.PersonalData.DATA_OF_BIRTH_ERROR_ICON)

        @allure.step('Отображение ошибки поля Handle')
        def display_error_field_handle(self, language, type_error):
            self.displaying_error_icon_handle_field()
            assertion = Comparison()
            field_errors_text = FIELD_ERRORS_LOCALES[(
                "error_field_handle")][language][type_error]
            handle_errors = self.get_text(
                self.locators_my_details.PersonalData.HANDLE_ERRORS)
            assertion.equals(handle_errors, field_errors_text)

        @allure.step('Отображение ошибки поля Name')
        def display_error_field_name(self, language, type_error):
            self.displaying_error_icon_name_field()
            assertion = Comparison()
            field_errors_text = FIELD_ERRORS_LOCALES[(
                "error_field_name")][language][type_error]
            name_errors = self.get_text(
                self.locators_my_details.PersonalData.NAME_ERRORS)
            assertion.equals(name_errors, field_errors_text)

        @allure.step('Отображение ошибки поля Surname')
        def display_error_field_surname(self, language, type_error):
            self.displaying_error_icon_surname_field()
            assertion = Comparison()
            field_errors_text = FIELD_ERRORS_LOCALES[(
                "error_field_surname")][language][type_error]
            surname_errors = self.get_text(
                self.locators_my_details.PersonalData.SURNAME_ERRORS)
            assertion.equals(surname_errors, field_errors_text)

        @allure.step('Отображение ошибки поля Date of birth')
        def display_error_field_date_of_birth(self, language, type_error):
            self.displaying_error_icon_date_of_birth_field()
            assertion = Comparison()
            field_errors_text = FIELD_ERRORS_LOCALES[(
                "error_field_date_of_birth")][language][type_error]
            date_of_birth_errors = self.get_text(
                self.locators_my_details.PersonalData.DATA_OF_BIRTH_ERRORS)
            assertion.equals(date_of_birth_errors, field_errors_text)

        @allure.step('Отображение ошибки Date of birth не заполнено')
        def display_error_not_field_in_date_of_birth(self, language):
            self.displaying_error_icon_date_of_birth_field()
            self.element_is_visible(
                self.locators_my_details.PersonalData
                .DATA_OF_BIRTH_NOT_FILLED_IN_ERROR_ICON)
            assertion = Comparison()
            not_field_errors_text = FIELD_ERRORS_LOCALES[(
                "error_field_date_of_birth")][language]["not_filled_in"]
            not_field_in_date_of_birth_errors = self.get_text(
                self.locators_my_details.PersonalData
                .DATA_OF_BIRTH_NOT_FILLED_IN_ERROR)
            assertion.equals(
                not_field_in_date_of_birth_errors, not_field_errors_text)

        @allure.step('Проверка блока "Password"')
        def checking_password(self, language):
            assertion = Comparison()

            title = self.get_text(
                self.locators_my_details.Password.PASSWORD_TITLE)
            reset_password_button_text = self.get_text(
                self.locators_my_details.Password.RESET_PASSWORD_BUTTON_TEXT)

            data = PROFILE_PAGE_LOCALES["password"][language]

            assertion.equals(title, data['title'])
            assertion.equals(
                reset_password_button_text, data['reset_password_button'])
            self.element_is_visible(
                self.locators_my_details.Password.RESET_PASSWORD_BUTTON_ICON)

        @allure.step('Клик на кнопку "Reset password" на блоке "Password"')
        def click_reset_password_button(self):
            self.click_element(
                self.locators_my_details.Password.RESET_PASSWORD_BUTTON)

        @allure.step('Проверка блока "E-mail"')
        def checking_email(self, language):
            assertion = Comparison()

            title = self.get_text(self.locators_my_details.Email.EMAIL_TITLE)
            email_label = self.get_text(
                self.locators_my_details.Email.EMAIL_LABEL)

            data = PROFILE_PAGE_LOCALES["email"][language]

            assertion.equals(title, data['title'])
            assertion.equals(email_label, data['label_email'])

        @allure.step('Проверка почты пользователя, блок "E-mail"')
        def checking_user_email(self, user_email):
            assertion = Comparison()
            assertion.equals(
                self.get_attribute(
                    self.locators_my_details.Email.EMAIL_INPUT,
                    'value'), user_email)

        @allure.step('Почта пользователя не доступна для редактирования, '
                     'блок "E-mail"')
        def user_email_disabled(self):
            self.element_to_be_disabled(
                self.locators_my_details.Email.EMAIL_INPUT)

        @allure.step('Проверка блока "Share"')
        def checking_sare(self, language):
            assertion = Comparison()

            title = self.get_text(self.locators_my_details.Share.SHARE_TITLE)
            share_link_button = self.get_text(
                self.locators_my_details.Share.SHARE_LINK_BUTTON_TEXT)

            data = PROFILE_PAGE_LOCALES["share"][language]

            assertion.equals(title, data['title'])
            assertion.equals(share_link_button, data['share_link_button'])
            self.element_is_visible(
                self.locators_my_details.Share.SHARE_LINK_BUTTON_ICON)

        @allure.step('Клик на кнопку "Share link" на блоке "Share"')
        def click_share_link_button(self):
            self.click_element(
                self.locators_my_details.Share.SHARE_LINK_BUTTON)

        @allure.step('Проверка блока "Telegram personal code"')
        def checking_telegram_personal_code(self, language):
            assertion = Comparison()

            title = self.get_text(
                self.locators_my_details.TelegramPersonalCode
                .TELEGRAM_PERSONAL_CODE_TITLE)
            generate_code_button = self.get_text(
                self.locators_my_details.TelegramPersonalCode
                .GENERATE_CODE_BUTTON)

            data = PROFILE_PAGE_LOCALES["telegram_personal_code"][language]

            assertion.equals(title, data['title'])
            assertion.equals(
                generate_code_button, data['generate_code_button'])
            self.element_is_visible(
                self.locators_my_details.TelegramPersonalCode
                .GENERATE_CODE_BUTTON)
            self.element_is_visible(
                self.locators_my_details.TelegramPersonalCode
                .INFORMATION_BUTTON)

        @allure.step('Клик на кнопку "Generate code" на блоке '
                     '"Telegram personal code"')
        def click_generate_code_button(self):
            self.click_element(
                self.locators_my_details.TelegramPersonalCode
                .GENERATE_CODE_BUTTON)

        @allure.step('Кнопка "Generate code" активна, отображается код')
        def generate_code_button_active(self):
            self.element_is_visible(
                self.locators_my_details.TelegramPersonalCode
                .GENERATED_CODE_BUTTON_ACTIVE)
            self.element_is_not_visible(
                self.locators_my_details.TelegramPersonalCode
                .GENERATED_CODE_BUTTON_COPY_SUCCESS)
            self.element_is_visible(
                self.locators_my_details.TelegramPersonalCode
                .GENERATED_CODE_BUTTON_ICON)

        @allure.step('Кнопка "Generate code" выделена, код скопирован')
        def generate_code_button_copy_success(self):
            self.element_is_visible(
                self.locators_my_details.TelegramPersonalCode
                .GENERATED_CODE_BUTTON_COPY_SUCCESS)
            self.element_is_visible(
                self.locators_my_details.TelegramPersonalCode
                .GENERATED_CODE_BUTTON_ICON)

        @allure.step('Кнопка "Generate code" не выделена')
        def generate_code_button_not_pressed(self):
            self.element_is_not_visible(
                self.locators_my_details.TelegramPersonalCode
                .GENERATED_CODE_BUTTON_ACTIVE)
            self.element_is_not_visible(
                self.locators_my_details.TelegramPersonalCode
                .GENERATED_CODE_BUTTON_COPY_SUCCESS)
            self.element_is_not_visible(
                self.locators_my_details.TelegramPersonalCode
                .GENERATED_CODE_BUTTON_ICON)

        @allure.step('Проверка кнопка "Generate code" не активна, '
                     'отображается Загрузка')
        def generate_code_button_loading_telegram_personal_code(self):
            self.element_is_visible(
                self.locators_my_details.TelegramPersonalCode
                .GENERATED_CODE_BUTTON_LOADING)

        @allure.step('Проверка информационного блока на блоке '
                     '"Telegram personal code"')
        def checking_telegram_personal_code_information_window(self, language):
            assertion = Comparison()

            self.element_is_visible(
                self.locators_my_details.TelegramPersonalCode
                .INFORMATION_BUTTON_ICON_CLOSED)
            self.element_hover(
                self.locators_my_details.TelegramPersonalCode
                .INFORMATION_BUTTON)
            self.element_is_visible(
                self.locators_my_details.TelegramPersonalCode
                .INFORMATION_BUTTON_ICON_OPEN)

            information_title_text = self.get_text(
                self.locators_my_details.TelegramPersonalCode.TOOLTIP_TITLE)
            first_list_questions_title_text = self.get_text(
                self.locators_my_details.TelegramPersonalCode
                .FIRST_LIST_QUESTIONS_TOOLTIP_TITLE)
            first_subparagraph_text = self.get_text(
                self.locators_my_details.TelegramPersonalCode
                .FIRST_SUBPARAGRAPH_TOOLTIP)
            second_subparagraph_text = self.get_text(
                self.locators_my_details.TelegramPersonalCode
                .SECOND_SUBPARAGRAPH_TOOLTIP)
            third_subparagraph_text = self.get_text(
                self.locators_my_details.TelegramPersonalCode
                .THIRD_SUBPARAGRAPH_TOOLTIP)
            second_list_questions_title_text = self.get_text(
                self.locators_my_details.TelegramPersonalCode
                .SECOND_LIST_QUESTIONS_TOOLTIP_TITLE)
            first_point_text = self.get_text(
                self.locators_my_details.TelegramPersonalCode
                .FIRST_POINT_TOOLTIP)
            second_point_text = self.get_text(
                self.locators_my_details.TelegramPersonalCode
                .SECOND_POINT_TOOLTIP)
            description = self.get_text(
                self.locators_my_details.TelegramPersonalCode
                .DESCRIPTION_TOOLTIP)

            data = PROFILE_PAGE_LOCALES["telegram_personal_code"][language]

            assertion.equals(
                information_title_text, data['information_title_text'])
            assertion.equals(
                first_list_questions_title_text,
                data['first_list_questions_title_text'])
            assertion.equals(
                first_subparagraph_text, data['first_subparagraph_text'])
            assertion.equals(
                second_subparagraph_text, data['second_subparagraph_text'])
            assertion.equals(
                third_subparagraph_text, data['third_subparagraph_text'])
            assertion.equals(
                second_list_questions_title_text,
                data['second_list_questions_title_text'])
            assertion.equals(first_point_text, data['first_point_text'])
            assertion.equals(second_point_text, data['second_point_text'])
            assertion.equals(description, data['description'])

        @allure.step('Клик на кнопку "Delete Profile" на странице '
                     '"My details"')
        def click_delete_profile_button(self):
            self.click_element(self.locators_my_details.DELETE_PROFILE_BUTTON)

        @allure.step('Клик на кнопку "Log out" на странице "My details"')
        def click_log_out_button(self):
            self.click_element(self.locators_my_details.LOG_OUT_BUTTON)

        @allure.step('Кнопка "Log out" не отображается')
        def log_out_button_is_not_displayed(self):
            self.element_is_not_visible(
                self.locators_my_details.LOG_OUT_BUTTON)

        @allure.step('Кнопка "Delete Profile" отображается')
        def delete_profile_button_visible(self):
            self.element_is_visible(
                self.locators_my_details.DELETE_PROFILE_BUTTON)

        @allure.step('Кнопка "Log out" отображается')
        def log_out_button_visible(self):
            self.element_is_visible(self.locators_my_details.LOG_OUT_BUTTON)
