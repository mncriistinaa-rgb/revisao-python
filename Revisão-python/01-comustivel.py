import os

#Limpando a tela
os.system ("cls")

#1 passo - Entrada de dados
print("Exemplo 01 - Combustivel")

km = float(input("Digite os KM percorrido: "))
litros = float(input("Digite os Litros gastos"))

#2 passo - Processamento de dados
consumo = km / litros

#3 passo - saída
print("Consumo:", consumo, "km/l")
