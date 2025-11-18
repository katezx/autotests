class ActivateConfirmationPageLocators:
    # title
    ACTIVATE_CONFIRMATION_TITLE = ("//*[contains(@class,"
                                   "'styles_ActivateContainer')]/h2")

    # buttons
    ACTIVATE_CONFIRMATION_BUTTON = ("//*[contains(@class,"
                                    "'styles_ActivateContainer__button')]")

    # text
    ACTIVATE_CONFIRMATION_TEXT = ("//*[contains(@class,"
                                  "'styles_ActivateContainer__content')]/p")

    # icon
    ACTIVATE_CONFIRMATION_MALE_ICON = ("//*[contains(@class,"
                                       "'styles_ActivateContainer__content"
                                       "')]/*[contains(@class,"
                                       "'styles_IconContainer')]")
