## Atividade 2
n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
n3 = int(input("Digite o terceiro número: "))
numeros = [n1, n2, n3]
maior = numeros[0]
if numeros[1] > maior:
    maior = numeros[1]
if numeros[2] > maior:
    maior = numeros[2]

menor = numeros[0]

if numeros[1] < menor:
    menor = numeros[1]

if numeros[2] < menor:
    menor = numeros[2]

print(f"o maior número é: {maior}")
print(f"o menor número é: {menor}")
