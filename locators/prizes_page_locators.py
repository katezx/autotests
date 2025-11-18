class PrizesPageLocators:
    # Banner
    HEADER_BANNER = ("//*[contains(@class,'styles_mainContainer')]/*["
                     "contains(@class,'styles_prizes')]/div[contains(@class,"
                     "'styles_header')]")

    class EndPeriodTimer:
        # text
        END_PERIOD_TIMER_TITLE = (
            "//*[contains(@class,'styles_currentMonthComment')]")
        END_PERIOD_TIMER_DAYS_TEXT = (
            "//*[contains(@class,'styles_personalSeriesBorder')]/div[1]/div[1]"
            "/p")
        END_PERIOD_TIMER_HOURS_TEXT = (
            "//*[contains(@class,'styles_personalSeriesBorder')]/div[1]"
            "/div[2]/p")
        END_PERIOD_TIMER_MINUTES_TEXT = (
            "//*[contains(@class,"
            "'styles_personalSeriesBorder')]/div[1]/div[3]/p")
        END_PERIOD_TIMER_SECONDS_TEXT = (
            "//*[contains(@class,"
            "'styles_personalSeriesBorder')]/div[1]/div[4]/p")
        END_PERIOD_TIMER_DAYS = (
            "//*[contains(@class,'styles_personalSeriesBorder')]/div[1]"
            "/div[1]/span")
        END_PERIOD_TIMER_HOURS = (
            "//*[contains(@class,'styles_personalSeriesBorder')]/div[1]"
            "/div[2]/span")
        END_PERIOD_TIMER_MINUTES = (
            "//*[contains(@class,'styles_personalSeriesBorder')]/div[1]"
            "/div[3]/span")
        END_PERIOD_TIMER_SECONDS = (
            "//*[contains(@class,'styles_personalSeriesBorder')]/div[1]"
            "/div[4]/span")
        END_PERIOD_TIMER_STUB = "//*[contains(@class,'styles_completionist')]"
        END_PERIOD_TIMER_STUB_TEXT = (
            "//*[contains(@class,'styles_completionist')]/p")
        END_PERIOD_TIMER_STUB_ICON = (
            "//*[contains(@class,'styles_completionist')]/div"
            "/img[@alt='Timeout icon']")

    class CoinsForPlaces:
        # text
        COINS_FOR_PLACES_TITLE = (
            "//*[contains(@class,'styles_prizesPrice')]/h2")
        WINNING_STREAK_TITLE = (
            "//*[contains(@class,'styles_prizesPrice')]/div[1]/div[1]")
        LOSING_STREAK_TITLE = (
            "//*[contains(@class,'styles_prizesPrice')]/div[2]/div[2]/div[1]")
        WINNING_TITLE = (
            "//*[contains(@class,'styles_prizesPrice')]/div[2]/div[1]/div[1]")

        # icon
        FIRST_WINNING_STREAK_COIN_ICON = (
            "//*[contains(@class,'styles_prizesPrice')]/div[1]/div[2]"
            "/div[2]/div/img")
        SECOND_WINNING_STREAK_COIN_ICON = (
            "//*[contains(@class,'styles_prizesPrice')]/div[1]/div[2]"
            "/div[1]/div/img")
        THIRD_WINNING_STREAK_COIN_ICON = (
            "//*[contains(@class,'styles_prizesPrice')]/div[1]/div[2]"
            "/div[3]/div/img")
        FIRST_LOSING_STREAK_COIN_ICON = (
            "//*[contains(@class,'styles_prizesPrice')]/div[2]/div[2]//img")
        FIRST_WINNING_COIN_ICON = (
            "//*[contains(@class,'styles_prizesPrice')]/div[2]/div[1]//img")

        # number of coins per seats
        FIRST_WINNING_STREAK_COINS = (
            "//*[contains(@class,'styles_prizesPrice')]/div[1]/div[2]/div[2]"
            "/p")
        SECOND_WINNING_STREAK_COINS = (
            "//*[contains(@class,'styles_prizesPrice')]/div[1]/div[2]/div[1]"
            "/p")
        THIRD_WINNING_STREAK_COINS = (
            "//*[contains(@class,'styles_prizesPrice')]/div[1]/div[2]/div[3]"
            "/p")
        FIRST_LOSING_STREAK_COINS = (
            "//*[contains(@class,'styles_prizesPrice')]/div[2]/div[2]/div[2]"
            "/p")
        FIRST_WINNING_COINS = (
            "//*[contains(@class,'styles_prizesPrice')]/div[2]/div[1]/div[2]"
            "/p")

        # places text
        FIRST_WINNING_STREAK_TEXT = (
            "//*[contains(@class,'styles_prizesPrice')]/div[1]/div[2]/div[2]"
            "/span")
        SECOND_WINNING_STREAK_TEXT = (
            "//*[contains(@class,'styles_prizesPrice')]/div[1]/div[2]/div[1]"
            "/span")
        THIRD_WINNING_STREAK_TEXT = (
            "//*[contains(@class,'styles_prizesPrice')]/div[1]/div[2]/div[3]"
            "/span")

    class ListPrizesPurchases:
        # text
        LIST_PRIZES_TITLE = "//*[contains(@class,'styles_prizesStore')]/h2"

        # prize cards desktop
        FIRST_PRIZE_CARD_PICTURE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[2]/div[1]/img")
        FIRST_PRIZE_CARD_PRICE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[2]/div[2]/p")
        FIRST_PRIZE_COIN_ICON = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[2]/div[2]"
            "//img")
        FIRST_PRIZE_NAME = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[2]/p")
        FIRST_PRIZE_GET_BUTTON = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[2]/button")
        # buttons loading
        FIRST_PRIZE_GET_BUTTON_LOADING = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[2]/button"
            "/*[contains(@class,'styles_loader')]")

        SECOND_PRIZE_CARD_PICTURE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[1]/img")
        SECOND_PRIZE_CARD_PRICE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[2]/p")
        SECOND_PRIZE_COIN_ICON = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[2]"
            "//img")
        SECOND_PRIZE_NAME = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/p")
        SECOND_PRIZE_GET_BUTTON = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/button")
        # buttons loading
        SECOND_PRIZE_GET_BUTTON_LOADING = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/button"
            "/*[contains(@class,'styles_loader')]")

        THIRD_PRIZE_CARD_PICTURE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[3]/div[1]/img")
        THIRD_PRIZE_CARD_PRICE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[3]/div[2]/p")
        THIRD_PRIZE_COIN_ICON = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[3]/div[2]"
            "//img")
        THIRD_PRIZE_NAME = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[3]/p")
        THIRD_PRIZE_GET_BUTTON = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[3]/button")
        # buttons loading
        THIRD_PRIZE_GET_BUTTON_LOADING = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[3]"
            "/button/*[contains(@class,'styles_loader')]")

        FOURTH_PRIZE_CARD_PICTURE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[4]/div[1]/img")
        FOURTH_PRIZE_CARD_PRICE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[4]/div[2]/p")
        FOURTH_PRIZE_COIN_ICON = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[4]/div[2]"
            "//img")
        FOURTH_PRIZE_NAME = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[4]/p")
        FOURTH_PRIZE_GET_BUTTON = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[4]/button")
        # buttons loading
        FOURTH_PRIZE_GET_BUTTON_LOADING = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[4]/button"
            "/*[contains(@class,'styles_loader')]")

        FIFTH_PRIZE_CARD_PICTURE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[5]/div[1]/img")
        FIFTH_PRIZE_CARD_PRICE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[5]/div[2]/p")
        FIFTH_PRIZE_COIN_ICON = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[5]/div[2]"
            "//img")
        FIFTH_PRIZE_NAME = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[5]/p")
        FIFTH_PRIZE_GET_BUTTON = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[5]/button")
        # buttons loading
        FIFTH_PRIZE_GET_BUTTON_LOADING = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[5]/button"
            "/*[contains(@class,'styles_loader')]")

        SIXTH_PRIZE_CARD_PICTURE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[6]/div[1]/img")
        SIXTH_PRIZE_CARD_PRICE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[6]/div[2]/p")
        SIXTH_PRIZE_COIN_ICON = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[6]/div[2]"
            "//img")
        SIXTH_PRIZE_NAME = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[6]/p")
        SIXTH_PRIZE_GET_BUTTON = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[6]/button")
        # buttons loading
        SIXTH_PRIZE_GET_BUTTON_LOADING = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[6]/button"
            "/*[contains(@class,'styles_loader')]")

        SEVENTH_PRIZE_CARD_PICTURE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[7]/div[1]/img")
        SEVENTH_PRIZE_CARD_PRICE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[7]/div[2]/p")
        SEVENTH_PRIZE_COIN_ICON = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[7]/div[2]"
            "//img")
        SEVENTH_PRIZE_NAME = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[7]/p")
        SEVENTH_PRIZE_GET_BUTTON = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[7]/button")
        # buttons loading
        SEVENTH_PRIZE_GET_BUTTON_LOADING = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[7]/button"
            "/*[contains(@class,'styles_loader')]")

        # prize cards mobile
        FIRST_PRIZE_CARD_MOBILE_ACTIVE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]"
            "/div[1][contains(@class,'swiper-slide swiper-slide-active')]")
        FIRST_PRIZE_CARD_MOBILE_PREV = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]"
            "/div[1][contains(@class,'swiper-slide swiper-slide-prev')]")
        FIRST_PRIZE_CARD_PICTURE_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[1]"
            "/div[1]/div[1]/img")
        FIRST_PRIZE_CARD_PRICE_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[1]"
            "/div[1]/div[2]/p")
        FIRST_PRIZE_COIN_ICON_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[1]"
            "/div[1]/div[2]//img")
        FIRST_PRIZE_NAME_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[1]"
            "/div[1]/p")
        FIRST_PRIZE_GET_BUTTON_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[1]"
            "/div[1]/button")
        FIRST_PRIZE_CARD_SWIPER_PAGINATION_ACTIVE = (
            "//*[contains(@class,'styles_prizesStore')]/div"
            "/div[contains(@class,'swiper-pagination')]/span[1]"
            "[contains(@class,'swiper-pagination-bullet "
            "swiper-pagination-bullet-active')]")
        # buttons loading
        FIRST_PRIZE_GET_BUTTON_LOADING_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[1]"
            "/div[1]/button/*[contains(@class,'styles_loader')]")

        SECOND_PRIZE_CARD_MOBILE_ACTIVE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]"
            "/div[2][contains(@class,'swiper-slide swiper-slide-active')]")
        SECOND_PRIZE_CARD_MOBILE_PREV = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[2]"
            "[contains(@class,'swiper-slide swiper-slide-prev')]")
        SECOND_PRIZE_CARD_MOBILE_NEXT = ""
        SECOND_PRIZE_CARD_PICTURE_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[2]"
            "/div[1]/div[1]/img")
        SECOND_PRIZE_CARD_PRICE_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[2]"
            "/div[1]/div[2]/p")
        SECOND_PRIZE_COIN_ICON_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[2]"
            "/div[1]/div[2]//img")
        SECOND_PRIZE_NAME_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[2]"
            "/div[1]/p")
        SECOND_PRIZE_GET_BUTTON_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[2]"
            "/div[1]/button")
        SECOND_PRIZE_CARD_SWIPER_PAGINATION_ACTIVE = (
            "//*[contains(@class,'styles_prizesStore')]/div"
            "/div[contains(@class,'swiper-pagination')]/span[2]"
            "[contains(@class,'swiper-pagination-bullet "
            "swiper-pagination-bullet-active')]")
        # buttons loading
        SECOND_PRIZE_GET_BUTTON_LOADING_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[2]"
            "/div[1]/button/*[contains(@class,'styles_loader')]")

        THIRD_PRIZE_CARD_MOBILE_ACTIVE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]"
            "/div[3][contains(@class,'swiper-slide swiper-slide-active')]")
        THIRD_PRIZE_CARD_MOBILE_PREV = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]"
            "/div[3][contains(@class,'swiper-slide swiper-slide-prev')]")
        THIRD_PRIZE_CARD_MOBILE_NEXT = ""
        THIRD_PRIZE_CARD_PICTURE_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[3]"
            "/div[1]/div[1]/img")
        THIRD_PRIZE_CARD_PRICE_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[3]"
            "/div[1]/div[2]/p")
        THIRD_PRIZE_COIN_ICON_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[3]"
            "/div[1]/div[2]//img")
        THIRD_PRIZE_NAME_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[3]"
            "/div[1]/p")
        THIRD_PRIZE_GET_BUTTON_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[3]"
            "/div[1]/button")
        THIRD_PRIZE_CARD_SWIPER_PAGINATION_ACTIVE = (
            "//*[contains(@class,'styles_prizesStore')]/div"
            "/div[contains(@class,'swiper-pagination')]/span[3]"
            "[contains(@class,'swiper-pagination-bullet "
            "swiper-pagination-bullet-active')]")
        # buttons loading
        THIRD_PRIZE_GET_BUTTON_LOADING_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[3]"
            "/div[1]/button/*[contains(@class,'styles_loader')]")

        FOURTH_PRIZE_CARD_MOBILE_ACTIVE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[4]"
            "[contains(@class,'swiper-slide swiper-slide-active')]")
        FOURTH_PRIZE_CARD_MOBILE_PREV = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[4]"
            "[contains(@class,'swiper-slide swiper-slide-prev')]")
        FOURTH_PRIZE_CARD_MOBILE_NEXT = ""
        FOURTH_PRIZE_CARD_PICTURE_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[4]"
            "/div[1]/div[1]/img")
        FOURTH_PRIZE_CARD_PRICE_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[4]"
            "/div[1]/div[2]/p")
        FOURTH_PRIZE_COIN_ICON_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[4]"
            "/div[1]/div[2]//img")
        FOURTH_PRIZE_NAME_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[4]"
            "/div[1]/p")
        FOURTH_PRIZE_GET_BUTTON_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[4]"
            "/div[1]/button")
        FOURTH_PRIZE_CARD_SWIPER_PAGINATION_ACTIVE = (
            "//*[contains(@class,'styles_prizesStore')]/div"
            "/div[contains(@class,'swiper-pagination')]/span[4]"
            "[contains(@class,'swiper-pagination-bullet "
            "swiper-pagination-bullet-active')]")
        # buttons loading
        FOURTH_PRIZE_GET_BUTTON_LOADING_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[4]"
            "/div[1]/button/*[contains(@class,'styles_loader')]")

        FIFTH_PRIZE_CARD_MOBILE_ACTIVE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[5]"
            "[contains(@class,'swiper-slide swiper-slide-active')]")
        FIFTH_PRIZE_CARD_MOBILE_PREV = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[5]"
            "[contains(@class,'swiper-slide swiper-slide-prev')]")
        FIFTH_PRIZE_CARD_MOBILE_NEXT = ""
        FIFTH_PRIZE_CARD_PICTURE_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[5]"
            "/div[1]/div[1]/img")
        FIFTH_PRIZE_CARD_PRICE_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[5]"
            "/div[1]/div[2]/p")
        FIFTH_PRIZE_COIN_ICON_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[5]"
            "/div[1]/div[2]//img")
        FIFTH_PRIZE_NAME_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[5]"
            "/div[1]/p")
        FIFTH_PRIZE_GET_BUTTON_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[5]"
            "/div[1]/button")
        FIFTH_PRIZE_CARD_SWIPER_PAGINATION_ACTIVE = (
            "//*[contains(@class,'styles_prizesStore')]/div"
            "/div[contains(@class,'swiper-pagination')]/span[5]"
            "[contains(@class,'swiper-pagination-bullet "
            "swiper-pagination-bullet-active')]")
        # buttons loading
        FIFTH_PRIZE_GET_BUTTON_LOADING_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[5]"
            "/div[1]/button/*[contains(@class,'styles_loader')]")

        SIXTH_PRIZE_CARD_MOBILE_ACTIVE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[6]"
            "[contains(@class,'swiper-slide swiper-slide-active')]")
        SIXTH_PRIZE_CARD_MOBILE_PREV = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[6]"
            "[contains(@class,'swiper-slide swiper-slide-prev')]")
        SIXTH_PRIZE_CARD_MOBILE_NEXT = ""
        SIXTH_PRIZE_CARD_PICTURE_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[6]"
            "/div[1]/div[1]/img")
        SIXTH_PRIZE_CARD_PRICE_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[6]"
            "/div[1]/div[2]/p")
        SIXTH_PRIZE_COIN_ICON_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[6]"
            "/div[1]/div[2]//img")
        SIXTH_PRIZE_NAME_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[6]"
            "/div[1]/p")
        SIXTH_PRIZE_GET_BUTTON_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[6]"
            "/div[1]/button")
        SIXTH_PRIZE_CARD_SWIPER_PAGINATION_ACTIVE = (
            "//*[contains(@class,'styles_prizesStore')]/div"
            "/div[contains(@class,'swiper-pagination')]/span[6]"
            "[contains(@class,'swiper-pagination-bullet "
            "swiper-pagination-bullet-active')]")
        # buttons loading
        SIXTH_PRIZE_GET_BUTTON_LOADING_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[6]"
            "/div[1]/button/*[contains(@class,'styles_loader')]")

        SEVENTH_PRIZE_CARD_MOBILE_ACTIVE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[7]"
            "[contains(@class,'swiper-slide swiper-slide-active')]")
        SEVENTH_PRIZE_CARD_MOBILE_PREV = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[7]"
            "[contains(@class,'swiper-slide swiper-slide-prev')]")
        SEVENTH_PRIZE_CARD_MOBILE_NEXT = ""
        SEVENTH_PRIZE_CARD_PICTURE_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[7]"
            "/div[1]/div[1]/img")
        SEVENTH_PRIZE_CARD_PRICE_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[7]"
            "/div[1]/div[2]/p")
        SEVENTH_PRIZE_COIN_ICON_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[7]"
            "/div[1]/div[2]//img")
        SEVENTH_PRIZE_NAME_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[7]"
            "/div[1]/p")
        SEVENTH_PRIZE_GET_BUTTON_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[7]"
            "/div[1]/button")
        SEVENTH_PRIZE_CARD_SWIPER_PAGINATION_ACTIVE = (
            "//*[contains(@class,'styles_prizesStore')]/div"
            "/div[contains(@class,'swiper-pagination')]/span[7]"
            "[contains(@class,'swiper-pagination-bullet "
            "swiper-pagination-bullet-active')]")
        # buttons loading
        SEVENTH_PRIZE_GET_BUTTON_LOADING_MOBILE = (
            "//*[contains(@class,'styles_prizesStore')]/div/div[1]/div[7]"
            "/div[1]/button/*[contains(@class,'styles_loader')]")

    class LearnDetails:
        # text
        LEARN_DETAILS_TITLE = "//*[contains(@class,'styles_learn')]/h2"

        # banner
        FIRST_BANNER_LEARN_DETAILS_PICTURE = (
            "//img[@alt='Prizes Learn Details 1']")
        SECOND_BANNER_LEARN_DETAILS_PICTURE = (
            "//img[@alt='Prizes Learn Details 2']")
        THIRD_BANNER_LEARN_DETAILS_PICTURE = (
            "//img[@alt='Prizes Learn Details 3']")

        FIRST_BANNER_LEARN_DETAILS_TEXT = (
            "//*[contains(@class,'styles_learn')]/div[1]/div[1]/p")
        SECOND_BANNER_LEARN_DETAILS_TEXT = (
            "//*[contains(@class,'styles_learn')]/div[1]/div[2]/p")
        THIRD_BANNER_LEARN_DETAILS_TEXT = (
            "//*[contains(@class,'styles_learn')]/div[1]/div[3]/p")

        FIRST_BANNER_LEARN_DETAILS_HYPERLINK_REGISTRATION = (
            "//*[contains(@class,'styles_learn')]/div[1]/div[1]/p/span[1]")
        FIRST_BANNER_LEARN_DETAILS_HYPERLINK_LOGIN = (
            "//*[contains(@class,'styles_learn')]/div[1]/div[1]/p/span[2]")

        # button
        LEARN_DETAILS_BUTTON_PREDICTION = (
            "//*[contains(@class,'styles_learnButtonContainer')]/div[1]")
        LEARN_DETAILS_BUTTON_RATING = (
            "//*[contains(@class,'styles_learnButtonContainer')]/a[1]")
        LEARN_DETAILS_BUTTON_CONTEST = (
            "//*[contains(@class,'styles_learnButtonContainer')]/a[2]")
        LEARN_DETAILS_BUTTON_TUTORIAL = (
            "//*[contains(@class,'styles_learnButtonContainer')]/a[1]")
