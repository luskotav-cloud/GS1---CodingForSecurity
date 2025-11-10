sshd_contagem = 0
arq = 'Linux.log'
contagem_rhost = 0
rhostlist = []

# dicionario = {}
# with open(arq, 'r') as f:
#     for linha in f:
#         linha = linha.strip()
#         if '=' in linha:
#             chave, valor = linha.split('=', 1)
#             dicionario[chave] = valor


with open(arq, 'r') as arquivo:

    for linha in arquivo:
        if 'sshd' in linha:
            sshd_contagem += 1
            if 'rhost' in linha:
                linha = linha.split()
                contagem_rhost += 1
                for item in linha:
                    if 'rhost' in item:
                        rhostlist.append(item)
    oi = set(rhostlist)

    print('Quantidade de logs SSHD: ',sshd_contagem)
    print('Quantidade de rhosts: ', oi)
    print('IPS:', oi)

# falta o terceiro topico