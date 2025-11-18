from playwright.sync_api import Route


def rout_abort(route: Route):
    route.abort()


def response_purchase_prize(route: Route):
    response = route.fetch()
    if not response.ok:
        assert False, 'Запрос не успешен. Код ответа: ' + str(response.status)
    route.fulfill(response=response)


def response_timer_stub(route: Route):
    json = {"start_date": "2023-01-27", "finish_date": "2023-02-02",
            "duration": 7}
    route.fulfill(json=json)
