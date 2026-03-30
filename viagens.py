# 3. Programa para calcular o preço da passagem de viagem
# Pergunta a distância desejada e calcula o preço conforme a tabela:
# - R$ 0,50 por km para viagens de até 200 km
# - R$ 0,45 por km para viagens mais longas

# Leitura da distância
distancia = float(input("Digite a distância desejada em km: "))

# Cálculo do preço da passagem
if distancia <= 200:
    preco = distancia * 0.50
else:
    preco = distancia * 0.45

# Exibição do resultado
print(f"\nDistância: {distancia} km")
print(f"Preço da passagem: R$ {preco:.2f}")
