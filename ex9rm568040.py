import socket

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

cliente.connect(("10.3.40.100", 5000))
print("Conectado ao servidor!")

resposta = cliente.recv(1024).decode()
print("Servidor respondeu:", resposta)
respSplit = resposta.split()

num1 = respSplit[-1]
num2 = respSplit[-3]
print(int(num1), int(num2))
mensagem = int(num1) + int(num2)
mensagem = str(mensagem)
print(mensagem)

cliente.send(mensagem.encode())

resposta = cliente.recv(1024).decode()
print("Servidor respondeu:", resposta)

cliente.close()

# Servidor respondeu: FLAG{RESPOSTA_CORRETA}