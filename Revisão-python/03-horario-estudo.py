import os 

os.system("cls")

horas = float(input("Quantas horas você estuda por dia? "))

if horas < 2:
    print("Pouco estudo")
elif horas <= 4:
    print("Estudo médio")
else:
    print("Muito estudo")