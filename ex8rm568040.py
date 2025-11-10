import os

pasta = input("Nome da pasta: ")
arquivo = input("Nome do arquivo: ")
conteudo = input("Conteudo do arquivo: ")

caminho_pasta = pasta
caminho_arquivo = os.path.join(caminho_pasta, arquivo)

os.makedirs(caminho_pasta, exist_ok=True)

with open(caminho_arquivo, 'w', encoding='utf-8') as f:
    f.write(conteudo)

print(f"Arquivo '{arquivo}' criado em '{caminho_pasta}' com sucesso.")   