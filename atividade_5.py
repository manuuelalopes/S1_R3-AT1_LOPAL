# Atividade 5 
# nome 
import time
nome = input("Digite seu nome:") 

contagem = 0 
for letra in nome:
  contagem = contagem+1 
while contagem <=3:
  print("Seu nome deve ter mais que 3 caracteres")
  nome = input("Digite seu nome novamente:")
  contagem = 0 
  for letra in nome:
    contagem = contagem +1

#idade
idade = int(input("Digite sua idade ps. sua idade deve estar entre 0 e 111:"))
while idade <0 or idade >111:
  idade = int(input("Digite sua idade novamente!"))

#salario
salario = float(input("Digite seu salario:"))
while salario <0:
  print("salario invalido, por favor digite novamente:")

#sexo
sexo = input("digite o seu sexo (f/m): ")
while sexo != "f" and sexo != "m":
  sexo = input("Sexo não identificado, digite novamente: ")

#estado 
estado = input("qual seu estado civil:")
while estado != "s" and estado != "c" and estado != "v" and estado != "d": 

  estado = input("Estado civil não identificado, digite novamente: ")

print("Considerando dados no sistema...")
time.sleep(2)
print("-" * 20)
print(f"Nome: {nome}")
print(f"Idade: {idade} anos")
print(f"Salário: R$ {salario:.2f}")
print(f"Sexo: {sexo}")
print(f"Estado Civil: {estado}")
