import requests, json

url1 = 'https://api.ipify.org/'
url2 = 'http://ip-api.com/json/{IP}'

IP = requests.get(url1)
dicio = requests.get(f'http://ip-api.com/json/{IP.text}')
dicio2 = dicio.json()

print(f'Meu IP: {IP.text}')
print(f'País: {dicio2['country']}')
print(f'Cidade: {dicio2['city']}')
print(f'Latitude/longetude: {dicio2['lat']} {dicio2['lon']}')