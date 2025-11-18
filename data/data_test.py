import json
import random
import time
from datetime import datetime, timedelta

import allure
from mimesis import Gender, Generic, Locale

from data.requests_api import get_me_user

DOMAINS = ['autotest.com']


def get_user(type_user, get_user_config):
    if type_user == 'admin':
        user_login = get_user_config['admin']['login']
        user_password = get_user_config['admin']['password']
    else:
        user_login = get_user_config['user']['login']
        user_password = get_user_config['user']['password']
    return user_login, user_password


def converting_text_to_json(text):
    return json.loads(text)


@allure.feature("Генерация имени и фамилии пользователя")
def create_user_name(language, gender='male'):
    if language == 'ar':
        generic = Generic(Locale.AR_EG)
    else:
        generic = Generic(Locale.EN)
    if gender == 'female':
        if language == 'ar':
            last_name = (generic.person.first_name(gender=Gender.FEMALE)
                         .replace('  ', ' '))
        else:
            last_name = (generic.person.last_name(gender=Gender.MALE)
                         .replace('  ', ' '))
        first_name = (generic.person.first_name(gender=Gender.FEMALE)
                      .replace('  ', ' '))
    else:
        if language == 'ar':
            last_name = (generic.person.first_name(gender=Gender.FEMALE)
                         .replace('  ', ' '))
        else:
            last_name = (generic.person.last_name(gender=Gender.MALE)
                         .replace('  ', ' '))
        first_name = (generic.person.first_name(gender=Gender.MALE)
                      .replace('  ', ' '))
    return first_name, last_name


@allure.feature("Генерация nickname пользователя")
def create_user_handle(language):
    if language == 'ar':
        generic = Generic(Locale.AR_EG)
    else:
        generic = Generic(Locale.EN)
    handle = (generic.person.username(mask='C_l.d')
              .replace('  ', ' '))
    return handle[:20]


@allure.feature("Генерация email пользователя")
def create_user_email():
    generic = Generic()
    email = generic.person.email(domains=DOMAINS)
    return email


@allure.feature("Генерация пароля пользователя")
def create_user_password():
    generic = Generic()
    password_user = generic.person.password(length=16)
    if any(map(str.isdigit, password_user)):
        password = password_user
    else:
        password_user = generic.person.password(length=16)
        if any(map(str.isdigit, password_user)):
            password = password_user
        else:
            password = password_user + '12'
    return password


@allure.feature("Генерация даты рождения пользователя")
def create_user_birth_date():
    generic = Generic()
    birth_date = (generic.person.birthdate(min_year=1900, max_year=2005)
                  .strftime('%d.%m.%Y'))
    return birth_date


@allure.feature("Генерация личных данных пользователя")
def create_user(language, gender=None):
    handle = create_user_handle(language)
    first_name, last_name = create_user_name(language, gender)
    birth_date = create_user_birth_date()
    email = create_user_email()
    password = create_user_password()
    return handle, first_name, last_name, birth_date, email, password


@allure.feature("Генерация данных пользователя для отправки приза")
def create_data_user(language):
    if language == 'ar':
        generic = Generic(Locale.AR_EG)
    else:
        generic = Generic(Locale.EN)

    identifier = generic.person.identifier('##-##/##')
    phone_number = generic.person.phone_number()
    address = generic.address.address()
    review = generating_text(language)

    return identifier, phone_number, address, review


@allure.feature("Генерация текста")
def generating_text(language, quantity=5):
    if language == 'ar':
        generic = Generic(Locale.AR_EG)
    else:
        generic = Generic(Locale.EN)
    review = generic.text.text(quantity)

    return review


@allure.feature("Генерация невалидной даты от 1000 г до 1899")
def generating_past_date():
    generic = Generic()
    date = generic.datetime.date(1000, end=1899).strftime('%d.%m.%Y')
    return date


@allure.feature("Генерация будущей даты")
def generating_future_date():
    generic = Generic()
    current_year = int(datetime.now().strftime('%Y'))
    date = (generic.datetime.date(start=current_year+1, end=2999)
            .strftime('%d.%m.%Y'))
    return date


@allure.feature("Текущая дата")
def current_date():
    return datetime.now().strftime('%d.%m.%Y')


@allure.feature("Возраст меньше 18 лет")
def inappropriate_age():
    data = datetime.now() + timedelta(1)
    return (data.strftime('%d') + '.' + data.strftime('%m') + '.'
            + str(int(data.strftime('%Y'))-18))


@allure.feature("Генерация случайной строки")
def generate_random_string(length,
                           latin_letters=False,
                           cyrillic_letters=False,
                           numbers=False,
                           special_characters=False):
    letters = ''
    if latin_letters:
        letters = letters + "qwertyuiopasdfghjklzxcvbnm"
    if cyrillic_letters:
        letters = letters + "йцукенгшщзхъфывапролджэячсмитьбюё"
    if numbers:
        letters = letters + "1234567890"
    if special_characters:
        letters = letters + "!@#$%^&*()_+=-.,/ '"
    rand_string = ''.join(random.choice(letters) for i in range(length))
    return rand_string


@allure.feature("Получение данных авторизованного пользователя")
def get_data_user(api_context, login, password):
    data = get_me_user(api_context, login, password)
    email = data['email']
    username = data['username']
    first_name = data['first_name']
    last_name = data['last_name']
    date_of_birth = data['date_of_birth']
    gender = data['gender']
    coins = data['coins']
    return (email, username, first_name, last_name,
            date_conversion(date_of_birth), gender, coins)


@allure.feature("Получение текста аватарки пользователя")
def get_text_user_avatar(username):
    return username[0]


@allure.feature("Преобразование даты")
def date_conversion(data):
    dt = time.strptime(data, '%Y-%m-%d')
    return time.strftime('%d.%m.%Y', dt)


@allure.feature("Обрезка строки")
def line_trimming(text, length):
    return text[:length]
