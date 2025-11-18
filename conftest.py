import time

import allure
import pytest
from playwright.sync_api import Page, Playwright

from config import (
    DESKTOP_BROWSER,
    DEVICE_MOBILE,
    DEVTOOLS,
    HEADLESS,
    MOBILE_BROWSER,
    SLOW_MO,
    TIMEOUT,
    get_viewport_size,
    http_authentication_data_config,
)


@pytest.fixture()
def browser(playwright: Playwright, device_type):
    if device_type == 'mobile':
        if MOBILE_BROWSER == 'firefox':
            browser_type = playwright.firefox
        elif MOBILE_BROWSER == 'chromium':
            browser_type = playwright.chromium
        else:
            browser_type = playwright.webkit
    else:
        if DESKTOP_BROWSER == 'firefox':
            browser_type = playwright.firefox
        elif DESKTOP_BROWSER == 'webkit':
            browser_type = playwright.webkit
        else:
            browser_type = playwright.chromium
    browser = browser_type.launch(
        channel='chromium',
        headless=HEADLESS,
        slow_mo=SLOW_MO,
        devtools=DEVTOOLS,
        timeout=TIMEOUT
    )

    yield browser
    browser.close()


@pytest.fixture()
def context(playwright: Playwright, browser, device_type):
    iphone_13 = playwright.devices['iPhone 13']
    iphone_se = playwright.devices['iPhone SE']
    samsung_galaxy_s8_plus = playwright.devices['Galaxy S8']
    if DEVICE_MOBILE == "samsung_galaxy_s8_plus":
        device_mobile = samsung_galaxy_s8_plus
    elif DEVICE_MOBILE == "iphone_13":
        device_mobile = iphone_13
    else:
        device_mobile = iphone_se
    if device_type == 'mobile':
        context = browser.new_context(
            http_credentials=http_authentication_data_config(),
            **device_mobile
        )
    else:
        context = browser.new_context(
            http_credentials=http_authentication_data_config(),
            viewport=get_viewport_size()
        )
    yield context
    context.close()


@pytest.fixture()
def page(context):
    page = context.new_page()
    page.set_default_timeout(5000)
    page.set_default_navigation_timeout(30000)
    yield page
    page.close()


@pytest.fixture(scope='session')
def browser_admin(playwright: Playwright):
    browser_admin = playwright.chromium.launch()

    yield browser_admin
    browser_admin.close()


@pytest.fixture(scope='session')
def page_admin(browser_admin):
    context = browser_admin.new_context()
    page_admin = context.new_page()
    yield page_admin
    page_admin.close()
    context.close()


@pytest.fixture()
def api_context(playwright: Playwright, language):
    api_context = playwright.request.new_context(
        extra_http_headers={"accept-language": language}
    )
    yield api_context
    api_context.dispose()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == 'call' and report.failed:
        try:
            if "browser" in item.funcargs:
                # скриншот для def browser(): Playwright
                page: Page = item.funcargs["page"]
                allure.attach(
                    page.screenshot(type='png', full_page=True),
                    name='ScreenShot',  # name=f"{slugify(item.nodeid)}.png",
                    # from slugify import slugify
                    attachment_type=allure.attachment_type.PNG
                )
        except Exception as e:
            print(f'Fail to take screen-shot: {e}')


@pytest.fixture(autouse=True, scope='session')
def footer_session_scope():
    """Сообщает время в конце session(сеанса)."""
    yield
    now = time.time()
    print('--')
    print('finished : {}'.format(
        time.strftime('%d %b %X', time.localtime(now)))
    )
    print('-----------------')


@pytest.fixture(autouse=True)
def footer_function_scope():
    """Сообщает продолжительность теста после каждой функции."""
    start = time.time()
    yield
    stop = time.time()
    delta = stop - start
    print('\ntest duration : {:0.3} seconds'.format(delta))
