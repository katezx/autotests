class EducationPageLocators:
    # Title education modal
    EDUCATION_MODAL_TITLE = "//*[contains(@class,'styles_modalTitle')]"

    # Education modal
    EDUCATION_MODAL = ("//*[contains(@class,'ReactModal__Overlay "
                       "ReactModal__Overlay--after-open "
                       "styles_modalOverlay')]")

    # Button education modal
    CLOSING_EDUCATION_MODAL_BUTTON = ("//*[contains(@class,"
                                      "'styles_modalCloseBtn')]/div")
    GET_STARTED_BUTTON = "//button[contains(@class,'styles_firstButton')]"

    # Text education modal
    EDUCATION_MODAL_TEXT = "//*[contains(@class,'styles_modalBody')]/div/span"
    GET_STARTED_BUTTON_TEXT = "//button[contains(@class,'styles_button')]"

    # Icon education modal
    EDUCATION_MODAL_ICON = ("//img[contains(@alt,'education question modal "
                            "icon')]")
