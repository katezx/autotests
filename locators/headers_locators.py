
class HeadersLocators:
    HEADER_EDUCATION = "//*[contains(@class,'styles_educationHeader')]"

    PROFILE_MENU = "//*[@id='HeaderProfileNameContainer']"
    PROFILE_MENU_OPEN = PROFILE_MENU + ("/*[contains(@class,"
                                        "'styles_headerProfileDropdownDrop')]")

    LANGUAGE_MENU = "//*[contains(@class,'styles_dropdown')][@role='menu']"

    # buttons
    NOTIFICATION_BUTTON = "//*[@id='NotificationIconContainer']"
    HEADER_MAIN_LOGO_BUTTON = "//img[contains(@alt,'Main logo desktop icon')]"
    HEADER_COIN_USERS_BALANCE_BUTTON = ("//*[contains(@rel,'alternate')]["
                                        "contains(@class,'styles_balance')]")
    LANGS_MENU_BUTTON = "//img[contains(@alt,'Planet Language icon')]/../../.."

    # buttons desktop
    HEADER_FAQ_BUTTON = "//*[contains(@class,'styles_faq')]"
    PREDICTIONS_BUTTON = "//*[contains(@class,'styles_navigation')]/a[1]"
    RANKINGS_BUTTON = "//*[contains(@class,'styles_navigation')]/a[2]"
    WINNERS_BUTTON = "//*[contains(@class,'styles_navigation')]/a[3]"
    PRIZES_BUTTON = "//*[contains(@class,'styles_navigation')]/a[4]"

    # buttons profile menu
    PROFILE_MENU_BUTTON = "//*[@id='HeaderProfileArrow']"
    PROFILE_MENU_BUTTON_UP = (PROFILE_MENU_BUTTON
                              + "[contains(@class,"
                                "'styles_headerProfileDropdownArrowUp')]")
    PROFILE_MENU_BUTTON_DOWN = (PROFILE_MENU_BUTTON
                                + "[contains(@class,"
                                  "'styles_headerProfileDropdownArrowDown')]")
    PROFILE_MENU_ACTIVE = PROFILE_MENU + "[contains(@class,'styles_active')]"
    STATISTICS_BUTTON = PROFILE_MENU_OPEN + "/li[2]"
    ACHIEVEMENTS_BUTTON = PROFILE_MENU_OPEN + "/li[3]"
    HISTORY_BUTTON = PROFILE_MENU_OPEN + "/li[4]"
    MY_PRIZES_BUTTON = PROFILE_MENU_OPEN + "/li[5]"
    MY_DETAILS_BUTTON = PROFILE_MENU_OPEN + "/li[6]"
    LOG_OUT_BUTTON = PROFILE_MENU_OPEN + "/li[7]"

    # buttons language menu
    LANGUAGE_EN_BUTTON = LANGUAGE_MENU + "/div/button[1]"
    LANGUAGE_AR_BUTTON = LANGUAGE_MENU + "/div/button[2]"
    LANGUAGE_EN_BUTTON_ACTIVE = (LANGUAGE_EN_BUTTON
                                 + "//img[@alt='Check Mark Menu Icon']")
    LANGUAGE_AR_BUTTON_ACTIVE = (LANGUAGE_AR_BUTTON
                                 + "//img[@alt='Check Mark Menu Icon']")

    # buttons user is not authorized
    HEADER_LOGIN_BUTTON = "//*[contains(@class,'styles_signIn')]"
    HEADER_REGISTER_BUTTON = "//*[contains(@class,'styles_signUp')]"

    # icon
    USER_AVATAR_PROFILE_MENU = PROFILE_MENU_OPEN + "/li[1]/p"
    USER_AVATAR = "//*[@id='HeaderProfileName']"
    LOG_OUT_ICON = LOG_OUT_BUTTON + "//img[@alt='logout icon']"
    HEADER_MAIN_LOGO_ICON = "//*[contains(@alt,'Main logo desktop icon')]"
    NEW_NOTIFICATION_ICON = "//*[@id='NotificationIconCounter']"
    HEADER_COIN_USERS_BALANCE_ICON = (HEADER_COIN_USERS_BALANCE_BUTTON
                                      + "//img[contains(@alt,'coin icon')]")
    LANGS_MENU_ICON = "//img[contains(@alt,'Planet Language icon')]"

    # text
    USER_NICKNAME_PROFILE_MENU = PROFILE_MENU_OPEN + "/li[1]/span"
    HEADER_COIN_USERS_BALANCE = ("//*[contains(@class,"
                                 "'styles_balance__number')]")
    NEW_NOTIFICATION_COUNTER = NEW_NOTIFICATION_ICON + "/p"

    LANGUAGE_EN = LANGUAGE_EN_BUTTON + "//p"
    LANGUAGE_AR = LANGUAGE_AR_BUTTON + "//p"

    # text desktop
    LANGS_MENU_TEXT = "//*[contains(@class,'styles_langsText')]"

    # active tab button
    ACTIVE_TAB = "[contains(@style,'border-bottom')]"
    PREDICTIONS_BUTTON_ACTIVE_TAB = PREDICTIONS_BUTTON + ACTIVE_TAB
    RANKINGS_BUTTON_ACTIVE_TAB = RANKINGS_BUTTON + ACTIVE_TAB
    WINNERS_BUTTON_ACTIVE_TAB = WINNERS_BUTTON + ACTIVE_TAB
    PRIZES_BUTTON_ACTIVE_TAB = PRIZES_BUTTON + ACTIVE_TAB

    # loader
    PROFILE_MENU_LOADER = PROFILE_MENU + ("//*[contains(@class,"
                                          "'styles_loader')]")


