# 7. Desenvolva um programa que receba um inteiro e exiba o mesmo na tela. Se o valor digitado for em branco exibir 'Dado inválido'
# Salvar o código como: validar_int.py
# Leitura do inteiro
entrada = input("Digite um número inteiro: ")
# Validação do inteiro
if entrada.strip() == "":
    print("Dado inválido")
else:
    try:
        numero = int(entrada)
        print(f"Você digitou: {numero}")
    except ValueError:
        print("Dado inválido. Por favor, digite um número inteiro.")
        
