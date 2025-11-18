from environs import Env

HEADLESS = False  # Открытие браузера в безголовом режиме
DEVICE_MOBILE = "samsung_galaxy_s8_plus"
TIMEOUT = 5000  # Максимальное время ожидания запуска экземпляра браузера
# в миллисекундах.
DEVTOOLS = False  # Только для Chromium** Следует ли автоматически открывать
# панель инструментов
SLOW_MO = 0  # Замедляет работу программы Playwriter на указанное количество
# миллисекунд.
DESKTOP_BROWSER = "chromium"
MOBILE_BROWSER = "chromium"


def get_host_config():
    env = Env()
    env.read_env()

    host = env.str("HOST")
    return host


def get_admin_host_config():
    env = Env()
    env.read_env()

    host = env.str("HOST_ADMIN")
    return host


def get_api_host_config():
    host = get_admin_host_config()
    return host.replace('/admin', '')


def get_user_config():
    """"Загружает данные user из .env файла """
    env = Env()
    env.read_env()

    users_data = env.json("USERS")

    return users_data


def get_viewport_size():
    env = Env()
    env.read_env()

    viewport_size = env.json("VIEWPORT_SIZE")
    return viewport_size


def http_authentication_data_config():
    """"Загружает данные для авторизации на песке из .env файла """
    env = Env()
    env.read_env()

    http_authentication_data = env.json("HTTP_AUTHENTICATION_DATA")

    return http_authentication_data
