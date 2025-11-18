import re

import allure
from playwright.sync_api import expect

TIMEOUT = 5000


class BasePage:

    def __init__(self, page, url=''):
        self.page = page
        self.url = url

    @allure.step('Открытие страницы')
    def open(self):
        self.page.goto(self.url)

    @allure.step('Элемент видимый')
    def element_is_visible(self, locator):
        expect(self.page.locator(locator)).to_be_visible(timeout=TIMEOUT)

    @allure.step('Нажатие на элемент')
    def click_element(self, locator):
        self.page.locator(locator).click(timeout=TIMEOUT)

    @allure.step('Выбор элемента из списка')
    def select_options(self, locator, selector):
        self.page.locator(locator).select_option(selector)

    @allure.step('Элемент не видимый')
    def element_is_not_visible(self, locator):
        expect(self.page.locator(locator)).not_to_be_visible(timeout=TIMEOUT)

    @allure.step('Получение аттрибута')
    def get_attribute(self, locator, attribute):
        return self.page.locator(locator).get_attribute(
            attribute, timeout=TIMEOUT)

    @allure.step('Получение текста элемента')
    def get_text(self, locator):
        return self.page.locator(locator).text_content(timeout=TIMEOUT)

    @allure.step('Обновление страницы')
    def refresh(self):
        self.page.reload()

    @allure.step('Очистить элемент')
    def element_clear(self, locator):
        self.page.locator(locator).clear()

    @allure.step('Заполнить элемент')
    def element_fill(self, locator, text):
        self.page.locator(locator).fill(text)

    @allure.step('Проверка url страницы')
    def checking_page_url(self, url):
        expect(self.page).to_have_url(re.compile(url))

    @allure.step('Получение разрешения экрана')
    def get_viewport_size(self):
        return self.page.viewport_size

    @allure.step('Навести курсор на элемент')
    def element_hover(self, locator):
        self.page.locator(locator).hover()

    @allure.step('Элемент не активен')
    def element_to_be_disabled(self, locator):
        expect(self.page.locator(locator)).to_be_disabled(timeout=TIMEOUT)

    @allure.step('Элемент активен')
    def element_not_to_be_disabled(self, locator):
        expect(self.page.locator(locator)).not_to_be_disabled(timeout=TIMEOUT)

    @allure.step('Элемент включен')
    def element_to_be_enabled(self, locator):
        expect(self.page.locator(locator)).to_be_enabled(timeout=TIMEOUT)

    @allure.step('Флажок отмечен')
    def element_to_be_checked(self, locator):
        expect(self.page.locator(locator)).to_be_checked(timeout=TIMEOUT)

    @allure.step('Флажок не отмечен')
    def element_not_to_be_checked(self, locator):
        expect(self.page.locator(locator)).not_to_be_checked(timeout=TIMEOUT)
