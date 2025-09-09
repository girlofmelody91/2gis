import requests
import re

BASE_URL = "https://regions-test.2gis.com"

def test_api():
    # Получение токена
    token_response = requests.post(f"{BASE_URL}/v1/auth/tokens")
    cookie_header = token_response.headers.get('Set-Cookie', '')
    token_match = re.search(r'token=([^;]+)', cookie_header)
    token_value = token_match.group(1)
    headers = {'Cookie': f'token={token_value}'}

    # Тест 1: Валидные данные
    valid_data = {'title': 'Театр', 'lat': 55.028254, 'lon': 82.918501}
    response = requests.post(f"{BASE_URL}/v1/favorites", data=valid_data, headers=headers)
    print(f"Создание с валидными данными: {response.status_code}")
    if response.status_code == 200:
        print(f"ID созданного места: {response.json()['id']}")

    # Тест 2: Отсутствует поле lon
    invalid_data = {'title': 'Тест', 'lat': 55.0}
    response2 = requests.post(f"{BASE_URL}/v1/favorites", data=invalid_data, headers=headers)
    print(f"Создание без поля lon: {response2.status_code}")

    # Тест 3: Невалидные координаты
    bad_coords = {'title': 'Тест', 'lat': 100.0, 'lon': 200.0}
    response3 = requests.post(f"{BASE_URL}/v1/favorites", data=bad_coords, headers=headers)
    print(f"Создание с невалидными координатами: {response3.status_code}")

if __name__ == "__main__":
    test_api()