class HeadersLocatorsMobile:
    APPLICATION_MOBILE_MENU = ("//*[contains(@class,"
                               "'styles_burgerMenuDropdown')]")

    # buttons the user's screen resolution is less than 1360
    APPLICATION_MENU_OPEN_BUTTON = "//*[@id='OpenBurgerIcon']"
    APPLICATION_MENU_CLOSE_BUTTON = "//*[@id='CloseBurgerIcon']"
    PREDICTIONS_MOBILE_BUTTON = APPLICATION_MOBILE_MENU + "/li[1]"
    RANKINGS_MOBILE_BUTTON = APPLICATION_MOBILE_MENU + "/li[2]"
    WINNERS_MOBILE_BUTTON = APPLICATION_MOBILE_MENU + "/li[3]"
    PRIZES_MOBILE_BUTTON = APPLICATION_MOBILE_MENU + "/li[4]"
    HEADER_FAQ_MOBILE_BUTTON = "//*[contains(@class,'styles_faq')]"

    # active tab button mobile
    ACTIVE_TAB_MOBILE = "[contains(@class,'styles_selected')]"
    PREDICTIONS_MOBILE_BUTTON_ACTIVE_TAB = (PREDICTIONS_MOBILE_BUTTON
                                            + ACTIVE_TAB_MOBILE)
    RANKINGS_MOBILE_BUTTON_ACTIVE_TAB = (RANKINGS_MOBILE_BUTTON
                                         + ACTIVE_TAB_MOBILE)
    WINNERS_MOBILE_BUTTON_ACTIVE_TAB = (WINNERS_MOBILE_BUTTON
                                        + ACTIVE_TAB_MOBILE)
    PRIZES_MOBILE_BUTTON_ACTIVE_TAB = PRIZES_MOBILE_BUTTON + ACTIVE_TAB_MOBILE

    # icon
    HEADER_MAIN_LOGO_MOBILE_ICON = ("//*[contains(@alt,'Main logo mobile "
                                    "icon')]")

    # text
    LANGS_MENU_MOBILE_TEXT = "//*[contains(@class,'styles_languageText')]"
