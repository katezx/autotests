import allure

from asserts.comparison import Comparison
from data.requests_api import get_awards_api, get_prizes_api
from locales.data_locales import upload_prizes_page_locales
from locators.prizes_page_locators import PrizesPageLocators
from pages.base_page import BasePage

PRIZES_PAGE_LOCALES = upload_prizes_page_locales()


class PrizesPage(BasePage):
    locators = PrizesPageLocators()

    @allure.step('Баннер на странице призы виден')
    def header_banner_visible(self):
        self.element_is_visible(self.locators.HEADER_BANNER)

    @allure.step('Сравнение перевода таймера')
    def timer_translation_comparison(self, language):
        assertion = Comparison()
        title, days, hours, minutes, seconds = self.get_translation_timer()

        data = PRIZES_PAGE_LOCALES["end_period_timer"][language]
        assertion.equals(title, data['title'])
        assertion.equals(days, data['days'])
        assertion.equals(hours, data['hours'])
        assertion.equals(minutes, data['minutes'])
        assertion.equals(seconds, data['seconds'])

    @allure.step('Проверка заглушки таймера')
    def checking_timer_stub(self, language):
        assertion = Comparison()
        self.element_is_visible(
            self.locators.EndPeriodTimer.END_PERIOD_TIMER_STUB)
        self.element_is_visible(
            self.locators.EndPeriodTimer.END_PERIOD_TIMER_STUB_ICON)

        data = PRIZES_PAGE_LOCALES["end_period_timer"][language]
        assertion.equals(
            self.get_text(
                self.locators.EndPeriodTimer.END_PERIOD_TIMER_TITLE),
            data['title'])
        assertion.equals(
            self.get_text(
                self.locators.EndPeriodTimer.END_PERIOD_TIMER_STUB_TEXT),
            data['stub_text'])

    @allure.step('Получения текста таймера')
    def get_translation_timer(self):
        self.element_is_visible(self.locators.HEADER_BANNER)
        title = self.get_text(
            self.locators.EndPeriodTimer.END_PERIOD_TIMER_TITLE)
        days = self.get_text(
            self.locators.EndPeriodTimer.END_PERIOD_TIMER_DAYS_TEXT)
        hours = self.get_text(
            self.locators.EndPeriodTimer.END_PERIOD_TIMER_HOURS_TEXT)
        minutes = self.get_text(
            self.locators.EndPeriodTimer.END_PERIOD_TIMER_MINUTES_TEXT)
        seconds = self.get_text(
            self.locators.EndPeriodTimer.END_PERIOD_TIMER_SECONDS_TEXT)

        return title, days, hours, minutes, seconds

    @allure.step('Сравнение перевода блока "Earn coins for top places"')
    def coins_for_places_translation_comparison(self, language):
        assertion = Comparison()
        data = PRIZES_PAGE_LOCALES['coins_for_places'][language]

        (title, winning_streak_title, losing_streak_title, winning_title,
         first_place_text, second_place_text,
         third_place_text) = self.get_translation_coins_for_places()

        assertion.equals(title, data['title'])
        assertion.equals(winning_streak_title, data['winning_streak_title'])
        assertion.equals(losing_streak_title, data['losing_streak_title'])
        assertion.equals(winning_title, data['winning_title'])
        assertion.equals(first_place_text, data['first_place'])
        assertion.equals(second_place_text, data['second_place'])
        assertion.equals(third_place_text, data['third_place'])

        self.element_is_visible(
            self.locators.CoinsForPlaces.FIRST_WINNING_STREAK_COIN_ICON)
        self.element_is_visible(
            self.locators.CoinsForPlaces.SECOND_WINNING_STREAK_COIN_ICON)
        self.element_is_visible(
            self.locators.CoinsForPlaces.THIRD_WINNING_STREAK_COIN_ICON)
        self.element_is_visible(
            self.locators.CoinsForPlaces.FIRST_LOSING_STREAK_COIN_ICON)
        self.element_is_visible(
            self.locators.CoinsForPlaces.FIRST_WINNING_COIN_ICON)

    @allure.step('Получения текста блока "Earn coins for top places"')
    def get_translation_coins_for_places(self):
        title = self.get_text(
            self.locators.CoinsForPlaces.COINS_FOR_PLACES_TITLE)
        winning_streak_title = self.get_text(
            self.locators.CoinsForPlaces.WINNING_STREAK_TITLE)
        losing_streak_title = self.get_text(
            self.locators.CoinsForPlaces.LOSING_STREAK_TITLE)
        winning_title = self.get_text(
            self.locators.CoinsForPlaces.WINNING_TITLE)
        first_place_text = self.get_text(
            self.locators.CoinsForPlaces.FIRST_WINNING_STREAK_TEXT)
        second_place_text = self.get_text(
            self.locators.CoinsForPlaces.SECOND_WINNING_STREAK_TEXT)
        third_place_text = self.get_text(
            self.locators.CoinsForPlaces.THIRD_WINNING_STREAK_TEXT)

        return (title, winning_streak_title, losing_streak_title,
                winning_title, first_place_text, second_place_text,
                third_place_text)

    @allure.step('Проверка количества монет за каждое место в блоке '
                 '"Earn coins for top places"')
    def checking_coins_for_places(self, language, api_context):
        assertion = Comparison()
        data = PRIZES_PAGE_LOCALES['coins_for_places'][language]

        expected_first_place_coins_winning_streak = ''
        expected_second_place_coins_winning_streak = ''
        expected_third_place_coins_winning_streak = ''
        expected_first_place_coins_losing_streak = ''
        expected_first_place_coins_winning = ''

        first_place_coins_winning_streak = self.get_text(
            self.locators.CoinsForPlaces.FIRST_WINNING_STREAK_COINS)
        second_place_coins_winning_streak = self.get_text(
            self.locators.CoinsForPlaces.SECOND_WINNING_STREAK_COINS)
        third_place_coins_winning_streak = self.get_text(
            self.locators.CoinsForPlaces.THIRD_WINNING_STREAK_COINS)
        first_place_coins_losing_streak = self.get_text(
            self.locators.CoinsForPlaces.FIRST_LOSING_STREAK_COINS)
        first_place_coins_winning = self.get_text(
            self.locators.CoinsForPlaces.FIRST_WINNING_COINS)

        awards_list = get_awards_api(api_context)

        for i in awards_list:
            if i['category'] == 'streak_wins' and i['start_place'] == 1:
                expected_first_place_coins_winning_streak = i['prize']
            elif i['category'] == 'streak_wins' and i['start_place'] == 2:
                expected_second_place_coins_winning_streak = i['prize']
            elif i['category'] == 'streak_wins' and i['start_place'] == 3:
                expected_third_place_coins_winning_streak = i['prize']
            elif i['category'] == 'streak_losses':
                expected_first_place_coins_losing_streak = i['prize']
            elif i['category'] == 'bets':
                expected_first_place_coins_winning = i['prize']

        assertion.equals(
            first_place_coins_winning_streak,
            expected_first_place_coins_winning_streak + ' ' + data['coins'])
        assertion.equals(
            second_place_coins_winning_streak,
            expected_second_place_coins_winning_streak + ' ' + data['coins'])
        assertion.equals(
            third_place_coins_winning_streak,
            expected_third_place_coins_winning_streak + ' ' + data['coins'])
        assertion.equals(
            first_place_coins_losing_streak,
            expected_first_place_coins_losing_streak + ' ' + data['coins'])
        assertion.equals(
            first_place_coins_winning,
            expected_first_place_coins_winning + ' ' + data['coins'])

    @allure.step('Проверка списка призов для покупки, блок '
                 '"Win and accumulate coins to redeem for prizes"')
    def checking_list_prizes_purchases(self, language, api_context):
        assertion = Comparison()
        width = self.get_viewport_size().get('width')
        data = PRIZES_PAGE_LOCALES['list_prizes_purchases'][language]
        prizes_list = get_prizes_api(api_context)
        if width > 1023:
            first_prize_title = self.get_text(
                self.locators.ListPrizesPurchases.FIRST_PRIZE_NAME)
            first_prize_price = self.get_text(
                self.locators.ListPrizesPurchases.FIRST_PRIZE_CARD_PRICE)
            first_prize_button = self.get_text(
                self.locators.ListPrizesPurchases.FIRST_PRIZE_GET_BUTTON)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.FIRST_PRIZE_CARD_PICTURE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.FIRST_PRIZE_COIN_ICON)

            second_prize_title = self.get_text(
                self.locators.ListPrizesPurchases.SECOND_PRIZE_NAME)
            second_prize_price = self.get_text(
                self.locators.ListPrizesPurchases.SECOND_PRIZE_CARD_PRICE)
            second_prize_button = self.get_text(
                self.locators.ListPrizesPurchases.SECOND_PRIZE_GET_BUTTON)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.SECOND_PRIZE_CARD_PICTURE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.SECOND_PRIZE_COIN_ICON)

            third_prize_title = self.get_text(
                self.locators.ListPrizesPurchases.THIRD_PRIZE_NAME)
            third_prize_price = self.get_text(
                self.locators.ListPrizesPurchases.THIRD_PRIZE_CARD_PRICE)
            third_prize_button = self.get_text(
                self.locators.ListPrizesPurchases.THIRD_PRIZE_GET_BUTTON)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.THIRD_PRIZE_CARD_PICTURE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.THIRD_PRIZE_COIN_ICON)

            fourth_prize_title = self.get_text(
                self.locators.ListPrizesPurchases.FOURTH_PRIZE_NAME)
            fourth_prize_price = self.get_text(
                self.locators.ListPrizesPurchases.FOURTH_PRIZE_CARD_PRICE)
            fourth_prize_button = self.get_text(
                self.locators.ListPrizesPurchases.FOURTH_PRIZE_GET_BUTTON)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.FOURTH_PRIZE_CARD_PICTURE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.FOURTH_PRIZE_COIN_ICON)

            fifth_prize_title = self.get_text(
                self.locators.ListPrizesPurchases.FIFTH_PRIZE_NAME)
            fifth_prize_price = self.get_text(
                self.locators.ListPrizesPurchases.FIFTH_PRIZE_CARD_PRICE)
            fifth_prize_button = self.get_text(
                self.locators.ListPrizesPurchases.FIFTH_PRIZE_GET_BUTTON)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.FIFTH_PRIZE_CARD_PICTURE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.FIFTH_PRIZE_COIN_ICON)

            sixth_prize_title = self.get_text(
                self.locators.ListPrizesPurchases.SIXTH_PRIZE_NAME)
            sixth_prize_price = self.get_text(
                self.locators.ListPrizesPurchases.SIXTH_PRIZE_CARD_PRICE)
            sixth_prize_button = self.get_text(
                self.locators.ListPrizesPurchases.SIXTH_PRIZE_GET_BUTTON)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.SIXTH_PRIZE_CARD_PICTURE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.SIXTH_PRIZE_COIN_ICON)

            seventh_prize_title = self.get_text(
                self.locators.ListPrizesPurchases.SEVENTH_PRIZE_NAME)
            seventh_prize_price = self.get_text(
                self.locators.ListPrizesPurchases.SEVENTH_PRIZE_CARD_PRICE)
            seventh_prize_button = self.get_text(
                self.locators.ListPrizesPurchases.SEVENTH_PRIZE_GET_BUTTON)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.SEVENTH_PRIZE_CARD_PICTURE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.SEVENTH_PRIZE_COIN_ICON)
        else:
            first_prize_title = self.get_text(
                self.locators.ListPrizesPurchases.FIRST_PRIZE_NAME_MOBILE)
            first_prize_price = self.get_text(
                self.locators.ListPrizesPurchases.
                FIRST_PRIZE_CARD_PRICE_MOBILE)
            first_prize_button = self.get_text(
                self.locators.ListPrizesPurchases.
                FIRST_PRIZE_GET_BUTTON_MOBILE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases
                .FIRST_PRIZE_CARD_PICTURE_MOBILE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.FIRST_PRIZE_COIN_ICON_MOBILE)

            second_prize_title = self.get_text(
                self.locators.ListPrizesPurchases.SECOND_PRIZE_NAME_MOBILE)
            second_prize_price = self.get_text(
                self.locators.ListPrizesPurchases
                .SECOND_PRIZE_CARD_PRICE_MOBILE)
            second_prize_button = self.get_text(
                self.locators.ListPrizesPurchases
                .SECOND_PRIZE_GET_BUTTON_MOBILE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases
                .SECOND_PRIZE_CARD_PICTURE_MOBILE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases
                .SECOND_PRIZE_COIN_ICON_MOBILE)

            third_prize_title = self.get_text(
                self.locators.ListPrizesPurchases.THIRD_PRIZE_NAME_MOBILE)
            third_prize_price = self.get_text(
                self.locators.ListPrizesPurchases
                .THIRD_PRIZE_CARD_PRICE_MOBILE)
            third_prize_button = self.get_text(
                self.locators.ListPrizesPurchases
                .THIRD_PRIZE_GET_BUTTON_MOBILE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases
                .THIRD_PRIZE_CARD_PICTURE_MOBILE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.THIRD_PRIZE_COIN_ICON_MOBILE)

            fourth_prize_title = self.get_text(
                self.locators.ListPrizesPurchases
                .FOURTH_PRIZE_NAME_MOBILE)
            fourth_prize_price = self.get_text(
                self.locators.ListPrizesPurchases
                .FOURTH_PRIZE_CARD_PRICE_MOBILE)
            fourth_prize_button = self.get_text(
                self.locators.ListPrizesPurchases
                .FOURTH_PRIZE_GET_BUTTON_MOBILE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases
                .FOURTH_PRIZE_CARD_PICTURE_MOBILE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases
                .FOURTH_PRIZE_COIN_ICON_MOBILE)

            fifth_prize_title = self.get_text(
                self.locators.ListPrizesPurchases.FIFTH_PRIZE_NAME_MOBILE)
            fifth_prize_price = self.get_text(
                self.locators.ListPrizesPurchases
                .FIFTH_PRIZE_CARD_PRICE_MOBILE)
            fifth_prize_button = self.get_text(
                self.locators.ListPrizesPurchases
                .FIFTH_PRIZE_GET_BUTTON_MOBILE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases
                .FIFTH_PRIZE_CARD_PICTURE_MOBILE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.FIFTH_PRIZE_COIN_ICON_MOBILE)

            sixth_prize_title = self.get_text(
                self.locators.ListPrizesPurchases.SIXTH_PRIZE_NAME_MOBILE)
            sixth_prize_price = self.get_text(
                self.locators.ListPrizesPurchases
                .SIXTH_PRIZE_CARD_PRICE_MOBILE)
            sixth_prize_button = self.get_text(
                self.locators.ListPrizesPurchases
                .SIXTH_PRIZE_GET_BUTTON_MOBILE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases
                .SIXTH_PRIZE_CARD_PICTURE_MOBILE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases.SIXTH_PRIZE_COIN_ICON_MOBILE)

            seventh_prize_title = self.get_text(
                self.locators.ListPrizesPurchases.SEVENTH_PRIZE_NAME_MOBILE)
            seventh_prize_price = self.get_text(
                self.locators.ListPrizesPurchases.
                SEVENTH_PRIZE_CARD_PRICE_MOBILE)
            seventh_prize_button = self.get_text(
                self.locators.ListPrizesPurchases
                .SEVENTH_PRIZE_GET_BUTTON_MOBILE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases
                .SEVENTH_PRIZE_CARD_PICTURE_MOBILE)
            self.element_is_visible(
                self.locators.ListPrizesPurchases
                .SEVENTH_PRIZE_COIN_ICON_MOBILE)

        assertion.equals(self.get_text(
            self.locators.ListPrizesPurchases.LIST_PRIZES_TITLE),
            data['title'])

        assertion.equals(first_prize_title, prizes_list[0]['title'])
        assertion.equals(first_prize_price, str(prizes_list[0]['price']))
        assertion.equals(first_prize_button, data['button_get'])

        assertion.equals(second_prize_title, prizes_list[1]['title'])
        assertion.equals(second_prize_price, str(prizes_list[1]['price']))
        assertion.equals(second_prize_button, data['button_get'])

        assertion.equals(third_prize_title, prizes_list[2]['title'])
        assertion.equals(third_prize_price, str(prizes_list[2]['price']))
        assertion.equals(third_prize_button, data['button_get'])

        assertion.equals(fourth_prize_title, prizes_list[3]['title'])
        assertion.equals(fourth_prize_price, str(prizes_list[3]['price']))
        assertion.equals(fourth_prize_button, data['button_get'])

        assertion.equals(fifth_prize_title, prizes_list[4]['title'])
        assertion.equals(fifth_prize_price, str(prizes_list[4]['price']))
        assertion.equals(fifth_prize_button, data['button_get'])

        assertion.equals(sixth_prize_title, prizes_list[5]['title'])
        assertion.equals(sixth_prize_price, str(prizes_list[5]['price']))
        assertion.equals(sixth_prize_button, data['button_get'])

        assertion.equals(seventh_prize_title, prizes_list[6]['title'])
        assertion.equals(seventh_prize_price, str(prizes_list[6]['price']))
        assertion.equals(seventh_prize_button, data['button_get'])

    @allure.step('Получение цены приза')
    def get_price_prizes(self, api_context, prize_number):
        prizes_list = get_prizes_api(api_context)
        prizes_price = 0
        if prize_number == 1:
            prizes_price = prizes_list[0]['price']
        elif prize_number == 2:
            prizes_price = prizes_list[1]['price']
        elif prize_number == 3:
            prizes_price = prizes_list[2]['price']
        elif prize_number == 4:
            prizes_price = prizes_list[3]['price']
        elif prize_number == 5:
            prizes_price = prizes_list[4]['price']
        elif prize_number == 6:
            prizes_price = prizes_list[5]['price']
        elif prize_number == 7:
            prizes_price = prizes_list[6]['price']
        return prizes_price

    @allure.step('Покупка одного из приза, блок "Win and accumulate coins '
                 'to redeem for prizes"')
    def purchasing_prize(self, prize_number=7):
        width = self.get_viewport_size().get('width')
        if width > 1023:
            if prize_number == 1:
                self.click_element(
                    self.locators.ListPrizesPurchases.FIRST_PRIZE_GET_BUTTON)
            elif prize_number == 2:
                self.click_element(
                    self.locators.ListPrizesPurchases.SECOND_PRIZE_GET_BUTTON)
            elif prize_number == 3:
                self.click_element(
                    self.locators.ListPrizesPurchases.THIRD_PRIZE_GET_BUTTON)
            elif prize_number == 4:
                self.click_element(
                    self.locators.ListPrizesPurchases.FOURTH_PRIZE_GET_BUTTON)
            elif prize_number == 5:
                self.click_element(
                    self.locators.ListPrizesPurchases.FIFTH_PRIZE_GET_BUTTON)
            elif prize_number == 6:
                self.click_element(
                    self.locators.ListPrizesPurchases.SIXTH_PRIZE_GET_BUTTON)
            elif prize_number == 7:
                self.click_element(
                    self.locators.ListPrizesPurchases.SEVENTH_PRIZE_GET_BUTTON)
        else:
            if prize_number == 1:
                self.click_element(
                    self.locators.ListPrizesPurchases
                    .FIRST_PRIZE_GET_BUTTON_MOBILE)
            elif prize_number == 2:
                self.click_element(
                    self.locators.ListPrizesPurchases
                    .SECOND_PRIZE_GET_BUTTON_MOBILE)
            elif prize_number == 3:
                self.click_element(
                    self.locators.ListPrizesPurchases
                    .THIRD_PRIZE_GET_BUTTON_MOBILE)
            elif prize_number == 4:
                self.click_element(
                    self.locators.ListPrizesPurchases
                    .FOURTH_PRIZE_GET_BUTTON_MOBILE)
            elif prize_number == 5:
                self.click_element(
                    self.locators.ListPrizesPurchases
                    .FIFTH_PRIZE_GET_BUTTON_MOBILE)
            elif prize_number == 6:
                self.click_element(
                    self.locators.ListPrizesPurchases
                    .SIXTH_PRIZE_GET_BUTTON_MOBILE)
            elif prize_number == 7:
                self.click_element(
                    self.locators.ListPrizesPurchases
                    .SEVENTH_PRIZE_GET_BUTTON_MOBILE)

    @allure.step('Отображение loader на кнопке покупки приза, '
                 'блок "Win and accumulate coins to redeem for prizes"')
    def displaying_loader_button_get_prize(self, prize_number=7):
        width = self.get_viewport_size().get('width')
        if width > 1023:
            if prize_number == 1:
                self.element_is_visible(
                    self.locators.ListPrizesPurchases
                    .FIRST_PRIZE_GET_BUTTON_LOADING)
            elif prize_number == 2:
                self.element_is_visible(
                    self.locators.ListPrizesPurchases
                    .SECOND_PRIZE_GET_BUTTON_LOADING)
            elif prize_number == 3:
                self.element_is_visible(
                    self.locators.ListPrizesPurchases
                    .THIRD_PRIZE_GET_BUTTON_LOADING)
            elif prize_number == 4:
                self.element_is_visible(
                    self.locators.ListPrizesPurchases
                    .FOURTH_PRIZE_GET_BUTTON_LOADING)
            elif prize_number == 5:
                self.element_is_visible(
                    self.locators.ListPrizesPurchases
                    .FIFTH_PRIZE_GET_BUTTON_LOADING)
            elif prize_number == 6:
                self.element_is_visible(
                    self.locators.ListPrizesPurchases
                    .SIXTH_PRIZE_GET_BUTTON_LOADING)
            elif prize_number == 7:
                self.element_is_visible(
                    self.locators.ListPrizesPurchases
                    .SEVENTH_PRIZE_GET_BUTTON_LOADING)
        else:
            if prize_number == 1:
                self.element_is_visible(
                    self.locators.ListPrizesPurchases
                    .FIRST_PRIZE_GET_BUTTON_LOADING_MOBILE)
            elif prize_number == 2:
                self.element_is_visible(
                    self.locators.ListPrizesPurchases
                    .SECOND_PRIZE_GET_BUTTON_LOADING_MOBILE)
            elif prize_number == 3:
                self.element_is_visible(
                    self.locators.ListPrizesPurchases
                    .THIRD_PRIZE_GET_BUTTON_LOADING_MOBILE)
            elif prize_number == 4:
                self.element_is_visible(
                    self.locators.ListPrizesPurchases
                    .FOURTH_PRIZE_GET_BUTTON_LOADING_MOBILE)
            elif prize_number == 5:
                self.element_is_visible(
                    self.locators.ListPrizesPurchases
                    .FIFTH_PRIZE_GET_BUTTON_LOADING_MOBILE)
            elif prize_number == 6:
                self.element_is_visible(
                    self.locators.ListPrizesPurchases
                    .SIXTH_PRIZE_GET_BUTTON_LOADING_MOBILE)
            elif prize_number == 7:
                self.element_is_visible(
                    self.locators.ListPrizesPurchases
                    .SEVENTH_PRIZE_GET_BUTTON_LOADING_MOBILE)

    @allure.step('Кнопка покупки первого приза заблокирована, блок '
                 '"Win and accumulate coins to redeem for prizes"')
    def button_get_first_prize_to_be_disabled(self):
        width = self.get_viewport_size().get('width')
        if width > 1023:
            self.element_to_be_disabled(
                self.locators.ListPrizesPurchases.FIRST_PRIZE_GET_BUTTON)
        else:
            self.element_to_be_disabled(
                self.locators.ListPrizesPurchases
                .FIRST_PRIZE_GET_BUTTON_MOBILE)

    @allure.step('Кнопка покупки второго приза заблокирована, блок '
                 '"Win and accumulate coins to redeem for prizes"')
    def button_get_second_prize_to_be_disabled(self):
        width = self.get_viewport_size().get('width')
        if width > 1023:
            self.element_to_be_disabled(
                self.locators.ListPrizesPurchases.SECOND_PRIZE_GET_BUTTON)
        else:
            self.element_to_be_disabled(
                self.locators.ListPrizesPurchases
                .SECOND_PRIZE_GET_BUTTON_MOBILE)

    @allure.step('Кнопка покупки третьего приза заблокирована, блок '
                 '"Win and accumulate coins to redeem for prizes"')
    def button_get_third_prize_to_be_disabled(self):
        width = self.get_viewport_size().get('width')
        if width > 1023:
            self.element_to_be_disabled(
                self.locators.ListPrizesPurchases.THIRD_PRIZE_GET_BUTTON)
        else:
            self.element_to_be_disabled(
                self.locators.ListPrizesPurchases
                .THIRD_PRIZE_GET_BUTTON_MOBILE)

    @allure.step('Кнопка покупки четвертого приза заблокирована, блок '
                 '"Win and accumulate coins to redeem for prizes"')
    def button_get_fourth_prize_to_be_disabled(self):
        width = self.get_viewport_size().get('width')
        if width > 1023:
            self.element_to_be_disabled(
                self.locators.ListPrizesPurchases.FOURTH_PRIZE_GET_BUTTON)
        else:
            self.element_to_be_disabled(
                self.locators.ListPrizesPurchases
                .FOURTH_PRIZE_GET_BUTTON_MOBILE)

    @allure.step('Кнопка покупки пятого приза заблокирована, блок '
                 '"Win and accumulate coins to redeem for prizes"')
    def button_get_fifth_prize_to_be_disabled(self):
        width = self.get_viewport_size().get('width')
        if width > 1023:
            self.element_to_be_disabled(
                self.locators.ListPrizesPurchases.FIFTH_PRIZE_GET_BUTTON)
        else:
            self.element_to_be_disabled(
                self.locators.ListPrizesPurchases
                .FIFTH_PRIZE_GET_BUTTON_MOBILE)

    @allure.step('Кнопка покупки шестого приза заблокирована, блок '
                 '"Win and accumulate coins to redeem for prizes"')
    def button_get_sixth_prize_to_be_disabled(self):
        width = self.get_viewport_size().get('width')
        if width > 1023:
            self.element_to_be_disabled(
                self.locators.ListPrizesPurchases.SIXTH_PRIZE_GET_BUTTON)
        else:
            self.element_to_be_disabled(
                self.locators.ListPrizesPurchases
                .SIXTH_PRIZE_GET_BUTTON_MOBILE)

    @allure.step('Кнопка покупки седьмого приза заблокирована, блок '
                 '"Win and accumulate coins to redeem for prizes"')
    def button_get_seventh_prize_to_be_disabled(self):
        width = self.get_viewport_size().get('width')
        if width > 1023:
            self.element_to_be_disabled(self.locators.ListPrizesPurchases
                                        .SEVENTH_PRIZE_GET_BUTTON)
        else:
            self.element_to_be_disabled(self.locators.ListPrizesPurchases
                                        .SEVENTH_PRIZE_GET_BUTTON_MOBILE)

    @allure.step('Сравнение перевода блока "How to take part" '
                 'пользователь авторизован')
    def learn_details_translation_comparison(self, language):
        assertion = Comparison()
        data = PRIZES_PAGE_LOCALES['learn_details'][language]
        (title, first_banner_text, second_banner_text,
         third_banner_text) = self.get_translation_learn_details()
        (button_make_prediction_text, button_rating_text,
         button_conditions_text) = self.get_translation_button_learn_details()
        assertion.equals(title, data['title'])
        assertion.equals(first_banner_text, data['first_banner_text'])
        assertion.equals(second_banner_text, data['second_banner_text'])
        assertion.equals(third_banner_text, data['third_banner_text'])

        assertion.equals(
            button_make_prediction_text, data['make_prediction_button'])
        assertion.equals(button_rating_text, data['rankings_button'])
        assertion.equals(button_conditions_text, data['conditions_button'])

    @allure.step('Сравнение перевода блока "How to take part" пользователь '
                 'не авторизован')
    def learn_details_not_authorized_translation_comparison(self, language):
        assertion = Comparison()
        data = PRIZES_PAGE_LOCALES['learn_details'][language]
        (title, first_banner_text, second_banner_text,
         third_banner_text) = self.get_translation_learn_details()
        (button_make_prediction_text, button_view_tutorial_text,
         button_conditions_text) = (
            self.get_translation_button_not_authorized_learn_details())
        assertion.equals(title, data['title'])
        assertion.equals(
            first_banner_text, data['first_banner_not_authorized_text'])
        assertion.equals(second_banner_text, data['second_banner_text'])
        assertion.equals(third_banner_text, data['third_banner_text'])

        assertion.equals(
            button_make_prediction_text, data['make_prediction_button'])
        assertion.equals(
            button_view_tutorial_text, data['view_tutorial_button'])
        assertion.equals(button_conditions_text, data['conditions_button'])

    @allure.step('Получения текста блока "How to take part"')
    def get_translation_learn_details(self):
        title = self.get_text(self.locators.LearnDetails.LEARN_DETAILS_TITLE)
        first_banner_text = self.get_text(
            self.locators.LearnDetails.FIRST_BANNER_LEARN_DETAILS_TEXT)
        second_banner_text = self.get_text(
            self.locators.LearnDetails.SECOND_BANNER_LEARN_DETAILS_TEXT)
        third_banner_text = self.get_text(
            self.locators.LearnDetails.THIRD_BANNER_LEARN_DETAILS_TEXT)

        return title, first_banner_text, second_banner_text, third_banner_text

    @allure.step('Получения текста кнопок блока "How to take part" '
                 'пользователь авторизован')
    def get_translation_button_learn_details(self):
        button_make_prediction_text = self.get_text(
            self.locators.LearnDetails.LEARN_DETAILS_BUTTON_PREDICTION)
        button_rating_text = self.get_text(
            self.locators.LearnDetails.LEARN_DETAILS_BUTTON_RATING)
        button_conditions_text = self.get_text(
            self.locators.LearnDetails.LEARN_DETAILS_BUTTON_CONTEST)

        return (button_make_prediction_text, button_rating_text,
                button_conditions_text)

    @allure.step('Получения текста кнопок блока "How to take part" '
                 'пользователь не авторизован')
    def get_translation_button_not_authorized_learn_details(self):
        button_make_prediction_text = self.get_text(
            self.locators.LearnDetails.LEARN_DETAILS_BUTTON_PREDICTION)
        button_view_tutorial_text = self.get_text(
            self.locators.LearnDetails.LEARN_DETAILS_BUTTON_TUTORIAL)
        button_conditions_text = self.get_text(
            self.locators.LearnDetails.LEARN_DETAILS_BUTTON_CONTEST)

        return (button_make_prediction_text, button_view_tutorial_text,
                button_conditions_text)

    @allure.step('Переход по гиперссылки "Register", блок "How to take part"'
                 ' пользователь не авторизован')
    def follow_hyperlink_register_learn_details(self):
        self.click_element(
            self.locators.LearnDetails
            .FIRST_BANNER_LEARN_DETAILS_HYPERLINK_REGISTRATION)

    @allure.step('Переход по гиперссылки "log in", блок "How to take part" '
                 'пользователь не авторизован')
    def follow_hyperlink_login_learn_details(self):
        self.click_element(
            self.locators.LearnDetails
            .FIRST_BANNER_LEARN_DETAILS_HYPERLINK_LOGIN)

    @allure.step('Нажатие на кнопку "Make a prediction", блок '
                 '"How to take part"')
    def pressing_button_make_prediction_learn_details(self):
        self.click_element(
            self.locators.LearnDetails.LEARN_DETAILS_BUTTON_PREDICTION)
        self.checking_page_url('.*/')

    @allure.step('Нажатие на кнопку "View tutorial", блок "How to take part"')
    def pressing_button_view_tutorial_learn_details(self):
        self.click_element(
            self.locators.LearnDetails.LEARN_DETAILS_BUTTON_TUTORIAL)
        self.checking_page_url('.*/education')

    @allure.step('Нажатие на кнопку "Rating", блок "How to take part"')
    def pressing_button_rating_learn_details(self):
        self.click_element(
            self.locators.LearnDetails.LEARN_DETAILS_BUTTON_RATING)
        self.checking_page_url('.*/rating')

    @allure.step('Нажатие на кнопку "FULL TERMS AND CONDITIONS", '
                 'блок "How to take part"')
    def pressing_button_conditions_learn_details(self):
        self.click_element(
            self.locators.LearnDetails.LEARN_DETAILS_BUTTON_CONTEST)
        self.checking_page_url('.*/contest-rules')
