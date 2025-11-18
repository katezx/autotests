import allure
import pytest
from data_tests import DEVICE_ALL, USER_LANGUAGE

from pages.login_register_modal_page import LoginRegisterModal
from pages.predictions_page import PredictionsPage


@pytest.mark.usefixtures("accepting_cookies")
@pytest.mark.parametrize("language", USER_LANGUAGE)
@pytest.mark.usefixtures("connect_facebook_request_blocking")
@allure.suite("KamKam Predictions Page")
class TestPredictionsPage:
    @pytest.mark.parametrize("device_type", DEVICE_ALL)
    @allure.feature("Predictions. Пользователь не авторизован")
    class TestUserIsNotAuthorized:
        @allure.title("[2028] Прогнозы. Мои результаты. Пользователь не "
                      "авторизован (language: {language}), "
                      "(device_type: {device_type})")
        def test_my_result(self, page, language):
            predictions = PredictionsPage(page)
            login_modal = LoginRegisterModal(page)
            predictions.checking_the_block_my_result_user_is_not_authorized(
                language)
            predictions.block_my_result_visible()
            predictions.click_all_statistics()
            login_modal.login_modal_open()
            login_modal.checking_the_login_modal(language)
