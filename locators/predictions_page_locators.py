class PredictionsPageLocators:
    class MyResults:

        # container
        # desktop
        MY_RESULTS_CONTAINER_DESKTOP = ("//*[contains(@class,"
                                        "'styles_userMenuDesktop')]/div[1]")
        # mobile
        MY_RESULTS_CONTAINER_MOBILE = ("//*[contains(@class,"
                                       "'styles_UserMenuCommon')]/div/div["
                                       "1]/div[1]")

        # text
        MY_RESULTS_CURRENT_SERIES_TITLE = ("//*[contains(@class,"
                                           "'styles_resultsContainer')]/div["
                                           "1]/p[1]")
        MY_RESULTS_TOTAL_FOR_THE_PERIOD_TITLE = (
            "//*[contains(@class,"
            "'styles_resultsContainer')]/div[2]/p[1]")
        # desktop
        MY_RESULTS_TITLE_DESKTOP = ("//*[contains(@class,"
                                    "'styles_userMenuDesktop')]/div["
                                    "1]/div/div/p")
        # mobile
        MY_RESULTS_TITLE_MOBILE = ("//*[contains(@class,"
                                   "'styles_UserMenuCommon')]/div/div["
                                   "1]/div[1]/div/div[1]/div[2]/p")

        # button
        ALL_STATISTICS_BUTTON = ("//*[contains(@class,"
                                 "'styles_resultsMain')]/button")
        ALL_STATISTICS_BUTTON_TEXT = ("//*[contains(@class,"
                                      "'styles_resultsMain')]/button/h2")

        # results block
        RESULTS_CURRENT_SERIES_BLOCK = ("//*[contains(@class,"
                                        "'styles_resultsContainer')]/div["
                                        "1]/p[2]")
        RESULTS_TOTAL_FOR_THE_PERIOD_BLOCK = (
            "//*[contains(@class,"
            "'styles_resultsContainer')]/div[2]/p[2]")

        # user is authorized
        # table ranking
        TABLE_RANKING_HEADER = ("//*[contains(@class,"
                                "'styles_userInRatingHeader')]")

    class MyPrediction:
        # container
        MY_PREDICTION_CONTAINER = ("//*[contains(@class,"
                                   "'styles_headingContainer')]")
