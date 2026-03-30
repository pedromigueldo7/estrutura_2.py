# 1. Desenvolva um programa que pergunte a velocidade do carro de um usuário. 
# Se a velocidade ultrapassar 80km/h, exiba uma mensagem dizendo que o usuário foi multado. 
# Nesse caso, exiba o valor da multa, cobrando R$ 50,00 por cada km acima de 80 km/h.
# Exemplo: Digite a velocidade em Km/h: 85
# Limite = 80Km/h
# Excedeu 5Km/h
# multa = 5Km/h * R$ 50,00
# Valor da multa: R$ 250,00
# Salvar o código como: multa.py
# multa.py

velocidade = float(input("Digite a velocidade em Km/h: "))
limite = 80

if velocidade > limite:
    excesso = velocidade - limite
    multa = excesso * 50

    print(f"Limite = {limite}Km/h")
    print(f"Excedeu {excesso:.0f}Km/h")
    print(f"multa = {excesso:.0f}Km/h * R$ 50,00")
    print(f"Valor da multa: R$ {multa:.2f}")
else:
    print("Velocidade dentro do limite. Boa viagem!")
