import requests

url = 'https://jsonplaceholder.typicode.com/posts?userId=1'
urlu = 'https://jsonplaceholder.typicode.com/users'

titles = []
mari = requests.get(urlu)
users = requests.get(url)

usuario = mari.json()
usumari = usuario[0]
dados = users.json()

for post in dados:
    titles.append(post['title'])

print(titles)
print('Nome: ', usumari['name'])
print('Email: ', usumari['email'])

# titles = titles.split("")
for a in titles:
    print('Titulo: ', a)