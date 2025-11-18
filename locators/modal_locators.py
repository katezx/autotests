

class ModalLocatorsCookieLocators:
    # modal
    COOKIE_MODAL = "//*[contains(@class,'styles_container__czEPc')]"

    # buttons
    BUTTON_CONTINUE = "//*[contains(@class,'styles_footer')]/button"
    BUTTON_LEARN_MORE = "//*[contains(@class,'styles_footer')]/a"
    BUTTON_CLOSE = "//*[contains(@class,'styles__loseBtn')]"

    # text
    TEXT_MODAL_COOKIE = "//*[contains(@class,'styles_container__czEPc')]/p"
    HYPERLINK = "//*[contains(@class,'styles_container__czEPc')]/p/a"


class ModalLocatorsWarningTooltipLocators:
    # modal
    WARING_TOOLTIP_MODAL = "//*[@class='WarningTooltip_container__FeFja']"

    # buttons
    BUTTON_CONTINUE = "//*[@class='WarningTooltip_button__AuP7D']"

    # text
    TEXT_MODAL_WARING_TOOLTIP = "//*[@class='WarningTooltip_text__Mj8_U']"


class ToastifyLocators:
    TOASTIFY = "//*[contains(@class,'Toastify__toast-container')]/div"

    # text
    TOASTIFY_MESSAGE = TOASTIFY + "/div/div[2]"

    # button
    TOASTIFY_CLOSE = TOASTIFY + "//button"

    # icon
    TOASTIFY_ICON_SUCCESS = (TOASTIFY
                             + "//*[contains(@fill,'var("
                               "--toastify-icon-color-success)')]")
    TOASTIFY_ICON_ERROR = (TOASTIFY
                           + "//*[contains(@fill,'var("
                             "--toastify-icon-color-error)')]")

    # progress bar
    TOASTIFY_PROGRESS_BAR_SUCCESS = (TOASTIFY
                                     + "//*[@role='progressbar'][contains("
                                       "@class,"
                                       "'Toastify__progress-bar--success')]")
    TOASTIFY_PROGRESS_BAR_ERROR = (TOASTIFY
                                   + "//*[@role='progressbar'][contains("
                                     "@class,"
                                     "'Toastify__progress-bar--error')]")


class InformationModalWindowLocators:
    MODAL_WINDOW = ("//*[contains(@class,'ReactModal__Content "
                    "ReactModal__Content--after-open "
                    "styles_modalCommonStyle')]")

    # text
    TITLE = "//*[contains(@class,'styles_modalTitle')]"
    DESCRIPTION = "//*[contains(@class,'styles_notificationText')]"

    # button
    OK_BUTTON = "//*[contains(@class,'styles_modalButtonsWrapper')]/button"
    CLOSING_BUTTON = "//*[contains(@class,'styles_modalCloseBtn')]"

    # icon
    SUCCESSFUL_ICON = ("//*[contains(@class,'styles_modalImage')][contains("
                       "@class,'styles_IconContainer')]/img[contains(@alt,"
                       "'check')]")
    EXCLAMATION_POINT_ICON = "//img[@alt='circle alert icon']"


