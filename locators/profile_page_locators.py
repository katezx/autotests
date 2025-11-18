class ProfilePageLocators:
    # text
    USER_NICKNAME = (
        "//*[contains(@class,'styles_ProfileHeaderContainer')]"
        "//*[contains(@class,'styles_userNameText')]")

    # icon
    USER_AVATAR = (
        "//*[contains(@class,'styles_ProfileHeaderContainer')]"
        "//*[contains(@class,'styles_userNameLetter')]")

    # tab button
    MENU_TAB = "//*[contains(@class,'styles_links')]"
    ACTIVE_TAB = "[contains(@style,'border-bottom')]"
    STATISTICS_TAB_BUTTON = MENU_TAB + "/a[1]"
    STATISTICS_TAB_BUTTON_ACTIVE = STATISTICS_TAB_BUTTON + ACTIVE_TAB
    ACHIEVEMENTS_TAB_BUTTON = MENU_TAB + "/a[2]"
    ACHIEVEMENTS_TAB_BUTTON_ACTIVE = ACHIEVEMENTS_TAB_BUTTON + ACTIVE_TAB
    HISTORY_TAB_BUTTON = MENU_TAB + "/a[3]"
    HISTORY_TAB_BUTTON_ACTIVE = HISTORY_TAB_BUTTON + ACTIVE_TAB
    PRIZES_TAB_BUTTON = MENU_TAB + "/a[4]"
    PRIZES_TAB_BUTTON_ACTIVE = PRIZES_TAB_BUTTON + ACTIVE_TAB
    MY_DETAILS_TAB_BUTTON = MENU_TAB + "/a[5]"
    MY_DETAILS_TAB_BUTTON_ACTIVE = MY_DETAILS_TAB_BUTTON + ACTIVE_TAB

    class ProfilePersonalPageLocators:
        # buttons
        LOG_OUT_BUTTON = ("//*[contains(@class,'styles_personalFooter')]"
                          "/*[contains(@class,'styles_personalButton')]")
        DELETE_PROFILE_BUTTON = (
            "//*[contains(@class,'styles_personalFooter')]"
            "/*[contains(@class,'styles_deleteProfile')]")

        class PersonalData:
            PERSONAL_DATA = "//*[contains(@class,'styles_infoForm')]"
            # text
            PERSONAL_DATA_TITLE = (PERSONAL_DATA
                                   + "//*[contains(@class,'styles_header')]")

            # label
            HANDLE_LABEL = "//label[contains(@for,'nickname')]"
            NAME_LABEL = "//label[contains(@for,'first_name')]"
            SURNAME_LABEL = "//label[contains(@for,'last_name')]"
            DATA_OF_BIRTH_LABEL = "//label[contains(@for,'birthDate')]"
            GENDER_LABEL = ("//*[contains(@class,'styles_genderContainer')]"
                            "/span")

            # inputs
            HANDLE_INPUT = "input[id='nickname']"
            NAME_INPUT = "input[id='first_name']"
            SURNAME_INPUT = "input[id='last_name']"
            DATA_OF_BIRTH_INPUT = "input[id='birthDate']"
            MALE_RADIO_BUTTON_INPUT = "input[id='gender-M']"
            FEMALE_RADIO_BUTTON_INPUT = "input[id='gender-F']"
            OTHER_RADIO_BUTTON_INPUT = "input[id='gender-O']"

            # radio button
            MALE_RADIO_BUTTON = "//*[contains(@for,'gender-M')]"
            FEMALE_RADIO_BUTTON = "//*[contains(@for,'gender-F')]"
            OTHER_RADIO_BUTTON = "//*[contains(@for,'gender-O')]"

            # error message
            HANDLE_ERRORS = (
                    HANDLE_LABEL
                    + "/../..//*[contains(@class,'styles_errorText')]")
            NAME_ERRORS = (NAME_LABEL
                           + "/../..//*[contains(@class,'styles_errorText')]")
            SURNAME_ERRORS = (
                    SURNAME_LABEL
                    + "/../..//*[contains(@class,'styles_errorText')]")
            DATA_OF_BIRTH_ERRORS = (
                    DATA_OF_BIRTH_LABEL
                    + "/../..//*[contains(@class,'styles_errorText')]")
            DATA_OF_BIRTH_NOT_FILLED_IN_ERROR = (
                "//*[contains(@class,'styles_birthdayNotificationText')]")

            # error icon
            HANDLE_ERROR_ICON = (HANDLE_LABEL
                                 + "/../..//img[contains(@alt,'Error Icon')]")
            NAME_ERROR_ICON = (NAME_LABEL
                               + "/../..//img[contains(@alt,'Error Icon')]")
            SURNAME_ERROR_ICON = (SURNAME_LABEL
                                  + "/../..//img[contains(@alt,'Error Icon')]")
            DATA_OF_BIRTH_ERROR_ICON = (
                    DATA_OF_BIRTH_LABEL
                    + "/../..//img[contains(@alt,'Error Icon')]")
            DATA_OF_BIRTH_NOT_FILLED_IN_ERROR_ICON = (
                "//*[contains(@class,'styles_birthdayNotification')]"
                "//img[contains(@alt,'error icon')]")

            # success icon
            HANDLE_SUCCESS_ICON = (
                    HANDLE_LABEL
                    + "/../..//img[contains(@alt,'All Good Icon')]")
            NAME_SUCCESS_ICON = (
                    NAME_LABEL
                    + "/../..//img[contains(@alt,'All Good Icon')]")
            SURNAME_SUCCESS_ICON = (
                    SURNAME_LABEL
                    + "/../..//img[contains(@alt,'All Good Icon')]")
            DATA_OF_BIRTH_SUCCESS_ICON = (
                    DATA_OF_BIRTH_LABEL
                    + "/../..//img[contains(@alt,'All Good Icon')]")

            # buttons
            SAVE_BUTTON = ("//*[contains(@class,'styles_personalInfoButtons')]"
                           "/button[1]")
            CANCEL_BUTTON = (
                "//*[contains(@class,'styles_personalInfoButtons')]/button[2]")
            EDIT_BUTTON = (
                "//*[contains(@class,'styles_personalInfoButtons')]/button[1]")
            SAVE_BUTTON_TEXT = SAVE_BUTTON + "//p"
            EDIT_BUTTON_TEXT = EDIT_BUTTON + "//p"

            # button icon
            SAVE_BUTTON_ICON = (SAVE_BUTTON
                                + "//img[@alt='black checkmark icon']")
            EDIT_BUTTON_ICON = EDIT_BUTTON + "//img[@alt='edit icon']"

            # buttons loading
            SAVE_BUTTON_LOADING = (SAVE_BUTTON
                                   + "/*[contains(@class,'styles_loader')]")

        class Email:
            EMAIL = "//*[contains(@class,'styles_email')]"
            INPUTS = EMAIL + "/*[contains(@class,'styles_personalInput')]"
            # text
            EMAIL_TITLE = (
                    EMAIL
                    + "//*[contains(@class,'styles_personalItemHeader')]")

            # label
            EMAIL_LABEL = INPUTS + "//label"

            # inputs
            EMAIL_INPUT = INPUTS + "//input"

        class Password:
            PASSWORD = "//*[contains(@class,'styles_password')]"
            # text
            PASSWORD_TITLE = (
                    PASSWORD
                    + "//*[contains(@class,'styles_personalItemHeader')]")

            # buttons
            RESET_PASSWORD_BUTTON = (
                    PASSWORD
                    + "/*[contains(@class,'styles_personalInput')]//button")
            RESET_PASSWORD_BUTTON_TEXT = RESET_PASSWORD_BUTTON + "/p"

            # button icon
            RESET_PASSWORD_BUTTON_ICON = (
                    RESET_PASSWORD_BUTTON
                    + "/*[contains(@class,'styles_IconContainer')]")

        class Share:
            SHARE = "//*[contains(@class,'styles_share')]"
            # text
            SHARE_TITLE = (
                    SHARE
                    + "//*[contains(@class,'styles_personalItemHeader')]")

            # buttons
            SHARE_LINK_BUTTON = (
                    SHARE
                    + "/*[contains(@class,'styles_personalInput')]//button")
            SHARE_LINK_BUTTON_TEXT = SHARE_LINK_BUTTON + "/p"

            # button icon
            SHARE_LINK_BUTTON_ICON = (
                    SHARE_LINK_BUTTON
                    + "/*[contains(@class,'styles_IconContainer')]")

        class TelegramPersonalCode:
            TELEGRAM_PERSONAL_CODE = (
                "//*[contains(@class,'styles_personalTg')]")
            TELEGRAM_PERSONAL_CODE_HEADER = (
                    TELEGRAM_PERSONAL_CODE
                    + "//*[contains(@class,'styles_personalItemHeader')]")
            INFORMATION_TOOLTIP = (
                "//*[contains(@class,'styles_personalTgList')]")
            # text
            TELEGRAM_PERSONAL_CODE_TITLE = TELEGRAM_PERSONAL_CODE_HEADER + "/p"
            TOOLTIP_TITLE = INFORMATION_TOOLTIP + "/h4"
            FIRST_LIST_QUESTIONS_TOOLTIP_TITLE = INFORMATION_TOOLTIP + "/p[1]"
            FIRST_SUBPARAGRAPH_TOOLTIP = INFORMATION_TOOLTIP + "/ul/li[1]"
            SECOND_SUBPARAGRAPH_TOOLTIP = INFORMATION_TOOLTIP + "/ul/li[2]"
            THIRD_SUBPARAGRAPH_TOOLTIP = INFORMATION_TOOLTIP + "/ul/li[3]"
            SECOND_LIST_QUESTIONS_TOOLTIP_TITLE = INFORMATION_TOOLTIP + "/p[2]"
            FIRST_POINT_TOOLTIP = INFORMATION_TOOLTIP + "/ol/li[1]"
            SECOND_POINT_TOOLTIP = INFORMATION_TOOLTIP + "/ol/li[2]"
            DESCRIPTION_TOOLTIP = INFORMATION_TOOLTIP + "/p[3]/p"

            # buttons
            GENERATE_CODE_BUTTON = (
                    TELEGRAM_PERSONAL_CODE
                    + "/*[contains(@class,'styles_personalInput')]//button")
            GENERATED_CODE_BUTTON_TEXT = GENERATE_CODE_BUTTON + "/p"
            GENERATED_CODE_BUTTON_ACTIVE = (
                    GENERATE_CODE_BUTTON
                    + "[contains(@class,'styles_active')]")
            GENERATED_CODE_BUTTON_COPY_SUCCESS = (
                    GENERATE_CODE_BUTTON
                    + "[contains(@class,'styles_copySucces')]")
            INFORMATION_BUTTON = TELEGRAM_PERSONAL_CODE_HEADER + "/button"

            # button icon
            INFORMATION_BUTTON_ICON_OPEN = (TELEGRAM_PERSONAL_CODE_HEADER
                                            + "/button[@data-state='open']")
            INFORMATION_BUTTON_ICON_CLOSED = (
                    TELEGRAM_PERSONAL_CODE_HEADER
                    + "/button[@data-state='closed']")
            GENERATED_CODE_BUTTON_ICON = (
                    GENERATE_CODE_BUTTON
                    + "/*[contains(@class,'styles_IconContainer')]")

            # buttons loading
            GENERATED_CODE_BUTTON_LOADING = (
                    GENERATE_CODE_BUTTON
                    + "/*[contains(@class,'styles_loader')]")
