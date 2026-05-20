# Atividade 10
senha_certa = "676767"

tentativa = input("Digite sua senha:")

while tentativa != senha_certa:
  print("Senha incorreta, por favor tente de novo")
  tentativa = input("Digite sua senha:")

print("Acesso liberado!!!")