class PrizeSubmissionFormModalWindowLocators:
    PRIZE_SUBMISSION_FORM_MODAL_WINDOW = ("//input[contains(@name,"
                                          "'name')]/../../../../../..")

    # text
    PRIZE_SUBMISSION_FROM_TITLE = "//*[contains(@class,'styles_modalTitle')]"
    PRIZE_SUBMISSION_FROM_DESCRIPTION = ("//*[contains(@class,"
                                         "'styles_notificationText')]")

    # label
    NAME_SURNAME_LABEL = ("//*[contains(@class,'styles_modalForm')]/div["
                          "2]/label")
    ID_NUMBER_LABEL = "//*[contains(@class,'styles_modalForm')]/div[3]/label"
    RECIPIENT_ADDRESS_LABEL = ("//*[contains(@class,'styles_modalForm')]/div["
                               "4]/label")
    PHONE_NUMBER_LABEL = ("//*[contains(@class,'styles_modalForm')]/div["
                          "5]/label")
    EMAIL_LABEL = "//*[contains(@class,'styles_modalForm')]/div[6]/label"
    REVIEW_LABEL = "//*[contains(@class,'styles_modalForm')]/div[7]/label"

    # inputs
    NAME_SURNAME = "input[name='name']"
    ID_NUMBER = "input[name='id_number']"
    RECIPIENT_ADDRESS = "textarea[name='address']"
    PHONE_NUMBER = "input[name='phone']"
    EMAIL = "input[name='email']"
    REVIEW = "textarea[name='feedback']"

    # error icon
    NAME_SURNAME_ERROR_ICON = ("//input[@name='name']/..//img[@alt='error "
                               "icon']")
    ID_NUMBER_ERROR_ICON = ("//input[@name='id_number']/..//img[@alt='error "
                            "icon']")
    RECIPIENT_ADDRESS_ERROR_ICON = ("//textarea[@name='address']/..//img["
                                    "@alt='error icon']")
    PHONE_NUMBER_ERROR_ICON = ("//input[@name='phone']/..//img[@alt='error "
                               "icon']")
    EMAIL_ERROR_ICON = "//input[@name='email']/..//img[@alt='error icon']"
    REVIEW_ERROR_ICON = ("//textarea[@name='feedback']/..//img[@alt='error "
                         "icon']")

    # error message
    NAME_SURNAME_ERROR = "//input[@name='name']/../../div[2]/p"
    ID_NUMBER_ERROR = "//input[@name='id_number']/../../div[2]/p"
    RECIPIENT_ADDRESS_ERROR = "//textarea[@name='address']/../../div[2]/p"
    PHONE_NUMBER_ERROR = "//input[@name='phone']/../../div[2]/p"
    EMAIL_ERROR = "//input[@name='email']/../../div[2]/p"
    REVIEW_ERROR = "//textarea[@name='feedback']/../../div[2]/p"

    # button
    SEND_BUTTON = "//*[contains(@class,'styles_modalButtonsWrapper')]/button"
    CLOSING_BUTTON = "//*[contains(@class,'styles_modalCloseBtn')]"
    SEND_BUTTON_DISABLED = ("//*[contains(@class,"
                            "'styles_modalButtonsWrapper')]/button[@disabled]")
    # buttons loading
    SEND_BUTTON_LOADING = ("//*[contains(@class,"
                           "'styles_modalButtonsWrapper')]/button/*["
                           "contains(@class,'styles_loader')]")


