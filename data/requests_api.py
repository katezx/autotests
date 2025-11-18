from config import get_api_host_config

api_host = get_api_host_config()


def get_prizes_api(api_context):
    response = api_context.get(
        api_host + '/api/v1/xxx_items/?ordering=-xxx, id')
    if (len(response.json()['results'])) == 0:
        assert False, 'Список призов пуст'
    else:
        prizes = response.json()['results']
    return prizes


def get_awards_api(api_context):
    response = api_context.get(api_host + '/api/xxx/awards/xxxx/')
    if (len(response.json()['results'])) == 0:
        assert False, 'Список наград пуст'
    else:
        awards = response.json()['results']
    return awards


def get_periods_api(api_context):
    response = api_context.get(api_host + '/api/xxx/periods/xxxx/')
    start_date = response.json()['start_date']
    finish_date = response.json()['finish_date']
    return start_date, finish_date


def post_jwt_create(api_context, login, password):
    response = api_context.post(
        url=api_host + "/api/xxx/jwt/xxxx/",
        data={"email": login, "password": password})
    if response.ok:
        access = response.json()['access']
    else:
        assert False, ('Авторизация не успешна ' + response.status +
                       response.status_text)
    return access


def get_me_user(api_context, login, password):
    response = api_context.get(
        url=api_host + "/api/xxx/auth/users/xxx/",
        headers={"authorization": 'Bearer ' + post_jwt_create(
            api_context, login, password)})
    return response.json()


def get_notifications_unread_count_user(api_context, login, password):
    response = api_context.get(
        url=api_host + "/api/xxx/notifications/unread_xxxx/",
        headers={"authorization": 'Bearer ' + post_jwt_create(
            api_context, login, password)})
    return response.json()['unread_count']
