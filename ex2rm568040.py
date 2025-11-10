aa = input('Digite 3 números com espaço entre eles: ')
numeros = aa.split()

num1 = int(numeros[0])
num2 = int(numeros[1])
num3 = int(numeros[2])

numUp = max(num1, num2, num3)
numMin = min(num1, num2, num3)
soma = num1+num2+num3

print(f'Maior numero: {numUp}')
print(f'Menor numero: {numMin}')
print(f'Soma dos numeros: {soma}')