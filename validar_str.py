# 6. Desenvolva um programa que receba uma string e exiba a mesma na tela. Se o valor digitado for em branco exibir 'Dado inválido'
# Salvar o código como: validar_str.py
# Leitura da string
entrada = input("Digite uma string: ")
# Validação da string
if entrada.strip() == "":
    print("Dado inválido")
else:
    print(f"Você digitou: {entrada}")

    
