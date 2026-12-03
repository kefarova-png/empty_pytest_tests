import pytest


# Для изменения порядка использован пакет pytest-order.
@pytest.mark.order(6)  # Выполнить 6-м из присутствующих функций-методов
def test_method_1(set_up_with_module_parameter):
    print('Сообщение от метода 1')

@pytest.mark.order(5)  # Выполнить 5-м из присутствующих функций-методов
def test_method_2(set_up_with_module_parameter):
    print('Сообщение от метода 2')

@pytest.mark.order(4)  # Выполнить 4-м из присутствующих функций-методов
def test_method_3(set_up_with_module_parameter):
    print('Сообщение от метода 3')

@pytest.mark.order(3)  # Выполнить 3-м из присутствующих функций-методов
def test_method_4(set_up_with_module_parameter):
    print('Сообщение от метода 4')

@pytest.mark.order(2)  # Выполнить 2-м из присутствующих функций-методов
def test_method_5(set_up_with_module_parameter):
    print('Сообщение от метода 5')

@pytest.mark.order(1)  # Выполнить 1-м из присутствующих функций-методов
def test_method_6(set_up_with_module_parameter):
    print('Сообщение от метода 6')