class ResetPasswordModalWindowLocators:
    RESET_PASSWORD_MODAL_WINDOW = ("//input[contains(@name,"
                                   "'newPassword')]/../../../../../..")

    # text
    RESET_PASSWORD_TITLE = "//*[contains(@class,'styles_modalTitle')]"

    # inputs
    OLD_PASSWORD_INPUT = "//input[@name='currentPassword']"
    NEW_PASSWORD_INPUT = "//input[@name='newPassword']"
    RE_ENTER_NEW_PASSWORD_INPUT = "//input[@name='newPasswordConfirmation']"
    RE_ENTER_PASSWORD_INPUT = "//input[@name='repeatPassword']"
    SHOW_OLD_PASSWORD_INPUT = OLD_PASSWORD_INPUT + "[@type='text']"
    SHOW_NEW_PASSWORD_INPUT = NEW_PASSWORD_INPUT + "[@type='text']"
    SHOW_RE_ENTER_NEW_PASSWORD_INPUT = (RE_ENTER_NEW_PASSWORD_INPUT
                                        + "[@type='text']")
    SHOW_RE_ENTER_PASSWORD_INPUT = (RE_ENTER_PASSWORD_INPUT
                                    + "[@type='text']")
    HIDE_OLD_PASSWORD_INPUT = OLD_PASSWORD_INPUT + "[@type='password']"
    HIDE_NEW_PASSWORD_INPUT = NEW_PASSWORD_INPUT + "[@type='password']"
    HIDE_RE_ENTER_NEW_PASSWORD_INPUT = (RE_ENTER_NEW_PASSWORD_INPUT
                                        + "[@type='password']")
    HIDE_RE_ENTER_PASSWORD_INPUT = (RE_ENTER_PASSWORD_INPUT
                                    + "[@type='password']")

    # label
    OLD_PASSWORD_LABEL = OLD_PASSWORD_INPUT + "/../../label"
    NEW_PASSWORD_LABEL = NEW_PASSWORD_INPUT + "/../../label"
    RE_ENTER_NEW_PASSWORD_LABEL = RE_ENTER_NEW_PASSWORD_INPUT + "/../../label"
    RE_ENTER_PASSWORD_LABEL = RE_ENTER_PASSWORD_INPUT + "/../../label"

    # error icon
    OLD_PASSWORD_ERROR_ICON = (OLD_PASSWORD_INPUT
                               + "/../div//*[contains(@alt,'error icon')]")
    NEW_PASSWORD_ERROR_ICON = (NEW_PASSWORD_INPUT
                               + "/../div//*[contains(@alt,'error icon')]")
    PASSWORD_ERROR_ICON = (NEW_PASSWORD_INPUT
                           + "/../div//*[contains(@alt,'Error icon')]")
    RE_ENTER_NEW_PASSWORD_ERROR_ICON = (
            RE_ENTER_NEW_PASSWORD_INPUT
            + "/../div//*[contains(@alt,'error icon')]")
    RE_ENTER_PASSWORD_ERROR_ICON = (
            RE_ENTER_PASSWORD_INPUT
            + "/../div//*[contains(@alt,'error icon')]")

    # eye icon
    SHOW_OLD_PASSWORD_ICON = (OLD_PASSWORD_INPUT
                              + "/../div//*[@alt='password show icon']")
    SHOW_NEW_PASSWORD_ICON = (NEW_PASSWORD_INPUT
                              + "/../div//*[@alt='password show icon']")
    SHOW_RE_ENTER_NEW_PASSWORD_ICON = (
            RE_ENTER_NEW_PASSWORD_INPUT
            + "/../div//*[@alt='password show icon']")
    SHOW_RE_ENTER_PASSWORD_ICON = (RE_ENTER_PASSWORD_INPUT
                                   + "/../div//*[@alt='password show icon']")

    # error message
    OLD_PASSWORD_ERROR = (OLD_PASSWORD_INPUT
                          + "/../../*[contains(@class,"
                            "'styles_modalInputWrapper__error')]/p")
    NEW_PASSWORD_ERROR = (
            NEW_PASSWORD_INPUT
            + "/../../*[contains(@class,'styles_modalInputWrapper__error')]/p")
    RE_ENTER_NEW_PASSWORD_ERROR = (
            RE_ENTER_NEW_PASSWORD_INPUT
            + "/../../*[contains(@class,'styles_modalInputWrapper__error')]/p")
    RE_ENTER_PASSWORD_ERROR = (
            RE_ENTER_PASSWORD_INPUT
            + "/../../*[contains(@class,'styles_modalInputWrapper__error')]/p")

    # button
    RESET_PASSWORD_BUTTON = ("//*[contains(@class,"
                             "'styles_modalButtonsWrapper')]/button")
    CLOSING_BUTTON = "//*[contains(@class,'styles_modalCloseBtn')]"

    # buttons loading
    RESET_PASSWORD_BUTTON_LOADING = (RESET_PASSWORD_BUTTON
                                     + "/*[contains(@class,'styles_loader')]")


