# main.py
import requests

# Создаём функцию, которая принимает случайное фото лисы
def get_random_fox():
    url = f'https://randomfox.ca/floof'
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        return None