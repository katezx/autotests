import allure


class Comparison:

    @staticmethod
    def equals(actual, expected, text="Сравнение ФР c ОР"):
        """
        Сравнивание ФР с ОР
        Args:
            actual: ФР
            expected: ОР
            text (str): Название шага по умолчанию "Сравнение ФР c ОР"
        """
        with allure.step(text):
            with allure.step('Проверка элемента ' + expected + ' ОР "'
                             + expected + '", ФР "' + actual + '"'):
                assert actual == expected, ('ОР "' + expected
                                            + '" не соответствует ФР "'
                                            + actual + '"')

    @staticmethod
    def equals_array(actual_array, expected_array, text="Сравнение ФР c ОР"):
        assert len(actual_array) == len(expected_array), \
            'Массивы содержат разное количество значений'
        # Сортировка массива.
        # Если одно значение отличается сортировка нарушит последовательность
        actual = sorted(actual_array)
        expected = sorted(expected_array)
        for i in range(len(actual)):
            Comparison.equals(actual[i], expected[i], text)
