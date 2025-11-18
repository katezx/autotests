

class LoginRegisterModalLocators:

    # modal
    LOGIN_REGISTER_MODAL = ("//*[contains(@class,"
                            "'styles_RegisterLoginModalBackground')]/div")

    # buttons
    LOGIN_REGISTER_BUTTON = ("//*[contains(@class,"
                             "'styles_RegisterLoginModalBackground')]//*["
                             "contains(@class,'styles_button')]")
    PASSWORD_RESTORE_BUTTON = ("//*[contains(@class,'styles_LoginWrapper')]"
                               "/span")
    LOGIN_GOOGLE_BUTTON = ("//*[contains(@class,'styles_SocialsButton')]"
                           "//img[contains(@alt, 'google icon')]")
    CLOSING_BUTTON = ("//*[contains(@class,"
                      "'styles_RegisterLoginModalContainer__closeButton')]")

    # login and registration tab
    ACTIVE_TAB = ("//h2[contains(@class, "
                  "'styles_RegisterLoginModalContainer__activeTab')]")
    LOGIN_TAB = ("//*[contains(@class,"
                 "'styles_RegisterLoginModalContainer__header')]/h2[1]")
    REGISTRATION_TAB = ("//*[contains(@class,"
                        "'styles_RegisterLoginModalContainer__header')]/h2[2]")

    # buttons disabled
    LOGIN_BUTTON_DISABLED = ("//*[contains(@class,"
                             "'styles_RegisterLoginModalBackground')]//*["
                             "contains(@class,'styles_button')][@disabled]")

    # buttons loading
    LOGIN_REGISTER_BUTTON_LOADING = ("//*[contains(@class,"
                                     "'styles_RegisterLoginModalBackground"
                                     "')]//*[contains(@class,"
                                     "'styles_button')]/*[contains(@class,"
                                     "'styles_loader')]")

    # inputs
    EMAIL_INPUTS = "input[id='email']"
    PASSWORD_INPUTS = "input[id='password']"
    HANDLE_INPUTS = "input[id='nickname']"
    NAME_INPUTS = "input[id='first_name']"
    SURNAME_INPUTS = "input[id='last_name']"
    DATA_OF_BIRTH_INPUTS = "input[id='birthDate']"
    RE_ENTER_PASSWORD_INPUTS = "input[id='passwordConfirmation']"

    # radio input
    MALE_RADIO_INPUTS = "//*[contains(@for,'gender-M')]"
    FEMALE_RADIO_INPUTS = "//*[contains(@for,'gender-F')]"
    OTHER_RADIO_INPUTS = "//*[contains(@for,'gender-O')]"

    # label
    EMAIL_LABEL = "label[for='email']"
    PASSWORD_LABEL = "label[for='password']"
    HANDLE_LABEL = "label[for='nickname']"
    NAME_LABEL = "label[for='first_name']"
    SURNAME_LABEL = "label[for='last_name']"
    DATA_OF_BIRTH_LABEL = "label[for='birthDate']"
    RE_ENTER_PASSWORD_LABEL = "label[for='passwordConfirmation']"
    GENDER_LABEL = ("//*[contains(@class,"
                    "'styles_registrationForm__gender')]/../label")

    # error message
    LOGIN_ERRORS = "//*[contains(@class, 'styles_LoginWrapper__errors')]"
    EMAIL_ERRORS = "//*[contains(@for,'email')]/../div[2]/p"
    PASSWORD_ERRORS = "//*[@for='password']/../div[2]/p"
    HANDLE_ERRORS = "//*[contains(@for,'nickname')]/../div[2]/p"
    NAME_ERRORS = "//*[contains(@for,'first_name')]/../div[2]/p"
    SURNAME_ERRORS = "//*[contains(@for,'last_name')]/../div[2]/p"
    DATA_OF_BIRTH_ERRORS = "//*[contains(@for,'birthDate')]/../div[2]/p"
    RE_ENTER_PASSWORD_ERRORS = ("//*[contains(@for,"
                                "'passwordConfirmation')]/../div[2]/p")

    # error icon
    EMAIL_ERROR_ICON = ("//*[@id='email']/../div/div/img[contains(@alt,'error "
                        "icon')]")
    PASSWORD_ERROR_ICON = ("//*[@id='password']/../div/div/img[contains(@alt,"
                           "'error icon')]")
    HANDLE_ERROR_ICON = ("//*[@id='nickname']/../div/div/img[contains(@alt,"
                         "'error icon')]")
    NAME_ERROR_ICON = ("//*[@id='first_name']/../div/div/img[contains(@alt,"
                       "'error icon')]")
    SURNAME_ERROR_ICON = ("//*[@id='last_name']/../div/div/img[contains(@alt,"
                          "'error icon')]")
    DATA_OF_BIRTH_ERROR_ICON = ("//*[@id='birthDate']/../div/div/img["
                                "contains(@alt,'error icon')]")
    RE_ENTER_PASSWORD_ERROR_ICON = ("//*[@id='passwordConfirmation']/../div"
                                    "/div/img[contains(@alt,'error icon')]")

    # success icon
    EMAIL_SUCCESS_ICON = ("//*[@id='email']/../div/div/img[contains(@alt,"
                          "'all good icon')]")
    PASSWORD_SUCCESS_ICON = ("//*[@id='password']/../div/div/img[contains("
                             "@alt,'all good icon')]")
    HANDLE_SUCCESS_ICON = ("//*[@id='nickname']/../div/div/img[contains(@alt,"
                           "'success icon')]")
    NAME_SUCCESS_ICON = ("//*[@id='first_name']/../div/div/img[contains(@alt,"
                         "'success icon')]")
    SURNAME_SUCCESS_ICON = ("//*[@id='last_name']/../div/div/img[contains("
                            "@alt,'all good icon')]")
    DATA_OF_BIRTH_SUCCESS_ICON = ("//*[@id='birthDate']/../div/div/img["
                                  "contains(@alt,'all good icon')]")
    RE_ENTER_PASSWORD_SUCCESS_ICON = ("//*[@id='passwordConfirmation']/../div"
                                      "/div/img[contains(@alt,'all good "
                                      "icon')]")

    # password show
    PASSWORD_SHOW = ("//*[@id='password']/../div/div/img[contains(@alt,"
                     "'password show icon')]")
    RE_ENTER_PASSWORD_SHOW = ("//*[@id='passwordConfirmation']/../div/div"
                              "/img[contains(@alt,'password show icon')]")

    # checkbox
    USER_AGREEMENT_CHECKBOX = "input[id='isCheckedUserAgreement']"
    COMPETITION_RULES_CHECKBOX = "input[id='competition-rules-checkbox']"
    AD_INFO_CHECKBOX = "input[id='ad-info-checkbox']"

    # checkbox enabled
    USER_AGREEMENT_CHECKBOX_ENABLED = ("//input[@id='isCheckedUserAgreement"
                                       "'][contains(@class,"
                                       "'styles_checkboxSelected')]")
    COMPETITION_RULES_CHECKBOX_ENABLED = ("//input[@id='competition-rules"
                                          "-checkbox'][contains(@class,"
                                          "'styles_checkboxSelected')]")
    AD_INFO_CHECKBOX_ENABLED = ("//input[@id='ad-info-checkbox'][contains("
                                "@class,'styles_checkboxSelected')]")

    # error checkbox
    USER_AGREEMENT_CHECKBOX_ERROR = ("//input[@id='isCheckedUserAgreement']["
                                     "contains(@class,"
                                     "'styles_checkboxError')]")
    COMPETITION_RULES_CHECKBOX_ERROR = ("//input[@id='competition-rules"
                                        "-checkbox'][contains(@class,"
                                        "'styles_checkboxError')]")

    # checkbox text
    USER_AGREEMENT_TEXT = "//label[@for='isCheckedUserAgreement']/h3"
    COMPETITION_RULES_TEXT = "//label[@for='competition-rules-checkbox']/h3"
    AD_INFO_TEXT = "//label[@for='ad-info-checkbox']/h3"

    # Banner desktop
    BANNER_LOGIN_REGISTER_MODAL = ("//*[contains(@class,"
                                   "'styles_RegisterLoginModalBackground"
                                   "')]/div[1]/div[1]/div[1]")
    FIRST_BANNER_LOGIN_REGISTER_MODAL = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div["
        "1]/div[1]/div[1]/div[1]")
    FIRST_BANNER_LOGIN_REGISTER_MODAL_TITLE_TEXT = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div["
        "1]/div[1]/div[1]/div[1]/div/h3")
    FIRST_BANNER_LOGIN_REGISTER_MODAL_TEXT = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div["
        "1]/div[1]/div[1]/div[1]/div/p")

    SECOND_BANNER_LOGIN_REGISTER_MODAL = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div["
        "1]/div[1]/div[1]/div[2]")
    SECOND_BANNER_LOGIN_REGISTER_MODAL_TITLE_TEXT = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div["
        "1]/div[1]/div[1]/div[2]/div/h3")
    SECOND_BANNER_LOGIN_REGISTER_MODAL_TEXT = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div["
        "1]/div[1]/div[1]/div[2]/div/p")

    THIRD_BANNER_LOGIN_REGISTER_MODAL = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div["
        "1]/div[1]/div[1]/div[3]")
    THIRD_BANNER_LOGIN_REGISTER_MODAL_TITLE_TEXT = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div["
        "1]/div[1]/div[1]/div[3]/div/h3")
    THIRD_BANNER_LOGIN_REGISTER_MODAL_TEXT = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div["
        "1]/div[1]/div[1]/div[3]/div/p")

    # Banner mobile, screen resolution is less than 1360
    BANNER_LOGIN_REGISTER_MODAL_MOBILE = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div"
        "/div[1]/div")
    FIRST_BANNER_LOGIN_REGISTER_MODAL_MOBILE = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div"
        "/div[1]/div/div[1]/div[1]/div[1]")
    FIRST_BANNER_LOGIN_REGISTER_MODAL_TITLE_TEXT_MOBILE = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div"
        "/div[1]/div/div[1]/div[1]/div[1]/div/div/h3")
    FIRST_BANNER_LOGIN_REGISTER_MODAL_TEXT_MOBILE = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div"
        "/div[1]/div/div[1]/div[1]/div[1]/div/div/p")

    SECOND_BANNER_LOGIN_REGISTER_MODAL_MOBILE = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div"
        "/div[1]/div/div[1]/div[1]/div[2]")
    SECOND_BANNER_LOGIN_REGISTER_MODAL_TITLE_TEXT_MOBILE = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div"
        "/div[1]/div/div[1]/div[1]/div[2]/div/div/h3")
    SECOND_BANNER_LOGIN_REGISTER_MODAL_TEXT_MOBILE = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div"
        "/div[1]/div/div[1]/div[1]/div[2]/div/div/p")

    THIRD_BANNER_LOGIN_REGISTER_MODAL_MOBILE = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div"
        "/div[1]/div/div[1]/div[1]/div[3]")
    THIRD_BANNER_LOGIN_REGISTER_MODAL_TITLE_TEXT_MOBILE = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div"
        "/div[1]/div/div[1]/div[1]/div[3]/div/div/h3")
    THIRD_BANNER_LOGIN_REGISTER_MODAL_TEXT_MOBILE = (
        "//*[contains(@class,'styles_RegisterLoginModalBackground')]/div"
        "/div[1]/div/div[1]/div[1]/div[3]/div/div/p")

    # Hyperlink to agreements
    USER_AGREEMENT_HYPERLINK = "//label[@for='isCheckedUserAgreement']/h3/a[1]"
    PRIVACY_POLICY_HYPERLINK = "//label[@for='isCheckedUserAgreement']/h3/a[2]"
    CONTENT_RULES_HYPERLINK = "//label[@for='competition-rules-checkbox']/h3/a"
