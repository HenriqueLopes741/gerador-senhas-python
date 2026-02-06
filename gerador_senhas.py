import random
import string

print(" GERADOR DE SENHAS ")

# Pergunta o tamanho da senha
tamanho = int(input("Digite o tamanho da senha: "))

caracteres = string.ascii_letters + string.digits + string.punctuation

# Gera a senha
senha = ""
for i in range(tamanho):
    senha += random.choice(caracteres)

# Mostra a senha
print("\n Senha gerada com sucesso!")
print(f" Sua senha é: {senha}")
