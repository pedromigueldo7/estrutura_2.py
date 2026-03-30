# 8. Um posto está vendendo combustíveis com a seguinte tabela de descontos: 
#    Álcool:
#       até 20 litros, desconto de 3% por litro
#       acima de 20 litros, desconto de 5% por litro 
#    Gasolina:
#       até 20 litros, desconto de 4% por litro
#       acima de 20 litros, desconto de 6% por litro 

# O programa deverá ler o número de litros vendidos, o tipo de combustível codificado da seguinte forma: 
#    A - Álcool, 
#    G - Gasolina, 
# e o preço por litro do combustível.
# Em seguida, o programa deve calcular e apresentar o valor a ser pago pelo cliente, considerando
# o desconto aplicado.
# Leitura do número de litros vendidos
litros = float(input("Digite o número de litros vendidos: "))
# Leitura do tipo de combustível
tipo_combustivel = input("Digite o tipo de combustível (A para Álcool, G para Gasolina): ").upper()
# Leitura do preço por litro
preco_litro = float(input("Digite o preço por litro do combustível: R$ "))
# Cálculo do valor a ser pago
if tipo_combustivel == "A":
    if litros <= 20:
        desconto = 0.03
    else:
        desconto = 0.05
elif tipo_combustivel == "G":
    if litros <= 20:
        desconto = 0.04
    else:
        desconto = 0.06
else:
    print("Tipo de combustível inválido.")
    desconto = 0
valor_total = litros * preco_litro
valor_desconto = valor_total * desconto
valor_a_pagar = valor_total - valor_desconto
# Exibição do valor a ser pago
print(f"\nValor total: R$ {valor_total:.2f}")
print(f"Desconto: R$ {valor_desconto:.2f}")
print(f"Valor a pagar: R$ {valor_a_pagar:.2f}")
