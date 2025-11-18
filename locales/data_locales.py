import json
import os


def upload_profile_locales():
    """"Загружает данные переводов из json файла """
    with open(os.path.dirname(os.path.abspath(__file__))
              + '/profile_page_locales.json', encoding='utf-8') as data_file:
        data = json.load(data_file)
    return data


def upload_prizes_page_locales():
    """"Загружает данные переводов из json файла """
    with open(os.path.dirname(os.path.abspath(__file__))
              + '/prizes_page_locales.json', encoding='utf-8') as data_file:
        data = json.load(data_file)
    return data


def upload_modal_locales():
    """"Загружает данные переводов из json файла """
    with open(os.path.dirname(os.path.abspath(__file__))
              + '/modal_locales.json', encoding='utf-8') as data_file:
        data = json.load(data_file)
    return data


def upload_agreement_page_locales():
    """"Загружает данные переводов из json файла """
    with open(os.path.dirname(os.path.abspath(__file__))
              + '/agreement_page_locales.json', encoding='utf-8') as \
            data_file:
        data = json.load(data_file)
    return data


def upload_errors_locales():
    """"Загружает данные переводов из json файла """
    with open(os.path.dirname(os.path.abspath(__file__))
              + '/field_errors_locales.json', encoding='utf-8') as data_file:
        data = json.load(data_file)
    return data


def upload_education_page_locales():
    """"Загружает данные переводов из json файла """
    with open(os.path.dirname(os.path.abspath(__file__))
              + '/education_page_locales.json', encoding='utf-8') \
            as data_file:
        data = json.load(data_file)
    return data


def upload_activate_confirmation_page_locales():
    """"Загружает данные переводов из json файла """
    with open(os.path.dirname(os.path.abspath(__file__))
              + '/activate_confirmation_page_locale.json', encoding='utf-8')\
            as data_file:
        data = json.load(data_file)
    return data


def upload_faq_page_locales():
    """"Загружает данные переводов из json файла """
    with open(os.path.dirname(os.path.abspath(__file__))
              + '/data_test_page_faq.json', encoding='utf-8') as data_file:
        data = json.load(data_file)
    return data


def upload_predictions_page_locales():
    """"Загружает данные переводов из json файла """
    with open(os.path.dirname(os.path.abspath(__file__))
              + '/data_test_page_predictions.json', encoding='utf-8') \
            as data_file:
        data = json.load(data_file)
    return data


def upload_headers_locales():
    """"Загружает данные переводов из json файла """
    with open(os.path.dirname(os.path.abspath(__file__))
              + '/headers_locales.json', encoding='utf-8') \
            as data_file:
        data = json.load(data_file)
    return data