class DeleteProfileModalWindowLocators:
    DELETE_PROFILE_MODAL_WINDOW = "//input[@name='password']/../../../../../.."

    # text
    DELETE_PROFILE_TITLE = "//*[contains(@class,'styles_modalTitle')]"
    DELETE_PROFILE_DESCRIPTION = ("//*[contains(@class,"
                                  "'styles_notificationText')]")

    # inputs
    PASSWORD_INPUT = "//input[@name='password']"
    SHOW_PASSWORD_INPUT = PASSWORD_INPUT + "[@type='text']"
    HIDE_PASSWORD_INPUT = PASSWORD_INPUT + "[@type='password']"

    # label
    PASSWORD_LABEL = PASSWORD_INPUT + "/../../label"

    # error icon
    PASSWORD_ERROR_ICON = (PASSWORD_INPUT
                           + "/../div//*[contains(@alt,'error icon')]")

    # error message
    PASSWORD_ERROR = (PASSWORD_INPUT
                      + "/../../*[contains(@class,"
                        "'styles_modalInputWrapper__error')]/p")

    # button
    DELETE_BUTTON = ("//*[contains(@class,"
                     "'styles_modalButtonsWrapper')]/button[1]")
    CLOSING_BUTTON = "//*[contains(@class,'styles_modalCloseBtn')]"
    CANCEL_BUTTON = ("//*[contains(@class,"
                     "'styles_modalButtonsWrapper')]/button[2]")
    RESTORE_PASSWORD_BUTTON = "//*[contains(@class,'styles_forgot')]"

    # buttons loading
    DELETE_BUTTON_LOADING = (DELETE_BUTTON
                             + "/*[contains(@class,'styles_loader')]")

    # eye icon
    SHOW_PASSWORD_ICON = (PASSWORD_INPUT
                          + "/../div//*[@alt='password show icon']")

    # icon
    TRASH_ICON = "//img[@alt='trash icon']"


class RemoteProfileModalWindowLocators:
    REMOTE_PROFILE_MODAL_WINDOW = "//img[@alt='trash icon']/../../../../.."

    # text
    REMOTE_PROFILE_TITLE = "//*[contains(@class,'styles_modalTitle')]"
    REMOTE_PROFILE_DESCRIPTION = ("//*[contains(@class,"
                                  "'styles_notificationText')][1]")
    REMOTE_PROFILE_TEXT = "//*[contains(@class,'styles_notificationText')][2]"
    DAYS_UNTIL_DELETION = ("//*[contains(@class,"
                           "'styles_modalTextOverlay')]/span")

    # button
    CLOSING_BUTTON = "//*[contains(@class,'styles_modalCloseBtn')]"
    RESTORE_MY_PROFILE_BUTTON = ("//*[contains(@class,"
                                 "'styles_modalButtonsWrapper')]/button")

    # buttons loading
    RESTORE_MY_PROFILE_BUTTON_LOADING = (
            RESTORE_MY_PROFILE_BUTTON
            + "/*[contains(@class,'styles_loader')]")

    # icon
    TRASH_ICON = "//img[@alt='trash icon']"


class RecoverPasswordModalWindowLocators:
    RECOVER_PASSWORD_MODAL_WINDOW = "//input[@name='email']/../../../../../.."

    # text
    RECOVER_PASSWORD_TITLE = "//*[contains(@class,'styles_modalTitle')]"

    # inputs
    EMAIL_INPUT = "//input[@name='email']"

    # label
    EMAIL_LABEL = EMAIL_INPUT + "/../../label"

    # error icon
    EMAIL_ERROR_ICON = EMAIL_INPUT + "/../div//*[contains(@alt,'error icon')]"

    # error message
    EMAIL_ERROR = EMAIL_INPUT + ("/../../*[contains(@class,"
                                 "'styles_modalInputWrapper__error')]/p")

    # button
    RECOVER_BUTTON = ("//*[contains(@class,"
                      "'styles_modalButtonsWrapper')]/button")
    CLOSING_BUTTON = "//*[contains(@class,'styles_modalCloseBtn')]"

    # buttons loading
    RECOVER_BUTTON_LOADING = (RECOVER_BUTTON
                              + "/*[contains(@class,'styles_loader')]")
