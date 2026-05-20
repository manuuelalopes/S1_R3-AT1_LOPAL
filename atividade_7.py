#Atividade 7 
numero = int(input("Digite um número inteiro descobrir a fatoração: "))
fatorial = 1
for i in range(1, numero + 1):
    fatorial = fatorial * i
print(f"O fatorial de {numero} é {fatorial}")