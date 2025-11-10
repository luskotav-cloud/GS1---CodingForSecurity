import requests

url = "https://httpbin.org/get"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}

dados = requests.get(url, headers=headers)
resposta = dados.json()
resp = resposta['headers']

print(resp['User-Agent'])  