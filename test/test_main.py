# test/test_main.py
import pytest
from main import get_random_fox

# Тест успешного ответа API (статус 200)
# Проверяем, что функция возвращает JSON с фото лисы.
def test_get_random_fox(mocker):
    # Мокаем requests.get, чтобы не делать реальный HTTP-запрос
    mock_get = mocker.patch('main.requests.get')
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "image": "https://randomfox.ca/images/32.jpg",
        "link": "https://randomfox.ca/?i=32"
    }

    # Вызываем функцию
    result = get_random_fox()

    # Проверяем, что вернулся ожидаемый JSON
    assert result == {
        "image": "https://randomfox.ca/images/32.jpg",
        "link": "https://randomfox.ca/?i=32"''
    }


# Тест ошибки сервера (статус 500)
# Функция должна вернуть None, так как статус не 200.
def test_get_random_fox_500(mocker):
    mock_get = mocker.patch('main.requests.get')
    mock_get.return_value.status_code = 400

    result = get_random_fox()

    assert result is None


# Тест ошибки сервера (статус 400)
# Функция должна вернуть None, так как статус не 200.
def test_get_random_fox_400(mocker):
    mock_get = mocker.patch('main.requests.get')
    mock_get.return_value.status_code = 500

    result = get_random_fox()

    assert result is None


# Тест исключения (например, проблемы с сетью)
# Проверяем, что функция пробрасывает исключение наружу.
def test_get_random_fox_exception(mocker):
    # side_effect заставляет мок выбрасывать исключение при вызове
    mocker.patch('main.requests.get', side_effect=Exception("Network error"))

    # Проверяем, что функция действительно выбрасывает исключение
    with pytest.raises(Exception):
        get_random_fox()











