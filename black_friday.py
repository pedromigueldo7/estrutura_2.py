# 4. Suponha que o professor Atila possua dois logins na rede do SENAI-SP. 
# Construa um programa que valide o acesso do professor à rede. 
# Caso o par usuário/senha informado esteja correto, o programa deve imprimir a mensagem “Seja bem vindo!”.
# Caso contrário, “Usuário e senha não conferem”.
# Dados dos dois logins:
# login 1			login 2
# usuário: atila		usuário: olivi
# senha: 12345		senha: 54321
# Salvar o código como: dois_logins.py

# 5. Na última Black Friday, o gerente de uma loja de perfumes colocou todo o seu estoque em promoção, de acordo com a tabela a seguir:

# Código	Condição de Pagamento	Desconto (%)
# 1 	À vista (em espécie) 	10
# 2	Cartão de débito	5
# 3	Cartão de crédito	3
# Construa um programa que solicite o valor do produto e a condição de pagamento, e apresente o valor final a ser pago pelo cliente.
# Salvar o código como: black_friday.py
# Leitura do valor do produto
valor_produto = float(input("Digite o valor do produto: R$ "))
# Leitura da condição de pagamento
print("Condição de pagamento:")
print("1 - À vista (em espécie)")
print("2 - Cartão de débito")
print("3 - Cartão de crédito")
print("4 - pagar com pix")
condicao_pagamento = int(input("Digite a condição de pagamento (1, 2 ,3 ou 4): "))
# Cálculo do valor final com desconto
if condicao_pagamento == 1:
    desconto = valor_produto * 0.10
elif condicao_pagamento == 2:
    desconto = valor_produto * 0.05
elif condicao_pagamento == 3:
    desconto = valor_produto * 0.03
elif condicao_pagamento == 4:   
    desconto = valor_produto * 0.15

else:
    print("Condição de pagamento inválida.")
    desconto = 0
valor_final = valor_produto - desconto
# Exibição do valor final
print(f"Valor do produto: R$ {valor_produto:.2f}")
print(f"Desconto: R$ {desconto:.2f}")
