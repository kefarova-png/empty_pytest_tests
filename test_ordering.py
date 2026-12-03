import pytest


# Для изменения порядка выполнения функций был использован пакет pytest-order

@pytest.mark.order(6)  # Это будет выполнено 6-м из существующих тест-функций
def test_method_1(set_up_with_module_parameter):
    print('Сообщение от метода 1')

@pytest.mark.order(5)  # Это будет выполнено 5-м из существующих тест-функций
def test_method_2(set_up_with_module_parameter):
    print('Сообщение от метода 2')

@pytest.mark.order(4)  # Это будет выполнено 4-м из существующих тест-функций
def test_method_3(set_up_with_module_parameter):
    print('Сообщение от метода 3')

@pytest.mark.order(3)  # Это будет выполнено 3-м из существующих тест-функций
def test_method_4(set_up_with_module_parameter):
    print('Сообщение от метода 4')

@pytest.mark.order(2)  # Это будет выполнено 2-м из существующих тест-функций
def test_method_5(set_up_with_module_parameter):
    print('Сообщение от метода 5')

@pytest.mark.order(1)  # Это будет выполнено 1-м из существующих тест-функций
def test_method_6(set_up_with_module_parameter):
    print('Сообщение от метода 6')