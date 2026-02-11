import os 

#Limpando a Tela
os.system("cls")

#1 passo - entrada de dados
print("Exemplo 02 - Login Simples")


usuario = input("Digite seu usuario: ")

#2 Passo - Verificar Dados
if usuario == "admin":
    senha = input("Digite sua senha: ")
  
    if senha == "123":
        print("Acesso Liberado")
    else:
        print("Acesso negado")

else:
    print("Ddos Incorretos")


print("Fim do Programa!")