# Atividade 4 
n = int(input("Digite os termos que você quer ter:"))

a = 0
b = 1
cont = 0
print("Sua sequencia fibonacci:")

#loop
while cont < n:
  print(a)
  proximo = a + b
  a = b
  b = proximo
  cont = cont + 1 