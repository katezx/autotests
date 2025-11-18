class AdminPageLocators:
    # inputs
    USERNAME_ADMIN_INPUTS = "//*[@id='id_username']"
    PASSWORD_ADMIN_INPUTS = "//*[@id='id_password']"
    SEARCHBAR_ADMIN_INPUTS = "//*[@id='searchbar']"

    # buttons
    LOGIN_ADMIN_BUTTON = "//*[contains(@class,'submit-row')]"
    SEARCH_ADMIN_BUTTON = "//input[@type='submit']"
    SAVE_BUTTON = "//input[@name='_save']"

    # buttons Outbox
    SECTION_OUTBOX_BUTTON = "//*[contains(@class,'model-outbox')]/th/a"

    # filters Outbox
    ACTIVATION_OUTBOX_FILTER_BUTTON = "//a[text() = 'Activation']"
    USER_DELETED_OUTBOX_FILTER_BUTTON = "//a[text() = 'User Deleted']"
    PASSWORD_RESET_OUTBOX_FILTER_BUTTON = "//a[text() = 'Password Reset']"

    # Table
    FIRST_ENTRY_IN_THE_TABLE_COLUMN_ID = ("//table[@id='result_list']/tbody"
                                          "/tr[1]//*[@class='field-id']/a")

    # Post editing page Outbox
    CONTEXT_OUTBOX = "//*[@id='id_context']"

    # buttons Users
    SECTION_USERS_BUTTON = ("//*[contains(@class,'app-accounts module')]//tr["
                            "4]/th/a")

    # inputs Users
    COUNTRY_USER_INPUTS = "//select[@id='id_country']"
    COINS_USER_INPUTS = "//input[@id='id_coins']"
    EMAIL_USER_INPUTS = "//input[@id='id_email']"

    # buttons Onex bet
    SECTION_ONEX_BET_SPORT_EVENT_BUTTON = ("//*[contains(@class,'app-onexbet "
                                           "module')]//*[contains(@class,"
                                           "'model-sportevent')]/th/a")

    # filters Onex bet
    ONEX_BET_FILTER = "//*[contains(@id,'changelist-filter')]"
    START_DATA_FILTER = ONEX_BET_FILTER + "/details[2]"
    START_DATA_TODAY_FILTER_BUTTON = START_DATA_FILTER + "/ul/li[2]"
    CONVERTED_FILTER = ONEX_BET_FILTER + "/details[1]"
    CONVERTED_YES_FILTER = CONVERTED_FILTER + "/ul/li[2]"
    CONVERTED_NO_FILTER = CONVERTED_FILTER + "/ul/li[3]"
