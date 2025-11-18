from data.data_test import (
    create_user_password,
    current_date,
    generate_random_string,
    generating_future_date,
    generating_past_date,
    inappropriate_age,
)

USER_LANGUAGE = ['ar', 'en']
PAGES = ['/', '/rating', '/winners', '/prizes', '/faq', '/education']
DEVICE_MOBILE = ['mobile']
DEVICE_DESKTOP = ['desktop']
DEVICE_ALL = ['mobile', 'desktop']
GENDER = ['female', 'male', 'other']
TYPE_AGREEMENT = ['user agreement', 'privacy policy', 'contest rules']
INVALID_DATE_OF_BIRTH = [('required_field', ''),
                         ('incorrect_date_format',
                          generating_past_date()),
                         ('incorrect_date_format', generating_future_date()),
                         ('incorrect_date_format',
                          generate_random_string(8, numbers=True)),
                         ('incorrect_date_format', '31.12.1899'),
                         ('incorrect_date_format', '00.00.0000'),
                         ('incorrect_date_format', '99.99.9999'),
                         ('inappropriate_age', current_date()),
                         ('inappropriate_age', inappropriate_age())]
INVALID_HANDLE = [('required_field', ''),
                  ('incorrect_handle', '_._'),
                  ('incorrect_handle',
                   generate_random_string(
                       20, numbers=True, cyrillic_letters=True)),
                  ('incorrect_handle',
                   generate_random_string(
                       20, latin_letters=True, special_characters=True)),
                  ('incorrect_handle', ' '),
                  ('less_three_characters',
                   generate_random_string(
                       2, numbers=True, latin_letters=True))]
INVALID_NAME = [('required_field', ''),
                ('incorrect_name', '_._'),
                ('incorrect_name',
                 generate_random_string(
                     30, numbers=True, cyrillic_letters=True)),
                ('incorrect_name',
                 generate_random_string(
                     30, latin_letters=True, special_characters=True)),
                ('incorrect_name',
                 generate_random_string(30, special_characters=True))]
INVALID_SURNAME = [('required_field', ''),
                   ('incorrect_surname', '_._'),
                   ('incorrect_surname',
                    generate_random_string(
                        45, numbers=True, cyrillic_letters=True)),
                   ('incorrect_surname',
                    generate_random_string(
                        45,
                        latin_letters=True,
                        special_characters=True)),
                   ('incorrect_surname',
                    generate_random_string(
                        45, special_characters=True))]
INVALID_EMAIL = [('required_field', ''),
                 ('incorrect_email',
                  generate_random_string(
                      45, numbers=True,
                      latin_letters=True,
                      special_characters=True)),
                 ('email_address_long',
                  'testwwwwtestwwwyrtttttfffhhhhgfgfgffhggf'
                  'ffffb@ffffffffffggfg.fggf')
                 # ('email_not_recognized', 'fggfgfgfgf@gffg.ffgg')
                 # - USE_EMAIL_CHECK - в окружениях отключена
                 ]
INVALID_PASSWORD = [('required_field', ''),
                    ('incorrect_password',
                     generate_random_string(
                         7, latin_letters=True,
                         numbers=True,
                         special_characters=True)),
                    ('incorrect_password',
                     generate_random_string(
                         8,
                         latin_letters=True,
                         special_characters=True)),
                    ('incorrect_password',
                     generate_random_string(
                         8, numbers=True,
                         special_characters=True)),
                    ('incorrect_password',
                     generate_random_string(8, latin_letters=True)),
                    ('incorrect_password',
                     generate_random_string(8, numbers=True))]
PRIZE_NUMBER_FOR_PURCHASE = [1, 2, 3, 4, 5, 6, 7]

CLOSING_TYPE_MODAL_WINDOW = ['via_button', 'via_close_button']

INVALID_HANDLE_MY_DATA = [('incorrect_handle', '_._'),
                          ('incorrect_handle',
                           generate_random_string(
                               20, numbers=True, cyrillic_letters=True)),
                          ('incorrect_handle',
                           generate_random_string(
                               20,
                               latin_letters=True,
                               special_characters=True)),
                          ('incorrect_handle', '34err '),
                          ('less_three_characters',
                           generate_random_string(
                               2, numbers=True, latin_letters=True))]

INVALID_NAME_MY_DATA = [('incorrect_name', '_._'),
                        ('incorrect_name',
                         generate_random_string(
                             30, numbers=True, cyrillic_letters=True)),
                        ('incorrect_name',
                         generate_random_string(
                             30,
                             latin_letters=True,
                             special_characters=True)),
                        ('incorrect_name',
                         generate_random_string(
                             30, special_characters=True))]

INVALID_SURNAME_MY_DATA = [('incorrect_surname', '_._'),
                           ('incorrect_surname',
                            generate_random_string(
                                45,
                                numbers=True,
                                cyrillic_letters=True)),
                           ('incorrect_surname',
                            generate_random_string(
                                45,
                                latin_letters=True,
                                special_characters=True)),
                           ('incorrect_surname',
                            generate_random_string(
                                45, special_characters=True)),
                           ('incorrect_surname',
                            generate_random_string(
                                20, latin_letters=True)
                            + generate_random_string(
                                25, special_characters=True,
                                numbers=True,
                                cyrillic_letters=True))]

INVALID_DATE_OF_BIRTH_MY_DATA = [('incorrect_date_format',
                                  generating_past_date()),
                                 ('incorrect_date_format',
                                  generating_future_date()),
                                 ('incorrect_date_format',
                                  generate_random_string(
                                      8, numbers=True)),
                                 ('incorrect_date_format', '31.12.1899'),
                                 ('incorrect_date_format', '00.00.0000'),
                                 ('incorrect_date_format', '99.99.9999'),
                                 ('inappropriate_age', current_date()),
                                 ('inappropriate_age', inappropriate_age())]

INVALID_OLD_PASSWORD = [('required_field', ''),
                        ('invalid_password', create_user_password())]

INVALID_NEW_PASSWORD = [('incorrect_password',
                         generate_random_string(
                             7, latin_letters=True, numbers=True,
                             special_characters=True)),
                        ('incorrect_password',
                         generate_random_string(
                             8, latin_letters=True,
                             special_characters=True)),
                        ('incorrect_password',
                         generate_random_string(
                             8, numbers=True, special_characters=True)),
                        ('incorrect_password',
                         generate_random_string(8, latin_letters=True)),
                        ('incorrect_password',
                         generate_random_string(8, numbers=True))]
