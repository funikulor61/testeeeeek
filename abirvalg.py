import requests

# Ваш текущий URL (замените на ваш реальный адрес, если он другой)
response = requests.get('https://github.com') 

# ВМЕСТО data = response.json() пишем:
print("СТАТУС-КОД:", response.status_code)
print("ПЕРВЫЕ 500 СИМВОЛОВ ОТВЕТА:")
print(response.text[:5000]) 